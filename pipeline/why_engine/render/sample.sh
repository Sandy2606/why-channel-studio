#!/bin/bash
# Render one production window to a finished MP4 (picture + burnt captions + mixed audio).
# usage: render/sample.sh <page.html> <prod> <lang> <outdir> <bed.wav> <voice_lead.wav> <captions.ass> <fontsdir>
set -e
PAGE=$1; PROD=$2; L=$3; OUT=$4; BED=$5; VOICE=$6; ASS=$7; FONTS=$8
D=$(cd "$(dirname "$0")" && pwd); mkdir -p "$OUT"
node "$D/render.js" "$PAGE" "$PROD" "$L" "$OUT/${PROD}_${L}_video.mp4" 30 "$OUT/${PROD}_${L}_cues.json"
python3 "$D/mix.py" "$OUT/${PROD}_${L}_cues.json" "$BED" "$OUT/${PROD}_${L}.wav" --voice "$VOICE"
S=$(python3 -c "import json;print(json.load(open('$OUT/${PROD}_${L}_cues.json'))['start'])")
ffmpeg -v error -y -i "$OUT/${PROD}_${L}_video.mp4" -i "$OUT/${PROD}_${L}.wav" \
  -vf "setpts=PTS+${S}/TB,ass=${ASS}:fontsdir=${FONTS},setpts=PTS-STARTPTS" \
  -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT/${PROD}_${L}.part.mp4"
mv "$OUT/${PROD}_${L}.part.mp4" "$OUT/WHY_doc_${PROD}_${L}.mp4"
ffmpeg -v error -y -i "$OUT/${PROD}_${L}.wav" -b:a 160k "$OUT/${PROD}_${L}.mp3"
echo "done $OUT/WHY_doc_${PROD}_${L}.mp4"
