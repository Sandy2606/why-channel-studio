# bash film/render.sh    both languages in 12 parts; the IG cut re-renders only the part with the follow card
cd "$(dirname "$0")/.."; rm -f /tmp/cuba/*_*_*.mp4 /tmp/cuba/done
for l in te en; do for k in $(seq 0 11); do echo "$l yt $k"; done; done > /tmp/cuba/jobs
for l in te en; do python3 - $l <<'P'
import json,sys
m=json.load(open(f'/tmp/cuba/marks_{sys.argv[1]}.json'));d=m['END']/12
for k in range(int((m['CTA0']-.1)/d),int((m['a']['r1']+1)/d)+1):open('/tmp/cuba/jobs','a').write(f'{sys.argv[1]} ig {k}\n')
P
done
xargs -P 2 -L 1 bash -c 'python3 film/film.py $0 $1 video $2 12 2>&1 | grep -v sandbox' < /tmp/cuba/jobs; touch /tmp/cuba/done
