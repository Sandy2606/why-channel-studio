"""Hampi Short · sound for the full film, one language per run (voice + ambience/SFX + score), per platform.
python3 audio.py <work_dir> en|te
Writes final/bed_<L>_<plat>.wav, final/voice_<L>_<plat>.wav, final/cues_<L>.json (empty: all sound is in the bed),
final/caps_<L>.json. Sound callbacks: the 1520 bazaar, the ox carts, and the festival drums + chariot ropes that return at the end."""
import json, subprocess, sys
import numpy as np
REPO = '/home/claude/why-channel-studio'; S = REPO + '/sfx/'
WD, L = sys.argv[1], sys.argv[2]; SR = 48000
P = json.load(open(f'{WD}/plan_{L}.json')); SH = {s['name']: s for s in P['shots']}
END = P['END']; n = int(END * SR); CL = P['CL']
def load(p):
    o = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(o, np.float32).reshape(-1, 2).copy()
CACHE = {}
def snd(name):
    if name not in CACHE: CACHE[name] = load(name if name.startswith('/') else S + name)
    return CACHE[name]
amb = np.zeros((n, 2), np.float32); mus = np.zeros((n, 2), np.float32)
def place(buf, name, t0, db=0, t1=None, fin=.02, fout=.08, offset=0, loop=False):
    x = snd(name); a = int(t0 * SR)
    if t1 is not None:
        m = int((t1 - t0) * SR)
        if loop and len(x) - int(offset * SR) < m: x = np.concatenate([x] * (m // len(x) + 2))
        x = x[int(offset * SR):int(offset * SR) + m]
    else: x = x[int(offset * SR):]
    x = x[:max(0, n - a)].copy()
    if len(x) == 0: return
    r = np.ones(len(x), np.float32); fi, fo = int(fin * SR), int(fout * SR)
    if fi: r[:fi] = np.linspace(0, 1, fi)[:len(r)]
    if fo and len(x) > fo: r[-fo:] *= np.linspace(1, 0, fo)
    buf[a:a + len(x)] += x * (10 ** (db / 20) * r)[:, None]
sh = lambda k: (SH[k]['t0'], SH[k]['t1'])
# --- 1520 and today
a, b = sh('s1'); place(amb, 'amb/bazaar.mp3', 0, -15, b, 0, .01, loop=True); place(amb, 'amb/hampi_gems_tray_a.mp3', 0, -15, b, 0, .2)
place(amb, 'sparkle_soft.wav', P['DIAM'] - .2 if P['DIAM'] < b else .9, -20)
a, b = sh('bazaar'); place(amb, 'wind_ambience.wav', a, -17, b + .3, .01, .3, offset=8)
place(amb, 'bell_ring.wav', P['Q'] + .35, -27, None, .05, .8)
place(amb, 'woosh_tunnel.wav', P['BACK'] - .15, -14, None, .02, .2)
a, b = sh('s4'); L4 = SH['s4']['args']['L']
place(amb, 'wind_ambience.wav', a, -19, a + L4 + .8, .2, 1.5, offset=20)
place(amb, 'amb/bazaar.mp3', a + L4 * .45, -16, b, 2.5, .2, offset=3, loop=True)
place(amb, 'amb/hampi_ox_carts_a.mp3', a + L4 * .7, -19, b, 1.5, .3, loop=True)
a, b = sh('gems'); place(amb, 'amb/bazaar.mp3', a, -17, b, .05, .1, offset=12, loop=True); place(amb, 'amb/hampi_gems_tray_b.mp3', a, -13, b, .05, .2)
a, b = sh('oxen'); place(amb, 'amb/hampi_ox_carts_b.mp3', a, -13, b, .05, .3, loop=True); place(amb, 'amb/bazaar.mp3', a, -20, b, .05, .3, offset=20, loop=True)
# --- festival (the drums that return at the end)
a, b = sh('fest'); place(amb, 'amb_drums.mp3', a, -13, b + .6, .05, .6, loop=True); place(amb, 'amb_crowd.mp3', a, -17, b + .6, .05, .6, loop=True)
place(amb, 'amb/hampi_chariot_ropes_a.mp3', a, -14, b, .05, .5)
a, b = sh('rise'); place(amb, 'wind_ambience.wav', a, -18, b, .8, .5, offset=30); place(amb, 'sub_knock.wav', P['ATT'], -14)
# --- the alliance and the battle
a, b = sh('map1')
for k in range(5): place(amb, 'sub_knock.wav', a + .8 + k * max(1.2, (SH['map1']['args']['join'] - 1) / 5), -18)
place(amb, 'riser.wav', a + SH['map1']['args']['join'] - 1.6, -17)
a, b = sh('map2'); place(amb, 'amb/battle.mp3', a + 1.0, -22, b + .3, 1.5, .4); place(amb, 'impact_big.wav', P['TAL'] - .1, -18)
a, b = sh('news'); place(amb, 'amb_crowd.mp3', a, -19, b, .05, .3, loop=True); place(amb, 'amb/horses.mp3', a, -15, a + 2.6, .05, .8)
place(amb, 'boom_distant.wav', P['BROKE'], -12, None, .02, 1.5)
# --- flight, stranded, sack, emptiness
a, b = sh('night'); place(amb, 'amb/hampi_elephants_night_a.mp3', a, -12, b, .1, .5, loop=True); place(amb, 'amb_fire.mp3', a, -24, b, .1, .5, loop=True)
a, b = sh('dawn'); place(amb, 'amb/birds_cattle.mp3', a, -26, b, .4, .4, offset=10); place(amb, 'wind_ambience.wav', a, -24, b, .4, .4, offset=40)
a, b = sh('sack'); dur = b - a
place(amb, 'amb_fire.mp3', a, -18, b - .7, .2, .05, loop=True)
place(amb, 'amb/hampi_stone_collapse_a.mp3', a + dur * .25, -14, b - .7, .05, .05)
place(amb, 'amb/hampi_stone_collapse_b.mp3', a + dur * .55, -14, b - .7, .05, .05)
a, b = sh('empty'); place(amb, 'wind_ambience.wav', a, -19, b, .6, .4, offset=5)
place(amb, 'amb/hampi_grass_bigcat_a.mp3', P['TIG'] - 1.2, -12, b, .3, .6)
a, b = sh('payoff'); place(amb, 'wind_ambience.wav', a, -20, b, .4, .4, offset=50); place(amb, 'impact_big.wav', a + .1, -22)
a, b = sh('map3'); place(amb, 'sub_knock.wav', a + 2.2, -18); place(amb, 'sub_knock.wav', a + 3.9, -18)
# --- today: the festival returns
a = SH['p_gopuram']['t0']; place(amb, 'bell_ring.wav', a + .2, -24)
a = SH['p_chariot']['t0']; place(amb, 'amb_drums.mp3', a - .3, -14, END, .4, 1.5, loop=True); place(amb, 'amb_crowd.mp3', a - .3, -18, END, .4, 1.5, loop=True)
place(amb, 'amb/hampi_chariot_ropes_b.mp3', a, -16, END, .3, 1.5)
# --- score: A wonder (question -> festival), B tension (rise -> stranded), silence through the sack and the empty city, C from the payoff
place(mus, REPO + '/music/where_the_river_bends.mp3', P['Q'] - .2, -21, SH['rise']['t0'] + .5, 1.8, 1.0)
place(mus, REPO + '/music/beneath_the_heavy_swell.m4a', SH['rise']['t0'], -21, SH['sack']['t0'] + .2, 1.5, 1.2)
place(mus, REPO + '/music/where_the_river_bends.mp3', SH['payoff']['t0'] + .3, -22, END, 2.5, 1.5, offset=40)
# --- voice + closing line
voice = load(f'{WD}/voice_{L}.wav'); vo = np.zeros((n, 2), np.float32); vo[:min(n, len(voice))] = voice[:n]
CLOSE = {('en', 'yt'): 'f4f5713943b7', ('en', 'ig'): '0af613292892', ('te', 'yt'): 'f8ba48f18ee6', ('te', 'ig'): '1b82e8e9fc8b'}
cldur = {}
for plat in ('yt', 'ig'):
    cl = load(f'{REPO}/voice_lib/{L}/{CLOSE[(L, plat)]}.mp3'); cldur[plat] = round(len(cl) / SR, 2)
    v2 = vo.copy(); a = int(CL * SR); m = min(len(cl), n - a); v2[a:a + m] += cl[:m] * .9
    env = np.convolve(np.abs(v2[:, 0]), np.ones(int(.15 * SR)) / int(.15 * SR), 'same'); duck = 1 - .5 * np.clip(env / .05, 0, 1)
    bed = v2 + amb * (1 - .3 * np.clip(env / .05, 0, 1))[:, None] + mus * duck[:, None]
    for nm, arr in ((f'bed_{L}_{plat}', bed), (f'voice_{L}_{plat}', v2)):
        tmp = f'{WD}/final/{nm}.f32'; open(tmp, 'wb').write(np.clip(arr, -1, 1).astype(np.float32).tobytes())
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', tmp, f'{WD}/final/{nm}.wav'], check=True)
json.dump({'start': 0, 'dur': END, 'cues': []}, open(f'{WD}/final/cues_{L}.json', 'w'))
# --- captions: what is said, with numbers as digits
W_ = json.load(open(f'{WD}/timeline_words_{L}.json'))
NUM = {('Five', 'hundred'): '500', ('Fifteen', 'twenty.'): '1520.', ('fifteen', 'sixty-five,'): '1565,', ('five', 'hundred', 'and', 'fifty'): '550',
       ('పదిహేను', 'వందల', 'ఇరవై.'): '1520.', ('పదిహేను', 'వందల', 'అరవై', 'ఐదు'): '1565', ('ఐదు', 'వందల', 'యాభై'): '550'}
caps, i = [], 0
while i < len(W_):
    hit = None
    for k, v in NUM.items():
        if tuple(x['w'] for x in W_[i:i + len(k)]) == k: hit = (k, v)
    if hit: caps.append({'w': hit[1], 's': W_[i]['s'], 'e': W_[i + len(hit[0]) - 1]['e'], 'g': W_[i]['g']}); i += len(hit[0]); continue
    caps.append({k: W_[i][k] for k in ('w', 's', 'e', 'g')}); i += 1
json.dump(caps, open(f'{WD}/final/caps_{L}.json', 'w'), ensure_ascii=False)
json.dump({'cl': CL, 'cldur': cldur}, open(f'{WD}/final/close_{L}.json', 'w'))
print('audio', L, END, cldur)
