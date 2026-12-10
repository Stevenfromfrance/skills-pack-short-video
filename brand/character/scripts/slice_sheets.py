#!/usr/bin/env python3
"""Slice locked character sheets into hero + pose/anim frames (PNG, keyed)."""
from __future__ import annotations

import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
SHEETS = ROOT / "brand/character/sheets"
OUT = ROOT / "brand/character/sprites"
OUT.mkdir(parents=True, exist_ok=True)

# 1024×576 sheets: left hero + right 2×6 grid with label bands under each row
COMMON_GRID = {
    "origin": (435, 72),
    "cell": (94, 190),
    "gap": (3, 48),  # vertical gap includes label strip
    "cols": 6,
    "rows": 2,
}

LAYOUTS = {
    "sheet-expressions.jpg": {
        "pack": "expressions",
        "hero": (8, 52, 355, 568),
        "grid": {
            **COMMON_GRID,
            "names": [
                ["surprise-01", "surprise-02", "surprise-03", "fail-01", "fail-02", "fail-03"],
                ["think-01", "think-02", "think-03", "eureka-01", "eureka-02", "eureka-03"],
            ],
        },
    },
    "sheet-educational-presenter.jpg": {
        "pack": "presenter",
        "hero": (8, 52, 355, 568),
        "grid": {
            **COMMON_GRID,
            "names": [
                ["present-01", "present-02", "present-03", "present-04", "present-05", "present-06"],
                ["talk-01", "talk-02", "talk-03", "talk-04", "talk-05", "talk-06"],
            ],
        },
    },
    "sheet-mechanic-scientist.jpg": {
        "pack": "mechanic",
        "hero": (8, 52, 355, 568),
        "grid": {
            **COMMON_GRID,
            "names": [
                ["walk-01", "walk-02", "walk-03", "walk-04", "walk-05", "walk-06"],
                ["repair-01", "repair-02", "repair-03", "repair-04", "idle-01", "idle-02"],
            ],
        },
    },
    "sheet-dance.jpg": {
        "pack": "dance",
        "hero": (8, 52, 355, 568),
        "grid": {
            **COMMON_GRID,
            "names": [
                ["viral-01", "viral-02", "viral-03", "viral-04", "viral-05", "viral-06"],
                ["groove-01", "groove-02", "groove-03", "groove-04", "groove-05", "groove-06"],
            ],
        },
    },
}


def key_blueprint(im: Image.Image) -> Image.Image:
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            # blueprint navy / grid lines
            if b >= r + 10 and b >= g + 5 and r < 95 and g < 110 and b < 160:
                px[x, y] = (0, 0, 0, 0)
            elif r < 40 and g < 55 and b < 80:
                px[x, y] = (0, 0, 0, 0)
    return im


def trim_alpha(im: Image.Image, pad: int = 2) -> Image.Image:
    bbox = im.split()[-1].getbbox()
    if not bbox:
        return im
    l, t, r, b = bbox
    l = max(0, l - pad)
    t = max(0, t - pad)
    r = min(im.width, r + pad)
    b = min(im.height, b + pad)
    return im.crop((l, t, r, b))


def main() -> None:
    index: dict = {"sprites": [], "packs": {}}
    for sheet_name, cfg in LAYOUTS.items():
        im = Image.open(SHEETS / sheet_name).convert("RGBA")
        pack = cfg["pack"]
        pack_dir = OUT / pack
        pack_dir.mkdir(parents=True, exist_ok=True)

        hero = trim_alpha(key_blueprint(im.crop(cfg["hero"])))
        hero_path = pack_dir / "hero.png"
        hero.save(hero_path)
        index["sprites"].append({"id": f"{pack}-hero", "path": str(hero_path.relative_to(ROOT))})
        frames = []

        g = cfg["grid"]
        ox, oy = g["origin"]
        cw, ch = g["cell"]
        gx, gy = g["gap"]
        for row in range(g["rows"]):
            for col in range(g["cols"]):
                name = g["names"][row][col]
                x0 = ox + col * (cw + gx)
                y0 = oy + row * (ch + gy)
                frame = trim_alpha(key_blueprint(im.crop((x0, y0, x0 + cw, y0 + ch))))
                fp = pack_dir / f"{name}.png"
                frame.save(fp)
                frames.append(name)
                index["sprites"].append({"id": f"{pack}-{name}", "path": str(fp.relative_to(ROOT))})

        index["packs"][pack] = {"hero": f"brand/character/sprites/{pack}/hero.png", "frames": frames}
        print(f"OK {pack}: {hero.size} hero + {len(frames)} frames")

    (OUT / "index.json").write_text(json.dumps(index, indent=2))
    print("total", len(index["sprites"]))


if __name__ == "__main__":
    main()
