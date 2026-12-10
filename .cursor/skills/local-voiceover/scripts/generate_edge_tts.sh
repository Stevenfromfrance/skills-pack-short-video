#!/usr/bin/env bash
# Bootstrap FR voiceover via edge-tts (no ElevenLabs)
set -euo pipefail
TEXT_FILE="${1:?usage: generate_edge_tts.sh vo-script.txt out-dir [voice]}"
OUT_DIR="${2:?}"
VOICE="${3:-fr-FR-DeniseNeural}"

mkdir -p "$OUT_DIR"
RAW_MP3="$OUT_DIR/vo-raw.mp3"
RAW_WAV="$OUT_DIR/vo-raw.wav"

if ! command -v edge-tts >/dev/null; then
  echo "Install: pip install edge-tts" >&2
  exit 1
fi

edge-tts --voice "$VOICE" --file "$TEXT_FILE" --write-media "$RAW_MP3"
ffmpeg -y -i "$RAW_MP3" "$RAW_WAV"

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
bash "$SCRIPT_DIR/normalize_loudness.sh" "$RAW_WAV" "$OUT_DIR/vo.wav"

cat > "$OUT_DIR/vo-meta.yaml" <<EOF
engine: edge-tts
voice: $VOICE
source_text: $TEXT_FILE
raw: $RAW_WAV
normalized: $OUT_DIR/vo.wav
EOF

echo "VO ready → $OUT_DIR/vo.wav"
