#!/usr/bin/env bash
set -euo pipefail
VO="${1:?usage: mix_cues_preview.sh vo.wav cues.yaml out.wav}"
CUES="${2:?}"
OUT="${3:?}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
python3 "$SCRIPT_DIR/mix_cues_preview.py" "$VO" "$CUES" "$OUT" --sfx-root brand/sfx
