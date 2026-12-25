cd /home/claude/leak
go(){ # name step start count
 mkdir -p seq/$1_i; rm -f seq/$1_i/*; ls seq/$1/*.jpg | sort > /tmp/$1.l; r=$((24/$2)); i=0; mkdir -p /tmp/q$1; rm -f /tmp/q$1/*; for f in $(cat /tmp/$1.l); do ln -s /home/claude/leak/$f /tmp/q$1/$(printf %04d $i).jpg; i=$((i+1)); done; l=$(tail -1 /tmp/$1.l); for k in 1 2; do ln -s /home/claude/leak/$l /tmp/q$1/$(printf %04d $i).jpg; i=$((i+1)); done
 ffmpeg -v error -y -framerate $r -i /tmp/q$1/%04d.jpg -vf "minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none" -start_number $3 -q:v 1 -qmin 1 seq/$1_i/%04d.jpg; echo $1 $(ls seq/$1_i | wc -l) $(ls seq/$1_i | head -1) $(ls seq/$1_i | tail -1); }
"$@"
