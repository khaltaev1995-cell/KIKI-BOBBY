#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
python3 demo.py | ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgra -s 1080x1920 -r 60 -i - -threads 5 -preset veryfast -crf 18 -pix_fmt yuv420p -movflags +faststart build/Jump.mp4
