"""Full-length film track per language (1080×1920, 30 fps), on the narration timeline:
   0 → lens-in at L2: the opening edit (film_hi_<lang>.mp4, clip A); hidden under the 3D after that.
   around the lens-out after the turntable (W1 end): clip A from 3.0 s (the door swinging shut) for 'And the door?'.
   from L10 − 0.6: clip B (door opens, steaming bowl out, close-up), slowed to fill the ending and the closing line.
Writes work/film_full_<lang>.mp4 and prints the plan."""
import json, subprocess, sys
FPS = 30; W = '/home/claude/mw/work'
B = json.loads(open('/home/claude/why-channel-studio/pipeline/why_engine/productions/microwave/media/beats.js').read().split('=', 1)[1].rstrip(';\n'))
CLD = {'en': 2.85, 'te': 3.87}
r30 = lambda x: round(x * FPS) / FPS
def part(src, ss, dur, rate, out, pad=0):
    vf = f"setpts=(PTS-STARTPTS)/{rate},fps={FPS},scale=-2:1920:flags=lanczos,crop=1080:1920,format=yuv420p"
    if pad > 0: vf += f",tpad=stop_mode=clone:stop_duration={pad:.4f}"
    n = round((dur + pad) * FPS)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.4f}', '-i', src, '-vf', vf, '-frames:v', str(n), '-an', '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-g', '10', out], check=True)
    return n
for L in sys.argv[1:] or ['en', 'te']:
    b = B[L]; w1e = r30(b['carrying'] + 1.1); w2s = r30(b['wave12'] - .05); l10 = r30(b['L10'])
    cl = b['L10e'] + .3; end = r30(cl + CLD[L] + 1.0)
    s2 = w1e - .6; s4 = l10 - .6
    A, Bc = f'{W}/../raw/clipA.mp4', f'{W}/../raw/clipB.mp4'
    hi = f'{W}/film_hi_{L}.mp4'
    hid = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', hi], capture_output=True, text=True).stdout)
    p1 = round(s2 * FPS); parts = []
    n = part(hi, 0, min(hid, s2) - .05, 1, f'{W}/fp1_{L}.mp4', pad=max(0, s2 - min(hid, s2) + .05)); parts.append(f'{W}/fp1_{L}.mp4')
    d2 = s4 - s2; n = part(A, 3.0, min(d2, 11.0), 1, f'{W}/fp2_{L}.mp4', pad=max(0, d2 - 11.0)); parts.append(f'{W}/fp2_{L}.mp4')
    d4 = end - s4; rate = min(1.0, 15.0 / d4) if d4 > 15.0 else 1.0; rate = max(rate, .82)
    srcd = 15.04 / rate; n = part(Bc, 0, min(d4, srcd), rate, f'{W}/fp4_{L}.mp4', pad=max(0, d4 - srcd)); parts.append(f'{W}/fp4_{L}.mp4')
    open(f'{W}/fp_{L}.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{W}/fp_{L}.txt', '-c', 'copy', f'{W}/film_full_{L}.mp4'], check=True)
    dur = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{W}/film_full_{L}.mp4'], capture_output=True, text=True).stdout.strip()
    json.dump({'w1e': w1e, 'w2s': w2s, 'l10': l10, 'cl': cl, 'end': end, 's2': s2, 's4': s4, 'clipB_rate': rate}, open(f'{W}/plan_{L}.json', 'w'))
    print(L, 'film', dur, 'end', end, 'clipB rate', round(rate, 3), 's2', s2, 's4', s4)
