#!/usr/bin/env python3
"""Mix VO + SFX cues into one WAV using ffmpeg (no extra deps)."""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path


def parse_cues(path: Path) -> tuple[int, list[dict]]:
    text = path.read_text(encoding="utf-8")
    fps_m = re.search(r"^fps:\s*(\d+)", text, re.M)
    fps = int(fps_m.group(1)) if fps_m else 30
    cues: list[dict] = []
    blocks = re.split(r"\n\s*-\s+id:", text)
    for block in blocks[1:]:
        cid = block.splitlines()[0].strip()
        sfx = re.search(r"sfx:\s*(\S+)", block)
        frame = re.search(r"start_frame:\s*(\d+)", block)
        gain = re.search(r"gain_db:\s*([-0-9.]+)", block)
        if not (sfx and frame):
            continue
        cues.append(
            {
                "id": cid,
                "sfx": sfx.group(1),
                "start_frame": int(frame.group(1)),
                "gain_db": float(gain.group(1)) if gain else -6.0,
            }
        )
    return fps, cues


def resolve_sfx(sfx_id: str, sfx_root: Path) -> Path:
    # match id to file stem under brand/sfx
    matches = list(sfx_root.rglob(f"{sfx_id}.*"))
    if not matches:
        # try path from manifest-style names
        matches = [p for p in sfx_root.rglob("*") if p.stem == sfx_id and p.suffix.lower() in {".wav", ".mp3", ".ogg"}]
    if not matches:
        raise FileNotFoundError(f"SFX not found for id={sfx_id} under {sfx_root}")
    return matches[0]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("vo_wav")
    ap.add_argument("cues_yaml")
    ap.add_argument("out_wav")
    ap.add_argument("--sfx-root", default="brand/sfx")
    args = ap.parse_args()

    vo = Path(args.vo_wav)
    cues_path = Path(args.cues_yaml)
    out = Path(args.out_wav)
    sfx_root = Path(args.sfx_root)
    fps, cues = parse_cues(cues_path)

    if not cues:
        subprocess.check_call(["ffmpeg", "-y", "-i", str(vo), str(out)])
        print(f"No cues; copied VO → {out}")
        return 0

    with tempfile.TemporaryDirectory() as td:
        td_path = Path(td)
        inputs = ["-i", str(vo)]
        filter_parts = []
        # [0] = vo
        for i, cue in enumerate(cues, start=1):
            sfx_path = resolve_sfx(cue["sfx"], sfx_root)
            delay_ms = int(round(cue["start_frame"] / fps * 1000))
            inputs += ["-i", str(sfx_path)]
            # delay then volume
            filter_parts.append(
                f"[{i}]adelay={delay_ms}|{delay_ms},volume={cue['gain_db']}dB[s{i}]"
            )
        mix_inputs = "[0]" + "".join(f"[s{i}]" for i in range(1, len(cues) + 1))
        n = 1 + len(cues)
        filter_complex = ";".join(filter_parts) + f";{mix_inputs}amix=inputs={n}:normalize=0:dropout_transition=0[mix]"
        cmd = [
            "ffmpeg",
            "-y",
            *inputs,
            "-filter_complex",
            filter_complex,
            "-map",
            "[mix]",
            str(out),
        ]
        print(" ".join(cmd))
        subprocess.check_call(cmd)

    print(f"OK → {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
