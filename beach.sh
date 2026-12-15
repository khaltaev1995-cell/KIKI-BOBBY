#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
"${CAIRO_PYTHON:-python3}" beach.py | ffmpeg -loglevel error -y -f rawvideo -s 1080x1920 -pix_fmt bgra -r 24 -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -threads 5 build/beach.mp4
python3 beach_audio.py
ffmpeg -loglevel error -y -i build/beach.mp4 -i build/beach.wav -c:v copy -c:a aac -b:a 192k -movflags faststart Beach01.mp4
