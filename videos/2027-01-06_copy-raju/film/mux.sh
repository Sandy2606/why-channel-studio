# bash film/mux.sh te yt <end or ''> <out.mp4>
L=$1;P=$2;M=/tmp/raju/mix_${L}_$P.wav
g=$(ffmpeg -hide_banner -i $M -af loudnorm=I=-14:TP=-1.8:print_format=json -f null - 2>&1 | grep input_i | grep -oE '[-0-9.]+');g=$(python3 -c "print(-13.8-($g))")
ffmpeg -y -v error -i /tmp/raju/pic_${L}_$P.mp4 -i $M -c:v libx264 -preset medium -crf 18 -maxrate 14M -bufsize 20M -pix_fmt yuv420p -af "volume=${g}dB,alimiter=limit=0.76:level=false:attack=3:release=60,aresample=48000" -c:a aac -b:a 320k -shortest -movflags +faststart $4
ffprobe -v error -show_entries stream=codec_type,width,height,duration,nb_frames -of csv=p=0 $4; ffmpeg -hide_banner -i $4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
