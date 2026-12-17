#!/usr/bin/env bash
# Rendert das Claus-Video (1080p60, ohne Ton) und prüft das Ergebnis. Zeigt die Gesamtzeit an.
set -euo pipefail
cd "$(dirname "$0")"
PYTHON="${PYTHON:-$HOME/.local/share/pipx/venvs/manim/bin/python}"
OUT="${OUT:-output/claus}"
MEDIA="${MEDIA:-media_claus}"
START=$(date +%s)
TMP=""
report_time() {
    local status=$?
    local seconds=$(($(date +%s) - START))
    if [[ -n "$TMP" ]]; then rm -f -- "$TMP"; fi
    printf 'Gesamtzeit: %d min %02d s\n' "$((seconds / 60))" "$((seconds % 60))"
    if (( status != 0 )); then echo "Abbruch mit Status $status" >&2; fi
}
trap report_time EXIT

for binary in ffmpeg ffprobe latex; do command -v "$binary" >/dev/null; done
mkdir -p "$OUT" "$MEDIA"
echo "== Prüfe die Szenen ohne Rendern"
"$PYTHON" tools/check_claus.py
echo "== Rendere ClausProzess"
# --disable_caching: Umgehung für den Hash-Fehler der Updater unter Python 3.14
"$PYTHON" -m manim -r 1920,1080 --fps 60 --disable_caching --media_dir "$MEDIA" claus_prozess.py ClausProzess
clip="$MEDIA/videos/claus_prozess/1080p60/ClausProzess.mp4"
[[ -s "$clip" ]]
TMP="$OUT/.ClausProzess.tmp.mp4"
ffmpeg -y -loglevel error -i "$clip" -map 0:v:0 -c copy -an -movflags +faststart "$TMP"
size=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 "$TMP")
rate=$(ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0 "$TMP")
audio=$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$TMP")
duration=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$TMP")
[[ "$size" == 1920,1080 && "$rate" == 60/1 && -z "$audio" ]] || {
    echo "FEHLER: Auflösung=$size, Bildrate=$rate, Audiospur=$audio" >&2; exit 1;
}
"$PYTHON" -c 'import sys; d=float(sys.argv[1]); sys.exit(0 if 240 <= d <= 330 else 1)' "$duration" || {
    echo "FEHLER: Das Video dauert $duration s (erwartet etwa 278 s)" >&2; exit 1;
}
mv -f -- "$TMP" "$OUT/ClausProzess.mp4"
TMP=""
cp -f sprechtexte/claus_prozess.md "$OUT/claus_prozess.md"
printf 'ClausProzess.mp4: %s s\n' "$duration"
echo "Fertig: $OUT/ClausProzess.mp4"
echo "Sprachaufnahme einfügen: ./mux_claus.sh deine_aufnahme.wav"
