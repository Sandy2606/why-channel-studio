#!/bin/bash
# Build and render this clip (CPU only). Needs clang++ (C++20) and ffmpeg.
set -eu; cd "$(dirname "$0")"
clang++ -std=c++20 -O3 -march=native -ffast-math engine.cpp -o engine
W=${1:-1080}; H=${2:-1920}
./engine $W $H 0 192 | ffmpeg -y -f rawvideo -pix_fmt rgb24 -s ${W}x${H} -framerate 24 -i - -c:v libx264 -preset fast -crf 16 -pix_fmt yuv420p -movflags +faststart engine.mp4
# Faster on N cores: python3 ../../bench/prender.py ./engine - $W $H 0 192 N engine.mp4
