"""NYC (English) assembly of the scenes with available assets (lines 1-16): audio + picture + review export (no CTA yet)."""
import sys, json, subprocess, os
sys.path.insert(0, '/home/claude/flush_prod/hyd')
from plan_en import plan
import audio as A, soundfile as sf
W = '/home/claude/flush_prod/work_en/'; os.makedirs(W, exist_ok=True)
L, CL, P = plan(); TOTAL = P['N9']['end']
TEXT = [l.strip() for l in open('/home/claude/review_v3/scripts/EN.txt') if l.strip() and not l.startswith('[')]
def cues():
    S = P
    return [dict(sfx='mouse_click', at=.33, gain=.6),
            dict(sfx='flush_rush', at=.42, dur=3.0, fadeIn=.04, fadeOut=1.8, gain=.5),
            dict(sfx='water_bubbles', at=1.6, dur=2.2, fadeIn=.2, fadeOut=1.0, gain=.26),
            dict(sfx='pipe_flow', at=2.6, dur=S['N1']['end'] - 2.6, fadeIn=1.2, fadeOut=.4, gain=.15),
            dict(sfx='woosh_air', at=S['N1']['end'], hit=.71, gain=.30),
            dict(sfx='pipe_flow', at=S['N2']['start'], dur=S['N2']['end'] - S['N2']['start'], fadeIn=.2, fadeOut=.4, gain=.22),
            dict(sfx='woosh_deep', at=S['N2']['end'] - .3, gain=.26),
            dict(sfx='pin_push', at=S['N3']['pin'], hit=.27, gain=.5),
            dict(sfx='sub_knock', at=S['N3']['net0'] + .3, gain=.4),
            dict(sfx='woosh_air', at=S['N4']['start'] + .1, hit=.71, gain=.22),
            dict(sfx='flush_rush', at=S['N4']['start'], ss=2, dur=S['N4']['grit'] - S['N4']['start'] + .3, fadeIn=.4, fadeOut=.4, gain=.30),
            dict(sfx='machine_hum', at=S['N4']['start'], dur=S['N4']['grit'] - S['N4']['start'] + .3, fadeIn=.4, fadeOut=.4, gain=.10),
            dict(sfx='harbour_waves', at=S['N4']['grit'], dur=S['N4']['murk'] - S['N4']['grit'] + .3, fadeIn=.3, fadeOut=.3, gain=.25),
            dict(sfx='sewer_rush', at=S['N4']['murk'], ss=1, dur=S['N4']['end'] - S['N4']['murk'], fadeIn=.3, fadeOut=.6, gain=.30),
            dict(sfx='water_bubbles', at=S['N5']['start'], ss=1, dur=S['N5']['end'] - S['N5']['start'], fadeIn=.8, fadeOut=1.0, gain=.10),
            dict(sfx='water_bubbles', at=S['N6']['start'], dur=S['N6']['end'] - S['N6']['start'], fadeIn=.4, fadeOut=.6, gain=.40),
            dict(sfx='machine_hum', at=S['N6']['start'], dur=S['N6']['end'] - S['N6']['start'], fadeIn=.4, fadeOut=.6, gain=.26),
            dict(sfx='harbour_waves', at=S['N9']['start'], dur=TOTAL - S['N9']['start'], fadeIn=.8, fadeOut=1.0, gain=.18)]
def captions():
    out = []
    for i, txt in enumerate(TEXT[:16], 1):
        ws = txt.split(); s, e = L[i]['start'], L[i]['end']
        lens = [max(2, len(w)) for w in ws]; tot = sum(lens); t = s + .02
        for w, l in zip(ws, lens):
            d = (e - s - .06) * l / tot; out.append({'w': w, 's': round(t, 3), 'e': round(t + d, 3), 'g': i}); t += d
    return out
if __name__ == '__main__':
    what = sys.argv[1]
    if what in ('audio', 'all'):
        Ls = {i: L[i] for i in range(1, 17)}
        v = A.voice_track(Ls, TOTAL); sf.write(W + 'voice.wav', v, A.SR)
        A.mix(v, A.music_bed('beneath_the_rising_current.mp3', TOTAL, gain=.22), A.sfx_track(cues(), TOTAL), W + 'bed.wav', tail_fade=1.0)
        json.dump(captions(), open(W + 'caps.json', 'w'))
        json.dump([[0, P['N1']['end'], 300], [P['N6']['start'], P['N6']['end'], 560]], open(W + 'zones.json', 'w'))
        json.dump({'start': 0, 'dur': TOTAL, 'cues': []}, open(W + 'cues.json', 'w'))
    if what in ('picture', 'all'):
        mid = round(TOTAL / 2 * 30) / 30
        ps = [subprocess.Popen([sys.executable, '/home/claude/flush_prod/hyd/render_en.py', str(a), str(b), W + f'pic_{k}.mp4']) for k, (a, b) in enumerate([(0, mid), (mid, TOTAL)])]
        for p in ps: p.wait()
        open(W + 'list.txt', 'w').write(f"file '{W}pic_0.mp4'\nfile '{W}pic_1.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', W + 'list.txt', '-c', 'copy', W + 'picture.mp4'], check=True)
    if what in ('final', 'all'):
        os.makedirs('/home/claude/flush_prod/final', exist_ok=True)
        subprocess.run([sys.executable, '/home/claude/flush_prod/tools/finalize_fj.py', '--video', W + 'picture.mp4', '--cues', W + 'cues.json', '--bed', W + 'bed.wav',
                        '--voice', W + 'voice.wav', '--caps', W + 'caps.json', '--lang', 'en', '--plat', 'yt', '--cl', str(TOTAL + 5), '--cldur', '2.85',
                        '--zones', W + 'zones.json', '--nocta', '--out', '/home/claude/flush_prod/final/WHY_Flush_EN_NYC_assembly_lines1-16.mp4'], check=True)
