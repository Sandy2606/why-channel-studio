"""Render the English (NYC) picture for a time range: python3 render_en.py t0 t1 out.mp4"""
import sys, subprocess
sys.path.insert(0, '/home/claude/flush_prod/hyd')
from plan_en import plan
import engine as E, scenes_nyc as sn
L, CL, P = plan()
def scene_at(t):
    for k in sn.ORDER:
        if P[k]['start'] <= t < P[k]['end']: return sn.TABLE[k], P[k]
    return sn.TABLE['N9'], P['N9']
t0, t1, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-',
                        '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
for n in range(int(round(t0 * 30)), int(round(t1 * 30))):
    t = n / 30; fn, T = scene_at(t)
    enc.stdin.write(E.to_u8(E.finish(fn(t, T), seed=n)).tobytes())
enc.stdin.close(); enc.wait(); print('rendered', out)
