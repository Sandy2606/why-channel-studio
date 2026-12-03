"""WHY? engine — finish a rendered engine video into a platform export.
python3 render/finalize.py --video V.mp4 --cues C.json --bed bed.wav --voice voice_lead.wav --caps capF.json
        --lang en|te --plat yt|ig --cl 96.57 --cldur 2.62 --out OUT.mp4 [--fonts DIR]
Adds, on top of the silent engine picture:
  * WHY? burnt-in captions (same ASS style as every WHY? video: 82 px EN / 88 px TE, amber word, closing line at y 1560)
  * the WHY? CTA card (pipeline/style_v2/cta_card.py) + "GOT A WHY? COMMENT IT" + profile logo over the final moving scene
  * the mix: voice + ducked music bed + engine SFX cues + CTA click/pop events, normalised to −14 LUFS
Writes OUT.part.mp4 and renames when ffmpeg succeeds."""
import argparse, json, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import cairo
REPO = '/home/claude/why-channel-studio'
sys.path.insert(0, REPO + '/pipeline/style_v2'); sys.path.insert(0, REPO + '/pipeline/why_engine/render')
import cta_card
W, H, FPS, LEAD = 1080, 1920, 30, 0.15
CLOSING = {'en': {'yt': 'Curious how things work? Subscribe to WHY?', 'ig': 'Curious how things work? Follow WHY?'},
           'te': {'yt': 'ఇలాంటివి ఇంకా తెలుసుకోవాలంటే, WHY?ని సబ్‌స్క్రైబ్ చేయండి.', 'ig': 'ఇలాంటివి ఇంకా తెలుసుకోవాలంటే, WHY?ని ఫాలో అవ్వండి.'}}
COMMENT = 'GOT A WHY? COMMENT IT'

ZONES = []  # [(t0, t1, y)] caption y overrides (scene-specific placement, LAY-02)
def capy(s, cl):
    if s >= cl: return 1560
    for a, b, y in ZONES:
        if a <= s < b: return y
    return 1446

def write_ass(path, cap, lang, plat, cl, cldur):
    CREAMA, AMBERA = '&H00EAF1F4', '&H0024B2FF'
    fontn, size = ('Archivo Black', 82) if lang == 'en' else ('WhyTelugu Black', 88)
    ts = lambda x: f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
    hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{fontn},{size},{CREAMA},{CREAMA},&H00000000,&H96000000,0,0,0,0,100,100,0,0,1,6,3,5,50,50,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    words = [dict(w) for w in cap]; n0 = len(words)
    closing = CLOSING[lang][plat].split(); Lw = [len(w) for w in closing]; tsum = sum(Lw); t = cl + .05; dur = cldur - .1; g = max(w['g'] for w in words) + 1
    for w, l in zip(closing, Lw): d_ = dur * l / tsum; words.append({'w': w, 's': t, 'e': t + d_, 'g': g}); t += d_
    chunks, cur = [], []
    for i, w in enumerate(words):
        cur.append(i); last = i == len(words) - 1 or words[i + 1]['g'] != w['g']
        nxt = len(' '.join(words[j]['w'] for j in cur)) + (len(words[i + 1]['w']) + 1 if not last else 0)
        if len(cur) >= 3 or last or (re.search(r'[.,?…!]$', w['w']) and len(cur) >= 2) or nxt > (26 if lang == 'te' else 30): chunks.append(cur); cur = []
    S = lambda i: words[i]['s'] + (LEAD if i < n0 else 0)
    ev = []
    for ci, c in enumerate(chunks):
        for k, i in enumerate(c):
            s = S(i)
            if k + 1 < len(c): e = S(c[k + 1])
            else:
                e = words[i]['e'] + .15 + (LEAD if i < n0 else 0)
                if ci + 1 < len(chunks): e = min(e, S(chunks[ci + 1][0]))
            txt = ' '.join(('{\\c' + AMBERA + '}' + words[j]['w'] + '{\\c' + CREAMA + '}') if j == i else words[j]['w'] for j in c)
            ev.append(f"Dialogue: 0,{ts(s)},{ts(max(e, s + .05))},Cap,,0,0,0,,{{\\pos(540,{capy(s, cl)})}}{txt}")
    open(path, 'w', encoding='utf-8').write(hdr + '\n'.join(ev) + '\n')

