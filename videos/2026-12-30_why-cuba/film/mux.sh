# bash film/mux.sh   joins the parts and the mixes into WhyCuba_{TE,EN}_{YT,IG}.mp4
for l in ${1:-te en}; do for p in yt ig; do L=/tmp/cuba/list_${l}_$p; : > $L
for k in $(seq 0 11); do f=/tmp/cuba/${l}_${p}_$k.mp4; [ -f $f ] || f=/tmp/cuba/${l}_yt_$k.mp4; echo "file '$f'" >> $L; done
n=WhyCuba_$(echo ${l}_$p | tr a-z A-Z).mp4; w=/tmp/cuba/mix_${l}_$p.wav
g=$(ffmpeg -hide_banner -i $w -af loudnorm=I=-14:TP=-1.8:print_format=json -f null - 2>&1 | grep input_i | grep -oE '[-0-9.]+'); g=$(python3 -c "print(-14-($g))")
ffmpeg -y -v error -f concat -safe 0 -i $L -i $w -map 0:v -map 1:a -c:v libx264 -preset fast -crf 18 -maxrate 12M -bufsize 18M -pix_fmt yuv420p -af "volume=${g}dB,alimiter=limit=0.8:level=false,aresample=48000" -c:a aac -b:a 256k -movflags +faststart $n
echo $n $(ffprobe -v error -show_entries stream=duration,nb_frames,width,height -of csv=p=0 $n) $(ffmpeg -hide_banner -i $n -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2) $(du -m $n | cut -f1)MB; done; done
