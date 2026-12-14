"""Procedural sound for pop.c, driven by the same event table (events.json written by the renderer).
Layers: pan sizzle that swells with the heat, hull creaks that speed up before the burst, the pop
(sharp transient + body thump + resonant tock), a slowed steam whoosh, two landings, room tone.
All synthesised here (numpy/scipy), no samples. Output: sound.wav (48 kHz stereo)."""
import json, wave
import numpy as np
from scipy.signal import butter, sosfilt

E = json.load(open("events.json"))
SR = 48000
N = int(SR * E["duration"])
t = np.arange(N) / SR
rng = np.random.default_rng(12)
L = np.zeros(N); R = np.zeros(N)

def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], fs=SR, btype="bandpass", output="sos"), x)
def lp(x, f): return sosfilt(butter(2, f, fs=SR, btype="lowpass", output="sos"), x)
def hp(x, f): return sosfilt(butter(2, f, fs=SR, btype="highpass", output="sos"), x)
def ss(a, b, x): k = np.clip((x - a) / (b - a), 0, 1); return k * k * (3 - 2 * k)
def place(sig, at, gain=1.0, pan=0.0):
    i = int(at * SR); n = min(len(sig), N - i)
    if n <= 0: return
    L[i:i + n] += sig[:n] * gain * (1 - max(0, pan)); R[i:i + n] += sig[:n] * gain * (1 + min(0, pan))

# room tone
L += lp(rng.normal(size=N), 300) * 0.010; R += lp(rng.normal(size=N), 300) * 0.010
# sizzle: crackly filtered noise that swells with the heat, then fades after the pop
heat = 0.25 + 0.75 * ss(E["tremble"] - 1, E["pop"], t)
heat *= np.where(t > E["pop"], np.exp(-(t - E["pop"]) * 0.35), 1)
cr = (rng.random(N) < 0.004 * heat).astype(float) * rng.normal(size=N)
siz = hp(rng.normal(size=N), 3500) * 0.020 * heat + bp(cr, 2000, 9000) * 0.35
L += siz; R += np.roll(siz, 37)
# creaks: small dry ticks with a rising rate as pressure builds (density follows the tremble)
tk = E["tremble"]; times = []
while tk < E["pop"] - 0.05:
    p = (tk - E["tremble"]) / (E["pop"] - E["tremble"])
    times.append(tk); tk += 0.42 * (1 - p) ** 1.6 + 0.035 + 0.04 * rng.random()
for i, at in enumerate(times):
    n = int(0.025 * SR); x = np.arange(n) / SR
    s = np.sin(2 * np.pi * (1700 + 600 * rng.random()) * x) * np.exp(-x * 260) + bp(rng.normal(size=n), 2500, 7000) * np.exp(-x * 400) * 0.6
    place(s, at, 0.10 + 0.10 * (at - E["tremble"]) / (E["pop"] - E["tremble"]), pan=-0.1)
# the crack: a short tearing burst
n = int(0.12 * SR); x = np.arange(n) / SR
place(bp(rng.normal(size=n), 1500, 6000) * (1 - x / 0.12) ** 2 * (0.5 + 0.5 * np.sin(x * 900)), E["crack"], 0.18)
# the pop: transient + thump + tock (lands on the picture's burst frame)
n = int(0.6 * SR); x = np.arange(n) / SR
click = hp(rng.normal(size=n), 1200) * np.exp(-x * 140)
thump = np.sin(2 * np.pi * (140 * np.exp(-x * 9) + 55) * x) * np.exp(-x * 14)
tock = np.sin(2 * np.pi * 820 * x) * np.exp(-x * 40) * 0.5
place(click * 0.9 + thump * 0.8 + tock, E["pop"], 0.85)
# steam whoosh in slow motion after the burst
n = int(1.8 * SR); x = np.arange(n) / SR
wh = bp(rng.normal(size=n), 400, 3000) * np.sin(np.pi * np.clip(x / 1.8, 0, 1)) ** 2 * np.exp(-x * 0.8)
place(wh, E["pop"] + 0.02, 0.22, pan=0.2)
# landings: a soft thud and a lighter second bounce, with a tiny rattle
for at, g in [(E["land"], 0.55), (E["land2"], 0.25)]:
    n = int(0.35 * SR); x = np.arange(n) / SR
    s = np.sin(2 * np.pi * (180 * np.exp(-x * 20) + 70) * x) * np.exp(-x * 22) + bp(rng.normal(size=n), 800, 4000) * np.exp(-x * 60) * 0.4
    place(s, at, g, pan=0.15)
# master: gentle limiter, -1.5 dBFS ceiling, tail to silence
mix = np.stack([L, R], 1)
mix *= 0.5 / np.max(np.abs(mix))
mix = np.tanh(mix * 1.6) / np.tanh(1.6) * 0.84
mix[-int(0.15 * SR):] = 0
with wave.open("sound.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype("<i2").tobytes())
json.dump({"creaks": [round(x, 3) for x in times], **E}, open("sound_cues.json", "w"), indent=1)
print("sound.wav", len(times), "creaks")
