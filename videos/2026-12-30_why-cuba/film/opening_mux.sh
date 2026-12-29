# bash film/opening_mux.sh   renders both previews
(python3 film/opening.py te video & python3 film/opening.py en video & wait)
for l in te en; do python3 film/opening_sound.py $l
n=$( [ $l = te ] && echo Telugu || echo English ); g=$(ffmpeg -hide_banner -i /tmp/op_$l.wav -af loudnorm=I=-14:TP=-1.8:print_format=json -f null - 2>&1 | grep input_i | grep -oE '[-0-9.]+'); g=$(python3 -c "print(-14-($g))")
ffmpeg -y -v error -i /tmp/op_$l.mp4 -i /tmp/op_$l.wav -c:v libx264 -preset medium -crf 18 -maxrate 12M -bufsize 18M -pix_fmt yuv420p -af "volume=${g}dB,alimiter=limit=0.8:level=false,aresample=48000" -c:a aac -b:a 256k -shortest -movflags +faststart Why_Cuba_Opening_$n.mp4
ffprobe -v error -show_entries stream=codec_type,width,height,duration -of csv=p=0 Why_Cuba_Opening_$n.mp4; ffmpeg -hide_banner -i Why_Cuba_Opening_$n.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2; done
