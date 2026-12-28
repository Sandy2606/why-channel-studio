# left/right separation of effects + score (voice excluded)
import sys,json,numpy as np,soundfile as sf
b,SR=sf.read(f'/tmp/bed_{sys.argv[1]}_yt.wav');P=json.load(open(f'time_{sys.argv[1]}.json'))['p'];S=lambda k:P[k][1];E=lambda k:P[k][2];tl,tr=S(19)+1.15,S(21)+.75
def d(a,z):x=b[int(a*SR):int(z*SR)];r=20*np.log10(np.sqrt((x**2).mean(0))+1e-6);return round(r[0]-r[1],1)
for n,a,z in(('mark left 1',S(13)-.05,S(13)+.12),('mark right 1',S(13)+.22,S(13)+.5),('second ear on (left)',S(16)+.75,S(16)+1.),('one here (left)',S(17)+.1,S(17)+.6),('steps at left',S(19)+.05,S(19)+.5),('left ear hit',tl,tl+.12),('arc 25%',tl+.27*(tr-tl),tl+.33*(tr-tl)),('arc middle',tl+.47*(tr-tl),tl+.53*(tr-tl)),('arc 70%',tl+.67*(tr-tl),tl+.73*(tr-tl)),('right ear hit',tr+.02,tr+.6),('chiruta is left',S(27),S(27)+.7),('snap left',S(69)+.24,S(69)+.4),('snap right',S(69)+.84,S(69)+1.),('test snap left',E(70)+.37,E(70)+.6),('behind',S(33)-.1,S(33)+.2)):print(f'{n:24s}{d(a,z):+7.1f} dB (plus = left)')
