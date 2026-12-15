#!/usr/bin/env bash
# Rendert alle Szenen des Lernvideos in Full HD mit 60 FPS, fügt sie ohne Ton zusammen und misst die Zeit.
set -euo pipefail

cd "$(dirname "$0")"
PYTHON="${PYTHON:-$HOME/.local/share/pipx/venvs/manim/bin/python}"
MANIM="${MANIM:-$PYTHON -m manim}"
OUT="${OUT:-output/exphys1_151226.mp4}"
MEDIA="media_exphys1"
START=$(date +%s)

report_time() {
    local status=$?
    local seconds=$(($(date +%s) - START))
    printf 'Gesamtzeit (Rendern und Zusammenfügen): %d min %02d s\n' $((seconds / 60)) $((seconds % 60))
    if [ "$status" -ne 0 ]; then
        echo "FEHLER: Abbruch mit Status $status" >&2
    fi
}
trap report_time EXIT

mapfile -t SCENES < <("$PYTHON" -c 'import exphys1_151226 as v; print("\n".join(v.SCENE_NAMES))')
if [ "${#SCENES[@]}" -eq 0 ]; then
    echo "FEHLER: keine Szenen gefunden" >&2
    exit 1
fi

mkdir -p "$(dirname "$OUT")"
LIST="$MEDIA/concat.txt"
mkdir -p "$MEDIA"
: > "$LIST"

for scene in "${SCENES[@]}"; do
    echo "== Rendere $scene"
    $MANIM -r 1920,1080 --fps 60 --media_dir "$MEDIA" --disable_caching exphys1_151226.py "$scene"
    clip="$MEDIA/videos/exphys1_151226/1080p60/$scene.mp4"
    if [ ! -s "$clip" ]; then
        echo "FEHLER: $clip fehlt" >&2
        exit 1
    fi
    echo "file '$PWD/$clip'" >> "$LIST"
done

echo "== Füge ${#SCENES[@]} Szenen zusammen"
ffmpeg -y -loglevel error -f concat -safe 0 -i "$LIST" -c copy -an "$OUT"

echo "== Prüfe $OUT"
probe() {
    ffprobe -v error -select_streams "$1" -show_entries "$2" -of csv=p=0 "$OUT"
}
size=$(probe v:0 stream=width,height)
rate=$(probe v:0 stream=r_frame_rate)
audio=$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$OUT")
[ "$size" = "1920,1080" ] || { echo "FEHLER: Größe $size" >&2; exit 1; }
[ "$rate" = "60/1" ] || { echo "FEHLER: Bildrate $rate" >&2; exit 1; }
[ -z "$audio" ] || { echo "FEHLER: Tonspur vorhanden" >&2; exit 1; }
duration=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")
printf 'Fertig: %s, %.0f s Videolänge\n' "$OUT" "$duration"
