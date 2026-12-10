#!/usr/bin/env python3
"""Generate EP.01 VO with Chatterbox voice clone from user studio master."""
from __future__ import annotations

import wave
from pathlib import Path

import numpy as np
import torch
import torchaudio as ta

ROOT = Path(__file__).resolve().parents[2]
REF_FULL = ROOT / "brand/voice/clone-ref.wav"
REF_CLIP = ROOT / "brand/voice/clone-ref-12s.wav"
SCRIPT = ROOT / "projects/ep01-know-your-specs/audio/vo-script.txt"
OUT_DIR = ROOT / "projects/ep01-know-your-specs/audio"
RAW = OUT_DIR / "vo-clone-raw.wav"
FINAL = OUT_DIR / "vo.wav"


def make_ref_clip(src: Path, dest: Path, seconds: float = 12.0) -> None:
    wav, sr = ta.load(str(src))
    if wav.shape[0] > 1:
        wav = wav.mean(dim=0, keepdim=True)
    n = int(sr * seconds)
    # take from 1s offset to skip WhatsApp pops
    start = min(int(sr * 1.0), max(0, wav.shape[-1] - n))
    clip = wav[:, start : start + n]
    dest.parent.mkdir(parents=True, exist_ok=True)
    ta.save(str(dest), clip, sr)
    print(f"ref clip → {dest} ({seconds}s @ {sr})")


def chunks_from_script(text: str) -> list[str]:
    # split on blank lines / paragraphs
    parts = [p.strip().replace("\n", " ") for p in text.split("\n\n") if p.strip()]
    # further split long paras on sentence ends if needed
    out: list[str] = []
    for p in parts:
        if len(p) < 420:
            out.append(p)
            continue
        buf = ""
        for sent in p.replace("…", "… ").split(". "):
            sent = sent.strip()
            if not sent:
                continue
            if not sent.endswith((".", "?", "!", "…")):
                sent += "."
            if len(buf) + len(sent) < 380:
                buf = f"{buf} {sent}".strip()
            else:
                if buf:
                    out.append(buf)
                buf = sent
        if buf:
            out.append(buf)
    return out


def main() -> None:
    device = "mps" if torch.backends.mps.is_available() else "cpu"
    print("device:", device)
    make_ref_clip(REF_FULL, REF_CLIP, 12.0)

    from chatterbox.tts import ChatterboxTTS

    model = ChatterboxTTS.from_pretrained(device=device)
    text = SCRIPT.read_text(encoding="utf-8")
    parts = chunks_from_script(text)
    print(f"segments: {len(parts)}")

    audio_bits: list[np.ndarray] = []
    sr = None
    for i, part in enumerate(parts, 1):
        print(f"[{i}/{len(parts)}] {part[:70]}…")
        wav = model.generate(
            part,
            audio_prompt_path=str(REF_CLIP),
            exaggeration=0.45,
            cfg_weight=0.5,
            temperature=0.7,
        )
        # wav is torch tensor
        if hasattr(wav, "cpu"):
            arr = wav.squeeze().detach().cpu().numpy()
        else:
            arr = np.asarray(wav).squeeze()
        if sr is None:
            sr = getattr(model, "sr", 24000)
        audio_bits.append(arr.astype(np.float32))
        # tiny pause between paras
        audio_bits.append(np.zeros(int(sr * 0.22), dtype=np.float32))

    full = np.concatenate(audio_bits)
    # peak normalize soft before ffmpeg master
    peak = np.max(np.abs(full)) + 1e-9
    full = full / peak * 0.95

    RAW.parent.mkdir(parents=True, exist_ok=True)
    ta.save(str(RAW), torch.from_numpy(full).unsqueeze(0), sr)
    print("raw →", RAW)

    # studio master via ffmpeg
    import subprocess

    subprocess.check_call(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(RAW),
            "-af",
            "highpass=f=80,lowpass=f=14000,afftdn=nr=8:nf=-30,"
            "equalizer=f=3200:t=q:w=1.2:g=2.5,acompressor=threshold=-18dB:ratio=2.5:attack=5:release=50:makeup=1.5,"
            "alimiter=limit=-1.2dB,loudnorm=I=-14:TP=-1.5:LRA=9",
            "-ar",
            "48000",
            str(FINAL),
        ]
    )
    print("studio VO →", FINAL)


if __name__ == "__main__":
    main()
