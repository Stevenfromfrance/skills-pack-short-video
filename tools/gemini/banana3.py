#!/usr/bin/env python3
"""Gemini Nano Banana 3 — generate / edit RGBA assets for the short pipeline.

Uses Interactions API (v1beta) + gemini-nano-banana-3.
Reads GEMINI_API_KEY or GOOGLE_API_KEY from repo-root .env (never prints secrets).
"""

from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import sys
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_MODEL = "gemini-nano-banana-3"
PROMPT_LOCK = ROOT / "brand" / "character" / "prompt_lock.txt"
MASTER_REF = (
    ROOT / "brand" / "character" / "refs" / "master" / "master-01-hero-walk-repair.jpg"
)


def _load_env() -> None:
    load_dotenv(ROOT / ".env")
    load_dotenv(ROOT / ".env.local")
    # Prefer GEMINI_API_KEY for AI Studio Nano Banana (SDK otherwise picks GOOGLE_API_KEY).
    import os

    gem = (os.environ.get("GEMINI_API_KEY") or "").strip()
    if gem:
        os.environ["GEMINI_API_KEY"] = gem
        os.environ.pop("GOOGLE_API_KEY", None)


def _client() -> genai.Client:
    _load_env()
    return genai.Client(http_options={"api_version": "v1beta"})


def _mime(path: Path) -> str:
    guessed, _ = mimetypes.guess_type(str(path))
    if guessed:
        return guessed
    suffix = path.suffix.lower()
    if suffix == ".png":
        return "image/png"
    if suffix in {".jpg", ".jpeg"}:
        return "image/jpeg"
    if suffix == ".webp":
        return "image/webp"
    raise SystemExit(f"unsupported image type: {path}")


def _b64(path: Path) -> str:
    return base64.b64encode(path.read_bytes()).decode("utf-8")


def _image_part(path: Path) -> dict:
    return {"type": "image", "mime_type": _mime(path), "data": _b64(path)}


def _text_part(text: str) -> dict:
    return {"type": "text", "text": text}


def _assemble_prompt(
    prompt: str,
    *,
    use_lock: bool,
    extra_lock: Path | None,
) -> str:
    chunks: list[str] = []
    if use_lock and PROMPT_LOCK.is_file():
        chunks.append(PROMPT_LOCK.read_text(encoding="utf-8").strip())
    if extra_lock and extra_lock.is_file():
        chunks.append(extra_lock.read_text(encoding="utf-8").strip())
    chunks.append(prompt.strip())
    return "\n\n".join(c for c in chunks if c)


def _response_format(
    *,
    background: str,
    aspect_ratio: str | None,
    image_size: str,
    mime_type: str,
) -> dict:
    fmt: dict = {
        "type": "image",
        "background": background,
        "mime_type": mime_type,
        "image_size": image_size,
    }
    if aspect_ratio:
        fmt["aspect_ratio"] = aspect_ratio
    return fmt


