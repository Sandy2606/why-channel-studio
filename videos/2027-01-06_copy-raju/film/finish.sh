# bash film/finish.sh  -> all four exports (resumable; progress in /tmp/raju/fin.txt)
cd /home/claude/why-channel-studio/videos/2027-01-06_copy-raju
[ -f /tmp/raju/f/bank_en.png ] && [ -f /tmp/raju/bank_en.exr ] || python3 film/shots.py en bank > /tmp/raju/log_enbank.txt 2>&1
one(){ L=$1;P=$2;O=CopyRaju_${L^^}_$3.mp4; grep -q "done $L $P" /tmp/raju/fin.txt 2>/dev/null && return; python3 film/sound.py $L $P > /tmp/raju/snd_${L}_$P.txt 2>&1 && python3 film/comp.py $L $P video > /tmp/raju/cmp_${L}_$P.txt 2>&1 && bash film/mux.sh $L $P '' $O > /tmp/raju/mux_${L}_$P.txt 2>&1 && echo "done $L $P" >> /tmp/raju/fin.txt; }
one te yt YouTube & one en yt YouTube & wait; one te ig Instagram & one en ig Instagram & wait; echo ALLFOUR >> /tmp/raju/fin.txt
