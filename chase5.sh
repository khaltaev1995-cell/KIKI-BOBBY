#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
"${CAIRO_PYTHON:-python3}" chase5.py | ffmpeg -loglevel error -y -f rawvideo -s 1080x1920 -pix_fmt bgra -r 24 -i - -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -threads 5 build/chase5.mp4
python3 chase5_sound.py
ffmpeg -loglevel error -y -i build/chase5.mp4 -i build/chase5.wav -c:v copy -c:a aac -b:a 192k -movflags faststart Chase5.mp4
