"""Real Mumbai footage over the rendered film (before finalize.py adds captions, CTA and logo).
python3 footage.py <lang> <film.mp4> <out.mp4> [--fps 30]
Shots (Pexels Licence: free commercial use, no attribution required; credits still listed in the post copy):
  OPEN  line 0  "This is Mumbai."           — Marine Drive from a balcony, looking south (vinay chuphal, pexels 5025258), cropped to 9:16
  MD    line 33 "That's Marine Drive!"      — the promenade and tetrapods curving to the skyline (Yash Kanbargi, pexels 28002581)
  END   line 37 "...a great city stands."   — dusk skyline across the sea, native vertical (Sphotoedit, pexels 20602695)
Each shot carries a small chip REAL FOOTAGE so it is never confused with the reconstruction."""
import json, subprocess, sys
REPO = '/home/claude/why-channel-studio'; FT = '/home/claude/mumbai/assets_in/footage'
L, FILM, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
FPS = 30
B = json.loads(open(f'{REPO}/pipeline/why_engine/productions/mumbai/media/beats.js').read().split('=', 1)[1].rstrip(';\n'))[L]
S = lambda k: B['S'][str(k)]; E = lambda k: B['E'][str(k)]
CHIP = {'en': 'REAL FOOTAGE · TODAY', 'te': 'నిజమైన దృశ్యం · ఇప్పుడు'}[L]
FONT = '/home/claude/cm_fonts/' + ('WhyTeluguBlack.ttf' if L == 'te' else 'ArchivoBlack-Regular.ttf')
# (name, file, source in-point, film start, film end, crop for 16:9 sources: x-centre fraction, fade in, fade out)
SHOTS = [
    ('open', 'A-alt-elevated-marine-drive_pexels-5025258-hd_1920_1080_30fps.mp4', 9.0, 0.0, S(1) - .05, .43, 0.0, .45),
    ('md', 'C-promenade_pexels-28002581_12286335_1920_1080_30fps.mp4', 0.6, S(33) + .25, min(E(33) + 1.1, S(34) - .1), .62, .25, .3),
    ('end', 'B-SUBSTITUTE-vertical-sunset_pexels-20602695-hd_1080_1920_25fps.mp4', 2.0, S(37) - .25, B['D'], None, .5, 0.0),
]
inputs = ['-i', FILM]; fc = []; last = '0:v'
for n, (name, f, src_in, a, b, cx, fi, fo) in enumerate(SHOTS, start=1):
    dur = b - a
    inputs += ['-ss', str(src_in), '-t', str(dur + .1), '-i', f'{FT}/{f}']
    if cx is None: geom = 'scale=1080:1920:flags=lanczos'
    else: geom = f"crop=ih*9/16:ih:(iw-ih*9/16)*{cx}:0,scale=1080:1920:flags=lanczos"
    chip = (f"drawbox=x=(iw-text_w)/2:y=0:w=0:h=0:t=0," if False else '') + \
           f"drawtext=fontfile={FONT}:text='{CHIP}':fontsize=34:fontcolor=0x0A0A0A:box=1:boxcolor=0xF4F1EA@0.92:boxborderw=14:x=(w-text_w)/2:y=300"
    fades = (f",fade=t=in:st=0:d={fi}:alpha=1" if fi > 0 else '') + (f",fade=t=out:st={dur - fo}:d={fo}:alpha=1" if fo > 0 else '')
    fc.append(f"[{n}:v]fps={FPS},tpad=stop_mode=clone:stop_duration=3,{geom},eq=saturation=1.05,{chip},format=yuva420p{fades},setpts=PTS-STARTPTS+{a}/TB[f{n}]")
    fc.append(f"[{last}][f{n}]overlay=eof_action=pass:enable='between(t,{a},{b})'[v{n}]"); last = f'v{n}'
cmd = ['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', ';'.join(fc), '-map', f'[{last}]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', str(FPS), OUT]
subprocess.run(cmd, check=True); print('wrote', OUT, [(s[0], round(s[3], 2), round(s[4], 2)) for s in SHOTS])
