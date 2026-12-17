#!/usr/bin/env bash
# Fügt deine Sprachaufnahme zum gerenderten Claus-Video hinzu. Das Bild wird nicht neu kodiert.
# Aufruf: ./mux_claus.sh aufnahme.wav [versatz_in_sekunden]
set -euo pipefail
cd "$(dirname "$0")"
AUDIO="${1:?Aufruf: ./mux_claus.sh aufnahme.wav [versatz_in_sekunden]}"
DELAY="${2:-0}"
VIDEO="${VIDEO:-output/claus/ClausProzess.mp4}"
OUT="${OUT:-output/claus/ClausProzess_mit_Ton.mp4}"
[[ -s "$VIDEO" && -s "$AUDIO" ]]
DURATION=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$VIDEO")
# Der Ton beginnt nach dem Versatz, ist er kürzer als das Bild, folgt Stille. Die Länge richtet sich nach dem Bild.
ffmpeg -y -i "$VIDEO" -itsoffset "$DELAY" -i "$AUDIO" \
    -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -af apad -t "$DURATION" \
    -movflags +faststart "$OUT"
echo "Fertig: $OUT"
