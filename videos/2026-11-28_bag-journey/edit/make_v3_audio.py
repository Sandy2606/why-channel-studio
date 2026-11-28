"""V3 hybrid sound: one continuous mix across the visual transitions.
bed  = approved voice + closing line + ducked music (unchanged) + the film's own ambience, which dips
       (never cuts) under the engine reveals with 0.4 s ramps centred on each Reveal Lens.
cues = V1 sound events inside film windows + V2 engine cues inside engine windows + a soft air woosh
       on each lens. finalize.py then adds the CTA sounds, mixes, ducks and loudness-normalises."""
import json, subprocess, sys, numpy as np, soundfile as sf
SR = 44100
WIN = {'en': [(4.0, 8.5), (25.35, 32.34), (51.85, 58.14), (63.6, 67.17)],
       'te': [(4.5, 9.75), (29.5, 37.38), (60.0, 66.84), (73.2, 77.26)]}
def load(p):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()
for lang in ('en', 'te'):
    W = WIN[lang]; inside = lambda t, m=0: any(a + m <= t < b - m for a, b in W)
    amb = load(f'/home/claude/bag/work/bodyOV_{lang}.mp4') * 0.42
    t = np.arange(len(amb)) / SR; env = np.ones(len(amb), np.float32)
    for a, b in W:
        env = np.minimum(env, np.interp(t, [a + .05, a + .45, b - .45, b - .05], [1, .18, .18, 1], left=1, right=1).astype(np.float32))
    amb *= env[:, None]
    for plat in ('yt', 'ig'):
        bed = load(f'/home/claude/bag2/mix_{lang}_{plat}.wav'); n = max(len(bed), len(amb))
        out = np.zeros((n, 2), np.float32); out[:len(bed)] += bed; out[:len(amb)] += amb
        sf.write(f'/home/claude/v3/bed_{lang}_{plat}.wav', np.clip(out, -1, 1), SR)
    v2 = json.load(open(f'/home/claude/final/full_{lang}_cues.json'))['cues']; v1 = json.load(open(f'/home/claude/bag/work/ov_events_{lang}.json'))
    cues = []
    for c in v2:
        hit = [w for w in W if w[0] <= c['at'] < w[1]]
        if hit:
            c = dict(c)
            if 'dur' in c: c['dur'] = round(min(c['dur'], hit[0][1] - c['at'] + .3), 3); c.setdefault('fadeOut', .3)
            cues.append(c)
    for nm, at, g in v1:
        if not inside(at, -0.0): cues.append({'sfx': nm, 'at': at, 'gain': g})
    for a, b in W:
        cues.append({'sfx': 'woosh_air', 'at': a + .25, 'gain': .3, 'align': 'hit'})
        cues.append({'sfx': 'woosh_air', 'at': b - .25, 'gain': .22, 'align': 'hit'})
    cues.sort(key=lambda c: c['at'])
    json.dump({'start': 0, 'dur': {'en': 100.19, 'te': 118.48}[lang], 'cues': cues}, open(f'/home/claude/v3/cues_{lang}.json', 'w'), indent=1)
    print(lang, len(cues), 'cues')
