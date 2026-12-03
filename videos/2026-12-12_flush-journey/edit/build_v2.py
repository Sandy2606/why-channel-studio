"""Revised films: python3 build_v2.py te|en audio|picture|final|all"""
import sys, json, subprocess, os
sys.path.insert(0, '/home/claude/flush_prod/hyd')
import audio as A, soundfile as sf
lang, what = sys.argv[1], sys.argv[2]
VL = '/home/claude/why-channel-studio/voice_lib/'
if lang == 'te':
    from plan_te2 import plan; W = '/home/claude/flush_prod/work_te2/'; LAST = 'release'; NAME = 'WHY_Flush_TE_v2'
    CLOSE = {'yt': (VL + 'te/f8ba48f18ee6.mp3', 3.87), 'ig': (VL + 'te/1b82e8e9fc8b.mp3', 3.63)}
else:
    from plan_en2 import plan; W = '/home/claude/flush_prod/work_en2/'; LAST = 'sky'; NAME = 'WHY_Flush_EN_NYC_v2'
    CLOSE = {'yt': (VL + 'en/f4f5713943b7.mp3', 2.85), 'ig': (VL + 'en/0af613292892.mp3', 2.77)}
os.makedirs(W, exist_ok=True)
L, CL, P = plan(); TOTAL = P[LAST]['end']

def c(sfx, at, **k): d = dict(sfx=sfx, at=at); d.update(k); return d
def span(sfx, a, b, g, **k): return c(sfx, a, dur=max(.2, b - a), fadeIn=k.pop('fi', .3), fadeOut=k.pop('fo', .4), gain=g, **k)

def cues_te():
    S = P; out = [c('mouse_click', .28, gain=.7), c('flush_rush', .36, dur=3.0, fadeIn=.04, fadeOut=1.6, gain=.5),
        span('pipe_flow', 2.4, S['bath']['end'], .16, fi=1.0),
        span('pipe_flow', S['stack']['start'], S['stack']['end'], .22, fi=.2),
        c('woosh_air', S['stack']['end'] - .5, hit=.71, gain=.18),
        span('wind_ambience', S['road']['start'], S['road']['end'], .12, ss=7, fi=.1, fo=.2),
        span('sewer_rush', S['sewer']['start'], S['sewer']['end'], .40, fi=.2),
        span('jet', S['sewer']['lat1'], S['sewer']['end'], .22, pan=-.4, fi=.2, fo=.5),
        span('jet', S['sewer']['lat2'], S['sewer']['end'], .22, pan=.4, ss=2, fi=.2, fo=.5),
        c('woosh_deep', S['map']['start'] - .2, gain=.18),
        c('pin_push', S['map']['pin'], hit=.27, gain=.5), c('sub_knock', S['plant']['cap'], gain=.42),
        span('flush_rush', S['plant']['start'], S['screen']['end'], .26, ss=2, fi=.3),
        span('machine_hum', S['plant']['start'], S['grit']['end'], .10, fi=.4),
        span('conveyor_belt_loop', S['screen']['rake'] - .1, S['screen']['rake'] + 3.3, .30, fi=.2, fo=.5),
        c('metal_transform', S['screen']['rake'] + 2.9, gain=.20),
        span('harbour_waves', S['grit']['start'], S['grit']['end'], .22),
        span('sewer_rush', S['murk']['start'], S['murk']['end'], .28, ss=1),
        span('water_bubbles', S['sbr']['fill'], S['sbr']['air'] + .3, .18, ss=3),
        span('water_bubbles', S['sbr']['air'], S['sbr']['stop'] + .6, .40, fo=.8),
        span('machine_hum', S['sbr']['air'], S['sbr']['stop'], .26, fo=.35),
        c('metal_transform', S['sbr']['stop'] - .05, gain=.30),
        span('birds_cattle', S['sbr']['stop'] + .8, S['draw']['end'], .07, ss=10, fi=1.0),
        span('pipe_flow', S['draw']['start'] + .5, S['draw']['end'], .14),
        c('mouse_click', S['chlor']['start'] + 1.3, gain=.35), span('water_bubbles', S['chlor']['start'] + 1.3, S['chlor']['end'], .14, ss=1),
        span('flush_rush', S['release']['start'], S['release']['nala0'] + .5, .38, ss=1, fi=.2, fo=1.0),
        span('harbour_waves', S['release']['start'], TOTAL, .20, ss=5, fi=1.0, fo=2.0),
        span('jet', S['release']['nala0'], S['release']['wide0'], .15, fi=.5, fo=.8),
        span('birds_cattle', S['release']['wide0'], TOTAL, .13, ss=30, fi=1.5, fo=2.0)]
    return out

