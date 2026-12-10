#!/usr/bin/env bash
# Normalize voiceover to ~-14 LUFS, peak < -1.5 dB
set -euo pipefail
IN="${1:?usage: normalize_loudness.sh input.wav output.wav}"
OUT="${2:?usage: normalize_loudness.sh input.wav output.wav}"

if ! command -v ffmpeg >/dev/null; then
  echo "ffmpeg required" >&2
  exit 1
fi

ffmpeg -y -i "$IN" \
  -af "loudnorm=I=-14:TP=-1.5:LRA=11" \
  -ar 48000 \
  "$OUT"

echo "OK → $OUT"
