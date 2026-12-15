"""Hampi Short · full-film edit plan, synced separately to each language's own narration (owner note Dec 14).
python3 film_plan.py <work_dir>  -> plan_en.json, plan_te.json
Each shot: name, kind (world|photo|map|bazaar), t0/t1 on the voice timeline, renderer args.
World shots share geometry, materials and camera paths across languages; their durations and event times
(landing, wall glow, rider, tiger, dotted line) come from each language's own word timings."""
import json, sys
WD = sys.argv[1]
B = json.load(open(f'{WD}/beats.json'))
FPS = 30
def words(L): return json.load(open(f'{WD}/timeline_words_{L}.json'))
def first(L, g, pred=lambda w: True):
    return [w for w in words(L) if w['g'] == g and pred(w)][0]['s']
def S(L, i): return B[L]['S'][str(i)]
def E(L, i): return B[L]['E'][str(i)]
plans = {}
for L in ('en', 'te'):
    W = words(L)
    def at(txt, g):
        return [w for w in W if w['g'] == g and w['w'].startswith(txt)][0]['s']
    if L == 'en':
        CUT1 = 2.95; M = at('Merchants', 3); OX = at('so', 3) - .1; QUOTE = at('A', 3); KING = at('Krishnadevaraya', 3)
        RR = at('Rama', 7); ATT = at('attacked', 5); TIG = at('tigers', 11); FAR = at('far', 12); NEVER = at('never', 13)
        P3 = at('every', 14); P4 = at('pulled', 14); BROKE = at('broke', 7); TAL = at('Talikota', 7); JOIN = at('joined', 6)
        DIAM = at('diamonds', 3)
    else:
        CUT1 = 2.4; M = at('వీధుల్లో', 3); OX = at('సామాన్లు', 3) - .1; QUOTE = at('"ప్రపంచంలోనే', 3); KING = at('రాజు', 3)
        RR = at('రామరాయలు', 7); ATT = at('దాడులు', 5); TIG = at('పులులు', 11); FAR = at('దూరంగా', 12); NEVER = at('ఎప్పుడూ', 13)
        P3 = at('ప్రతి', 14); P4 = at('రథోత్సవం', 14); BROKE = at('విజయనగర', 7); TAL = at('తళ్ళికోట', 7); JOIN = at('అందరూ', 6)
        DIAM = at('వజ్రాలు', 3)
    BACK = S(L, 3); S4 = BACK + .23
    land = (QUOTE if L == 'en' else KING) - S4
    end = E(L, 14)
    CL = round(end + .55, 2)
    shots = [
        dict(name='s1', kind='world', t0=0, t1=CUT1, args={'D': CUT1}),
        dict(name='bazaar', kind='photo', t0=CUT1, t1=BACK),
        dict(name='s4', kind='world', t0=S4, t1=M, args={'D': M - S4, 'L': land}),
        dict(name='gems', kind='world', t0=M, t1=OX, args={'D': OX - M}),
        dict(name='oxen', kind='world', t0=OX, t1=S(L, 4), args={'D': S(L, 4) - OX}),
        dict(name='fest', kind='world', t0=S(L, 4), t1=S(L, 5), args={'D': S(L, 5) - S(L, 4)}),
        dict(name='rise', kind='world', t0=S(L, 5), t1=S(L, 6), args={'D': S(L, 6) - S(L, 5), 'G': ATT - S(L, 5), 'C0': .55 * (S(L, 5) - S(L, 4))}),
        dict(name='map1', kind='map', t0=S(L, 6), t1=S(L, 7), args={'join': JOIN - S(L, 6)}),
        dict(name='map2', kind='map', t0=S(L, 7), t1=RR, args={'tal': TAL - S(L, 7)}),
        dict(name='news', kind='world', t0=RR, t1=S(L, 8), args={'D': S(L, 8) - RR, 'R': 1.2, 'BR': BROKE - RR}),
        dict(name='night', kind='world', t0=S(L, 8), t1=S(L, 9), args={'D': S(L, 9) - S(L, 8)}),
        dict(name='dawn', kind='world', t0=S(L, 9), t1=S(L, 10), args={'D': S(L, 10) - S(L, 9)}),
        dict(name='sack', kind='world', t0=S(L, 10), t1=S(L, 11), args={'D': S(L, 11) - S(L, 10)}),
        dict(name='empty', kind='world', t0=S(L, 11), t1=S(L, 12), args={'D': S(L, 12) - S(L, 11), 'TG': TIG - S(L, 11)}),
        dict(name='payoff', kind='world', t0=S(L, 12), t1=S(L, 13), args={'D': S(L, 13) - S(L, 12), 'DT': FAR - S(L, 12)}),
        dict(name='map3', kind='map', t0=S(L, 13), t1=S(L, 14), args={'never': NEVER - S(L, 13)}),
        dict(name='p_gopuram', kind='photo', t0=S(L, 14), t1=P3),
        dict(name='p_chariot', kind='photo', t0=P3, t1=P4),
        dict(name='p_crowd', kind='photo', t0=P4, t1=CL + 4.6),
    ]
    for s in shots:
        s['frames'] = int(round((s['t1'] - s['t0']) * FPS)) + 2
        s['t0'] = round(s['t0'], 3); s['t1'] = round(s['t1'], 3)
    plans[L] = dict(lang=L, shots=shots, CUT1=CUT1, BACK=BACK, S4=S4, Q=S(L, 2), END=round(CL + 4.6, 2), CL=CL,
                    Y1520=at('Fifteen' if L == 'en' else 'పదిహేను', 3), KING=KING, QUOTE=QUOTE, DIAM=DIAM, TAL=TAL, BROKE=BROKE,
                    TIG=TIG, FAR=FAR, NEVER=NEVER, ATT=ATT, JOIN=JOIN, S=B[L]['S'], E=B[L]['E'],
                    AMUKTA=at('తెలుగులో', 3) if L == 'te' else None)
    json.dump(plans[L], open(f'{WD}/plan_{L}.json', 'w'), indent=1, ensure_ascii=False)
    print(L, 'END', plans[L]['END'], 'world frames', sum(s['frames'] for s in shots if s['kind'] == 'world'))
