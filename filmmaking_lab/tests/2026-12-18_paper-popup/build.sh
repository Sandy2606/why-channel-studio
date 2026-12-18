#!/bin/bash
# Needs the Embree 4.3.3 and OIDN 2.3.0 release archives (both Apache-2.0) unpacked in $LIBS
LIBS=${LIBS:-/home/claude/dl}; cd "$(dirname "$0")"; mkdir -p /home/claude/paper
clang++ -O3 -march=native -ffast-math -std=c++20 src/howrah_paper.cpp -o ${OUT:-/home/claude/paper/howrah_paper} -I$LIBS/embree/include -I$LIBS/oidn/include -L$LIBS/embree/lib -L$LIBS/oidn/lib -lembree4 -lOpenImageDenoise -lpthread -Wl,-rpath,$LIBS/embree/lib:$LIBS/oidn/lib
