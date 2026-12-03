"""python3 render_v2.py te|en t0 t1 out.mp4"""
import sys, subprocess
sys.path.insert(0, '/home/claude/flush_prod/hyd')
import engine as E
lang = sys.argv[1]
if lang == 'te':
    from plan_te2 import plan; import scenes_v2 as V
else:
    from plan_en2 import plan; import scenes_en2 as V
L, CL, P = plan()
def scene_at(t):
    for k in V.ORDER:
        if P[k]['start'] <= t < P[k]['end']: return V.TABLE[k], P[k]
    k = V.ORDER[-1]; return V.TABLE[k], P[k]
t0, t1, out = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-',
                        '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
for n in range(int(round(t0 * 30)), int(round(t1 * 30))):
    t = n / 30; fn, T = scene_at(t)
    enc.stdin.write(E.to_u8(E.finish(fn(t, T), seed=n)).tobytes())
enc.stdin.close(); enc.wait(); print('rendered', out)
