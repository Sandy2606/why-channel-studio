cd /home/claude/leak
STEP=2 python3 -W ignore anim.py box 810 1440 6 lock seq/lock 0 73 | grep -c FRAME
STEP=2 python3 -W ignore anim.py box 810 1440 6 open seq/open 0 61 | grep -c FRAME
STEP=2 python3 -W ignore anim.py box 810 1440 6 fail seq/fail 14 61 | grep -c FRAME
STEP=3 python3 -W ignore anim.py hall 810 1440 6 glide seq/glide 0 112 | grep -c FRAME
echo all done
