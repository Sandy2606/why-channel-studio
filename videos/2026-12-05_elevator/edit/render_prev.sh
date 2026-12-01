#!/bin/bash
# render the preview 3D windows: render_prev.sh <lang> <which: tower|open|decel>
cd /home/claude/why-channel-studio/pipeline/why_engine; L=$1; X=$2
read T0 T1 S0 S1 D0 D1 < <(python3 -c "
import json;b=json.loads(open('productions/elevator/media/beats.js').read().split('=',1)[1].rstrip(';\n'))['$L']
r=lambda x: round(x*30)/30
print(r(b['china']-.15), r(b['yet']), r(b['L2']), r(b['L2e']+.6), r(b['L7']-.4), r(b['L8e']+.6))")
case $X in
 tower) RANGE=$T0:$T1 node render/render.js productions/elevator/science.html sci $L /home/claude/el/prev/tower_$L.mp4 30 ;;
 open) RANGE=$S0:$S1 node render/render.js productions/elevator/science.html sci $L /home/claude/el/prev/open_$L.mp4 30 ;;
 decel) RANGE=$D0:$D1 node render/render.js productions/elevator/science.html sci $L /home/claude/el/prev/decel_$L.mp4 30 ;;
esac > /home/claude/el/prev/${X}_$L.log 2>&1
echo "$L $X done"
