#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
python3 studio.py fetch.json sound
ffmpeg -y -loglevel error -i Fetch.mp4 -i build/story.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -metadata comment="Basketball bounce by andre.nascimento https://freesound.org/s/51461/ CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ resampled, pitch and level adjusted" -movflags faststart build/FetchLive.mp4
