#!/bin/bash
# four platform exports from the v3 hybrid edit: captions, closing line, CTA card, mix at -14 LUFS
set -e; cd /home/claude/why-channel-studio/pipeline/why_engine; W=/home/claude/upi/work; F=/home/claude/upi/final
for L in ${@:-en te}; do
  CL=$(python3 -c "import json;print(json.load(open('$W/v4_plan_$L.json'))['cl'])")
  for P in yt ig; do
    CLD=$(python3 -c "import soundfile as sf;print(round(sf.info('/home/claude/bag/work/voice_cl_${L}_${P}.wav').duration,3))")
    U=$(echo $L | tr a-z A-Z); UP=$(echo $P | tr a-z A-Z)
    python3 render/finalize.py --video $W/v4_full_$L.mp4 --cues $W/v4_cues_$L.json --bed $W/v4_bed_${L}_$P.wav --voice $W/v4_voice_${L}_$P.wav \
      --caps $W/v4_caps_$L.json --lang $L --plat $P --cl $CL --cldur $CLD --out $F/WHY_UPI_${U}_${UP}.mp4
  done
done
echo FINAL_DONE