def _save_interaction_image(interaction, out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    img = getattr(interaction, "output_image", None)
    if img is None:
        # Fallbacks across SDK shapes
        outputs = getattr(interaction, "outputs", None) or []
        for item in outputs:
            data = getattr(item, "data", None) or (
                item.get("data") if isinstance(item, dict) else None
            )
            if data:
                raw = base64.b64decode(data)
                out.write_bytes(raw)
                return out
        raise SystemExit(
            "no output_image on interaction "
            f"(id={getattr(interaction, 'id', None)!r})"
        )
    data = getattr(img, "data", None)
    if not data:
        raise SystemExit("output_image.data empty")
    out.write_bytes(base64.b64decode(data))
    return out


def _alpha_stats(path: Path) -> dict:
    with Image.open(path) as im:
        im = im.convert("RGBA")
        alpha = im.getchannel("A")
        hist = alpha.histogram()
        transparent = sum(hist[:250])
        opaque = sum(hist[250:])
        return {
            "size": list(im.size),
            "mode": im.mode,
            "transparent_px": transparent,
            "opaque_px": opaque,
            "has_alpha": transparent > 0,
        }


def _write_meta(out: Path, payload: dict) -> None:
    meta = out.with_suffix(out.suffix + ".meta.json")
    meta.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def cmd_generate(args: argparse.Namespace) -> int:
    client = _client()
    prompt = _assemble_prompt(
        args.prompt, use_lock=args.character_lock, extra_lock=args.lock_file
    )
    inputs: list | str
    if args.ref or args.character_ref:
        parts: list = []
        refs = list(args.ref or [])
        if args.character_ref:
            if not MASTER_REF.is_file():
                raise SystemExit(f"missing character master ref: {MASTER_REF}")
            refs = [MASTER_REF, *refs]
        for ref in refs:
            parts.append(_image_part(Path(ref)))
        parts.append(_text_part(prompt))
        inputs = parts
    else:
        inputs = prompt

    interaction = client.interactions.create(
        model=args.model,
        input=inputs,
        response_format=_response_format(
            background=args.background,
            aspect_ratio=args.aspect_ratio,
            image_size=args.image_size,
            mime_type=args.mime_type,
        ),
        previous_interaction_id=args.previous or None,
    )
    out = Path(args.out)
    _save_interaction_image(interaction, out)
    stats = _alpha_stats(out)
    _write_meta(
        out,
        {
            "model": args.model,
            "interaction_id": getattr(interaction, "id", None),
            "background": args.background,
            "aspect_ratio": args.aspect_ratio,
            "image_size": args.image_size,
            "character_lock": args.character_lock,
            "refs": [str(p) for p in (args.ref or [])]
            + (["character:master"] if args.character_ref else []),
            "prompt": prompt,
            "alpha": stats,
        },
    )
    print(json.dumps({"ok": True, "out": str(out), "alpha": stats}, indent=2))
    return 0


def cmd_edit(args: argparse.Namespace) -> int:
    client = _client()
    src = Path(args.image)
    if not src.is_file():
        raise SystemExit(f"missing --image {src}")
    prompt = _assemble_prompt(
        args.prompt, use_lock=args.character_lock, extra_lock=args.lock_file
    )
    parts: list = [_image_part(src)]
    if args.character_ref:
        if not MASTER_REF.is_file():
            raise SystemExit(f"missing character master ref: {MASTER_REF}")
        parts.append(_image_part(MASTER_REF))
    for ref in args.ref or []:
        parts.append(_image_part(Path(ref)))
    parts.append(_text_part(prompt))

    interaction = client.interactions.create(
        model=args.model,
        input=parts,
        response_format=_response_format(
            background=args.background,
            aspect_ratio=args.aspect_ratio,
            image_size=args.image_size,
            mime_type=args.mime_type,
        ),
        previous_interaction_id=args.previous or None,
    )
    out = Path(args.out)
    _save_interaction_image(interaction, out)
    stats = _alpha_stats(out)
    _write_meta(
        out,
        {
            "model": args.model,
            "interaction_id": getattr(interaction, "id", None),
            "mode": "edit",
            "source": str(src),
            "background": args.background,
            "prompt": prompt,
            "alpha": stats,
        },
    )
    print(json.dumps({"ok": True, "out": str(out), "alpha": stats}, indent=2))
    return 0


def _add_common(p: argparse.ArgumentParser) -> None:
    p.add_argument("--out", required=True, help="Output PNG path")
    p.add_argument(
        "--model",
        default=DEFAULT_MODEL,
        help=f"Model id (default {DEFAULT_MODEL})",
    )
    p.add_argument(
        "--background",
        choices=("transparent", "opaque", "auto"),
        default="transparent",
    )
    p.add_argument(
        "--aspect-ratio",
        default="1:1",
        help='e.g. 1:1, 9:16, 16:9 (omit with "" for model default)',
    )
    p.add_argument("--image-size", default="1K", choices=("1K", "2K", "4K", "8K"))
    p.add_argument("--mime-type", default="image/png")
    p.add_argument(
        "--character-lock",
        action=argparse.BooleanOptionalAction,
        default=False,
        help="Prefix brand/character/prompt_lock.txt",
    )
    p.add_argument(
        "--character-ref",
        action="store_true",
        help="Attach master character ref image",
    )
    p.add_argument(
        "--ref",
        action="append",
        default=[],
        help="Extra reference image (repeatable)",
    )
    p.add_argument("--lock-file", type=Path, default=None)
    p.add_argument(
        "--previous",
        default=None,
        help="previous_interaction_id for stateful follow-up",
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="banana3",
        description="Gemini Nano Banana 3 asset CLI (RGBA / edits)",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    g = sub.add_parser("generate", help="Text(+refs) → image")
    g.add_argument("--prompt", required=True)
    _add_common(g)
    g.set_defaults(func=cmd_generate)

    e = sub.add_parser("edit", help="Edit existing image (keeps alpha if transparent)")
    e.add_argument("--image", required=True)
    e.add_argument("--prompt", required=True)
    _add_common(e)
    e.set_defaults(func=cmd_edit)

    args = parser.parse_args(argv)
    if args.aspect_ratio == "":
        args.aspect_ratio = None
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
