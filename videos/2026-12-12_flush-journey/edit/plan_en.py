"""English (NYC) plan: lines + scene windows for the scenes whose assets exist (through line 16)."""
import json, os
TRIM = json.load(open('/home/claude/flush_prod/voice/trim.json'))
GAP = {1: .25, 2: .40, 3: .45, 4: .45, 5: .55, 6: .55, 7: .35, 8: .60, 9: .40, 10: .55, 11: .30, 12: .55, 13: .55, 14: .55, 15: .55, 16: .60, 17: .45, 18: .50, 19: .55}
LEAD = .95
def words(key):
    p = '/home/claude/flush_prod/voice/asr.json'
    return json.load(open(p)).get(key, {}).get('words', []) if os.path.exists(p) else []
def plan():
    t = LEAD; L = {}
    for i in range(1, 20):
        s0, e0, n = TRIM[f'en{i:02d}']; a, b = max(0, s0 - .03), min(n, e0 + .08)
        L[i] = {'file': f'/home/claude/flush_prod/voice/en/en{i:02d}.mp3', 'clip_in': a, 'clip_out': b, 'start': round(t, 3), 'end': round(t + b - a, 3)}
        t += (b - a) + GAP[i]
    cl = round(t, 3)
    S = lambda i: L[i]['start']; E = lambda i: L[i]['end']
    def wt(i, frac, token=None):
        if token:
            for s, e, w in words(f'en{i:02d}'):
                if token.lower() in w.lower(): return S(i) + s - L[i]['clip_in']
        return S(i) + frac * (E(i) - S(i))
    P = {}
    P['N1'] = dict(start=0., flush=.45, end=E(5) + .3)
    P['N2'] = dict(start=P['N1']['end'], end=E(6) + .3)
    P['N3'] = dict(start=P['N2']['end'], net0=S(7), cross0=S(8) + .2, pin=S(8) + 1.0, end=E(8) + .3)
    P['N4'] = dict(start=P['N3']['end'], grit=wt(9, .55, 'grit') - .1, murk=S(10) - .1, end=E(10) + .35)
    P['N5'] = dict(start=P['N4']['end'], end=E(12) + .35)
    P['N6'] = dict(start=P['N5']['end'], end=E(13) + .3)
    P['N7'] = dict(start=P['N6']['end'], end=E(14) + .35)
    P['N8'] = dict(start=P['N7']['end'], end=E(15) + .35)
    P['N9'] = dict(start=P['N8']['end'], pin=P['N8']['end'] - 1, end=E(16) + .9)
    return L, cl, P
if __name__ == '__main__':
    L, cl, P = plan()
    for k, v in P.items(): print(k, {a: round(b, 2) for a, b in v.items()})
