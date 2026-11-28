"""WHY? engine — audio mix for a production window.
python3 render/mix.py <cues.json> <voice_music.wav> <out.wav> [--sfx sfx_dir]
  cues.json comes from render.js: {start, dur, cues:[{sfx, at, gain, dur, fadeIn, fadeOut, align}]}
  voice_music.wav: the episode's voice + ducked music bed on the voice timeline (t=0 = voice timeline 0).
  Cue times are on the voice timeline; align:'hit' places the catalog hit_at on `at`.
  SFX are ducked ~5 dB under narration, then the whole mix is loudness-normalised to -14 LUFS (FMT rules)."""
import json, subprocess, sys, os, numpy as np, soundfile as sf
SR = 48000
def load(p):
    o = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(o, np.float32).reshape(-1, 2).copy()
def main():
    cues_p, bed_p, out = sys.argv[1:4]
    sfx_dir = sys.argv[sys.argv.index('--sfx') + 1] if '--sfx' in sys.argv else os.path.join(os.path.dirname(__file__), '../../../sfx')
    voice_p = sys.argv[sys.argv.index('--voice') + 1] if '--voice' in sys.argv else None
    info = json.load(open(cues_p)); cat = json.load(open(os.path.join(sfx_dir, 'catalog.json')))
    t0, dur = info['start'], info['dur']; n = int(round(dur * SR))
    bed = load(bed_p); a = int(t0 * SR); bedw = np.zeros((n, 2), np.float32); seg = bed[a:a + n]; bedw[:len(seg)] = seg
    # narration envelope (for ducking SFX): from a voice-only file if given, else from the bed
    env_src = bedw if not voice_p else (lambda v: np.pad(v[a:a + n], ((0, max(0, n - len(v[a:a + n]))), (0, 0))))(load(voice_p))
    k = int(.2 * SR); env = np.convolve(np.abs(env_src).mean(1), np.ones(k) / k, 'same'); duck = 1 - .45 * np.clip(env / .05, 0, 1)
    sfx = np.zeros((n, 2), np.float32)
    for c in info['cues']:
        e = cat.get(c['sfx']);
        if not e: print('missing sfx', c['sfx']); continue
        x = load(os.path.join(sfx_dir, e['file']))
        start = c['at'] - (e.get('hit_at', 0) if c.get('align') == 'hit' else 0)
        if c.get('dur'):  # loop / trim to dur
            m = int(c['dur'] * SR); reps = int(np.ceil(m / len(x))) + 1; x = np.concatenate([x] * reps)[:m]
        fi, fo = int(c.get('fadeIn', .01) * SR), int(c.get('fadeOut', .05) * SR)
        if fi > 0: x[:fi] *= np.linspace(0, 1, min(fi, len(x)))[:, None][:len(x[:fi])]
        if fo > 0: x[-fo:] *= np.linspace(1, 0, min(fo, len(x)))[:, None]
        s = int(round((start - t0) * SR)); x = x * c.get('gain', .5)
        if s < 0: x = x[-s:]; s = 0
        e2 = min(n, s + len(x));
        if e2 > s: sfx[s:e2] += x[:e2 - s]
    mix = bedw + sfx * duck[:, None]
    fo = int(.25 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
    tmp = out + '.tmp.wav'; sf.write(tmp, np.clip(mix, -1, 1), SR)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), out], check=True); os.remove(tmp)
    print(out, round(dur, 2), 's')
if __name__ == '__main__': main()
