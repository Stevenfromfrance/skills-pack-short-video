#!/usr/bin/env bash
# List SFX pack files and manifest status
set -euo pipefail
ROOT="${1:-brand/sfx}"
echo "## Files under $ROOT"
find "$ROOT" -type f \( -name '*.wav' -o -name '*.mp3' -o -name '*.ogg' \) | sort
echo
if [[ -f "$ROOT/manifest.yaml" ]]; then
  echo "## manifest.yaml"
  cat "$ROOT/manifest.yaml"
fi