def main():
    ap = argparse.ArgumentParser()
    for k in ['video', 'cues', 'bed', 'voice', 'caps', 'lang', 'plat', 'out']: ap.add_argument('--' + k, required=True)
    ap.add_argument('--cl', type=float, required=True); ap.add_argument('--cldur', type=float, required=True); ap.add_argument('--fonts', default='/home/claude/bag/work/fonts'); ap.add_argument('--zones', default=None); ap.add_argument('--nocta', action='store_true')
    a = ap.parse_args(); base = a.out[:-4]
    global ZONES
    if a.zones: ZONES = json.load(open(a.zones))
    # --- mix (engine cues + CTA events) ---
    info = json.load(open(a.cues)); cat = json.load(open(REPO + '/sfx/catalog.json')); t0 = a.cl + .15
    for (nm, t, g) in ([] if a.nocta else cta_card.events(t0, a.plat)): info['cues'].append({'sfx': nm if nm in cat else 'ui_click', 'at': t, 'gain': g * .8})
    cj = base + '_cues.json'; json.dump(info, open(cj, 'w'))
    wav = base + '.wav'
    subprocess.run([sys.executable, REPO + '/pipeline/why_engine/render/mix.py', cj, a.bed, wav, '--voice', a.voice, '--sfx', REPO + '/sfx'], check=True)
    # --- captions ---
    ass = base + '.ass'; write_ass(ass, json.load(open(a.caps)), a.lang, a.plat, a.cl, a.cldur)
    # --- picture: CTA + comment + logo over the closing, then captions + audio ---
    logo = Image.open(REPO + ('/brand/avatars/why_profile_2160.png' if a.lang == 'en' else '/brand/avatars/why_telugu_profile_2160.png')).convert('RGBA').resize((120, 120))
    fc = ImageFont.truetype(REPO + '/brand/fonts/SpaceMono-Bold.ttf', 40)
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', a.video, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    tmp = base + '.part.mp4'
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
                            '-vf', f"ass={ass}:fontsdir={a.fonts}", '-map', '0:v', '-map', '1:a', '-shortest', '-c:v', 'libx264', '-crf', '19', '-preset', 'veryfast',
                            '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
    fsz = W * H * 3; f = 0
    prog = lambda t, x, y: max(0., min(1., (t - x) / (y - x)))
    while True:
        buf = dec.stdout.read(fsz)
        if len(buf) < fsz: break
        t = f / FPS; f += 1
        if t >= t0 - .2 and not a.nocta:
            im = Image.frombytes('RGB', (W, H), buf).convert('RGBA'); lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            srf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(srf); cta_card.draw(c, t, t0, a.plat, a.lang, y=1120)
            arr = np.ndarray((H, W, 4), np.uint8, srf.get_data()).copy(); lay = Image.alpha_composite(lay, Image.fromarray(arr[:, :, [2, 1, 0, 3]], 'RGBA'))
            ka = prog(t, t0 + 1.4, t0 + 1.8)
            if ka > 0: d2 = ImageDraw.Draw(lay); d2.text((540 - d2.textlength(COMMENT, font=fc) / 2, 1400), COMMENT, font=fc, fill=(244, 241, 234, int(255 * ka)), stroke_width=3, stroke_fill=(0, 0, 0, int(200 * ka)))
            kl = prog(t, t0 - .2, t0 + .2)
            if kl > 0: lg = logo.copy(); m = Image.new('L', (120, 120), 0); ImageDraw.Draw(m).ellipse([0, 0, 119, 119], fill=int(255 * kl)); lg.putalpha(m); lay.alpha_composite(lg, (900, 150))
            buf = Image.alpha_composite(im, lay).convert('RGB').tobytes()
        enc.stdin.write(buf)
    enc.stdin.close(); code = enc.wait(); dec.wait()
    if code != 0: sys.exit('ffmpeg failed')
    os.replace(tmp, a.out); print('final', a.out, f / FPS, 's')

if __name__ == '__main__': main()
