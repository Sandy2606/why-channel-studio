#!/bin/bash
# Charminar: join the approved opening frames + the rest of the film, then four platform exports (captions, closing line, CTA card, mix at -14 LUFS).
set -e; cd /home/claude/why-channel-studio/pipeline/why_engine; A=/home/claude/cm_audio; O=/home/claude/cm_out; F=/home/claude/cm_final; mkdir -p $F
for L in ${LANGS:-en te}; do
  printf "file '%s'\nfile '%s'\n" $O/prev_$L.mp4 $O/rest_$L.mp4 > $O/join_$L.txt
  ffmpeg -v error -y -f concat -safe 0 -i $O/join_$L.txt -c copy $O/pic0_$L.mp4
  # camera-key fixes (Dec 12): re-rendered stretches spliced in frame-exactly
  if [ $L = en ]; then SEGS="$O/seg_en_road.mp4:27.9"; else SEGS="$O/seg_te_open.mp4:4.4 $O/seg_te_road.mp4:26.4"; fi
  python3 render/splice.py $O/pic0_$L.mp4 $O/pic_$L.mp4 --fps 30 $SEGS
  CL=$(python3 -c "import json;print(json.load(open('$A/plan_$L.json'))['cl'])")
  for P in ${PLATS:-yt ig}; do
    CLD=$(python3 -c "import json;print(json.load(open('$A/plan_$L.json'))['cldur']['$P'])")
    U=$(echo $L | tr a-z A-Z); UP=$(echo $P | tr a-z A-Z)
    python3 render/finalize.py --video $O/pic_$L.mp4 --cues $A/cues_$L.json --bed $A/bed_${L}_$P.wav --voice $A/voice_${L}_$P.wav \
      --caps $A/caps_$L.json --lang $L --plat $P --cl $CL --cldur $CLD --fonts /home/claude/cm_fonts --out $F/WHY_Charminar_${U}_${UP}.mp4
  done
done
echo FINAL_DONE
