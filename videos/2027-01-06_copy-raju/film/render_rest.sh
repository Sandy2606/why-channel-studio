cd /home/claude/why-channel-studio/videos/2027-01-06_copy-raju; mkdir -p /tmp/raju
for k in light relief hold tilt raju touch rdesk desk shop lady mark; do grep -q "finished $k" /tmp/raju/rest.txt 2>/dev/null || { python3 -u film/clips.py $k >> /tmp/raju/log2_$k.txt 2>&1 && echo "finished $k" >> /tmp/raju/rest.txt; }; done; echo ALL >> /tmp/raju/rest.txt
