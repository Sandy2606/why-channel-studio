"""Scene plan for the Telugu (HYD) film: scene windows and event times anchored to the voice lines."""
import json, os
from timeline import build

def words(key):
    p = '/home/claude/flush_prod/voice/asr.json'
    if not os.path.exists(p): return []
    return json.load(open(p)).get(key, {}).get('words', [])

def plan():
    L, cl = build('te')
    S = lambda i: L[i]['start']; E = lambda i: L[i]['end']
    def wt(i, frac, token=None):
        """time of a word in line i (by token substring from ASR) or a fraction of the line."""
        if token:
            for s, e, w in words(f'te{i:02d}'):
                if token in w: return S(i) + s - L[i]['clip_in']
        return S(i) + frac * (E(i) - S(i))
    P = {}
    P['S1'] = dict(start=0.0, press=.35, flush=.45, to_win0=S(2) - .2, to_win1=E(3), pan0=S(4) - .1, end=E(4) + .3)
    cut23 = wt(5, .45, 'రోడ్డు') - .12
    P['S2'] = dict(start=P['S1']['end'], end=cut23)
    P['S3'] = dict(start=cut23, end=cut23 + 1.35)
    P['S4'] = dict(start=cut23 + 1.35, lat1=wt(6, .12, 'పక్కింటి'), lat2=wt(6, .42, 'ఆ'), push0=E(6) + .05, end=S(7) - .15)
    P['S5'] = dict(start=P['S4']['end'], cap=S(8) + .2, end=E(8) + .3)
    P['S6'] = dict(start=P['S5']['end'], grit=wt(9, .55, 'ఇసుక') - .1, murk=S(10) - .1, end=E(10) + .35)
    P['S7'] = dict(start=P['S6']['end'], end=E(12) + .35)
    P['S8'] = dict(start=P['S7']['end'], stop=E(13) + .2, end=E(14) + .45)
    P['S10'] = dict(start=P['S8']['end'], end=E(15) + .35)
    P['S11'] = dict(start=P['S10']['end'], nala0=S(17), wide0=S(18), end=cl + 3.87 + 1.6)
    return L, cl, P

if __name__ == '__main__':
    L, cl, P = plan()
    for k, v in P.items(): print(k, {a: round(b, 2) for a, b in v.items()})
