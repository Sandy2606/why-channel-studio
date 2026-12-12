"""Charminar Short: audio + caption data for finalize.py (both languages, both platforms).
python3 build_audio.py <work_dir>   (expects vo_en.mp3, vo_te.mp3, words_en.json, chunks_te.json, sfx_*.mp3 in work_dir)
Writes per L/P: voice_<L>_<P>.wav (narration + reusable closing line), bed_<L>_<P>.wav (voice + ducked music + ambiences),
caps_<L>.json (script words with times, g = script line), cues_<L>.json (one-shot SFX for mix.py), plan_<L>.json (cl, D)."""
import json, re, subprocess, sys, difflib, os
import numpy as np, soundfile as sf
REPO = '/home/claude/why-channel-studio'; SR = 48000
WD = sys.argv[1]; BEATS = json.loads(open(f'{REPO}/pipeline/why_engine/productions/charminar/media/beats.js').read().split('=', 1)[1].rstrip(';\n'))
V0 = 1.2

SCRIPT = {
 'en': ["In the old city of Hyderabad, four busy streets meet at one point. And standing right on that point... is a 430-year-old monument.",
        "Charminar. Traffic, shops, people... all squeezing around it. So why build it right there?",
        "To find out, let's take the whole city away.",
        "Back then, the capital was up in this fort, Golconda. Rich... but crowded, and short of water.",
        "And past it ran a busy trade road, all the way to the sea port of Machilipatnam.",
        "So the Sultan decided to build a whole new city, by the river, right on that road.",
        "And here's the clever part. The very first thing they built... was one building.",
        "Right at the centre. On the road. Four sides, four huge arches... one facing each direction.",
        "That's Charminar. The first building of the new city.",
        "Then the city grew around it. Main streets ran out from its four arches...",
        "...grand arches and a fountain to the north, a great mosque next door, and shops along every street.",
        "And for four hundred years, Hyderabad kept growing... around that same centre.",
        "So Charminar isn't standing in the road by chance. Hyderabad was planned around Charminar.",
        "That's why, even today, the old city's four main streets still meet right at its arches."],
 'te': ["మన హైదరాబాద్‌లో చార్మినార్ ఉంది కదా. అది సరిగ్గా నాలుగు రోడ్లు కలిసే చోటే ఎందుకు ఉందో ఎప్పుడైనా ఆలోచించారా?",
        "చుట్టూ ట్రాఫిక్, షాపులు, జనం... మధ్యలో నాలుగు వందల ఏళ్ల కట్టడం.",
        "ఇది అర్థం కావాలంటే, ఒక్కసారి ఈ సిటీ మొత్తాన్ని తీసేద్దాం.",
        "అప్పట్లో రాజధాని గోల్కొండ కోటలో ఉండేది. డబ్బు బాగా ఉంది... కానీ జనం కిక్కిరిసిపోయారు, నీళ్లు సరిపోలేదు.",
        "దాని పక్కనుంచే ఒక పెద్ద వ్యాపార దారి ఉండేది, సముద్రం దగ్గర మచిలీపట్నం రేవు దాకా.",
        "అందుకే సుల్తాన్ ఒక నిర్ణయం తీసుకున్నాడు: నది పక్కన, ఆ దారి మీదే, ఒక కొత్త నగరం కట్టాలని.",
        "ఇక్కడే అసలు కిటుకు ఉంది. కొత్త నగరంలో వాళ్లు మొదట కట్టింది ఒకే ఒక్క కట్టడం.",
        "సరిగ్గా మధ్యలో. ఆ దారి మీదే. నాలుగు వైపులు, నాలుగు పెద్ద ఆర్చ్‌లు... ఒక్కోటి ఒక్కో దిక్కుకి.",
        "అదే చార్మినార్. కొత్త నగరంలో కట్టిన మొదటి కట్టడం.",
        "ఆ తర్వాత నగరం దాని చుట్టూ పెరిగింది. దాని నాలుగు ఆర్చ్‌ల నుంచి పెద్ద వీధులు బయలుదేరాయి...",
        "పక్కనే ఇంకో నాలుగు ఆర్చ్‌లు, మధ్యలో ఫౌంటెన్, పక్కన పెద్ద మసీదు, ప్రతి వీధి పొడవునా దుకాణాలు.",
        "నాలుగు వందల ఏళ్లుగా హైదరాబాద్ పెరుగుతూనే ఉంది... అదే కేంద్రం చుట్టూ.",
        "అంటే చార్మినార్ అనుకోకుండా రోడ్డు మధ్యలో రాలేదు. చార్మినార్ కేంద్రంగానే హైదరాబాద్‌ని ప్లాన్ చేశారు.",
        "అందుకే ఇప్పటికీ, పాతబస్తీలో నాలుగు ప్రధాన వీధులు సరిగ్గా దాని ఆర్చ్‌ల దగ్గరే కలుస్తాయి."]}
