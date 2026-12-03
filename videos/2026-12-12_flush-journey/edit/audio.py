"""Audio for the Flush Journey films: voice track, music bed (EQ-carved, ducked), SFX cues, final loudness."""
import numpy as np, subprocess, soundfile as sf, os
SR = 48000
SFX = '/home/claude/flush_prod/sfx/'
MUSIC = '/home/claude/why-channel-studio/music/'

def load(p, ss=None, to=None):
    cmd = ['ffmpeg', '-v', 'error']
    if ss is not None: cmd += ['-ss', str(ss)]
    if to is not None: cmd += ['-to', str(to)]
    cmd += ['-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()

def place(buf, x, t, gain=1.0):
    s = int(round(t * SR))
    if s < 0: x = x[-s:]; s = 0
    e = min(len(buf), s + len(x))
    if e > s: buf[s:e] += x[:e - s] * gain

def looped(x, n, xf=0.5):
    """Loop x to n samples with crossfades."""
    k = int(xf * SR)
    if len(x) >= n: return x[:n].copy()
    out = np.zeros((n, 2), np.float32); pos = 0; first = True
    fade_in = np.linspace(0, 1, k)[:, None]; fade_out = fade_in[::-1]
    while pos < n:
        seg = x.copy()
        if not first: seg[:k] *= fade_in
        seg[-k:] *= fade_out
        e = min(n, pos + len(seg)); out[pos:e] += seg[:e - pos]
        pos += len(seg) - k; first = False
    return out

def voice_track(lines, total, extra=None):
    buf = np.zeros((int(total * SR), 2), np.float32)
    for v in lines.values():
        x = load(v['file'], v['clip_in'], v['clip_out'])
        f = int(.012 * SR); x[:f] *= np.linspace(0, 1, f)[:, None]; x[-f:] *= np.linspace(1, 0, f)[:, None]
        place(buf, x, v['start'])
    for (p, t) in (extra or []):
        place(buf, load(p), t)
    return buf

def env(x, win=.25):
    k = int(win * SR); e = np.convolve(np.abs(x).mean(1), np.ones(k) / k, 'same')
    return e

def sfx_track(cues, total):
    buf = np.zeros((int(total * SR), 2), np.float32)
    cache = {}
    for c in cues:
        nm = c['sfx']; p = SFX + nm + '.wav'
        if nm not in cache: cache[nm] = load(p)
        x = cache[nm]
        if c.get('ss'): x = x[int(c['ss'] * SR):]
        if c.get('dur'): x = looped(x, int(c['dur'] * SR))
        else: x = x.copy()
        fi, fo = int(c.get('fadeIn', .01) * SR), int(c.get('fadeOut', .05) * SR)
        fi = min(fi, len(x)); fo = min(fo, len(x))
        if fi > 0: x[:fi] *= np.linspace(0, 1, fi)[:, None]
        if fo > 0: x[-fo:] *= np.linspace(1, 0, fo)[:, None]
        if c.get('pan') is not None:
            pn = c['pan']; x[:, 0] *= min(1, 1 - pn); x[:, 1] *= min(1, 1 + pn)
        place(buf, x, c['at'] - c.get('hit', 0), c.get('gain', .5))
    return buf

def music_bed(track, total, start=0.0, gain=.22, fade_in=1.5):
    x = load(MUSIC + track, start, start + total + 1)
    tmp = '/tmp/_mus.wav'; sf.write(tmp, x, SR)
    out = subprocess.run(['ffmpeg', '-v', 'error', '-i', tmp, '-af', 'equalizer=f=2200:t=q:w=1.0:g=-5,highshelf=f=6000:g=-5,lowpass=f=10000',
                          '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(out, np.float32).reshape(-1, 2).copy()[:int(total * SR)]
    if len(x) < int(total * SR): x = np.pad(x, ((0, int(total * SR) - len(x)), (0, 0)))
    f = int(fade_in * SR); x[:f] *= np.linspace(0, 1, f)[:, None]
    return x * gain

def mix(voice, music, sfx, out, tail_fade=1.2, duck_music=.62, duck_sfx=.45):
    n = len(voice)
    e = env(voice); d = np.clip(e / .03, 0, 1)
    m = music[:n] * (1 - duck_music * d)[:, None]
    s = sfx[:n] * (1 - duck_sfx * d)[:, None]
    x = voice + m + s
    f = int(tail_fade * SR); x[-f:] *= np.linspace(1, 0, f)[:, None]
    tmp = out + '.tmp.wav'; sf.write(tmp, np.clip(x, -1, 1), SR)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), out], check=True)
    os.remove(tmp)
