#!/usr/bin/env python3
"""Remaster all lab-v3 assets onto ONE locked empty lab background.

Rule: background pixels come ONLY from bg-lab-empty-LOCKED.png.
Only the heroine sprite changes (pose / slight x zone).
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from PIL import Image
from rembg import new_session, remove

ROOT = Path(__file__).resolve().parents[2]
LOCKED_BG = ROOT / "brand/world/environments/lab/v3/locked/bg-lab-empty-LOCKED.png"
SCENES = ROOT / "brand/character/refs/lab-v3/scenes/9x16"
CUTOUTS = ROOT / "brand/character/sprites/lab-v3/hero-cutouts"
POSES = ROOT / "brand/character/sprites/lab-v3/hero-poses-only"
OUT_PLANS = ROOT / "brand/character/refs/lab-v3/remastered/plans"
OUT_HEROES = ROOT / "brand/character/refs/lab-v3/remastered/heroes"
OUT_META = ROOT / "brand/character/refs/lab-v3/remastered/manifest.yaml"
REMOTION = (
    ROOT
    / "projects/ep01-know-your-specs/remotion/public/assets/lab-v3/remastered"
)

# filename hints → horizontal anchor (0..1)
ZONE_HINTS = [
    (r"right|thumbs|think|celebrate|confused|adjust|present-right", 0.58),
    (r"left|walk-left|welcome", 0.42),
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
    a = im.split()[-1]
    bbox = a.getbbox()
    return im.crop(bbox) if bbox else im


def extract_hero(path: Path, session) -> Image.Image:
    im = Image.open(path).convert("RGBA")
    # Already a cutout with lots of transparency?
    a = im.getchannel("A")
    hist = a.histogram()
    transparent = sum(hist[:10])
    if im.mode == "RGBA" and transparent > (im.width * im.height * 0.25):
        return trim_alpha(im)
    cut = remove(im, session=session)
    return trim_alpha(cut)


def place_hero(
    bg: Image.Image,
    hero: Image.Image,
    *,
    x_frac: float,
    hero_h_frac: float = 0.52,
    feet_y_frac: float = 0.72,
) -> tuple[Image.Image, dict]:
    W, H = bg.size
    hero_h = int(H * hero_h_frac)
    ratio = hero_h / max(1, hero.height)
    nw = max(1, int(hero.width * ratio))
    hero_r = hero.resize((nw, hero_h), Image.Resampling.NEAREST)
    feet_y = int(H * feet_y_frac)
    x = int(W * x_frac - hero_r.width / 2)
    y = feet_y - hero_r.height
    x = max(0, min(W - hero_r.width, x))
    y = max(0, min(H - hero_r.height, y))
    canvas = bg.copy().convert("RGBA")
    canvas.alpha_composite(hero_r, (x, y))
    meta = {
        "x": x,
        "y": y,
        "x_frac": x_frac,
        "hero_size": [hero_r.width, hero_r.height],
    }
    return canvas.convert("RGB"), meta


def main() -> int:
    if not LOCKED_BG.is_file():
        raise SystemExit(f"missing locked BG: {LOCKED_BG}")

    OUT_PLANS.mkdir(parents=True, exist_ok=True)
    OUT_HEROES.mkdir(parents=True, exist_ok=True)
    REMOTION.mkdir(parents=True, exist_ok=True)

    bg = Image.open(LOCKED_BG).convert("RGB")
    bg_sha = hashlib.sha256(LOCKED_BG.read_bytes()).hexdigest()
    session = new_session("u2net")

    jobs: list[tuple[str, Path, float]] = []

    for p in sorted(SCENES.glob("scene-*.jpg")):
        jobs.append((p.stem.replace("scene-", "from-scene-"), p, zone_for(p.stem)))
    for p in sorted(CUTOUTS.glob("hero-*.png")):
        jobs.append((p.stem.replace("hero-", "from-cutout-"), p, zone_for(p.stem)))
    for p in sorted(POSES.glob("hero-*.png")):
        jobs.append((p.stem.replace("hero-", "from-pose-"), p, zone_for(p.stem)))

    # de-dupe by normalized pose keyword preference: poses > cutouts > scenes
    # Keep all — user asked everything remastered; names already namespaced.

    manifest = {
        "rule": "locked_background_only_hero_moves",
        "locked_bg": str(LOCKED_BG.relative_to(ROOT)),
        "locked_bg_sha256": bg_sha,
        "locked_bg_size": list(bg.size),
        "assets": [],
    }

    print(f"BG {bg.size} sha={bg_sha[:16]}…  jobs={len(jobs)}")
    for stem, src, x_frac in jobs:
        try:
            hero = extract_hero(src, session)
        except Exception as e:
            print("FAIL extract", src.name, e)
            continue
        hero_out = OUT_HEROES / f"{stem}.png"
        hero.save(hero_out)
        plan, meta = place_hero(bg, hero, x_frac=x_frac)
        plan_out = OUT_PLANS / f"plan-{stem}.png"
        plan.save(plan_out)
        # sync remotion
        plan.save(REMOTION / plan_out.name)
        hero.save(REMOTION / f"hero-{stem}.png")
        entry = {
            "id": stem,
            "source": str(src.relative_to(ROOT)),
            "plan": str(plan_out.relative_to(ROOT)),
            "hero": str(hero_out.relative_to(ROOT)),
            **meta,
        }
        manifest["assets"].append(entry)
        print("OK", stem, meta["x"], meta["y"])

    # contact sheet (max 20)
    assets = manifest["assets"][:20]
    if assets:
        W, H = bg.size
        cols = 5
        rows = (len(assets) + cols - 1) // cols
        sheet = Image.new("RGB", (W * cols, H * rows), (16, 16, 16))
        for i, a in enumerate(assets):
            im = Image.open(ROOT / a["plan"])
            r, c = divmod(i, cols)
            sheet.paste(im, (c * W, r * H))
        sheet.resize((W * cols // 2, H * rows // 2), Image.Resampling.NEAREST).save(
            OUT_PLANS.parent / "contact-sheet-remastered.jpg", quality=90
        )

    import yaml  # type: ignore

    try:
        OUT_META.write_text(yaml.safe_dump(manifest, sort_keys=False), encoding="utf-8")
    except Exception:
        OUT_META.with_suffix(".json").write_text(
            json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
        )

    # copy locked bg into remotion
    Image.open(LOCKED_BG).save(REMOTION / "bg-lab-empty-LOCKED.png")
    print("done", len(manifest["assets"]), "→", OUT_PLANS)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
