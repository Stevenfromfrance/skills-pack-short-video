#!/usr/bin/env python3
"""Remaster plans with desk-sandwich integration (not sticker).

z1 locked BG → z2 contact shadow + hero → z3 FG desk occluder
Hero is PART of the room: behind workbench, soft floor shadow, legs clipped by desk.
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from rembg import new_session, remove

ROOT = Path(__file__).resolve().parents[2]
LOCKED = ROOT / "brand/world/environments/lab/v3/locked"
BG = LOCKED / "bg-lab-empty-LOCKED.png"
FG = LOCKED / "fg_desk_LOCKED.png"
DESK_LINE = int((LOCKED / "desk_line.txt").read_text().strip())

SCENES = ROOT / "brand/character/refs/lab-v3/scenes/9x16"
POSES = ROOT / "brand/character/sprites/lab-v3/hero-poses-only"
OUT = ROOT / "brand/character/refs/lab-v3/remastered/sandwich"
OUT_CANON = OUT / "canon"
REMOTION = (
    ROOT
    / "projects/ep01-know-your-specs/remotion/public/assets/lab-v3/remastered/sandwich"
)

ZONE_HINTS = [
    (r"right|thumbs|think|celebrate|confused|adjust|present-right", 0.56),
    (r"left|walk-left|welcome", 0.44),
    (r"solder|lean|bench", 0.50),
    (r"walk-to-board|back-point|lookback", 0.48),
]


def zone_for(name: str, default: float = 0.50) -> float:
    n = name.lower()
    for pat, x in ZONE_HINTS:
        if re.search(pat, n):
            return x
    return default


def trim_alpha(im: Image.Image) -> Image.Image:
    bbox = im.split()[-1].getbbox()
    return im.crop(bbox) if bbox else im


def extract_hero(path: Path, session) -> Image.Image:
    im = Image.open(path).convert("RGBA")
    a = im.getchannel("A")
    if sum(a.histogram()[:10]) > im.width * im.height * 0.25:
        return trim_alpha(im)
    return trim_alpha(remove(im, session=session))


def contact_shadow(w: int, h: int, strength: float = 0.45) -> Image.Image:
    """Soft elliptical floor shadow (light from window RIGHT → shade slightly left)."""
    sh = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(sh)
    # ellipse under feet, stretched horizontally
    ew, eh = int(w * 0.55), int(h * 0.10)
    cx, cy = w // 2 - int(w * 0.04), int(h * 0.92)  # bias left of feet
    d.ellipse([cx - ew, cy - eh, cx + ew, cy + eh], fill=(0, 0, 0, int(255 * strength)))
    return sh.filter(ImageFilter.GaussianBlur(radius=max(4, w // 40)))


def compose(bg: Image.Image, fg: Image.Image, hero: Image.Image, x_frac: float):
    W, H = bg.size
    canvas = bg.convert("RGBA")

    # Hero height ~48% of frame; feet BELOW desk line so desk occludes legs
    hero_h = int(H * 0.48)
    ratio = hero_h / max(1, hero.height)
    nw = max(1, int(hero.width * ratio))
    hero_r = hero.resize((nw, hero_h), Image.Resampling.NEAREST)

    feet_y = DESK_LINE + int(H * 0.12)  # legs under desk lip
    x = int(W * x_frac - hero_r.width / 2)
    y = feet_y - hero_r.height
    x = max(0, min(W - hero_r.width, x))
    y = max(0, min(H - hero_r.height, y))

    # Shadow first (on floor, under desk occlusion too — looks grounded)
    sh = contact_shadow(hero_r.width, hero_r.height)
    canvas.alpha_composite(sh, (x, y))
    canvas.alpha_composite(hero_r, (x, y))

    # FG desk on top → heroine PART of sandwich (behind bench)
    if fg.mode != "RGBA":
        fg = fg.convert("RGBA")
    if fg.size != (W, H):
        fg = fg.resize((W, H), Image.Resampling.NEAREST)
    canvas.alpha_composite(fg)

    meta = {"x": x, "y": y, "x_frac": x_frac, "desk_line": DESK_LINE, "feet_y": feet_y}
    return canvas.convert("RGB"), meta


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    OUT_CANON.mkdir(parents=True, exist_ok=True)
    REMOTION.mkdir(parents=True, exist_ok=True)

    bg = Image.open(BG).convert("RGB")
    fg = Image.open(FG)
    bg_sha = hashlib.sha256(BG.read_bytes()).hexdigest()
    session = new_session("u2net")

    jobs: list[tuple[str, Path, float]] = []
    for p in sorted(SCENES.glob("scene-*.jpg")):
        jobs.append((p.stem.replace("scene-", ""), p, zone_for(p.stem)))
    for p in sorted(POSES.glob("hero-*.png")):
        jobs.append((p.stem.replace("hero-", "pose-"), p, zone_for(p.stem)))

    print(f"desk_line={DESK_LINE} bg={bg.size} sha={bg_sha[:12]} jobs={len(jobs)}")
    manifest = {"rule": "desk_sandwich", "desk_line": DESK_LINE, "bg_sha": bg_sha, "assets": []}

    for stem, src, xf in jobs:
        hero = extract_hero(src, session)
        plan, meta = compose(bg, fg, hero, xf)
        out = OUT / f"plan-{stem}.png"
        plan.save(out)
        plan.save(REMOTION / out.name)
        if not stem.startswith("pose-"):
            plan.save(OUT_CANON / f"plan-{stem}.png")
        manifest["assets"].append({"id": stem, "source": str(src), **meta})
        print("OK", stem, meta)

    # contact sheet canon
    canon = sorted(OUT_CANON.glob("plan-*.png"))
    if canon:
        W, H = bg.size
        cols = 6
        rows = (len(canon) + cols - 1) // cols
        sheet = Image.new("RGB", (W * cols, H * rows), (10, 10, 10))
        for i, p in enumerate(canon):
            r, c = divmod(i, cols)
            sheet.paste(Image.open(p), (c * W, r * H))
        sheet.resize((W * cols // 3, H * rows // 3)).save(
            OUT / "contact-sheet-sandwich.jpg", quality=90
        )
        # verify BG top identical
        a = np.array(Image.open(canon[0]))
        ok = all(np.array_equal(np.array(Image.open(p))[:200], a[:200]) for p in canon)
        print("top200 identical", ok, "canon", len(canon))

    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    Image.open(BG).save(REMOTION / "bg-lab-empty-LOCKED.png")
    Image.open(FG).save(REMOTION / "fg_desk_LOCKED.png")
    print("→", OUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
