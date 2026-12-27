#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/production"
python edit.py
python film.py check
if [[ ${1:-} != --reuse-video ]]; then
  python film.py | ffmpeg -loglevel error -y -f rawvideo -pix_fmt bgr0 -s 1920x1080 -r 24 -i - -c:v libx264 -crf 16 -preset veryfast -pix_fmt yuv420p video.mp4
fi
ffmpeg -loglevel error -y -i video.mp4 -i voice.wav -i ../VectorSearch.srt -map 0:v -map 1:a -map 2:s -c:v copy -c:a aac -b:a 192k -c:s mov_text -metadata:s:s:0 language=eng -metadata title="How Vector Search Works" -movflags +faststart ../VectorSearch.mp4
