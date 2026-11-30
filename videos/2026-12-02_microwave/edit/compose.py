"""Fast hybrid picture: the film track with the rendered 3D windows cut in (ffmpeg only), then the engine is rendered
only where it adds something (the four Reveal Lens transitions and the closing chips) and spliced in frame-exact.
python3 compose.py <lang>  → work/full_<lang>.mp4 + work/full_<lang>_cues.json"""
import json, subprocess, sys, os
L = sys.argv[1]; W = '/home/claude/mw/work'; E = '/home/claude/why-channel-studio/pipeline/why_engine'; FPS = 30
b = json.loads(open(f'{E}/productions/microwave/media/beats.js').read().split('=', 1)[1].rstrip(';\n'))[L]
r30 = lambda x: round(x * FPS) / FPS
L2, w1e, w2s, l10 = r30(b['L2']), r30(b['carrying'] + 1.1), r30(b['wave12'] - .05), r30(b['L10'])
end = json.load(open(f'{W}/plan_{L}.json'))['end']
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-g', '30', '-an']
def cut(src, ss, dur, out):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.4f}', '-i', src, '-frames:v', str(round(dur * FPS)), *ENC, out], check=True)
film = f'{W}/film_full_{L}.mp4'; P = []
for i, (src, ss, a, z) in enumerate([(film, 0, 0, L2), (f'{W}/sci_{L}_a.mp4', 0, L2, w1e), (film, w1e, w1e, w2s), (f'{W}/sci_{L}_b.mp4', 0, w2s, l10), (film, l10, l10, end)]):
    p = f'{W}/cp{i}_{L}.mp4'; cut(src, ss, z - a, p); P.append(p)
open(f'{W}/cp_{L}.txt', 'w').write(''.join(f"file '{p}'\n" for p in P))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{W}/cp_{L}.txt', '-c', 'copy', f'{W}/base_{L}.mp4'], check=True)
# engine windows: lenses (0.5 s each) with margin, and the closing chips
wins = [(L2 - .1, L2 + .7), (w1e - .7, w1e + .1), (w2s - .1, w2s + .7), (l10 - .7, l10 + .1), (b['oven'] - .2, b['L10e'] + .7)]
segs = []
for k, (a, z) in enumerate(wins):
    a, z = r30(a), r30(z); out = f'{W}/eng{k}_{L}.mp4'
    env = dict(os.environ, RANGE=f'{a}:{z}')
    subprocess.run(['node', 'render/render.js', 'productions/microwave/full.html', 'full', L, out, '30', f'{W}/full_{L}_cues.json'], cwd=E, env=env, check=True, stdout=subprocess.DEVNULL)
    segs.append(f'{out}:{a}')
subprocess.run([sys.executable, f'{E}/render/splice.py', f'{W}/base_{L}.mp4', f'{W}/full_{L}.mp4', '--fps', '30', *segs], check=True)
print(L, 'composed', end)
