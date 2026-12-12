#!/bin/bash
# four platform exports: captions, closing line, CTA card, mix at -14 LUFS (finalize.py)
set -e; cd /home/claude/why-channel-studio/pipeline/why_engine; W=/home/claude/mosq/film; F=/home/claude/mosq/final; mkdir -p $F
for L in ${LANGS:-en te}; do
  CL=$(python3 -c "import json;print(json.load(open('$W/plan_$L.json'))['cl'])")
  for P in ${PLATS:-yt ig}; do
    CLD=$(python3 -c "import soundfile as sf;print(round(sf.info('/home/claude/bag/work/voice_cl_${L}_${P}.wav').duration,3))")
    U=$(echo $L | tr a-z A-Z); UP=$(echo $P | tr a-z A-Z)
    python3 render/finalize.py --video $W/pic_$L.mp4 --cues $W/cues_$L.json --bed $W/bed_${L}_$P.wav --voice $W/voice_${L}_$P.wav \
      --caps $W/caps_$L.json --lang $L --plat $P --cl $CL --cldur $CLD --out $F/WHY_Mosquito_${U}_${UP}.mp4
  done
done
echo FINAL_DONE
