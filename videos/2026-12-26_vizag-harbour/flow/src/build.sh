#!/bin/bash
# Needs Embree 4.3.3 and OIDN 2.3.0 unpacked in $LIBS, and the lab paper kit.
LIBS=${LIBS:-/home/claude/dl}; cd "$(dirname "$0")"; K=../../../../filmmaking_lab/tests/2026-12-18_paper-popup/src
clang++ -O3 -march=native -ffast-math -std=c++20 vizag_paper.cpp -o ${OUT:-/tmp/vizag_paper} -I$K -I$LIBS/embree/include -I$LIBS/oidn/include -L$LIBS/embree/lib -L$LIBS/oidn/lib -lembree4 -lOpenImageDenoise -lpthread -Wl,-rpath,$LIBS/embree/lib:$LIBS/oidn/lib