def cues_en():
    S = P; out = [c('mouse_click', .28, gain=.7), c('flush_rush', .36, dur=3.0, fadeIn=.04, fadeOut=1.6, gain=.5),
        span('pipe_flow', 2.4, S['N1']['end'], .16, fi=1.0),
        span('pipe_flow', S['N2']['start'], S['N2']['end'], .22, fi=.2),
        c('woosh_deep', S['N3']['start'] - .2, gain=.18),
        span('sewer_rush', S['N3']['start'], S['N3']['cross0'], .10, fi=.8),
        span('machine_hum', S['N3']['pump'], S['N3']['cross0'] + .5, .12),
        c('pin_push', S['N3']['pin'], hit=.27, gain=.5),
        span('flush_rush', S['screen']['start'], S['screen']['end'], .28, ss=2),
        span('machine_hum', S['screen']['start'], S['grit']['end'], .10, fi=.4),
        span('conveyor_belt_loop', S['screen']['rake'] - .1, S['screen']['rake'] + 3.3, .30, fi=.2, fo=.5),
        c('metal_transform', S['screen']['rake'] + 2.9, gain=.20),
        span('harbour_waves', S['grit']['start'], S['grit']['end'], .22),
        span('sewer_rush', S['murk']['start'], S['murk']['end'], .28, ss=1),
        span('water_bubbles', S['aer']['start'], S['aer']['end'] + .3, .40, fo=.6),
        span('machine_hum', S['aer']['start'], S['aer']['end'], .24),
        span('harbour_waves', S['settle']['start'], S['settle']['end'], .16, ss=3),
        span('pipe_flow', S['settle']['ret'], S['settle']['end'], .14),
        span('machine_hum', S['dig']['start'], S['dig']['end'], .14),
        span('water_bubbles', S['dig']['diag'], S['dig']['end'], .22, ss=2),
        span('pipe_flow', S['dig']['gas'], S['dig']['end'], .12),
        c('mouse_click', S['chlor']['dose'], gain=.35), span('water_bubbles', S['chlor']['dose'], S['chlor']['end'], .14, ss=1),
        c('mouse_click', S['chlor']['dose2'], gain=.3),
        span('harbour_waves', S['outlet']['start'], S['outlet']['end'], .26, ss=5),
        span('wind_ambience', S['cso']['start'], S['cso']['end'], .10, ss=3),
        span('sewer_rush', S['cso']['rain'], S['cso']['end'], .30, fi=1.0),
        span('flush_rush', S['cso']['spill'], S['cso']['end'], .22, fi=.4),
        span('harbour_waves', S['sky']['start'], TOTAL, .22, ss=8, fi=.6, fo=2.0)]
    return out

def captions():
    out = []
    for i in sorted(L):
        txt = L[i]['text'].replace('‌', '')
        if lang == 'en' and i == 23: txt = txt.replace('this system', 'the system')   # audio says "the system"
        ws = txt.split(); s, e = L[i]['start'], L[i]['end']
        lens = [max(2, len(w)) for w in ws]; tot = sum(lens); t = s + .02
        for w, l in zip(ws, lens):
            d = (e - s - .06) * l / tot
            out.append({'w': w, 's': round(t, 3), 'e': round(t + d, 3), 'g': i}); t += d
    return out

def zones():
    if lang == 'te':
        return [[0, P['bath']['end'], 300], [P['sewer']['start'], P['sewer']['end'], 560], [P['sbr']['start'], P['sbr']['end'], 560]]
    return [[0, P['N1']['end'], 300], [P['aer']['start'], P['aer']['end'], 560]]

def build_audio():
    cu = cues_te() if lang == 'te' else cues_en()
    for plat, (cp, cd) in CLOSE.items():
        v = A.voice_track(L, TOTAL, extra=[(cp, CL)]); sf.write(W + f'voice_{plat}.wav', v, A.SR)
        m = A.music_bed('where_the_river_bends.mp3', TOTAL, start=0.0, gain=.22)
        x = A.sfx_track(cu, TOTAL)
        A.mix(v, m, x, W + f'bed_{plat}.wav', tail_fade=1.4)
    json.dump(captions(), open(W + 'caps.json', 'w'), ensure_ascii=False)
    json.dump(zones(), open(W + 'zones.json', 'w'))
    json.dump({'start': 0, 'dur': TOTAL, 'cues': []}, open(W + 'cues.json', 'w'))
    print('audio ok', TOTAL)

def build_picture():
    te = TOTAL; mid = round(te / 2 * 30) / 30
    ps = [subprocess.Popen([sys.executable, '/home/claude/flush_prod/hyd/render_v2.py', lang, str(a), str(b), W + f'pic_{k}.mp4'])
          for k, (a, b) in enumerate([(0, mid), (mid, te)])]
    for p in ps: p.wait()
    open(W + 'list.txt', 'w').write(f"file '{W}pic_0.mp4'\nfile '{W}pic_1.mp4'\n")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', W + 'list.txt', '-c', 'copy', W + 'picture.mp4'], check=True)
    print('picture ok', te)

def build_final(out_dir='/home/claude/flush_prod/final'):
    for plat in ('yt', 'ig'):
        subprocess.run([sys.executable, '/home/claude/flush_prod/tools/finalize_fj.py', '--video', W + 'picture.mp4', '--cues', W + 'cues.json',
                        '--bed', W + f'bed_{plat}.wav', '--voice', W + f'voice_{plat}.wav', '--caps', W + 'caps.json', '--lang', lang, '--plat', plat,
                        '--cl', str(CL), '--cldur', str(CLOSE[plat][1]), '--zones', W + 'zones.json', '--out', f'{out_dir}/{NAME}_{plat.upper()}.mp4'], check=True)

if what in ('audio', 'all'): build_audio()
if what in ('picture', 'all'): build_picture()
if what in ('final', 'all'): build_final()
