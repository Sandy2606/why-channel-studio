#!/bin/bash
# Needs Embree 4.3.3 and OIDN 2.3.0 unpacked in $LIBS (both Apache-2.0)
LIBS=${LIBS:-/home/claude/dl}; cd "$(dirname "$0")"
clang++ -O3 -march=native -ffast-math -std=c++20 varanasi.cpp -o ${OUT:-/tmp/vara} -I. -I$LIBS/embree/include -I$LIBS/oidn/include -L$LIBS/embree/lib -L$LIBS/oidn/lib -lembree4 -lOpenImageDenoise -lpthread -Wl,-rpath,$LIBS/embree/lib:$LIBS/oidn/lib
