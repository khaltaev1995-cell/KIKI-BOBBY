#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
"${CAIRO_PYTHON:-python3}" trip.py | ffmpeg -loglevel error -y -f rawvideo -s 1080x1920 -pix_fmt bgra -r 24 -i - -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -threads 5 build/trip.mp4
python3 trip_audio.py
ffmpeg -loglevel error -y -i build/trip.mp4 -i build/trip.wav -c:v copy -c:a aac -b:a 192k -movflags faststart build/Astrakhan-Dubai.mp4
