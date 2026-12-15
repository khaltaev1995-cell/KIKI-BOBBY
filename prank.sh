#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
python3 gag_audio.py
"${CAIRO_PYTHON:-python3}" prank.py | ffmpeg -loglevel error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r 24 -i - -i build/prank.wav -threads 4 -preset veryfast -crf 18 -pix_fmt yuv420p -movflags +faststart build/RedNose.mp4
