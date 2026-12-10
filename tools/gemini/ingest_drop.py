#!/usr/bin/env python3
"""Ingest assets generated in Google AI Studio (Pro web) into the brand library.

While the Gemini API key is Free Tier, generate in AI Studio UI with your
€21 Pro plan, export PNGs/JPGs, drop them here, then run this script.

  brand/inbox/banana-drop/   ← put exports here
  tools/gemini/.venv/bin/python tools/gemini/ingest_drop.py

Options:
  --kind scene|hero|prop|sheet   (default: scene)
  --slug my-pose-name            filename stem (optional)
"""

from __future__ import annotations

import argparse
import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INBOX = ROOT / "brand" / "inbox" / "banana-drop"
DEST = {
    "scene": ROOT / "brand" / "character" / "refs" / "lab-v3" / "scenes" / "9x16",
    "hero": ROOT / "brand" / "character" / "sprites" / "lab-v3" / "hero-cutouts",
    "prop": ROOT / "brand" / "world" / "props" / "inbox",
    "sheet": ROOT / "brand" / "character" / "refs" / "lab-v3" / "sheets",
}
REMOTION = (
    ROOT
    / "projects"
    / "ep01-know-your-specs"
    / "remotion"
    / "public"
    / "assets"
    / "lab-v3"
)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--kind", choices=DEST.keys(), default="scene")
    ap.add_argument("--slug", default="")
    ap.add_argument("--to-remotion", action="store_true", help="Also copy into Remotion public")
    args = ap.parse_args()

    INBOX.mkdir(parents=True, exist_ok=True)
    out_dir = DEST[args.kind]
    out_dir.mkdir(parents=True, exist_ok=True)

    files = sorted(
        p
        for p in INBOX.iterdir()
        if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"} and p.is_file()
    )
    if not files:
        print(f"Inbox empty: {INBOX}")
        print("Drop AI Studio exports there, then re-run.")
        return 0

    stamp = datetime.now().strftime("%Y%m%d-%H%M")
    moved = []
    for i, src in enumerate(files, 1):
        stem = args.slug or src.stem
        stem = stem.replace(" ", "-").lower()
        prefix = {
            "scene": "scene-",
            "hero": "hero-",
            "prop": "prop-",
            "sheet": "sheet-",
        }[args.kind]
        if not stem.startswith(prefix.rstrip("-")):
            stem = f"{prefix}{stem}"
        dest = out_dir / f"{stem}-{stamp}-{i:02d}{src.suffix.lower()}"
        shutil.move(str(src), str(dest))
        moved.append(dest)
        if args.to_remotion:
            sub = {"scene": "scenes", "hero": "hero", "sheet": "sheets", "prop": "props"}[
                args.kind
            ]
            rdir = REMOTION / sub
            rdir.mkdir(parents=True, exist_ok=True)
            shutil.copy2(dest, rdir / dest.name)
        print("→", dest.relative_to(ROOT))

    print(f"Ingested {len(moved)} file(s) as {args.kind}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
