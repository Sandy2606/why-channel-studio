"""Mumbai Short: sound beds, music and the closing line, for finalize.py (both languages, both platforms).
python3 build_audio.py <work_dir> [en|te]   (run prep.py first: it writes voice_<L>.wav, caps_<L>.json and media/beats.js)
Writes per L/P: voice_<L>_<P>.wav (narration + reusable closing line), bed_<L>_<P>.wav (voice + ducked music + ambiences),
cues_<L>.json (one-shot SFX for mix.py), plan_<L>.json (cl, D, cldur).
Sound follows the land: harbour and village at the start, the tide on the flats, surf through the breach, earth and stone on the wall,
water draining, picks and carts on the hill, a capsizing boat, and the night seafront at the reveal."""
import json, subprocess, sys, os
import numpy as np, soundfile as sf
REPO = '/home/claude/why-channel-studio'; SR = 48000
WD = sys.argv[1]; BEATS = json.loads(open(f'{REPO}/pipeline/why_engine/productions/mumbai/media/beats.js').read().split('=', 1)[1].rstrip(';\n'))
CLOSE = {('en', 'yt'): 'f4f5713943b7', ('en', 'ig'): '0af613292892', ('te', 'yt'): 'f8ba48f18ee6', ('te', 'ig'): '1b82e8e9fc8b'}
MUSIC = f'{REPO}/music/the_last_threshold.m4a'   # owner left the choice to Claude (Dec 12): the only major-key, most rhythmic and brightest library track — curiosity, adventure, building

def load(p):
    o = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(o, np.float32).copy()

