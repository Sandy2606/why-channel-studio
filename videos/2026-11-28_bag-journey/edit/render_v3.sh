#!/bin/bash
# Render the engine windows (with Reveal Lens) of the V3 hybrid and splice them into the film track.
cd /home/claude/why-channel-studio/pipeline/why_engine
H=productions/bag_journey/index.html; O=/home/claude/v3
for L in $LANGS; do
  if [ $L = en ]; then WINS="4.0:8.5 25.35:32.34 51.85:58.14 63.6:67.17"; else WINS="4.5:9.75 29.5:37.38 60.0:66.84 73.2:77.26"; fi
  SEGS=""; k=0
  for w in $WINS; do
    a=${w%:*}; b=${w#*:}
    i0=$(python3 -c "import math;print(math.floor($a*30+1e-6))"); i1=$(python3 -c "import math;print(math.ceil($b*30-1e-6))")
    ra=$(python3 -c "print($i0/30+0.0001)"); rb=$(python3 -c "print($i1/30+0.0001)")
    RANGE=$ra:$rb node render/render.js $H hybrid $L $O/seg_${L}_$k.mp4 30 | tail -2
    SEGS="$SEGS $O/seg_${L}_$k.mp4:$ra"; k=$((k+1))
  done
  python3 render/splice.py /home/claude/bag/work/bodyOV_$L.mp4 $O/v3_${L}_video.mp4 $SEGS
done
echo ALLDONE
