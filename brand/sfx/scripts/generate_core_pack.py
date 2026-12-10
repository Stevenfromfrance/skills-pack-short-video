#!/usr/bin/env python3
"""Generate royalty-free procedural SFX pack as 48kHz mono WAV (stdlib only)."""
from __future__ import annotations

import math
import random
import struct
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SFX = ROOT / "brand/sfx"
SR = 48000


def write_wav(path: Path, samples: list[float]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "w") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        frames = b"".join(
            struct.pack("<h", max(-32767, min(32767, int(s * 32767)))) for s in samples
        )
        w.writeframes(frames)


def env(i: int, n: int, attack: float, release: float) -> float:
    a = int(SR * attack)
    r = int(SR * release)
    if i < a:
        return i / max(1, a)
    if i > n - r:
        return max(0.0, (n - i) / max(1, r))
    return 1.0


def sine(freq: float, dur: float, vol: float = 0.5, attack=0.01, release=0.08) -> list[float]:
    n = int(SR * dur)
    return [vol * env(i, n, attack, release) * math.sin(2 * math.pi * freq * i / SR) for i in range(n)]


def noise(dur: float, vol: float = 0.3, attack=0.02, release=0.1) -> list[float]:
    n = int(SR * dur)
    rng = random.Random(42)
    return [vol * env(i, n, attack, release) * (rng.random() * 2 - 1) for i in range(n)]


def whoosh(dur: float, vol: float = 0.35) -> list[float]:
    n = int(SR * dur)
    rng = random.Random(7)
    out = []
    for i in range(n):
        # band-limited-ish noise with rising HP feel
        t = i / n
        s = (rng.random() * 2 - 1) * vol * (0.3 + 0.7 * t) * env(i, n, 0.02, 0.12)
        out.append(s)
    return out


def main() -> None:
    files = {
        "whoosh/soft-01.wav": whoosh(0.32, 0.3),
        "whoosh/fast-01.wav": whoosh(0.18, 0.4),
        "whoosh/reverse-01.wav": list(reversed(whoosh(0.35, 0.28))),
        "ui/ding-correct.wav": sine(880, 0.16, 0.45, 0.005, 0.12),
        "ui/check-pop.wav": sine(1200, 0.1, 0.4, 0.003, 0.08),
        "ui/pop-cta.wav": sine(660, 0.09, 0.35, 0.003, 0.07),
        "ui/error-soft.wav": sine(220, 0.22, 0.5, 0.01, 0.15),
        "punch/impact-01.wav": sine(70, 0.32, 0.9, 0.002, 0.28),
        "punch/bass-hit.wav": sine(55, 0.38, 1.0, 0.002, 0.32),
        "meme/vine-boom.wav": sine(58, 0.65, 1.0, 0.01, 0.45),
        "meme/airhorn.wav": [
            0.25 * env(i, int(SR * 0.5), 0.01, 0.15) * math.sin(2 * math.pi * (480 + 40 * math.sin(2 * math.pi * 8 * i / SR)) * i / SR)
            for i in range(int(SR * 0.5))
        ],
        "meme/sad-trombone.wav": [
            0.4 * env(i, int(SR * 0.85), 0.02, 0.35) * math.sin(2 * math.pi * (340 - 80 * i / (SR * 0.85)) * i / SR)
            for i in range(int(SR * 0.85))
        ],
        "troll/record-scratch.wav": whoosh(0.25, 0.55),
        "troll/bruh.wav": sine(180, 0.3, 0.45, 0.02, 0.18),
        "troll/fail-buzzer.wav": sine(140, 0.35, 0.6, 0.01, 0.25),
        "troll/windows-error.wav": sine(800, 0.12, 0.25, 0.005, 0.08) + sine(800, 0.12, 0.25, 0.005, 0.08) + sine(800, 0.15, 0.25, 0.005, 0.1),
        "troll/crickets.wav": [
            0.06 * env(i, int(SR * 1.1), 0.15, 0.25) * math.sin(2 * math.pi * 440 * i / SR)
            for i in range(int(SR * 1.1))
        ],
    }
    for rel, samples in files.items():
        write_wav(SFX / rel, samples)
        print("wrote", rel)
    # update manifest statuses
    man = SFX / "manifest.yaml"
    man.write_text(man.read_text().replace("status: missing", "status: ready"))
    print("manifest ready;", len(files), "wavs")


if __name__ == "__main__":
    main()
