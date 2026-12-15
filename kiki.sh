#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
python3 kiki_voice.py
"${CAIRO_PYTHON:-python3}" kiki.py | ffmpeg -loglevel error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r 24 -i - -i build/kiki.wav -threads 4 -preset veryfast -crf 18 -pix_fmt yuv420p -movflags +faststart -b:a 192k build/Kiki.mp4
