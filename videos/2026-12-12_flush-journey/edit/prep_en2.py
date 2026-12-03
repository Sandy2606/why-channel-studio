"""English v2 clips: reuse en01-en08/en18/en19, new e-lines; 1.08x atempo (pitch kept); trim measurement."""
import subprocess, json, numpy as np, soundfile as sf
V1 = '/home/claude/flush_prod/voice/en/'; V2 = '/home/claude/flush_prod/voice2/'
ORDER = [V1 + f'en{i:02d}.mp3' for i in range(1, 8)] + [V2 + 'en_pump.mp3', V1 + 'en08.mp3'] + [V2 + f'en_e{i:02d}.mp3' for i in range(1, 16)] + [V1 + 'en18.mp3', V1 + 'en19.mp3']
tr = {}
for i, src in enumerate(ORDER, 1):
    out = f'/home/claude/flush_prod/voice_en2/L{i:02d}.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', 'atempo=1.08', '-ar', '44100', '-ac', '2', out], check=True)
    x, sr = sf.read(out); m = np.abs(x).mean(1); k = int(.02 * sr)
    e = np.convolve(m, np.ones(k) / k, 'same'); thr = max(e.max() * .03, 1e-3); idx = np.where(e > thr)[0]
    tr[f'L{i:02d}'] = [round(idx[0] / sr, 3), round(idx[-1] / sr, 3), round(len(x) / sr, 3)]
json.dump(tr, open('/home/claude/flush_prod/voice_en2/trim.json', 'w'), indent=0)
json.dump(ORDER, open('/home/claude/flush_prod/voice_en2/order.json', 'w'), indent=0)
print(sum(b - a for a, b, n in tr.values()))
