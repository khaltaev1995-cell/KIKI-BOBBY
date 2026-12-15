#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
python3 foley.py
"${CAIRO_PYTHON:-python3}" spring.py --sunset --cut | ffmpeg -loglevel error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r 24 -i - -i build/cut.wav -threads 4 -preset veryfast -crf 18 -pix_fmt yuv420p -movflags +faststart -b:a 192k build/Director.mp4
