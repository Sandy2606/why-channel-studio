#!/bin/bash
# render_prev.sh <lang> <open|twist>
cd /home/claude/why-channel-studio/pipeline/why_engine; L=$1; X=$2
read S0 S1 D0 D1 < <(python3 -c "
import json;b=json.loads(open('productions/upi/media/beats.js').read().split('=',1)[1].rstrip(';\n'))['$L']
r=lambda x: round(x*30)/30
print(r(b['L2']), r(b['L2e']+.6), r(b['L8']-.3), r(b['L9e']+.4))")
case $X in
 open) RANGE=$S0:$S1 node render/render.js productions/upi/science.html sci $L /home/claude/upi/prev/open_$L.mp4 30 ;;
 twist) RANGE=$D0:$D1 node render/render.js productions/upi/science.html sci $L /home/claude/upi/prev/twist_$L.mp4 30 ;;
esac > /home/claude/upi/prev/${X}_$L.log 2>&1
echo "$L $X done"
