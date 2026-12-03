"""Render the Telugu (HYD) film picture for a time range: python3 render_te.py t0 t1 out.mp4"""
import sys, subprocess, numpy as np
sys.path.insert(0, '/home/claude/flush_prod/hyd')
from plan_te import plan
import engine as E
import scenes_open as so
try:
    import scenes_mid as sm
except ImportError:
    sm = None

L, CL, P = plan()

def scene_at(t):
    order = ['S1', 'S2', 'S3', 'S4'] + (sm.ORDER if sm else [])
    table = {'S1': so.s1_frame, 'S2': so.s2_frame, 'S3': so.s3_frame, 'S4': so.s4_frame}
    if sm: table.update(sm.TABLE)
    for k in order:
        if k in P and P[k]['start'] <= t < P[k]['end']: return table[k], P[k]
    k = order[-1] if order[-1] in P else 'S4'
    return table[k], P[k]

def main():
    t0, t1, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-',
                            '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    n0, n1 = int(round(t0 * 30)), int(round(t1 * 30))
    for n in range(n0, n1):
        t = n / 30
        fn, T = scene_at(t)
        fr = E.finish(fn(t, T), seed=n)
        enc.stdin.write(E.to_u8(fr).tobytes())
    enc.stdin.close(); enc.wait()
    print('rendered', out, n1 - n0, 'frames')

if __name__ == '__main__':
    main()
