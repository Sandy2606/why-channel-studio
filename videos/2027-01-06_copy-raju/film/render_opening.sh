cd /home/claude/why-channel-studio/videos/2027-01-06_copy-raju
for k in raju opp shop1 shop2 desk; do python3 -u film/shots.py te $k > /tmp/raju/log_$k.txt 2>&1; done; echo finished > /tmp/raju/finished
