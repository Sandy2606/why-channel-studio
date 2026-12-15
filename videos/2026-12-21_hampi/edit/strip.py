"""QC strip: every k-th frame of a rendered shot (all its chunks), small.  python3 strip.py <work_dir> <lang_shot> <k> <out.jpg>"""
import cv2, numpy as np, glob, sys
WD, name, k, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
fr = []
for f in sorted(glob.glob(f'{WD}/shots/{name}_[0-9]*.mp4')):
    cap = cv2.VideoCapture(f)
    while True:
        ok, x = cap.read()
        if not ok: break
        if len(fr) % k == 0 or True: fr.append(x)
sel = fr[::k][:12]
cv2.imwrite(out, np.concatenate([cv2.resize(x, (216, 384)) for x in sel], 1)); print(len(fr), 'frames')
