# bash build.sh te|en yt|ig  -> ../BehindYou_<TE|EN>_<YouTube|Instagram>.mp4   (run from gt/)
set -e; l=$1; p=$2; python3 sound.py $l $p >/tmp/snd_$l$p.log 2>&1
LG=$l PLAT=$p python3 film.py part 0 2 & a=$!; LG=$l PLAT=$p python3 film.py part 1 2; wait $a
O=../BehindYou_${l^^}_$([ $p = yt ] && echo YouTube || echo Instagram).mp4; M=/tmp/mix_${l}_$p.wav; printf "file /tmp/${l}_${p}_0.mp4\nfile /tmp/${l}_${p}_1.mp4\n">/tmp/l_$l$p.txt
g=$(ffmpeg -hide_banner -i $M -af loudnorm=I=-14:TP=-1.8:print_format=json -f null - 2>&1 | grep input_i | grep -oE '[-0-9.]+'); g=$(python3 -c "print(-13.9-($g))")
ffmpeg -y -v error -f concat -safe 0 -i /tmp/l_$l$p.txt -i $M -c:v libx264 -preset veryfast -b:v 6M -maxrate 9M -bufsize 12M -af "volume=${g}dB,alimiter=limit=0.70:level=false:attack=3:release=60,aresample=48000" -c:a aac -b:a 320k -movflags +faststart $O
echo $O $(ffprobe -v error -show_entries stream=codec_type,duration,nb_frames -of csv=p=0 $O | tr '\n' ' ') $(ffmpeg -hide_banner -i $O -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2 | tr '\n' ' ')
