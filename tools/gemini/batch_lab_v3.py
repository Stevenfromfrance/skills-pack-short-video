#!/usr/bin/env python3
"""Generate missing lab-v3 hero/env assets via Nano Banana 3.

Respects free-tier: stops cleanly on 429.
Usage:
  ./tools/gemini/banana3.sh  # venv
  tools/gemini/.venv/bin/python tools/gemini/batch_lab_v3.py [--limit N] [--dry-run]
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from banana3 import (  # noqa: E402
    DEFAULT_MODEL,
    MASTER_REF,
    PROMPT_LOCK,
    _alpha_stats,
    _assemble_prompt,
    _b64,
    _client,
    _image_part,
    _mime,
    _response_format,
    _save_interaction_image,
    _text_part,
    _write_meta,
)

OUT = ROOT / "brand" / "character" / "sprites" / "lab-v3" / "banana3"
REF_SCENE = (
    ROOT
    / "brand"
    / "character"
    / "refs"
    / "lab-v3"
    / "scenes"
    / "9x16"
    / "scene-present-point-board.jpg"
)

JOBS = [
    {
        "id": "env-lab-empty-9x16",
        "kind": "generate",
        "out": "env/env-lab-empty-9x16.png",
        "background": "opaque",
        "aspect_ratio": "9:16",
        "image_size": "2K",
        "character_lock": False,
        "refs": [REF_SCENE],
        "prompt": (
            "Exact same locked engineering lab room as the reference image. "
            "REMOVE the woman completely. Empty midground floor for character compositing. "
            "Keep chalkboard with motor diagram and formulas V=I·R P=U·I, "
            "foreground workbench tools, shelves left, CRT desk right, window light. "
            "HD pixel voxel engineer style. No people."
        ),
    },
    {
        "id": "env-lab-board-blank-9x16",
        "kind": "generate",
        "out": "env/env-lab-board-blank-9x16.png",
        "background": "opaque",
        "aspect_ratio": "9:16",
        "image_size": "2K",
        "character_lock": False,
        "refs": [REF_SCENE],
        "prompt": (
            "Exact same locked engineering lab as reference, NO character. "
            "Chalkboard completely blank clean green. Keep FG desk, shelves, CRT, window. "
            "HD pixel voxel engineer style."
        ),
    },
    {
        "id": "hero-idle-breath",
        "kind": "generate",
        "out": "hero/hero-idle-breath.png",
        "background": "transparent",
        "aspect_ratio": "2:3",
        "image_size": "2K",
        "character_lock": True,
        "character_ref": True,
        "refs": [REF_SCENE],
        "prompt": (
            "Isolated full-body heroine only on transparent background. "
            "Neutral friendly idle standing pose, arms relaxed, looking at camera. "
            "Same outfit/hair/goggles as refs. No lab room, no desk, no shadow plate."
        ),
    },
    {
        "id": "hero-talk-01",
        "kind": "generate",
        "out": "hero/hero-talk-01.png",
        "background": "transparent",
        "aspect_ratio": "2:3",
        "image_size": "2K",
        "character_lock": True,
        "character_ref": True,
        "refs": [REF_SCENE],
        "prompt": (
            "Isolated full-body heroine transparent BG. Teaching talk pose, "
            "one hand open explaining, mouth slightly open, confident smile. "
            "No room, no desk."
        ),
    },
    {
        "id": "hero-write-chalk",
        "kind": "generate",
        "out": "hero/hero-write-chalk.png",
        "background": "transparent",
        "aspect_ratio": "2:3",
        "image_size": "2K",
        "character_lock": True,
        "character_ref": True,
        "refs": [REF_SCENE],
        "prompt": (
            "Isolated full-body heroine transparent BG. Facing left-ish, writing on "
            "imaginary chalkboard with chalk in right hand, tablet in left. Focused. "
            "No room drawn."
        ),
    },
    {
        "id": "hero-shrug",
        "kind": "generate",
        "out": "hero/hero-shrug.png",
        "background": "transparent",
        "aspect_ratio": "2:3",
        "image_size": "2K",
        "character_lock": True,
        "character_ref": True,
        "refs": [REF_SCENE],
        "prompt": (
            "Isolated full-body heroine transparent BG. Confused shrug, both palms up, "
            "raised eyebrows. Same locked design. No room."
        ),
    },
    {
        "id": "hero-wink-cta",
        "kind": "generate",
        "out": "hero/hero-wink-cta.png",
        "background": "transparent",
        "aspect_ratio": "2:3",
        "image_size": "2K",
        "character_lock": True,
        "character_ref": True,
        "refs": [REF_SCENE],
        "prompt": (
            "Isolated waist-up heroine transparent BG. Playful wink + thumbs up for CTA endcard. "
            "No room."
        ),
    },
    {
        "id": "hero-wave-hello",
        "kind": "generate",
        "out": "hero/hero-wave-hello.png",
        "background": "transparent",
        "aspect_ratio": "2:3",
        "image_size": "2K",
        "character_lock": True,
        "character_ref": True,
        "refs": [REF_SCENE],
        "prompt": (
            "Isolated full-body heroine transparent BG. Friendly wave hello with right hand, "
            "tablet in left. Big smile. No room."
        ),
    },
    {
        "id": "hero-show-prop-battery",
        "kind": "generate",
        "out": "hero/hero-show-prop-battery.png",
        "background": "transparent",
        "aspect_ratio": "2:3",
        "image_size": "2K",
        "character_lock": True,
        "character_ref": True,
        "refs": [REF_SCENE],
        "prompt": (
            "Isolated full-body heroine transparent BG. Holds EV battery pack module toward camera "
            "with both hands, teaching pose. No room."
        ),
    },
    {
        "id": "cu-emotion-sheet",
        "kind": "generate",
        "out": "sheets/sheet-emotions-cu.png",
        "background": "transparent",
        "aspect_ratio": "16:9",
        "image_size": "2K",
        "character_lock": True,
        "character_ref": True,
        "refs": [REF_SCENE],
        "prompt": (
            "Sprite sheet of the SAME locked heroine face+shoulders, 2 rows x 5: "
            "surprise, angry/fail, confused, think, eureka, smile, wink, serious, exhausted, determined. "
            "Transparent BG, labeled cells, consistent face/hair/goggles."
        ),
    },
]


def run_job(client, job: dict, dry: bool) -> dict:
    out = OUT / job["out"]
    if out.exists() and out.stat().st_size > 5000:
        return {"id": job["id"], "status": "exists", "out": str(out)}
    if dry:
        return {"id": job["id"], "status": "dry-run", "out": str(out)}

    prompt = _assemble_prompt(
        job["prompt"],
        use_lock=job.get("character_lock", False),
        extra_lock=None,
    )
    parts = []
    for ref in job.get("refs") or []:
        parts.append(_image_part(Path(ref)))
    if job.get("character_ref") and MASTER_REF.is_file():
        parts.append(_image_part(MASTER_REF))
    parts.append(_text_part(prompt))
    inputs = parts if len(parts) > 1 else prompt

    try:
        interaction = client.interactions.create(
            model=DEFAULT_MODEL,
            input=inputs,
            response_format=_response_format(
                background=job["background"],
                aspect_ratio=job.get("aspect_ratio"),
                image_size=job.get("image_size", "1K"),
                mime_type="image/png",
            ),
        )
    except Exception as e:
        err = str(e)
        if "429" in err or "RESOURCE_EXHAUSTED" in err:
            return {"id": job["id"], "status": "quota", "error": err[:300]}
        return {"id": job["id"], "status": "error", "error": err[:500]}

    _save_interaction_image(interaction, out)
    stats = _alpha_stats(out) if job["background"] == "transparent" else {"mode": "opaque"}
    _write_meta(
        out,
        {
            "id": job["id"],
            "interaction_id": getattr(interaction, "id", None),
            "prompt": prompt,
            "alpha": stats,
        },
    )
    return {"id": job["id"], "status": "ok", "out": str(out), "alpha": stats}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--sleep", type=float, default=2.0)
    args = ap.parse_args()

    # Prefer GEMINI_API_KEY for AI Studio
    if os.environ.get("GEMINI_API_KEY"):
        os.environ.pop("GOOGLE_API_KEY", None)

    jobs = JOBS[: args.limit] if args.limit else JOBS
    client = None if args.dry_run else _client()
    results = []
    for job in jobs:
        print("→", job["id"], flush=True)
        r = run_job(client, job, args.dry_run)
        results.append(r)
        print(json.dumps(r), flush=True)
        if r.get("status") == "quota":
            print("STOP: quota exhausted", flush=True)
            break
        if not args.dry_run and r.get("status") == "ok":
            time.sleep(args.sleep)

    summary = OUT / "batch-summary.json"
    summary.parent.mkdir(parents=True, exist_ok=True)
    summary.write_text(json.dumps(results, indent=2) + "\n")
    print("summary", summary)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
