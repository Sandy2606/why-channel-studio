#!/bin/bash
# render_one.sh <lang> <a|b|ab>: render the 3D science windows for one language.
cd /home/claude/why-channel-studio/pipeline/why_engine; L=$1; W=${2:-ab}
read A1 B1 A2 B2 < <(python3 -c "
import json;b=json.loads(open('productions/microwave/media/beats.js').read().split('=',1)[1].rstrip(';\n'))['$L']
r=lambda x: round(x*30)/30
print(r(b['L2']), r(b['carrying']+1.1), r(b['wave12']-.05), r(b['L10']))")
[[ $W == *a* ]] && RANGE=$A1:$B1 node render/render.js productions/microwave/science.html sci $L /home/claude/mw/work/sci_${L}_a.mp4 30 > /home/claude/mw/work/sci_${L}_a.log 2>&1
[[ $W == *b* ]] && RANGE=$A2:$B2 node render/render.js productions/microwave/science.html sci $L /home/claude/mw/work/sci_${L}_b.mp4 30 > /home/claude/mw/work/sci_${L}_b.log 2>&1
echo "$L $W done"
