#!/bin/bash
# four platform exports from the hybrid edit: captions, closing line, CTA card, mix at -14 LUFS
set -e; cd /home/claude/why-channel-studio/pipeline/why_engine; W=/home/claude/el/work; F=/home/claude/el/final
for L in ${@:-en te}; do
  CL=$(python3 -c "import json;print(json.load(open('$W/plan_$L.json'))['cl'])")
  for P in yt ig; do
    CLD=$(python3 -c "import soundfile as sf;print(round(sf.info('/home/claude/bag/work/voice_cl_${L}_${P}.wav').duration,3))")
    U=$(echo $L | tr a-z A-Z); UP=$(echo $P | tr a-z A-Z)
    python3 render/finalize.py --video $W/full_$L.mp4 --cues $W/cues_$L.json --bed $W/bedF_${L}_$P.wav --voice $W/voiceF_${L}_$P.wav \
      --caps $W/caps_$L.json --lang $L --plat $P --cl $CL --cldur $CLD --out $F/WHY_Elevator_${U}_${UP}.mp4
  done
done
echo FINAL_DONE
