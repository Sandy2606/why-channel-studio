"""Full-Short bed per language and platform: voice (0.15 s lead) + closing line (voice library, at L10e + 0.3) + library music
(the_quiet_meridian from 20 s, ducked under the voice, fades out at the end) + clip B's own sound (door, room) under the ending.
Writes work/bedF_<lang>_<plat>.wav and work/voiceF_<lang>_<plat>.wav (voice-only, for SFX ducking)."""
import json, subprocess, numpy as np, soundfile as sf
SR = 48000; LEAD = .15
MUSIC = '/home/claude/why-channel-studio/music/the_quiet_meridian.mp3'
def load(p, extra=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', p] + (['-af', extra] if extra else []) + ['-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
for L in ('en', 'te'):
    P = json.load(open(f'work/plan_{L}.json')); n = int(P['end'] * SR)
    v = load(f'work/voice_{L}.wav'); mu = load(MUSIC); mu = mu[int(20 * SR):]
    if len(mu) < n: mu = np.concatenate([mu, mu[int(8 * SR):]])[:n]
    mu = mu[:n]
    rate = P['clipB_rate']; cb = load('raw/clipB.mp4', f'atempo={rate:.4f}' if rate < .999 else None) * .3
    for plat in ('yt', 'ig'):
        clv = load(f'/home/claude/bag/work/voice_cl_{L}_{plat}.wav')
        voice = np.zeros((n, 2), np.float32); a = int(LEAD * SR); m = min(len(v), n - a); voice[a:a + m] = v[:m]
        c0 = int(P['cl'] * SR); m = min(len(clv), n - c0); voice[c0:c0 + m] += clv[:m]
        k = int(.25 * SR); env = np.convolve(np.abs(voice).mean(1), np.ones(k) / k, 'same'); g = .2 - .13 * np.clip(env / .04, 0, 1)
        fade = np.ones(n); fi = int(.6 * SR); fo = int(1.5 * SR); fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo)
        bed = voice + mu * (g * fade)[:, None]
        s4 = int(P['s4'] * SR); m = min(len(cb), n - s4); amb = np.zeros((n, 2), np.float32); amb[s4:s4 + m] = cb[:m]
        ramp = np.clip((np.arange(n) - s4) / (.5 * SR), 0, 1); amb *= ramp[:, None]; bed += amb * fade[:, None]
        sf.write(f'work/bedF_{L}_{plat}.wav', np.clip(bed, -1, 1), SR); sf.write(f'work/voiceF_{L}_{plat}.wav', voice, SR)
        print(L, plat, round(n / SR, 2), 'closing at', round(P['cl'], 2), 'len', round(len(clv) / SR, 2))
