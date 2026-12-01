#!/bin/bash
# re-render the phone ✓ window (chip moved off the tick) and splice it into journey.mp4
cd /home/claude/why-channel-studio/pipeline/why_engine; L=$1
read A Z S < <(python3 -c "
import json;b=json.loads(open('productions/upi/media/beats.js').read().split('=',1)[1].rstrip(';\n'))['$L'];p=json.load(open('/home/claude/upi/work/v3_plan_$L.json'))
r=lambda x: round(x*30)/30;a=r(b['done']-.2);z=r(p['JE']+.5);print(a,z,round(a-p['L2'],4))")
RANGE=$A:$Z node render/render.js productions/upi/science.html sci $L /home/claude/upi/full/$L/patch.mp4 30 > /home/claude/upi/full/$L/patch.log 2>&1
python3 render/splice.py /home/claude/upi/full/$L/journey.mp4 /home/claude/upi/full/$L/journey2.mp4 /home/claude/upi/full/$L/patch.mp4:$S && mv /home/claude/upi/full/$L/journey2.mp4 /home/claude/upi/full/$L/journey.mp4
echo patched $L
