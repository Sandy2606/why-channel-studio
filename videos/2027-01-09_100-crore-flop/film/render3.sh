# bash film/render3.sh te|en    body once per language; only the 3 s with the channel card differ between YouTube and Instagram
l=$1;d=/home/claude/out/seg3/$l;rm -rf $d;mkdir -p $d /home/claude/out/final
read C0 C1 E M <<<$(python3 -c "
import json;a=json.load(open('film/anchors3_$l.json'));f=lambda x:round(x*30)
print(f(a['card0'])-3,f(a['card1'])+3,f(a['END']),f(a['s7']))")
v(){ python3 film/film3.py $l $1 video $d/$2.mp4 $(python3 -c "print($3/30,$4/30)") 2>/dev/null; }
(v yt a1 0 $M; v yt cy $C0 $C1)& (v yt a2 $M $C0; v ig ci $C0 $C1)& wait
(v yt b1 $C1 $((C1+(E-C1)/2)))& (v yt b2 $((C1+(E-C1)/2)) $E)& wait
for p in yt ig;do c=c${p:0:1};printf "file $d/a1.mp4\nfile $d/a2.mp4\nfile $d/$c.mp4\nfile $d/b1.mp4\nfile $d/b2.mp4\n">$d/$p.txt;python3 film/sound3.py $l $p $d/$p.wav;done
echo done $l $E
