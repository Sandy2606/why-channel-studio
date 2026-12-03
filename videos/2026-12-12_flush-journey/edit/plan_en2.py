"""English (NYC) revised plan: 26 lines at 1.08x, tightened pauses, scene windows anchored to lines."""
import json
TR = json.load(open('/home/claude/flush_prod/voice_en2/trim.json'))
LEAD = .70
GAP = {1: .22, 2: .35, 3: .30, 4: .30, 5: .30, 6: .30, 7: .25, 8: .22, 9: .40, 10: .25, 11: .30, 12: .40, 13: .15, 14: .30,
       15: .25, 16: .25, 17: .40, 18: .25, 19: .25, 20: .40, 21: .35, 22: .50, 23: .25, 24: .45, 25: .40, 26: .45}
KEYS = ['en01', 'en02', 'en03', 'en04', 'en05', 'en06', 'en07', 'en_pump', 'en08'] + [f'en_e{i:02d}' for i in range(1, 16)] + ['en18', 'en19']
def text_of(k):
    if k.startswith('en_'): return json.load(open('/home/claude/flush_prod/voice2/texts.json'))['en'][k]
    lines = [l.strip() for l in open('/home/claude/review_v3/scripts/EN.txt', encoding='utf-8') if l.strip() and not l.startswith('[')]
    return lines[int(k[2:]) - 1]
CLOSE = 2.85
def plan():
    t = LEAD; L = {}
    for i in range(1, 27):
        s0, e0, n = TR[f'L{i:02d}']; a, b = max(0, s0 - .03), min(n, e0 + .07)
        L[i] = {'file': f'/home/claude/flush_prod/voice_en2/L{i:02d}.wav', 'clip_in': a, 'clip_out': b, 'start': round(t, 3),
                'end': round(t + b - a, 3), 'text': text_of(KEYS[i - 1])}
        t += (b - a) + GAP[i]
    cl = round(t, 3)
    S = lambda i: L[i]['start']; E = lambda i: L[i]['end']; Mf = lambda i, f: S(i) + f * (E(i) - S(i))
    P = {}
    P['N1'] = dict(start=0., flush=.35, end=E(2) + .15)
    P['N2'] = dict(start=P['N1']['end'], end=E(5) + .15)
    P['N3'] = dict(start=P['N2']['end'], net0=S(6), miles=S(7), pump=S(8), cross0=S(9) + .1, pin=Mf(9, .6), end=E(9) + .15)
    P['screen'] = dict(start=P['N3']['end'], rake=Mf(10, .45), end=E(10) + .12)
    P['grit'] = dict(start=P['screen']['end'], end=E(11) + .15)
    P['murk'] = dict(start=P['grit']['end'], end=E(12) + .2)
    P['aer'] = dict(start=P['murk']['end'], fill=S(13), air=S(13) + .3, lens0=Mf(14, .05), lens1=Mf(14, .50), floc=Mf(14, .50), stop=1e9, end=E(14) + .12)
    P['settle'] = dict(start=P['aer']['end'], tilt=Mf(15, .45), ret=S(16) + .1, exc=S(17) + .2, end=E(17) + .15)
    P['dig'] = dict(start=P['settle']['end'], diag=S(18) + 1.3, gas=Mf(18, .75), grid=S(19) + .9, solids=S(20) + .2, end=E(20) + .2)
    P['chlor'] = dict(start=P['dig']['end'], ctx=.9, dose=P['dig']['end'] + 1.4, dose2=Mf(21, .62), end=E(21) + .2)
    P['outlet'] = dict(start=P['chlor']['end'], ctx=.9, flow=P['chlor']['end'] + 1.0, card=Mf(22, .72), end=E(22) + .25)
    P['cso'] = dict(start=P['outlet']['end'], ctx=1.0, rain=S(24) - .1, spill=Mf(24, .55), end=E(25) + .2)
    P['sky'] = dict(start=P['cso']['end'], end=cl + CLOSE + 1.5)
    return L, cl, P
if __name__ == '__main__':
    L, cl, P = plan()
    for i, v in L.items(): print(i, v['start'], v['end'], v['text'][:50])
    for k, v in P.items(): print(k, {a: round(b, 2) for a, b in v.items()})
    print('closing', cl, 'total', P['sky']['end'])
