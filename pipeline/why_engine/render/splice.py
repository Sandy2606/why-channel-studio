"""Splice re-rendered sections into an existing silent render, frame-exact.
python3 render/splice.py base.mp4 out.mp4 --fps 30 seg1.mp4:START_S seg2.mp4:START_S ...
Each segment replaces the base frames from round(START_S*fps) for its own length (RANGE renders from render.js)."""
import subprocess, sys, argparse, os
ap = argparse.ArgumentParser(); ap.add_argument('base'); ap.add_argument('out'); ap.add_argument('segs', nargs='+'); ap.add_argument('--fps', type=int, default=30); a = ap.parse_args()
def nframes(f): return int(subprocess.check_output(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', f]).strip())
segs = sorted([(round(float(s.rsplit(':', 1)[1]) * a.fps), s.rsplit(':', 1)[0]) for s in a.segs]); N = nframes(a.base)
inputs = ['-i', a.base]; parts = []; cur = 0
for k, (st, f) in enumerate(segs):
    n = nframes(f); inputs += ['-i', f]
    if st > cur: parts.append(f'[0:v]trim=start_frame={cur}:end_frame={st},setpts=PTS-STARTPTS[p{len(parts)}]')
    parts.append(f'[{k + 1}:v]setpts=PTS-STARTPTS[p{len(parts)}]'); cur = st + n
if cur < N: parts.append(f'[0:v]trim=start_frame={cur},setpts=PTS-STARTPTS[p{len(parts)}]')
fc = ';'.join(parts) + ';' + ''.join(f'[p{i}]' for i in range(len(parts))) + f'concat=n={len(parts)}:v=1:a=0[v]'
tmp = a.out.replace('.mp4', '.part.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', fc, '-map', '[v]', '-r', str(a.fps), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp], check=True)
assert nframes(tmp) == N, 'frame count changed'; os.replace(tmp, a.out); print('spliced', a.out, N, 'frames')
