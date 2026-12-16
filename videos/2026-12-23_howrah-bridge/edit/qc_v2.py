"""Howrah correction pass QC (owner review Dec 16): before/after sheets and character tracking.
python3 qc_v2.py <work_dir>
- before = the Dec 16 previews (prev/WHY_Howrah_preview_*.mp4), after = the v2 excerpts (prev/WHY_Howrah_v2_*.mp4)
- tracking: every person in the station shots is logged per frame by the renderer (TRACK=1: id + screen position);
  the check fails if any id that is inside the frame is missing in the next frame, or jumps; crops of four long-visible
  characters are cut from the rendered frames as a strip."""
import json, os, subprocess, sys
import numpy as np, cv2
WD = sys.argv[1]; P = WD + '/prev'; Q = WD + '/qc/v2'; os.makedirs(Q, exist_ok=True)
BIN = '/home/claude/why-channel-studio/videos/2026-12-23_howrah-bridge/world/howrah'
beats = json.load(open(f'{WD}/beats.json'))

def grab(path, t, w=540):
    o = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', path, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
    img = np.frombuffer(o, np.uint8).reshape(1920, 1080, 3)
    return cv2.resize(img, (w, int(w * 1920 / 1080)), interpolation=cv2.INTER_AREA)

def label(img, text):
    img = img.copy(); cv2.rectangle(img, (0, 0), (img.shape[1], 44), (20, 19, 18), -1)
    cv2.putText(img, text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, .7, (230, 238, 244), 2, cv2.LINE_AA); return img

def sheet(name, rows):   # rows: [(title, [(img, caption), ...])]
    out = []
    for title, cells in rows:
        r = np.hstack([label(i, c) for i, c in cells])
        bar = np.full((56, r.shape[1], 3), (36, 178, 255), np.uint8)
        cv2.putText(bar, title, (12, 38), cv2.FONT_HERSHEY_SIMPLEX, .95, (20, 19, 18), 2, cv2.LINE_AA)
        out += [bar, r]
    wmax = max(x.shape[1] for x in out)
    out = [np.hstack([x, np.zeros((x.shape[0], wmax - x.shape[1], 3), np.uint8)]) for x in out]
    cv2.imwrite(f'{Q}/{name}.jpg', np.vstack(out), [cv2.IMWRITE_JPEG_QUALITY, 88]); print('wrote', name)

old_o_en, old_o_te, old_b = P + '/WHY_Howrah_preview_open_en.mp4', P + '/WHY_Howrah_preview_open_te.mp4', P + '/WHY_Howrah_preview_build_en.mp4'
new_o8, new_st_en, new_st_te, new_b = P + '/WHY_Howrah_v2_open8_en.mp4', P + '/WHY_Howrah_v2_station_en.mp4', P + '/WHY_Howrah_v2_station_te.mp4', P + '/WHY_Howrah_v2_build_en.mp4'
S = lambda L, b: beats[L]['S'][str(b)]
T4en, T4te = S('en', 3), S('te', 3)          # postcard starts; station excerpts begin 1 s before
st0en, st0te = T4en - 1, T4te - 1

# 1. crowd continuity: the reported window (EN 14.8-15.1 s) frame by frame, before and after; TE equivalent
ts = [14.70, 14.80, 14.90, 15.00, 15.10, 15.20]
sheet('1_crowd_continuity_EN', [('BEFORE (Dec 16 preview) EN 14.7-15.2 s: people pop out while in frame', [(grab(old_o_en, t, 300), f'{t:.2f}s') for t in ts]),
                               ('AFTER (v2) EN same times: persistent people, slower walk', [(grab(new_st_en, t - st0en, 300), f'{t:.2f}s') for t in ts])])
tt = [S('te', 4) + d for d in (1.0, 1.1, 1.2, 1.3, 1.4, 1.5)]
sheet('1b_crowd_continuity_TE', [('BEFORE TE', [(grab(old_o_te, t, 300), f'{t:.2f}s') for t in tt]),
                                ('AFTER TE', [(grab(new_st_te, t - st0te, 300), f'{t:.2f}s') for t in tt])])
