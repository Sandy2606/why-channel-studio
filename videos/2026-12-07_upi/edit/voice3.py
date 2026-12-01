"""UPI v3 voice track: new takes + reused v2 takes (or their tails) + the soundbox (same take twice). Writes work/voice3_<lang>.wav, marks3_<lang>.json"""
import numpy as np, soundfile as sf, subprocess, json, sys
sys.path.insert(0, '/home/claude/upi'); SR = 44100
from scipy.signal import butter, sosfilt
def load(p):
    out = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(out, dtype=np.float32).copy()
exec(open('/home/claude/upi/voice.py').read().split('lang=sys.argv')[0].split('def tighten', 1)[0])  # load()
src = open('/home/claude/upi/voice.py').read(); exec('def tighten' + src.split('def tighten', 1)[1].split('lang=sys.argv')[0])
L = sys.argv[1]
old = load(f'/home/claude/upi/work/voice_{L}.wav'); OM = {m[0]: m for m in json.load(open(f'/home/claude/upi/work/marks_{L}.json'))}
W = json.load(open('/home/claude/upi/work/words.json'))[L]
def oldseg(n, t0=None):
    _, s, e = OM[f'{L}{n}']; s = t0 if t0 is not None else s; return old[int(s * SR):int(e * SR)]
def cutpoint(t):
    """quietest 10 ms within 0.35 s before a word start"""
    a, z = int((t - .35) * SR), int((t + .03) * SR); hop = int(.01 * SR)
    e = [np.sqrt(np.mean(old[i:i + hop] ** 2)) for i in range(a, z - hop, hop)]; return (a + int(np.argmin(e)) * hop) / SR
ws8 = W[7]['words']; tail_word = 'Ravi' if L == 'en' else 'రవిదీ'
t8 = cutpoint([w for w in ws8 if w[0].startswith(tail_word)][0][1])
def box():
    y = tighten(load(f'/home/claude/upi/raw3/{L}box.mp3'), cap=.3)
    y = sosfilt(butter(4, [380, 3800], 'bandpass', fs=SR, output='sos'), y)     # small-speaker voice
    y = np.tanh(y / (np.abs(y).max() + 1e-6) * 2.2) * .55; return y.astype(np.float32)
B = box()
new = lambda n, cap=.38: tighten(load(f'/home/claude/upi/raw3/{L}{n}.mp3'), cap=cap)
SEQ = [('1a', new('1a', .5), 0), ('box1', B, .75), ('1b', new('1b', .45), .65), ('2', new('2'), .35), ('3', oldseg(3), .3), ('4a', new('4a'), .3),
       ('4', oldseg(4), .2), ('5', oldseg(5), .3), ('6', oldseg(6), .25), ('7', new('7', .5), .3), ('box2', B, .45), ('8', new('8', .6), .7),
       ('8t', oldseg(8, t8), .3), ('9', new('9', .45), .35), ('9o', oldseg(9), .35), ('10', oldseg(10), .5)]
parts, marks, t = [], [], 0.
for nm, y, g in SEQ:
    if g: parts.append(np.zeros(int(g * SR), np.float32)); t += g
    marks.append([nm, round(t, 3), round(t + len(y) / SR, 3)]); parts.append(y); t += len(y) / SR
v = np.concatenate(parts); sf.write(f'/home/claude/upi/work/voice3_{L}.wav', v, SR)
json.dump(marks, open(f'/home/claude/upi/work/marks3_{L}.json', 'w'))
print(L, round(len(v) / SR, 2), marks)
