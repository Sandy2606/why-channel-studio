cd /home/claude/leak
E=$(LG=en python3 -c "
import sys;sys.argv=['x','no'];sys.path.insert(0,'/home/claude/leak')
import leak as L;print(int((L.S[21]+.05)*24),int(L.S[22]*24)+1,round(L.END*24))")
T=$(LG=te python3 -c "
import sys;sys.argv=['x','no'];sys.path.insert(0,'/home/claude/leak')
import leak as L;print(int((L.S[21]+.05)*24),int(L.S[22]*24)+1,round(L.END*24))")
echo "$E|$T" > out/ig.txt; set -- $E; N=$3
(LG=en python3 leak.py seg 0 1000 out/e0.mp4; LG=en python3 leak.py seg 1000 1800 out/e1.mp4) &
(LG=en python3 leak.py seg 1800 2750 out/e2.mp4; LG=en python3 leak.py seg 2750 $N out/e3.mp4; PF=ig LG=en python3 leak.py seg $1 $2 out/ie.mp4; set -- $T; PF=ig LG=te python3 leak.py seg $1 $2 out/it.mp4) &
wait; echo done