# 2. bridge framing: opening
fo = [1.0, 2.2, 3.6, 5.6, 7.4]
sheet('2_bridge_framing_opening', [('BEFORE opening EN', [(grab(old_o_en, t, 300), f'{t:.1f}s') for t in fo]),
                                   ('AFTER opening EN', [(grab(new_o8, t, 300), f'{t:.1f}s') for t in fo])])
# 3. construction readability (film times from 43.45)
fb = [44.6, 47.2, 50.5, 52.6, 55.0, 57.0, 59.5, 62.3]
sheet('3_construction', [('BEFORE construction EN', [(grab(old_b, t - 43.45, 270), f'{t:.1f}s') for t in fb]),
                         ('AFTER construction EN', [(grab(new_b, t - 43.45, 270), f'{t:.1f}s') for t in fb])])
# 4. photo matching: photo->3D dissolve midpoints, postcard->3D dissolve midpoints
sheet('4_photo_matching', [('BEFORE: photo->3D (1.55 s) and postcard->3D (T4+1.6 s) dissolves', [(grab(old_o_en, 1.55, 360), 'photo dissolve'), (grab(old_o_en, T4en + 1.6, 360), 'postcard dissolve')]),
                           ('AFTER: same dissolves (matched cameras, shorter)', [(grab(new_o8, 1.42, 360), 'photo dissolve'), (grab(new_st_en, T4en + 1.57 - st0en, 360), 'postcard dissolve')])])

# 5. tracking: log the station shot's people per frame from the renderer, check, and crop four characters from the rendered excerpt
def track(L, D, n, t_shot0, video, v0):
    o = subprocess.run([BIN, 'plat', '270', '480', '0', str(n), '30', f'D={D:.4f}'], env=dict(os.environ, TRACK='1'), stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True).stderr
    fr = []
    for l in o.splitlines():
        x = l.split()
        if x[0] == 'F': fr.append({})
        elif x[0] == 'T': fr[-1][int(x[1])] = (float(x[2]) * 2, float(x[3]) * 2, float(x[4]))
    ins = lambda q: q[2] > .3 and 0 < q[0] < 1080 and 0 < q[1] < 1920
    pops = [(k, i) for k in range(len(fr) - 1) for i, q in fr[k].items() if ins(q) and i not in fr[k + 1]]
    jumps = [(k, i) for k in range(len(fr) - 1) for i, q in fr[k].items() if i in fr[k + 1] and ins(q) and abs(fr[k + 1][i][0] - q[0]) + abs(fr[k + 1][i][1] - q[1]) > 120]
    vis = {}
    for k, f in enumerate(fr):
        for i, q in f.items():
            if ins(q) and 3 < q[2] < 40 and 200 < q[0] < 880: vis.setdefault(i, []).append(k)
    pick = sorted(vis, key=lambda i: -len(vis[i]))[:4]
    rows = []
    for i in pick:
        ks = vis[i][::max(1, len(vis[i]) // 10)][:10]; cells = []
        for k in ks:
            img = grab(video, t_shot0 + k / 30 - v0, 1080); x, y, z = fr[k][i]
            r = int(np.clip(5200 / z, 70, 300)); x0, y0 = int(np.clip(x - r, 0, 1080 - 2 * r)), int(np.clip(y - 1.6 * r, 0, 1920 - 2 * r))
            c = cv2.resize(img[y0:y0 + 2 * r, x0:x0 + 2 * r], (180, 180)); cv2.circle(c, (int((x - x0) * 180 / (2 * r)), int((y - y0) * 180 / (2 * r))), 5, (36, 178, 255), -1)
            cells.append((c, f'f{k}'))
        rows.append((f'{L} station: person id {i}, visible {len(vis[i])} frames (dot = logged head position)', cells))
    sheet(f'5_tracking_{L}', rows)
    return dict(frames=len(fr), ids=len(set().union(*map(set, fr))), ids_per_frame=[min(map(len, fr)), max(map(len, fr))],
                disappear_while_in_frame=len(pops), jumps=len(jumps), tracked=pick)

res = {}
for L, video, v0 in (('en', new_st_en, st0en), ('te', new_st_te, st0te)):
    t5, end = S(L, 4), beats[L]['E']['4'] + .55; D = end - t5
    res[L] = track(L, D, int(round(D * 30)) + 2, t5, video, v0)
json.dump(res, open(f'{Q}/tracking.json', 'w'), indent=1); print(json.dumps(res))
