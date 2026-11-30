#!/bin/bash
# Full Short: hybrid render (film + Reveal Lens + 3D windows) per language, then four platform exports.
set -e
cd /home/claude/why-channel-studio/pipeline/why_engine; W=/home/claude/mw/work; F=/home/claude/mw/final
for L in ${@:-en te}; do
  python3 /home/claude/mw/compose.py $L > $W/full_$L.log 2>&1
  CL=$(python3 -c "import json;print(json.load(open('$W/plan_$L.json'))['cl'])")
  for P in yt ig; do
    CLD=$(python3 -c "import soundfile as sf;print(round(sf.info('/home/claude/bag/work/voice_cl_${L}_${P}.wav').duration,3))")
    U=$(echo $L | tr a-z A-Z); UP=$(echo $P | tr a-z A-Z)
    python3 render/finalize.py --video $W/full_$L.mp4 --cues $W/full_${L}_cues.json --bed $W/bedF_${L}_$P.wav --voice $W/voiceF_${L}_$P.wav \
      --caps $W/caps_$L.json --lang $L --plat $P --cl $CL --cldur $CLD --out $F/WHY_Microwave_${U}_${UP}.mp4 >> $W/final_$L.log 2>&1
  done
done
echo FINAL_DONE
