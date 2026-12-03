"""Build the Telugu (HYD) film: audio bed, captions, picture, then YT/IG finals via finalize_fj.
python3 build_te.py audio|picture|final|all [t_end]"""
import sys, json, subprocess, os
sys.path.insert(0, '/home/claude/flush_prod/hyd')
from plan_te import plan
import audio as A
import soundfile as sf

W = '/home/claude/flush_prod/work_te/'; os.makedirs(W, exist_ok=True)
L, CL, P = plan()
TOTAL = P['S11']['end']
CLOSE = {'yt': ('/home/claude/why-channel-studio/voice_lib/te/f8ba48f18ee6.mp3', 3.87), 'ig': ('/home/claude/why-channel-studio/voice_lib/te/1b82e8e9fc8b.mp3', 3.63)}
TEXT = [l.strip() for l in open('/home/claude/review_v3/scripts/TE.txt', encoding='utf-8') if l.strip() and not l.startswith('[')]

def cues():
    S = P
    c = [dict(sfx='mouse_click', at=.33, gain=.7),
         dict(sfx='flush_rush', at=.42, dur=3.0, fadeIn=.04, fadeOut=1.8, gain=.5),
         dict(sfx='water_bubbles', at=1.6, dur=2.2, fadeIn=.2, fadeOut=1.0, gain=.28),
         dict(sfx='pipe_flow', at=2.6, dur=S['S1']['end'] - 2.6, fadeIn=1.2, fadeOut=.4, gain=.16),
         dict(sfx='woosh_air', at=S['S1']['end'], hit=.71, gain=.30),
         dict(sfx='pipe_flow', at=S['S2']['start'], dur=S['S2']['end'] - S['S2']['start'], fadeIn=.2, fadeOut=.3, gain=.22),
         dict(sfx='woosh_deep', at=S['S2']['end'] - .3, gain=.20),
         dict(sfx='wind_ambience', at=S['S3']['start'], ss=7, dur=S['S3']['end'] - S['S3']['start'], fadeIn=.2, fadeOut=.3, gain=.12),
         dict(sfx='woosh_deep', at=S['S3']['end'] - .3, gain=.24),
         dict(sfx='sewer_rush', at=S['S4']['start'], dur=S['S4']['end'] - S['S4']['start'], fadeIn=.3, fadeOut=.5, gain=.40),
         dict(sfx='jet', at=S['S4']['lat1'], dur=S['S4']['end'] - S['S4']['lat1'], fadeIn=.2, fadeOut=.8, gain=.22, pan=-.4),
         dict(sfx='jet', at=S['S4']['lat2'], ss=2, dur=S['S4']['end'] - S['S4']['lat2'], fadeIn=.2, fadeOut=.8, gain=.22, pan=.4),
         dict(sfx='woosh_deep', at=S['S4']['push0'] - .2, gain=.30),
         dict(sfx='pin_push', at=S['S5']['start'] + 1.0, hit=.27, gain=.5),
         dict(sfx='sub_knock', at=S['S5']['cap'], gain=.45),
         dict(sfx='woosh_air', at=S['S6']['start'] + .1, hit=.71, gain=.22),
         dict(sfx='flush_rush', at=S['S6']['start'], ss=2, dur=S['S6']['grit'] - S['S6']['start'] + .3, fadeIn=.4, fadeOut=.4, gain=.30),
         dict(sfx='machine_hum', at=S['S6']['start'], dur=S['S6']['grit'] - S['S6']['start'] + .3, fadeIn=.4, fadeOut=.4, gain=.10),
         dict(sfx='harbour_waves', at=S['S6']['grit'], dur=S['S6']['murk'] - S['S6']['grit'] + .3, fadeIn=.3, fadeOut=.3, gain=.25),
         dict(sfx='sewer_rush', at=S['S6']['murk'], ss=1, dur=S['S6']['end'] - S['S6']['murk'], fadeIn=.3, fadeOut=.6, gain=.30),
         dict(sfx='water_bubbles', at=S['S7']['start'], ss=1, dur=S['S7']['end'] - S['S7']['start'], fadeIn=.8, fadeOut=1.0, gain=.10),
         dict(sfx='water_bubbles', at=S['S8']['start'], dur=S['S8']['stop'] - S['S8']['start'] + .8, fadeIn=.4, fadeOut=.9, gain=.42),
         dict(sfx='machine_hum', at=S['S8']['start'], dur=S['S8']['stop'] - S['S8']['start'], fadeIn=.4, fadeOut=.35, gain=.28),
         dict(sfx='metal_transform', at=S['S8']['stop'] - .05, gain=.33),
         dict(sfx='birds_cattle', at=S['S8']['stop'] + .9, ss=10, dur=S['S8']['end'] - S['S8']['stop'] - .9, fadeIn=1.0, fadeOut=.5, gain=.08),
         dict(sfx='flush_rush', at=S['S11']['start'], ss=1, dur=S['S11']['nala0'] - S['S11']['start'] + .5, fadeIn=.2, fadeOut=1.0, gain=.40),
         dict(sfx='harbour_waves', at=S['S11']['start'], ss=5, dur=TOTAL - S['S11']['start'], fadeIn=1.0, fadeOut=2.0, gain=.20),
         dict(sfx='jet', at=S['S11']['nala0'], dur=S['S11']['wide0'] - S['S11']['nala0'], fadeIn=.5, fadeOut=.8, gain=.15),
         dict(sfx='birds_cattle', at=S['S11']['wide0'], ss=30, dur=TOTAL - S['S11']['wide0'], fadeIn=1.5, fadeOut=2.0, gain=.13)]
    return c

