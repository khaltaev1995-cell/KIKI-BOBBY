#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
story=${1:-fetch.json}
python3 studio.py "$story" sound
"${CAIRO_PYTHON:-python3}" studio.py "$story" frames | ffmpeg -loglevel error -y -f rawvideo -pix_fmt bgra -s 1080x1920 -r 24 -i - -i build/story.wav -threads 4 -preset veryfast -crf 18 -pix_fmt yuv420p -b:a 192k -movflags +faststart build/Story.mp4
