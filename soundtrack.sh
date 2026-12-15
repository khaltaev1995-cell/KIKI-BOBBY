#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
python3 soundtrack.py
ffmpeg -loglevel error -y -i Kiki.mp4 -i build/scene.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 224k -movflags faststart KikiMusic.mp4
ffmpeg -loglevel error -y -i build/theme.wav -b:a 224k KikiTheme.mp3