CLOSE = {('en', 'yt'): 'f4f5713943b7', ('en', 'ig'): '0af613292892', ('te', 'yt'): 'f8ba48f18ee6', ('te', 'ig'): '1b82e8e9fc8b'}

def load(p, mono=True):
    o = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(o, np.float32).copy()
norm = lambda s: re.sub(r'[^\w]', '', s.lower().replace('‌', ''))

def heard(L):
    """(token, start, end) on the voice timeline."""
    if L == 'en':
        out = []
        for w, s, e in json.load(open(f'{WD}/words_en.json')):
            out.append((w, s, e))
        return out
    out = []
    for c0, c1, txt in json.load(open(f'{WD}/chunks_te.json')):
        toks = txt.split(); n = sum(len(t) for t in toks) or 1; t = c0
        for tk in toks: d = (c1 - c0) * len(tk) / n; out.append((tk, t, t + d)); t += d
    return out

def captions(L):
    sw = [(w, gi) for gi, line in enumerate(SCRIPT[L]) for w in line.split()]
    hw = heard(L)
    if L == 'en':  # expand script compounds to match the spoken tokens' rhythm (times only)
        pass
    a = [norm(w) for w, _ in sw]; b = [norm(w) for w, _, _ in hw]
    times = [None] * len(sw)
    # character-level alignment (robust to split/merged tokens)
    sa = ''.join(a); sb = ''.join(b)
    pos_a = []; k = 0
    for x in a: pos_a.append((k, k + len(x))); k += len(x)
    cmap = [None] * len(sb); k = 0
    for (w, s, e), x in zip(hw, b):
        for j in range(len(x)): cmap[k + j] = s + (e - s) * j / max(1, len(x)); k += len(x) if False else 0
        k += len(x)
    sm = difflib.SequenceMatcher(None, sa, sb, autojunk=False); amap = [None] * len(sa)
    for blk in sm.get_matching_blocks():
        for j in range(blk.size): amap[blk.a + j] = cmap[blk.b + j]
    for i, (p0, p1) in enumerate(pos_a):
        ts = [amap[j] for j in range(p0, p1) if amap[j] is not None]
        if ts: times[i] = (min(ts), max(ts))
    # fill gaps by interpolation
    for i in range(len(times)):
        if times[i] is None:
            j0 = i - 1
            while j0 >= 0 and times[j0] is None: j0 -= 1
            j1 = i + 1
            while j1 < len(times) and times[j1] is None: j1 += 1
            s = times[j0][1] if j0 >= 0 else 0; e = times[j1][0] if j1 < len(times) else s + .4
            n = j1 - j0 - 1; idx = i - j0 - 1; times[i] = (s + (e - s) * idx / n, s + (e - s) * (idx + 1) / n)
    caps = []
    for i, ((w, g), (s, e)) in enumerate(zip(sw, times)):
        e2 = times[i + 1][0] if i + 1 < len(times) and sw[i + 1][1] == g else e + .25
        sh = lambda x: x + V0 + (BEATS[L]['gap'] if x > BEATS[L]['cut'] else 0)
        caps.append({'w': w, 's': round(sh(s), 3), 'e': round(sh(max(e, min(e2, e + .5))), 3), 'g': g})
    for i in range(1, len(caps)):  # monotonic
        if caps[i]['s'] < caps[i - 1]['s']: caps[i]['s'] = caps[i - 1]['s'] + .02
    return caps

