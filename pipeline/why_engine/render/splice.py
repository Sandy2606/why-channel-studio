"""Splice re-rendered sections into an existing silent render, frame-exact.
python3 render/splice.py base.mp4 out.mp4 --fps 30 seg1.mp4:START_S seg2.mp4:START_S ...
Each segment replaces the base frames from round(START_S*fps) for its own length (RANGE renders from render.js).
Streams piece by piece (each base stretch is cut to its own file, then all pieces are joined with the
concat demuxer), so memory stays flat however many segments there are."""
import subprocess, argparse, os, tempfile
ap = argparse.ArgumentParser(); ap.add_argument('base'); ap.add_argument('out'); ap.add_argument('segs', nargs='+'); ap.add_argument('--fps', type=int, default=30); a = ap.parse_args()
def nframes(f): return int(subprocess.check_output(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', f]).strip())
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(a.fps), '-an']
segs = sorted([(round(float(s.rsplit(':', 1)[1]) * a.fps), s.rsplit(':', 1)[0]) for s in a.segs]); N = nframes(a.base)
tmpd = tempfile.mkdtemp(prefix='splice_'); pieces = []; cur = 0
def cut(f0, f1):
    p = f'{tmpd}/b{len(pieces):02d}.mp4'
    g0 = max(0, f0 - 2 * a.fps); ss = max(0.0, g0 / a.fps - 0.0005)   # accurate seek to frame g0, then exact select
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.4f}', '-i', a.base, '-vf', f'select=between(n\\,{f0 - g0}\\,{f1 - 1 - g0}),setpts=N/{a.fps}/TB', '-frames:v', str(f1 - f0), *ENC, p], check=True)
    pieces.append(p)
def recode(f):
    p = f'{tmpd}/s{len(pieces):02d}.mp4'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, *ENC, p], check=True); pieces.append(p)
for st, f in segs:
    if st > cur: cut(cur, st)
    recode(f); cur = st + nframes(f)
if cur < N: cut(cur, N)
lst = f'{tmpd}/list.txt'; open(lst, 'w').write(''.join(f"file '{p}'\n" for p in pieces))
tmp = a.out.replace('.mp4', '.part.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', tmp], check=True)
n = nframes(tmp); assert n == N, f'frame count changed {n} != {N}'
os.replace(tmp, a.out); [os.remove(p) for p in pieces]; os.remove(lst); os.rmdir(tmpd); print('spliced', a.out, N, 'frames')
