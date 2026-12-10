#!/usr/bin/env python3
"""Slice presenter hero into CharacterRig parts + procedural mouths/eyes."""
from __future__ import annotations

from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
HERO = ROOT / "public/library/sprites/presenter/hero.png"
OUT = ROOT / "public/assets/character"
OUT.mkdir(parents=True, exist_ok=True)


def harden(arr: np.ndarray, thr: int = 160) -> np.ndarray:
    a = arr.copy()
    mask = a[:, :, 3] < thr
    a[mask] = 0
    a[:, :, 3] = np.where(a[:, :, 3] >= thr, 255, 0).astype(np.uint8)
    return a


def save(name: str, arr: np.ndarray) -> None:
    Image.fromarray(harden(arr)).save(OUT / name)
    print("wrote", name, arr.shape[1], "x", arr.shape[0])


def mouth_sheet(w: int = 48, h: int = 28) -> None:
    """Procedural pixel mouths A–F matching Rhubarb visemes."""
    skin = (120, 72, 52, 255)
    lip = (90, 40, 40, 255)
    dark = (35, 15, 15, 255)
    teeth = (235, 230, 220, 255)

    def blank():
        return np.zeros((h, w, 4), dtype=np.uint8)

    def draw_base(img, open_h: int, roundness: float = 0.5, teeth_on=False, pinch=False):
        im = Image.fromarray(img)
        d = ImageDraw.Draw(im)
        cx, cy = w // 2, h // 2 + 2
        rw = int(14 * (0.55 if pinch else 1.0))
        rh = max(2, open_h)
        # lips outer
        d.ellipse([cx - rw - 2, cy - rh - 2, cx + rw + 2, cy + rh + 2], fill=lip)
        if open_h <= 2:
            d.ellipse([cx - rw, cy - 1, cx + rw, cy + 2], fill=dark)
        else:
            d.ellipse([cx - rw, cy - rh, cx + rw, cy + rh], fill=dark)
            if teeth_on and open_h >= 5:
                d.rectangle([cx - rw + 3, cy - rh + 1, cx + rw - 3, cy - 1], fill=teeth)
        return np.array(im)

    variants = {
        "mouth_A.png": draw_base(blank(), 1, pinch=False),  # closed
        "mouth_B.png": draw_base(blank(), 3, teeth_on=True),
        "mouth_C.png": draw_base(blank(), 6, teeth_on=True),
        "mouth_D.png": draw_base(blank(), 10, teeth_on=True),
        "mouth_E.png": draw_base(blank(), 5, pinch=False),  # O-ish wider
        "mouth_F.png": draw_base(blank(), 3, pinch=True),
    }
    for name, arr in variants.items():
        save(name, arr)


def eye_overlays(head: np.ndarray) -> None:
    """eyes_open = transparent (use base face); eyes_closed = lids painted."""
    h, w = head.shape[:2]
    open_img = np.zeros_like(head)
    save("eyes_open.png", open_img)

    closed = np.zeros_like(head)
    im = Image.fromarray(closed)
    d = ImageDraw.Draw(im)
    # approximate eye band relative to head crop
    y = int(h * 0.55)
    for cx in (int(w * 0.38), int(w * 0.62)):
        d.ellipse([cx - 10, y - 3, cx + 10, y + 4], fill=(55, 35, 28, 255))
        d.line([cx - 9, y, cx + 9, y], fill=(30, 18, 14, 255), width=2)
    save("eyes_closed.png", np.array(im))


def main() -> None:
    hero = harden(np.array(Image.open(HERO).convert("RGBA")))
    H, W = hero.shape[:2]
    ys, xs = np.where(hero[:, :, 3] > 0)
    x0, x1 = int(xs.min()), int(xs.max())
    y0, y1 = int(ys.min()), int(ys.max())
    # normalize canvas to full hero size for easy stacking
    canvas = np.zeros_like(hero)
    canvas[y0 : y1 + 1, x0 : x1 + 1] = hero[y0 : y1 + 1, x0 : x1 + 1]

    # Relative bands from bbox
    bh = y1 - y0 + 1
    head_y1 = y0 + int(bh * 0.28)
    torso_y1 = y0 + int(bh * 0.62)

    torso = canvas.copy()
    torso[:head_y1, :, 3] = 0  # remove head from torso base
    # clear arm regions lightly — keep full torso+legs+arms as base idle
    save("torso_base.png", torso)

    head = canvas.copy()
    head[head_y1 + 8 :, :, 3] = 0
    save("head_base.png", head)

    # Arms: left/right halves below head, above knees
    arm_band = canvas.copy()
    arm_band[:head_y1, :, 3] = 0
    arm_band[torso_y1:, :, 3] = 0
    mid = (x0 + x1) // 2
    left = arm_band.copy()
    left[:, mid:, 3] = 0
    right = arm_band.copy()
    right[:, :mid, 3] = 0
    save("arm_left_idle.png", left)
    save("arm_left_point.png", left)  # same crop; pose via rotate in rig
    save("arm_right_chin.png", right)
    save("arm_right_gesture.png", right)

    # Also keep full body for fallback / shadow
    save("body_full.png", canvas)

    eye_overlays(head[y0:head_y1, x0:x1] if head_y1 > y0 else head)
    mouth_sheet()
    print("CharacterRig parts →", OUT)


if __name__ == "__main__":
    main()
