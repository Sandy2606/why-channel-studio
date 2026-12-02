#!/bin/bash
# re-render the confirmations-return window (slow push added) and splice into journey.mp4, then recompose + export
cd /home/claude/why-channel-studio/pipeline/why_engine; L=$1
read A Z S < <(python3 -c "
import json;b=json.loads(open('productions/upi/media/beats.js').read().split('=',1)[1].rstrip(';\n'))['$L'];p=json.load(open('/home/claude/upi/work/v4_plan_$L.json'))
r=lambda x: round(x*30)/30;a=r(b['report']-.2);z=r(b['done']+.1);print(a,z,round(a-p['L2'],4))")
RANGE=$A:$Z node render/render.js productions/upi/graphics.html sci $L /home/claude/upi/full4/$L/patch.mp4 30 > /home/claude/upi/full4/$L/patch.log 2>&1
python3 render/splice.py /home/claude/upi/full4/$L/journey.mp4 /home/claude/upi/full4/$L/journey2.mp4 /home/claude/upi/full4/$L/patch.mp4:$S && mv /home/claude/upi/full4/$L/journey2.mp4 /home/claude/upi/full4/$L/journey.mp4
cd /home/claude/upi/v3 && python3 compose4.py $L --skip-render && ./final4.sh $L