def build(L):
    B = BEATS[L]; D = B['D']; N = int(D * SR) + SR; t = np.arange(N) / SR
    S = lambda k: B['S'][str(k)]; E = lambda k: B['E'][str(k)]
    own = lambda n: load(f'{WD}/sfx_{n}.mp3')
    cat = json.load(open(f'{REPO}/sfx/catalog.json')); F = lambda n: load(f"{REPO}/sfx/{cat[n]['file']}")
    amb = np.zeros(N)
    def bed(x, a, z, db, fi=.6, fo=.8):
        if z <= a: return
        n0, n1 = int(a * SR), min(N, int(z * SR)); m = n1 - n0
        y = np.tile(x, int(np.ceil(m / len(x))) + 1)[:m].copy()
        env = np.minimum(1, np.minimum(np.arange(m) / max(1, fi * SR), (m - np.arange(m)) / max(1, fo * SR)))
        amb[n0:n1] += y * env * 10 ** (db / 20)
    def hit(x, at, db, fo=.4):
        n0 = int(at * SR); m = min(len(x), N - n0); env = np.minimum(1, (m - np.arange(m)) / max(1, fo * SR)); amb[n0:n0 + m] += x[:m] * env * 10 ** (db / 20)
    harb, vill, surf, tidef, earth, waves, picks, boat, drain, night = F('amb_harbour'), F('amb_village'), own('surf_gap'), own('tide_flats'), own('earth_dump'), own('waves_wall'), own('picks_carts'), own('boat_capsize'), own('water_drain'), own('night_seafront')
    city = F('amb_oldcity_traffic')
    bed(city, 0, S(1) + .3, -22, .3, .6)                               # real Mumbai: traffic on Marine Drive
    bed(harb, S(1), S(7), -27, 1.0, 1.0)                               # islands, open water
    bed(city, S(33) + .2, S(34), -26, .3, .5)                          # the real promenade
    bed(city, S(37) - .3, D, -27, .6, 2.0)                             # and the real city at the end
    bed(vill, S(3) - .3, S(11), -29, .8, 1.0)                          # Koli village, the town grows
    bed(F('sfx_ship_bell'), S(4) + .6, S(4) + 4, -26, .1, 1.0)         # ships arrive
    bed(tidef, S(7) - .2, E(8) + .5, -22, .8, .8)                      # low tide on the flats
    bed(earth, S(8) + 1.0, E(9), -21, .3, .8)                          # the channel is filled
    bed(F('amb_bazaar'), S(10) - .2, S(11) + .4, -27, .6, .8)          # Pydhonie today: a market
    bed(F('wind_ambience'), S(11), E(13) + .5, -26, 1.0, 1.0)         # the storm
    bed(surf, S(11) + .6, S(13) + 1.2, -18, .8, 1.2)                   # seawater rushes through the gap
    bed(earth, S(13) + .4, lerp(S(14), E(14), .78), -21, .4, .6)       # the wall goes up
    bed(F('amb_stone_masons'), S(13) + .8, E(14), -24, .6, .8)
    bed(waves, E(14) - .4, E(15) + .6, -21, .6, 1.0)                   # waves against the finished wall
    bed(drain, S(16) - .2, E(16) + .8, -19, .4, 1.2)                   # the low ground drains
    bed(earth, E(16), S(18) + .6, -25, .5, .8)
    bed(vill, S(18), S(20), -29, .8, .8)                               # streets, homes, markets
    bed(picks, S(21) + .3, E(23), -20, .5, 1.0)                        # hills cut, marshes filled
    bed(harb, S(24), S(29), -26, .8, .8)                               # Colaba: boats
    bed(earth, S(28) - .2, S(28) + 3.2, -24, .3, .8)                   # the causeway
    bed(F('amb_village'), S(30), S(32) - .6, -30, .8, .8)
    bed(night, S(32) - 1.5, D, -21, 1.5, 2.0)                          # the seafront at night
    cues = [
        {'sfx': 'swoosh_slow', 'at': S(1) - .2, 'gain': .5},
        {'sfx': 'sub_knock', 'at': E(9) - .3, 'gain': .55},            # "There we go."
        {'sfx': 'sub_knock', 'at': lerp(S(14), E(14), .78), 'gain': .7},  # the gap closes, 1784
        {'sfx': 'swoosh_slow', 'at': S(19), 'gain': .45},              # progress view
        {'sfx': 'swoosh_slow', 'at': S(29), 'gain': .45},
        {'sfx': 'sparkle_soft', 'at': S(32) + .1, 'gain': .55},        # streetlights switch on
        {'sfx': 'sub_knock', 'at': S(33), 'gain': .6},                 # "That's Marine Drive."
    ]
    json.dump({'start': 0, 'dur': D, 'cues': cues}, open(f'{WD}/cues_{L}.json', 'w'))
    vo = load(f'{WD}/voice_{L}.wav'); mu = load(MUSIC)
    for P in ('yt', 'ig'):
        v = np.zeros(N); v[:min(N, len(vo))] = vo[:N]
        cl = load(f'{REPO}/voice_lib/{L}/{CLOSE[(L, P)]}.mp3'); c0 = int(B['cl'] * SR); v[c0:c0 + len(cl)] += cl[:N - c0]
        mus = np.zeros(N); m = min(N, len(mu)); mus[:m] = mu[:m]
        k = int(.25 * SR); env = np.convolve(np.abs(v), np.ones(k) / k, 'same')
        g = .2 - .12 * np.clip(env / .04, 0, 1)
        g *= np.clip(t / 1.5, 0, 1) * np.clip((D - t) / 2.0, 0, 1)
        dip = 1 - .8 * np.exp(-((t - (S(32) - .5)) / .45) ** 2)       # a breath of quiet before "Look familiar?"
        lift = 1 + .4 * np.clip((t - S(33)) / 1.2, 0, 1) * np.clip((B['cl'] - t) / 1.5, 0, 1)
        mus = mus * g * dip * lift
        sf.write(f'{WD}/voice_{L}_{P}.wav', np.clip(v[:int(D * SR)], -1, 1), SR)
        sf.write(f'{WD}/bed_{L}_{P}.wav', np.clip((v + amb + mus)[:int(D * SR)], -1, 1), SR)
    cld = {P: round(len(load(f'{REPO}/voice_lib/{L}/{CLOSE[(L, P)]}.mp3')) / SR, 3) for P in ('yt', 'ig')}
    json.dump({'cl': B['cl'], 'D': D, 'cldur': cld}, open(f'{WD}/plan_{L}.json', 'w'))
    print(L, 'D', D, 'cl', B['cl'], cld)

lerp = lambda a, b, k: a + (b - a) * k
for L in (sys.argv[2:] or ['en', 'te']): build(L)
