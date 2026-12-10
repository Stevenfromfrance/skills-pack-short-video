#!/usr/bin/env bash
# Studio-master a voice recording (WhatsApp/phone → broadcast-ready ~-14 LUFS)
set -euo pipefail
IN="${1:?usage: studio_master.sh input.(wav|ogg|m4a) output.wav}"
OUT="${2:?}"
TMP="$(mktemp -t vo_studioXXXX).wav"

ffmpeg -y -i "$IN" -ac 1 -ar 48000 -af "\
highpass=f=75,\
lowpass=f=12000,\
afftdn=nr=12:nf=-30,\
equalizer=f=180:t=q:w=0.8:g=-3,\
equalizer=f=2500:t=q:w=1:g=2.5,\
equalizer=f=4500:t=q:w=1.1:g=2,\
equalizer=f=8000:t=q:w=1:g=-1,\
acompressor=threshold=-20dB:ratio=3.5:attack=4:release=60:makeup=3,\
agate=threshold=-42dB:ratio=2:attack=5:release=120,\
alimiter=limit=-2dB\
" "$TMP"

ffmpeg -y -i "$TMP" -af "loudnorm=I=-14:TP=-1.5:LRA=9" -ar 48000 "$OUT"
rm -f "$TMP"
echo "Studio master → $OUT"
