MI="minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:me=epzs:vsbmc=1:search_param=48:scd=none"
cut(){ ffmpeg -v error -y -ss $(python3 -c "print(($2-.3)/24)") -i ../src/tos.mov -frames:v $3 -an -c:v libx264 -qp 6 -preset ultrafast $1_a.mp4; ffmpeg -v error -y -i $1_a.mp4 -vf "$MI" -c:v libx264 -qp 8 -preset ultrafast $1_b.mp4; }
cut walk 6456 186 & cut hurry 6950 60; wait
cut pair 8920 53 & cut girl 9216 140; wait
cut rope 11799 41 & cut shoot 12034 55; wait
cut arm 12942 93 & cut lamp 12142 60; wait
