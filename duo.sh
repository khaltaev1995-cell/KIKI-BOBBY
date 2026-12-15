#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
for name in Volley Flutter; do
"${CAIRO_PYTHON:-python3}" duo.py "$name" | ffmpeg -loglevel error -y -f rawvideo -s 1080x1920 -pix_fmt bgra -r 24 -i - -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -threads 5 build/$name.mp4
done
python3 duo_audio.py
for name in Volley Flutter; do
ffmpeg -loglevel error -y -i build/$name.mp4 -i build/$name.wav -c:v copy -c:a aac -b:a 192k -movflags faststart $name.mp4
done
