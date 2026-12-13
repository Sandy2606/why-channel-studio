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
CLOSING_LINE = {('en', 'yt'): 'f4f5713943b7', ('en', 'ig'): '0af613292892', ('te', 'yt'): 'f8ba48f18ee6', ('te', 'ig'): '1b82e8e9fc8b'}
MUSIC = f'{REPO}/music/beneath_the_rising_current.mp3'   # placeholder outside the scored sections (owner: replace with an original score)
SCORE_A = f'{REPO}/music/mumbai_score_A_sea_and_wall.mp3'      # ElevenLabs Music v2.5, Dec 12: tension → effort, peak at ~24 s
SCORE_B = f'{REPO}/music/mumbai_score_B_relief_to_achievement.mp3'  # relief, a quiet valley 11–16 s, the swell at 17 s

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
    bed(harb, 0, S(7), -27, 1.0, 1.0)                                  # islands, open water
    bed(vill, S(3) - .3, S(11), -29, .8, 1.0)                          # Koli village, the town grows
    bed(F('sfx_ship_bell'), S(4) + .6, S(4) + 4, -26, .1, 1.0)         # ships arrive
    bed(tidef, S(7) - .2, E(8) + .5, -22, .8, .8)                      # low tide on the flats
    bed(earth, S(8) + 1.0, E(9), -21, .3, .8)                          # the channel is filled
    bed(F('amb_bazaar'), S(10) - .2, S(11) + .4, -27, .6, .8)          # Pydhonie today: a market
    CLOSE = lerp(S(14), E(14), .78)
    bed(F('wind_ambience'), S(11) - 1, CLOSE + 1.5, -23, 1.5, 2.0)    # the storm
    bed(surf, S(11) + .3, S(12) + .2, -21, 1.0, .2)                    # the sea at the gap…
    bed(surf, S(12), CLOSE + .1, -15, .6, .15)                         # …pouring in; it stops dead when the wall closes
    bed(F('amb_crowd'), S(12) + 1, S(13) + .5, -29, .8, 1.0)           # villagers leaving the flooded fields
    bed(earth, S(13) + .4, CLOSE - .2, -20, .4, .3)                    # the wall goes up
    bed(F('amb_stone_masons'), S(13) + .8, CLOSE, -22, .6, .3)
    bed(waves, S(13) + 1.0, CLOSE, -24, .8, .2)                        # waves hitting the building front
    bed(waves, CLOSE + .2, E(16), -17, .05, 2.5)                       # the sea breaks on the finished wall
    bed(F('amb_crowd'), CLOSE + .3, CLOSE + 2.6, -24, .1, 1.2)         # a cheer on the wall
    bed(drain, lerp(S(16), E(16), .3), E(16) + 3.0, -16, .6, 1.5)      # the water goes
    bed(F('amb_birds_cattle'), E(16) + 1.5, S(18) + 1, -26, 1.5, 1.0) # life comes back to the land
    bed(vill, S(18), S(20), -27, .8, .8)                               # streets, homes, markets
    bed(F('handcart_wheels_bridge'), S(18) + 1, S(19) + .5, -28, .8, .8)
    bed(picks, S(21) + .3, E(23), -20, .5, 1.0)                        # hills cut, marshes filled
    bed(harb, S(24), S(29), -26, .8, .8)                               # Colaba: boats
    bed(earth, S(28) - .2, S(28) + 3.2, -24, .3, .8)                   # the causeway
    bed(F('amb_village'), S(30), S(32) - .6, -30, .8, .8)
    bed(night, S(32) - 1.5, D, -21, 1.5, 2.0)                          # the seafront at night
    hit(boat, lerp(S(25), E(25), .5), -16)                             # the boat capsizes
    cues = [
        {'sfx': 'swoosh_slow', 'at': S(1) - .2, 'gain': .5},
        {'sfx': 'sub_knock', 'at': E(9) - .3, 'gain': .55},            # "There we go."
        {'sfx': 'boom_impact', 'at': CLOSE, 'gain': .75},              # the gap closes, 1784
        {'sfx': 'swoosh_slow', 'at': S(17) - .3, 'gain': .35},         # rising to see the land
        {'sfx': 'swoosh_slow', 'at': S(19), 'gain': .45},              # progress view
        {'sfx': 'swoosh_slow', 'at': S(29), 'gain': .45},
        {'sfx': 'sparkle_soft', 'at': S(32) + .1, 'gain': .55},        # streetlights switch on
        {'sfx': 'sub_knock', 'at': S(33), 'gain': .6},                 # "That's Marine Drive."
    ]
    json.dump({'start': 0, 'dur': D, 'cues': cues}, open(f'{WD}/cues_{L}.json', 'w'))
    vo = load(f'{WD}/voice_{L}.wav'); mu = load(MUSIC)
    for P in ('yt', 'ig'):
        v = np.zeros(N); v[:min(N, len(vo))] = vo[:N]
        cl = load(f'{REPO}/voice_lib/{L}/{CLOSING_LINE[(L, P)]}.mp3'); c0 = int(B['cl'] * SR); v[c0:c0 + len(cl)] += cl[:N - c0]
        mus = np.zeros(N); m = min(N, len(mu)); mus[:m] = mu[:m]
        # original score for the sea → wall → land sequence: A ends on its peak just before the wall closes, a beat of silence, B from the close
        a0 = CLOSE - 24.4; scA, scB = load(SCORE_A), load(SCORE_B)
        mus *= np.clip((S(11) - 1 - t) / 1.5, 0, 1) + np.clip((t - (CLOSE + 32)) / 2, 0, 1)
        ia = int(a0 * SR); na = int(24.0 * SR); ea = np.ones(na); ea[-int(.25 * SR):] = np.linspace(1, 0, int(.25 * SR))
        mus[ia:ia + na] += scA[:na] * ea * 2.2
        ib = int(CLOSE * SR); nb = min(len(scB), N - ib); mus[ib:ib + nb] += scB[:nb] * 2.2
        k = int(.25 * SR); env = np.convolve(np.abs(v), np.ones(k) / k, 'same')
        g = .2 - .12 * np.clip(env / .04, 0, 1)
        g *= np.clip(t / 1.5, 0, 1) * np.clip((D - t) / 2.0, 0, 1)
        dip = 1 - .8 * np.exp(-((t - (S(32) - .5)) / .45) ** 2)       # a breath of quiet before "Look familiar?"
        lift = 1 + .4 * np.clip((t - S(33)) / 1.2, 0, 1) * np.clip((B['cl'] - t) / 1.5, 0, 1)
        mus = mus * g * dip * lift
        sf.write(f'{WD}/voice_{L}_{P}.wav', np.clip(v[:int(D * SR)], -1, 1), SR)
        sf.write(f'{WD}/bed_{L}_{P}.wav', np.clip((v + amb + mus)[:int(D * SR)], -1, 1), SR)
    cld = {P: round(len(load(f'{REPO}/voice_lib/{L}/{CLOSING_LINE[(L, P)]}.mp3')) / SR, 3) for P in ('yt', 'ig')}
    json.dump({'cl': B['cl'], 'D': D, 'cldur': cld}, open(f'{WD}/plan_{L}.json', 'w'))
    print(L, 'D', D, 'cl', B['cl'], cld)

lerp = lambda a, b, k: a + (b - a) * k
for L in (sys.argv[2:] or ['en', 'te']): build(L)
