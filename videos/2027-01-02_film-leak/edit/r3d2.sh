cd /home/claude/leak
STEP=2 python3 -W ignore anim.py box 810 1440 6 lock seq/lock 1 72 | grep -c FRAME
STEP=2 python3 -W ignore anim.py box 810 1440 6 open seq/open 1 60 | grep -c FRAME
STEP=2 python3 -W ignore anim.py box 810 1440 6 fail seq/fail 15 60 | grep -c FRAME
echo all done
