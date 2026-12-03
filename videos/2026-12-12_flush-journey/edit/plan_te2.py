"""Telugu (HYD) revised plan: 24 lines at 1.10x, tightened pauses, scene windows anchored to lines."""
import json
TR = json.load(open('/home/claude/flush_prod/voice_te2/trim.json'))
LEAD = .70
# pause AFTER line i (seconds)
GAP = {1: .18, 2: .35, 3: .30, 4: .30, 5: .20, 6: .22, 7: .25, 8: .20, 9: .40, 10: .15, 11: .22, 12: .35, 13: .40,
       14: .15, 15: .20, 16: .30, 17: .55, 18: .25, 19: .35, 20: .30, 21: .45, 22: .30, 23: .40, 24: .45}
TEXT_KEYS = ['te01', 'te02', 'te03', 'te04', 'te05', 'te06', 'te_pump', 'te07', 'te08', 'te_n01', 'te_n02', 'te_n03', 'te_n04',
             'te_n05', 'te_n06', 'te_n07', 'te_n08', 'te_n09', 'te_n10', 'te_n11', 'te_n12', 'te17', 'te18', 'te19']

def text_of(k):
    if k.startswith('te_'):
        return json.load(open('/home/claude/flush_prod/voice2/texts.json'))['te'][k]
    lines = [l.strip() for l in open('/home/claude/review_v3/scripts/TE.txt', encoding='utf-8') if l.strip() and not l.startswith('[')]
    return lines[int(k[2:]) - 1]

def plan():
    t = LEAD; L = {}
    for i in range(1, 25):
        s0, e0, n = TR[f'L{i:02d}']
        a, b = max(0, s0 - .03), min(n, e0 + .07)
        L[i] = {'file': f'/home/claude/flush_prod/voice_te2/L{i:02d}.wav', 'clip_in': a, 'clip_out': b, 'start': round(t, 3), 'end': round(t + b - a, 3),
                'text': text_of(TEXT_KEYS[i - 1])}
        t += (b - a) + GAP[i]
    cl = round(t, 3)
    S = lambda i: L[i]['start']; E = lambda i: L[i]['end']; M = lambda i, f: S(i) + f * (E(i) - S(i))
    P = {}
    P['bath'] = dict(start=0., press=.25, flush=.32, end=E(2) + .15)
    P['stack'] = dict(start=P['bath']['end'], end=M(5, .42))                      # L3-L4 + start of L5 ("our home pipes")
    P['road'] = dict(start=P['stack']['end'], end=P['stack']['end'] + 1.1)       # "under the road"
    P['sewer'] = dict(start=P['road']['end'], lat1=M(6, .10), lat2=M(6, .45), end=E(6) + .15)
    P['map'] = dict(start=P['sewer']['end'], pump=S(7), pin=S(8) + .2, end=E(8) + .12)
    P['plant'] = dict(start=P['map']['end'], cap=S(9) + .1, end=E(9) + .30)
    P['screen'] = dict(start=P['plant']['end'], rake=S(11) + .2, end=E(11) + .15)
    P['grit'] = dict(start=P['screen']['end'], end=E(12) + .25)
    P['murk'] = dict(start=P['grit']['end'], end=E(13) + .30)
    P['sbr'] = dict(start=P['murk']['end'], fill=S(14), air=S(15), lens0=M(15, .48), lens1=E(15) + .1, floc=S(16), stop=S(17) + .35,
                    settle=S(18), end=E(18) + .20)
    P['draw'] = dict(start=P['sbr']['end'], end=E(19) + .25)
    P['chlor'] = dict(start=P['draw']['end'], end=E(20) + .20)
    P['release'] = dict(start=P['chlor']['end'], card=M(21, .55), nala0=S(22), wide0=S(23), end=cl + 3.87 + 1.5)
    return L, cl, P

if __name__ == '__main__':
    L, cl, P = plan()
    for i, v in L.items(): print(i, v['start'], v['end'])
    for k, v in P.items(): print(k, {a: round(b, 2) for a, b in v.items()})
    print('closing', cl, 'total', P['release']['end'])
