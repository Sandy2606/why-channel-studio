#!/bin/bash
# re-render the last 1.4 s of window A (new lens-out framing) and splice it in
cd /home/claude/why-channel-studio/pipeline/why_engine; L=$1; W=/home/claude/mw/work
read A1 T0 B1 < <(python3 -c "
import json;b=json.loads(open('productions/microwave/media/beats.js').read().split('=',1)[1].rstrip(';\n'))['$L']
r=lambda x: round(x*30)/30
print(r(b['L2']), r(b['carrying']-.3), r(b['carrying']+1.1))")
RANGE=$T0:$B1 node render/render.js productions/microwave/science.html sci $L $W/sci_${L}_tail.mp4 30 > $W/sci_${L}_tail.log 2>&1
OFF=$(python3 -c "print(round($T0-$A1,4))")
python3 render/splice.py $W/sci_${L}_a.mp4 $W/sci_${L}_a2.mp4 --fps 30 $W/sci_${L}_tail.mp4:$OFF && mv $W/sci_${L}_a2.mp4 $W/sci_${L}_a.mp4
echo "$L tail spliced at $OFF"
