#!/usr/bin/env bash
# Procedural royalty-free SFX core pack (ffmpeg) — pedagogic/meme timing
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SFX="$ROOT/brand/sfx"
mkdir -p "$SFX"/{whoosh,ui,punch,meme,troll,transition,ambient}

gen() { # name outpath filter duration
  local out="$1"; shift
  ffmpeg -y -f lavfi -i "anullsrc=r=48000:cl=mono" -t "$1" -af "$2" "$out" 2>/dev/null
}

# whoosh soft (noise sweep)
ffmpeg -y -f lavfi -i "anoisesrc=color=pink:r=48000:a=0.4" -t 0.35 \
  -af "highpass=f=400,lowpass=f=4000,afade=t=in:st=0:d=0.05,afade=t=out:st=0.2:d=0.15,volume=0.7" \
  "$SFX/whoosh/soft-01.wav" 2>/dev/null

ffmpeg -y -f lavfi -i "anoisesrc=color=white:r=48000:a=0.5" -t 0.22 \
  -af "highpass=f=800,lowpass=f=8000,afade=t=in:st=0:d=0.02,afade=t=out:st=0.12:d=0.1,volume=0.75" \
  "$SFX/whoosh/fast-01.wav" 2>/dev/null

ffmpeg -y -f lavfi -i "anoisesrc=color=pink:r=48000:a=0.35" -t 0.4 \
  -af "lowpass=f=2000,afade=t=in:st=0:d=0.25,afade=t=out:st=0.3:d=0.1,areverse,volume=0.65" \
  "$SFX/whoosh/reverse-01.wav" 2>/dev/null

# UI ding / check / pop / error
ffmpeg -y -f lavfi -i "sine=f=880:r=48000" -t 0.18 \
  -af "afade=t=out:st=0.05:d=0.13,volume=0.5" "$SFX/ui/ding-correct.wav" 2>/dev/null
ffmpeg -y -f lavfi -i "sine=f=1200:r=48000" -t 0.12 \
  -af "afade=t=out:st=0.03:d=0.09,volume=0.45" "$SFX/ui/check-pop.wav" 2>/dev/null
ffmpeg -y -f lavfi -i "sine=f=660:r=48000" -t 0.1 \
  -af "afade=t=out:st=0.02:d=0.08,volume=0.4" "$SFX/ui/pop-cta.wav" 2>/dev/null
ffmpeg -y -f lavfi -i "sine=f=220:r=48000" -t 0.25 \
  -af "afade=t=out:st=0.08:d=0.17,volume=0.55" "$SFX/ui/error-soft.wav" 2>/dev/null

# punch
ffmpeg -y -f lavfi -i "sine=f=70:r=48000" -t 0.35 \
  -af "afade=t=out:st=0.05:d=0.3,volume=1.2" "$SFX/punch/impact-01.wav" 2>/dev/null
ffmpeg -y -f lavfi -i "sine=f=55:r=48000" -t 0.4 \
  -af "afade=t=out:st=0.04:d=0.35,volume=1.3" "$SFX/punch/bass-hit.wav" 2>/dev/null

# meme vine-boom-ish + airhorn-ish + sad trombone-ish
ffmpeg -y -f lavfi -i "sine=f=60:r=48000" -t 0.7 \
  -af "afade=t=in:st=0:d=0.05,afade=t=out:st=0.25:d=0.45,volume=1.4" \
  "$SFX/meme/vine-boom.wav" 2>/dev/null
ffmpeg -y -f lavfi -i "sine=f=480:r=48000" -t 0.55 \
  -af "tremolo=f=8:d=0.8,afade=t=out:st=0.35:d=0.2,volume=0.35" \
  "$SFX/meme/airhorn.wav" 2>/dev/null
ffmpeg -y -f lavfi -i "sine=f=350:r=48000" -t 0.9 \
  -af "asetrate=48000*0.85,aresample=48000,afade=t=out:st=0.5:d=0.4,volume=0.45" \
  "$SFX/meme/sad-trombone.wav" 2>/dev/null

# troll
ffmpeg -y -f lavfi -i "anoisesrc=color=white:r=48000:a=0.6" -t 0.28 \
  -af "asetrate=48000*1.4,aresample=48000,highpass=f=1000,afade=t=out:st=0.15:d=0.13,volume=0.7" \
  "$SFX/troll/record-scratch.wav" 2>/dev/null
ffmpeg -y -f lavfi -i "sine=f=180:r=48000" -t 0.35 \
  -af "vibrato=f=6:d=0.6,afade=t=out:st=0.15:d=0.2,volume=0.5" \
  "$SFX/troll/bruh.wav" 2>/dev/null
ffmpeg -y -f lavfi -i "sine=f=140:r=48000" -t 0.4 \
  -af "afade=t=out:st=0.1:d=0.3,volume=0.7" "$SFX/troll/fail-buzzer.wav" 2>/dev/null
ffmpeg -y -f lavfi -i "sine=f=800:r=48000" -t 0.45 \
  -af "afade=t=out:st=0.05:d=0.1,volume=0.25,aloop=loop=2:size=4800" \
  "$SFX/troll/windows-error.wav" 2>/dev/null
ffmpeg -y -f lavfi -i "sine=f=440:r=48000" -t 1.2 \
  -af "volume=0.08,afade=t=in:st=0:d=0.2,afade=t=out:st=0.9:d=0.3" \
  "$SFX/troll/crickets.wav" 2>/dev/null

# mark manifest ready
python3 - <<PY
from pathlib import Path
p = Path("$SFX/manifest.yaml")
t = p.read_text()
t = t.replace("status: missing", "status: ready")
p.write_text(t)
print("manifest → ready")
PY

echo "SFX pack generated under $SFX"
find "$SFX" -name '*.wav' | wc -l
