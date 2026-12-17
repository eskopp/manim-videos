#!/usr/bin/env bash
# Separate, stumme MP4-Dateien (je etwa 3 Minuten) und je eine Markdown-Datei mit dem Sprechtext.
set -euo pipefail
cd "$(dirname "$0")"
PYTHON="${PYTHON:-$HOME/.local/share/pipx/venvs/manim/bin/python}"
OUT="${OUT:-output/2026-12-15-versuche}"
MEDIA="${MEDIA:-media_versuche_151226}"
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

for binary in ffmpeg ffprobe; do command -v "$binary" >/dev/null; done
scene_names=$("$PYTHON" -c 'from exphys1_versuche_151226 import SCENE_NAMES; print("\n".join(SCENE_NAMES))')
[[ -n "$scene_names" ]]
mapfile -t SCENES <<< "$scene_names"
mkdir -p "$OUT" "$MEDIA"
echo "== Prüfe Szenen und schreibe die Sprechtexte"
"$PYTHON" tools/check_versuche.py --sprechtexte "$OUT" > "$MEDIA/check.log" 2>&1 || {
    grep -E '^(V[0-9]|    |Summe|Traceback)' "$MEDIA/check.log" >&2 || true; echo "FEHLER: Prüfung fehlgeschlagen ($MEDIA/check.log)" >&2; exit 1;
}
grep -E '^(V[0-9]|Summe)' "$MEDIA/check.log"
for scene in "${SCENES[@]}"; do
    echo "== Rendere $scene"
    # Work around Manim closure hashing of NumPy Cython functions on Python 3.14.
    "$PYTHON" -m manim -r 1920,1080 --fps 60 --disable_caching --media_dir "$MEDIA" exphys1_versuche_151226.py "$scene"
    clip="$MEDIA/videos/exphys1_versuche_151226/1080p60/$scene.mp4"
    [[ -s "$clip" ]]
    TMP="$OUT/.$scene.tmp.mp4"
    ffmpeg -y -loglevel error -i "$clip" -map 0:v:0 -c copy -an -movflags +faststart "$TMP"
    size=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 "$TMP")
    rate=$(ffprobe -v error -select_streams v:0 -show_entries stream=r_frame_rate -of csv=p=0 "$TMP")
    audio=$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$TMP")
    duration=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$TMP")
    [[ "$size" == 1920,1080 && "$rate" == 60/1 && -z "$audio" ]] || {
        echo "FEHLER: $scene: Auflösung=$size, Bildrate=$rate, Audiospur=$audio" >&2; exit 1;
    }
    "$PYTHON" -c 'import sys; d=float(sys.argv[1]); sys.exit(0 if 0 < d <= 180 else 1)' "$duration" || {
        echo "FEHLER: $scene dauert $duration s (maximal 180 s)" >&2; exit 1;
    }
    mv -f -- "$TMP" "$OUT/$scene.mp4"
    TMP=""
    printf '%s: %s s\n' "$scene" "$duration"
done
echo "Fertig: $OUT"