def build(L):
    B = BEATS[L]; D = B['D']; N = int(D * SR) + SR; t = np.arange(N) / SR
    vo = load(f'{WD}/vo_{L}.mp3')
    mu = load(f'{REPO}/music/where_the_river_bends.mp3')
    S = lambda n: load(f'{WD}/sfx_{n}.mp3') if os.path.exists(f'{WD}/sfx_{n}.mp3') else None
    cat = json.load(open(f'{REPO}/sfx/catalog.json')); F = lambda n: load(f"{REPO}/sfx/{cat[n]['file']}")
    amb = np.zeros(N)
    def bed(x, a, z, db, fi=.5, fo=.8):
        if x is None or z <= a: return
        n0, n1 = int(a * SR), min(N, int(z * SR)); m = n1 - n0
        reps = int(np.ceil(m / len(x))) + 1; y = np.tile(x, reps)[:m].copy()
        env = np.minimum(1, np.minimum(np.arange(m) / max(1, fi * SR), (m - np.arange(m)) / max(1, fo * SR)))
        amb[n0:n1] += y * env * 10 ** (db / 20)
    RW0, RW1 = B['take'] + .2, B['away'] + 2.0
    traffic = S('traffic'); masons = S('masons'); fountain = S('fountain')
    bed(traffic, 0, RW0 + .9, -17, .05, 1.0)                                   # TODAY: the street first
    bed(F('amb_bazaar'), 0, RW0 + .6, -24, .05, .8)
    bed(F('amb_birds_cattle'), RW1 - 1.2, B['b4'] + .6, -22, 1, .6)            # 1591 countryside
    bed(F('wind_ambience'), RW0 + .6, B['b4'] + 1, -30, 1, .8)
    bed(F('amb_crowd'), B['golconda'] - .6, B['water'] + .2, -24, .4, .4)     # packed Golconda, drops on "water"
    bed(F('amb_crowd'), B['water'] + .2, B['b5'], -33, .1, .5)
    bed(F('handcart_wheels_bridge'), B['b5'], B['port'] - 2.4, -24, .3, .4)    # ox carts on the road
    bed(F('amb_birds_cattle'), B['port'] + 1.4, B['b8'], -24, .6, .6)
    bed(masons, B['b8'] - .3, B['b9'] + .2, -19, .3, .5)                       # the build
    bed(fountain, B['fountain'] - .3, B['mosque'] + .8, -21, .3, .6)
    bed(F('amb_bazaar'), B['shops'] - .4, B['centre'] + .4, -23, .6, .6)       # shops fill the streets
    bed(traffic, B['centre'] - .4, D, -24, .8, 2.0)                            # TODAY again, softer (callback)
    cues = [
        {'sfx': 'ticker_run', 'at': RW0, 'dur': RW1 - RW0 - .3, 'gain': .5, 'fadeOut': .4},
        {'sfx': 'map_unfold', 'at': B['port'] - 2.6, 'gain': .8, 'align': 'hit'},
        {'sfx': 'stamp', 'at': B['newcity'], 'gain': .7, 'align': 'hit'},
        {'sfx': 'scribble', 'at': B['one'] - 2.4, 'gain': .6, 'align': 'hit'},
        {'sfx': 'sub_knock', 'at': B['b9'], 'gain': .8},
        {'sfx': 'ticker_run', 'at': B['b12'], 'dur': B['centre'] - B['b12'], 'gain': .45, 'fadeOut': .4},
        {'sfx': 'sub_knock', 'at': B['planned'], 'gain': .7},
    ]
    json.dump({'start': 0, 'dur': D, 'cues': cues}, open(f'{WD}/cues_{L}.json', 'w'))
    caps = captions(L); json.dump(caps, open(f'{WD}/caps_{L}.json', 'w'), ensure_ascii=False)
    for P in ('yt', 'ig'):
        cut = int(B['cut'] * SR); gap = int(B['gap'] * SR); vv = np.concatenate([vo[:cut], np.zeros(gap), vo[cut:]])
        v = np.zeros(N); v[int(V0 * SR):int(V0 * SR) + len(vv)] = vv[:N - int(V0 * SR)]
        cl = load(f'{REPO}/voice_lib/{L}/{CLOSE[(L, P)]}.mp3'); c0 = int(B['cl'] * SR); v[c0:c0 + len(cl)] += cl[:N - c0]
        mus = np.zeros(N); m = min(N, len(mu)); mus[:m] = mu[:m]
        k = int(.25 * SR); env = np.convolve(np.abs(v), np.ones(k) / k, 'same')
        g = .2 - .12 * np.clip(env / .04, 0, 1)
        g *= np.clip(t / 1.5, 0, 1) * np.clip((D - t) / 2.0, 0, 1)
        dip = 1 - .85 * np.exp(-((t - (B['planned'] - .45)) / .35) ** 2)   # a beat of silence before the payoff
        lift = 1 + .35 * np.clip((t - B['planned']) / 1.0, 0, 1) * np.clip((B['b14'] + 1.5 - t) / 1.5, 0, 1)
        mus = mus * g * dip * lift
        sf.write(f'{WD}/voice_{L}_{P}.wav', np.clip(v[:int(D * SR)], -1, 1), SR)
        sf.write(f'{WD}/bed_{L}_{P}.wav', np.clip((v + amb + mus)[:int(D * SR)], -1, 1), SR)
    cld = {P: round(len(load(f'{REPO}/voice_lib/{L}/{CLOSE[(L, P)]}.mp3')) / SR, 3) for P in ('yt', 'ig')}
    json.dump({'cl': B['cl'], 'D': D, 'cldur': cld}, open(f'{WD}/plan_{L}.json', 'w'))
    print(L, 'D', D, 'caps', len(caps), caps[:3], caps[-2:])

for L in (sys.argv[2:] or ['en', 'te']): build(L)
