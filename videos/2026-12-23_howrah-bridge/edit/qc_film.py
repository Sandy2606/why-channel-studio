"""Howrah full-film QC (both languages, four exports). python3 qc_film.py <work_dir>
Writes <work_dir>/qc/film/: contact sheets (one frame per shot, captions and chips burnt in = the mute test sheet),
tracking.json (persistent people: no one disappears while in frame, no jumps), tech.json (duration, size, fps, loudness,
true peak, frame-difference spikes vs planned cuts), glyphs.json (every chip/caption character exists in its font)."""
import json, os, subprocess, sys, re
import numpy as np, cv2
from fontTools.ttLib import TTFont
WD = sys.argv[1]; Q = WD + '/qc/film'; os.makedirs(Q, exist_ok=True)
REPO = '/home/claude/why-channel-studio'; BIN = REPO + '/videos/2026-12-23_howrah-bridge/world/howrah'; FONTS = REPO + '/pipeline/why_engine/engine/fonts'
EXP = {(L, p): f"{WD}/deliver/WHY_Howrah_{L.upper()}_{'YouTube' if p == 'yt' else 'Instagram'}.mp4" for L in ('en', 'te') for p in ('yt', 'ig')}
def grab(path, t, w=270):
    o = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', path, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
    img = np.frombuffer(o, np.uint8).reshape(1920, 1080, 3); return cv2.resize(img, (w, int(w * 16 / 9)), interpolation=cv2.INTER_AREA)
res = {'tech': {}, 'tracking': {}, 'glyphs': {}}
for L in ('en', 'te'):
    plan = json.load(open(f'{WD}/final/plan_{L}.json')); sh = plan['shots']
    # --- contact sheet: middle of every shot (= mute test: does each picture + chip carry the story without sound?)
    for p in ('yt', 'ig'):
        cells = []
        for s in sh:
            t = (s['t0'] + s['t1']) / 2; im = grab(EXP[(L, p)], t); cv2.putText(im, f"{s['name']} {t:.1f}", (6, 20), cv2.FONT_HERSHEY_SIMPLEX, .5, (36, 178, 255), 2); cells.append(im)
        for extra in (plan['P']['CL'] + 2.5, plan['P']['END'] - .5): im = grab(EXP[(L, p)], extra); cv2.putText(im, f"close {extra:.1f}", (6, 20), cv2.FONT_HERSHEY_SIMPLEX, .5, (36, 178, 255), 2); cells.append(im)
        while len(cells) % 7: cells.append(np.zeros_like(cells[0]))
        rows = [np.hstack(cells[i:i + 7]) for i in range(0, len(cells), 7)]; cv2.imwrite(f'{Q}/sheet_{L}_{p}.jpg', np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85])
    # --- tracking: every shot with people, logged per frame by the renderer
    for s in sh:
        if s['name'] not in ('p1900', 'plat', 'fl6', 'sh7', 'gp8', 'cb23', 'dk24', 'dr17'): continue
        args = [BIN, s['name'], '270', '480', '0', str(s['frames']), '30', f"D={s['D']:.4f}"] + [f'{k}={v:.4f}' for k, v in s['args'].items()]
        o = subprocess.run(args, env=dict(os.environ, TRACK='1'), stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True).stderr
        fr = []
        for l in o.splitlines():
            x = l.split()
            if x[0] == 'F': fr.append({})
            elif x[0] == 'T' and fr: fr[-1][int(x[1])] = (float(x[2]), float(x[3]), float(x[4]))
        ins = lambda q: q[2] > .3 and 0 < q[0] < 540 and 0 < q[1] < 960
        pops = [(k, i) for k in range(len(fr) - 1) for i, q in fr[k].items() if ins(q) and i not in fr[k + 1]]
        jumps = [(k, i) for k in range(len(fr) - 1) for i, q in fr[k].items() if i in fr[k + 1] and ins(q) and q[2] > 2 and abs(fr[k + 1][i][0] - q[0]) + abs(fr[k + 1][i][1] - q[1]) > 60]
        near = min([q[2] for f in fr for q in f.values() if ins(q)] or [99])
        res['tracking'][f"{L}_{s['name']}"] = dict(frames=len(fr), people=len(set().union(*map(set, fr))) if fr else 0, in_frame_max=max([sum(ins(q) for q in f.values()) for f in fr] or [0]),
                                                  disappear_while_in_frame=len(pops), jumps=len(jumps), closest_m=round(near, 2))
    # --- glyphs: every character of the chips and captions exists in the font that draws it
    ass = open(f'{WD}/final/chips_{L}.ass', encoding='utf-8').read()
    caps = json.load(open(f'{WD}/final/caps_{L}.json'))
    fonts = {'Archivo Black': 'ArchivoBlack-Regular.ttf', 'Space Mono': 'SpaceMono-Bold.ttf', 'WhyTelugu Black': 'WhyTeluguBlack.ttf'}
    cm = {k: TTFont(f'{FONTS}/{v}').getBestCmap() for k, v in fonts.items()}
    style_font = {m.group(1): m.group(2) for m in re.finditer(r'Style: (\w+),([^,]+),', ass)}
    miss = set()
    for m in re.finditer(r'Dialogue: [^,]*,[^,]*,[^,]*,(\w+),,0,0,0,,(.*)', ass):
        txt = re.sub(r'\{[^}]*\}', '', m.group(2)); f = style_font[m.group(1)]
        miss |= {(f, c) for c in txt if ord(c) not in cm[f] and c not in ' \u200c\u200d'}
    capf = 'Archivo Black' if L == 'en' else 'WhyTelugu Black'
    miss |= {(capf, c) for w in caps for c in w['w'] if ord(c) not in cm[capf] and c not in '\u200c\u200d'}
    res['glyphs'][L] = sorted(f'{f}: {c} U+{ord(c):04X}' for f, c in miss)
# --- technical: duration, size, loudness, true peak, frame-difference spikes (cuts) vs the plan
for (L, p), f in EXP.items():
    pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', f], capture_output=True, text=True).stdout)
    v = [s for s in pr['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in pr['streams'] if s['codec_type'] == 'audio'][0]
    lo = subprocess.run(['ffmpeg', '-nostats', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', lo)[-1]); TP = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', lo)[-1])
    plan = json.load(open(f'{WD}/final/plan_{L}.json')); cuts = sorted({round(s['t0'], 2) for s in plan['shots']})
    # frame differences on a 96x170 proxy
    o = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', 'scale=96:170', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
    fr = np.frombuffer(o, np.uint8).reshape(-1, 170, 96).astype(np.int16); d = np.abs(np.diff(fr, axis=0)).mean((1, 2))
    thr = max(18, np.percentile(d, 99.5)); spikes = [round((i + 1) / 30, 2) for i in np.where(d > thr)[0]]
    unplanned = [t for t in spikes if min(abs(t - c) for c in cuts) > .3 and not (plan['P']['CL'] - .5 < t)]
    res['tech'][f'{L}_{p}'] = dict(file=os.path.basename(f), size_mb=round(os.path.getsize(f) / 1e6, 1), duration=round(float(pr['format']['duration']), 2),
                                   w=v['width'], h=v['height'], fps=v['r_frame_rate'], vcodec=v['codec_name'], acodec=a['codec_name'], sr=a['sample_rate'],
                                   lufs=I, true_peak=TP, spikes=spikes, spikes_off_cut=unplanned)
json.dump(res, open(f'{Q}/qc.json', 'w'), indent=1, ensure_ascii=False); print(json.dumps(res, indent=1, ensure_ascii=False)[:6000])
