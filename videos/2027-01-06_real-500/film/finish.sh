cd /home/claude/why-channel-studio/videos/2027-01-06_real-500
one(){ L=$1;P=$2;O=Real500_${L^^}_$3.mp4;grep -q "done $L $P" /tmp/raju/fin5.txt 2>/dev/null && return;python3 film/sound.py $L $P >/tmp/raju/snd5_${L}_$P.txt 2>&1 && python3 film/film.py $L $P video >/tmp/raju/cmp5_${L}_$P.txt 2>&1 && bash ../2027-01-06_copy-raju/film/mux.sh $L $P '' $O >/tmp/raju/mux5_${L}_$P.txt 2>&1 && echo "done $L $P">>/tmp/raju/fin5.txt; }
one te yt YouTube & one en yt YouTube & wait; one te ig Instagram & one en ig Instagram & wait; echo ALLFOUR>>/tmp/raju/fin5.txt
