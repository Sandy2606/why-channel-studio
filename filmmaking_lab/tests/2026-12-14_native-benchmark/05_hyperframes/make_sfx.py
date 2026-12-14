"""Original synthesized sound effects for the UPI sample (numpy only). Writes assets/sfx/*.wav. CC0 (our own)."""
import numpy as np, wave, os
sr = 48000; os.makedirs('assets/sfx', exist_ok=True)
def save(name, x):
    x = np.clip(x, -1, 1); s = (x * 32767 * 0.9).astype('<i2'); st = np.stack([s, s], 1)
    with wave.open(f'assets/sfx/{name}.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(st.tobytes())
t = lambda d: np.arange(int(sr * d)) / sr
rng = np.random.default_rng(4)
d = t(.06); save('tap', (np.sin(2 * np.pi * 1800 * d) * .5 + rng.normal(size=d.size) * .25) * np.exp(-d * 90))
d = t(.9); n = rng.normal(size=d.size); f = np.convolve(n, np.ones(8) / 8, 'same'); save('scan', f * np.sin(np.pi * d / .9) ** 2 * .5 + .08 * np.sin(2 * np.pi * (600 + 900 * d / .9) * d) * np.sin(np.pi * d / .9))
d = t(.08); save('lock', (np.sin(2 * np.pi * 2600 * d) + .6 * np.sin(2 * np.pi * 3900 * d)) * np.exp(-d * 70) * .5)
d = t(.45); n = rng.normal(size=d.size); env = np.sin(np.pi * np.clip(d / .45, 0, 1)) ** 3; k = np.cumsum(n); k = k - np.convolve(k, np.ones(60) / 60, 'same'); save('hop', k / np.abs(k).max() * env * .45)
for nm, f0, f1 in [('debit', 900, 620), ('credit', 620, 1100)]:
    d = t(.22); fr = np.linspace(f0, f1, d.size); ph = 2 * np.pi * np.cumsum(fr) / sr; save(nm, np.sin(ph) * np.exp(-d * 14) * .6)
d = t(1.1); c = np.zeros_like(d)
for st, fq in [(0, 880), (.12, 1320.0)]:
    m = d >= st; dd = d[m] - st; c[m] += (np.sin(2 * np.pi * fq * dd) + .3 * np.sin(2 * np.pi * fq * 2 * dd)) * np.exp(-dd * 4.5) * .45
save('success', c)
