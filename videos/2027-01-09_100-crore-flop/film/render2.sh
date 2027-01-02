# bash film/render2.sh te yt out.mp4 [parts]    renders in parallel parts, then joins with the sound
l=$1;p=$2;o=$3;n=${4:-4};d=/home/claude/out/seg/$l$p;rm -rf $d;mkdir -p $d
E=$(python3 -c "import json;print(round(json.load(open('film/anchors2_$l.json'))['END']*30))")
for i in $(seq 0 $((n-1)));do a=$(python3 -c "print(($E*$i//$n)/30)");b=$(python3 -c "print(($E*($i+1)//$n)/30)");python3 film/film2.py $l $p video $d/$i.mp4 $a $b & done;wait
for i in $(seq 0 $((n-1)));do echo "file $d/$i.mp4";done>$d/l.txt
python3 film/sound2.py $l $p $d/a.wav
ffmpeg -v error -y -f concat -safe 0 -i $d/l.txt -i $d/a.wav -c:v copy -c:a aac -b:a 256k -movflags +faststart -shortest $o;ffprobe -v error -show_entries format=duration,size -of csv=p=0 $o