def captions():
    out = []
    for i, txt in enumerate(TEXT, 1):
        ws = txt.split(); s, e = L[i]['start'], L[i]['end']
        lens = [max(2, len(w)) for w in ws]; tot = sum(lens); t = s + .02
        for w, l in zip(ws, lens):
            d = (e - s - .06) * l / tot
            out.append({'w': w, 's': round(t, 3), 'e': round(t + d, 3), 'g': i}); t += d
    return out

def build_audio():
    for plat, (cp, cd) in CLOSE.items():
        v = A.voice_track(L, TOTAL, extra=[(cp, CL)])
        sf.write(W + f'voice_{plat}.wav', v, A.SR)
        m = A.music_bed('where_the_river_bends.mp3', TOTAL, start=0.0, gain=.22)
        x = A.sfx_track(cues(), TOTAL)
        A.mix(v, m, x, W + f'bed_{plat}.wav', tail_fade=1.4)
    json.dump(captions(), open(W + 'caps.json', 'w'), ensure_ascii=False)
    zones = [[0, P['S1']['end'], 300], [P['S4']['start'], P['S4']['end'], 560], [P['S8']['start'], P['S8']['end'], 560]]
    json.dump(zones, open(W + 'zones.json', 'w'))
    json.dump({'start': 0, 'dur': TOTAL, 'cues': []}, open(W + 'cues.json', 'w'))
    print('audio ok', TOTAL)

def build_picture(t_end=None):
    te = t_end or TOTAL; mid = round(te / 2 * 30) / 30
    ps = [subprocess.Popen([sys.executable, '/home/claude/flush_prod/hyd/render_te.py', str(a), str(b), W + f'pic_{k}.mp4']) for k, (a, b) in enumerate([(0, mid), (mid, te)])]
    for p in ps: p.wait()
    open(W + 'list.txt', 'w').write(f"file '{W}pic_0.mp4'\nfile '{W}pic_1.mp4'\n")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', W + 'list.txt', '-c', 'copy', W + 'picture.mp4'], check=True)
    print('picture ok', te)

def build_final(out_dir, t_end=None, plats=('yt', 'ig'), name='WHY_Flush_TE'):
    os.makedirs(out_dir, exist_ok=True)
    for plat in plats:
        cd = CLOSE[plat][1]
        args = [sys.executable, '/home/claude/flush_prod/tools/finalize_fj.py', '--video', W + 'picture.mp4', '--cues', W + 'cues.json',
                '--bed', W + f'bed_{plat}.wav', '--voice', W + f'voice_{plat}.wav', '--caps', W + 'caps.json', '--lang', 'te', '--plat', plat,
                '--cl', str(CL), '--cldur', str(cd), '--zones', W + 'zones.json', '--out', f'{out_dir}/{name}_{plat.upper()}.mp4']
        if t_end and t_end < CL: args.append('--nocta')
        subprocess.run(args, check=True)

if __name__ == '__main__':
    what = sys.argv[1]; te = float(sys.argv[2]) if len(sys.argv) > 2 else None
    if what in ('audio', 'all'): build_audio()
    if what in ('picture', 'all'): build_picture(te)
    if what in ('final', 'all'): build_final('/home/claude/flush_prod/final', te)
