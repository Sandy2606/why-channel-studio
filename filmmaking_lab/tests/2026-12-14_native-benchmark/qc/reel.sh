#!/bin/bash
# Combined comparison reel: eight native samples, 720x1280 @ 30 fps, each with a label bar; audio levelled to -16 LUFS.
set -e
cd /home/claude/bench
FONT=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
mkdir -p reel
i=0
while IFS='|' read -r src label status; do
  i=$((i+1)); out=reel/seg$i.mp4
  hasa=$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$src" | head -1)
  dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$src")
  vf="scale=720:1280:flags=lanczos,fps=30,format=yuv420p,drawbox=x=0:y=0:w=720:h=86:color=black@0.62:t=fill,drawtext=fontfile=$FONT:text='$i/8  $label':x=24:y=18:fontsize=28:fontcolor=white,drawtext=fontfile=$FONT:text='$status':x=24:y=54:fontsize=20:fontcolor=0xFFC861"
  if [ -n "$hasa" ]; then
    ffmpeg -v error -y -i "$src" -vf "$vf" -af "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000" -ac 2 -c:v libx264 -preset veryfast -crf 19 -c:a aac -b:a 160k -t "$dur" "$out"
  else
    ffmpeg -v error -y -i "$src" -f lavfi -i anullsrc=r=48000:cl=stereo -vf "$vf" -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 19 -c:a aac -b:a 160k -t "$dur" "$out"
  fi
  echo "file 'seg$i.mp4'" >> reel/list.tmp
done <<'EOF'
01_make-the-film/popcorn_540.mp4|make-the-film · custom C raymarcher|PASS · method skill, own renderer · 540x960 draft
02_every-frame/lock_1080.mp4|every-frame-is-code · Three.js cutaway|PASS · kit render.mjs + vendored three r160
03_motion-skills/ice_1080.mp4|motion-skills · Remotion + GSAP explainer|PASS · iart template + explainer method
04_motion-pack/paper_1080.mp4|motion-pack · paper-cut style-scene|PARTIAL · software-GL debug path, template story
05_hyperframes/upi_1080.mp4|HyperFrames 0.10.44 · UPI journey|PASS · native CLI render + audio clips
06_motion-canvas/elevator_720.mp4|Motion Canvas 3.17.2 · traction lift|PASS · editor RENDER + FFmpeg exporter
07_manim/media/videos/orbit/1280p30/newton_cannonball.mp4|Manim 0.22.1 · Newton's cannonball|PASS · native manim CLI, RK45 orbits
08_givemotion/water_720.mp4|givemotion 0.1.8 · isometric water system|PASS · native givemotion render
EOF
mv reel/list.tmp reel/list.txt
ffmpeg -v error -y -f concat -safe 0 -i reel/list.txt -c copy WHY_filmmaking_lab_native_benchmark_reel.mp4
rm reel/list.txt
ffprobe -v error -show_entries format=duration -of csv=p=0 WHY_filmmaking_lab_native_benchmark_reel.mp4
