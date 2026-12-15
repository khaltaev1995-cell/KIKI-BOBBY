set -eo pipefail
mkdir -p build
"${CAIRO_PYTHON:-python3}" school.py | ffmpeg -loglevel error -y -f rawvideo -s 1080x1920 -pix_fmt bgra -r 24 -i - -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -threads 5 build/school.mp4
python3 school_audio.py
ffmpeg -loglevel error -y -i build/school.mp4 -i build/school.wav -c:v copy -c:a aac -b:a 192k -movflags faststart School.mp4
