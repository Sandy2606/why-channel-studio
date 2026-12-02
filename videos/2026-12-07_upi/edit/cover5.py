"""UPI covers v5 (approved v4 + refinements: WHY? logo, phone ~10% smaller with margins, Ravi recognisable but secondary, everything key inside the Instagram 3:4 profile-grid crop).
UPI covers v4 (EN/TE): UPI dominant. Big UPI heading + the 2-second question, a large realistic smartphone showing the ₹15 success screen
with a green tick, a 2-second stopwatch badge; Ravi and the chai stall soft in the background. No lock, no extra text. Kept out of the repo (Ravi likeness)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import subprocess, math
W, H = 1080, 1920; FD = '/home/claude/bag/work/fonts/'
F = lambda n, s: ImageFont.truetype(FD + n, s)
AMBER, CREAM, GREEN = (255, 178, 36), (244, 241, 234), (33, 196, 93)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '1.3', '-i', '/home/claude/upi/raw/clipA.mp4', '-frames:v', '1', '-vf', 'scale=1097:1920:flags=lanczos,crop=1080:1920', '-q:v', '2', '/tmp/cvu/base4.jpg'], check=True)
def rrect(size, r, fill):
    m = Image.new('L', size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], r, fill=255); im = Image.new('RGBA', size, fill); im.putalpha(m); return im
def vgrad(size, top, bot):
    g = Image.new('RGBA', size); d = ImageDraw.Draw(g)
    for y in range(size[1]): k = y / max(1, size[1] - 1); d.line([(0, y), (size[0], y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * k) for i in range(3)) + (255,))
    return g
def phone(lang):
    pw, ph = 504, 1026; S = 2; PW, PH = pw * S, ph * S
    body = Image.new('RGBA', (PW + 200, PH + 200), (0, 0, 0, 0)); ox = oy = 100
    # metal frame with a light-to-dark gradient, then the black glass
    frame = vgrad((PW, PH), (200, 204, 212), (70, 74, 82)); m = Image.new('L', (PW, PH), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, PW - 1, PH - 1], 150, fill=255); frame.putalpha(m)
    body.alpha_composite(frame, (ox, oy))
    glass = rrect((PW - 16, PH - 16), 142, (8, 9, 11, 255)); body.alpha_composite(glass, (ox + 8, oy + 8))
    sx, sy, sw, sh = ox + 36, oy + 36, PW - 72, PH - 72
    scr = vgrad((sw, sh), (248, 249, 251), (232, 236, 242)); sm_ = Image.new('L', (sw, sh), 0); ImageDraw.Draw(sm_).rounded_rectangle([0, 0, sw - 1, sh - 1], 118, fill=255); scr.putalpha(sm_)
    d = ImageDraw.Draw(scr); cx = sw // 2
    d.rounded_rectangle([cx - 140, 34, cx + 140, 104], 35, fill=(8, 9, 11))                              # camera island
    d.text((70, 66), '7:42', font=F('ArchivoBlack-Regular.ttf', 44), fill=(20, 20, 24), anchor='lm')
    for i in range(4): d.rectangle([sw - 190 + i * 22, 82 - i * 9, sw - 176 + i * 22, 90], fill=(20, 20, 24))
    d.rounded_rectangle([sw - 92, 62, sw - 40, 88], 8, outline=(20, 20, 24), width=4); d.rectangle([sw - 86, 68, sw - 56, 82], fill=(20, 20, 24))
    tcx, tcy, r = cx, 640, 210                                                                             # success tick
    gl = Image.new('RGBA', (sw, sh), (0, 0, 0, 0)); ImageDraw.Draw(gl).ellipse([tcx - r - 50, tcy - r - 50, tcx + r + 50, tcy + r + 50], fill=(33, 196, 93, 90)); scr.alpha_composite(gl.filter(ImageFilter.GaussianBlur(40))); d = ImageDraw.Draw(scr)
    d.ellipse([tcx - r, tcy - r, tcx + r, tcy + r], fill=GREEN)
    d.line([(tcx - 95, tcy + 5), (tcx - 25, tcy + 78), (tcx + 105, tcy - 72)], fill=(255, 255, 255), width=44, joint='curve')
    d.text((cx, 1010), '₹15', font=F('SpaceMono-Bold.ttf', 230), fill=(16, 18, 22), anchor='mm')
    if lang == 'en':
        d.text((cx, 1205), 'Paid to Chai Stall', font=F('ArchivoBlack-Regular.ttf', 64), fill=(70, 74, 82), anchor='mm')
        d.text((cx, 1300), 'Payment successful', font=F('ArchivoBlack-Regular.ttf', 54), fill=GREEN, anchor='mm')
    else:
        d.text((cx, 1205), 'చాయ్ స్టాల్‌కి పే చేశారు', font=F('WhyTeluguBlack.ttf', 70), fill=(70, 74, 82), anchor='mm')
        d.text((cx, 1305), 'పేమెంట్ సక్సెస్', font=F('WhyTeluguBlack.ttf', 62), fill=GREEN, anchor='mm')
    d.rounded_rectangle([90, sh - 330, sw - 90, sh - 190], 70, fill=(16, 18, 22)); d.text((cx, sh - 260), 'UPI', font=F('ArchivoBlack-Regular.ttf', 70), fill=(255, 255, 255), anchor='mm')
    d.rounded_rectangle([cx - 150, sh - 60, cx + 150, sh - 48], 6, fill=(30, 30, 34))
    body.alpha_composite(scr, (sx, sy))
    # glass reflection
    refl = Image.new('RGBA', body.size, (0, 0, 0, 0)); rd = ImageDraw.Draw(refl)
    rd.polygon([(ox + 60, oy + 40), (ox + PW * .55, oy + 40), (ox + PW * .18, oy + PH * .55), (ox + 60, oy + PH * .6)], fill=(255, 255, 255, 26)); body.alpha_composite(refl.filter(ImageFilter.GaussianBlur(20)))
    bd = ImageDraw.Draw(body)                                                                                # side buttons
    for y0, y1 in ((520, 700), (760, 940)): bd.rounded_rectangle([ox - 10, oy + y0, ox + 4, oy + y1], 6, fill=(120, 124, 132))
    bd.rounded_rectangle([ox + PW - 4, oy + 600, ox + PW + 10, oy + 860], 6, fill=(120, 124, 132))
    return body.resize((body.width // S, body.height // S), Image.LANCZOS)
def badge(d, x, y, sz):
    f = F('SpaceMono-Bold.ttf', sz); t = '2.00 s'; tw = d.textlength(t, font=f); w = tw + sz * 2.2; h = sz * 1.7
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], h / 2, fill=(10, 11, 13, 235), outline=AMBER, width=6)
    ix, iy, r = x - tw / 2 - sz * .45, y + 4, sz * .42
    d.ellipse([ix - r, iy - r, ix + r, iy + r], outline=CREAM, width=7); d.line([ix, iy, ix, iy - r * .6], fill=CREAM, width=6); d.rectangle([ix - 8, iy - r - 16, ix + 8, iy - r - 6], fill=CREAM)
    d.text((x + sz * .45, y), t, font=f, fill=CREAM, anchor='mm')
def txt(im, s, xy, font, fill, sh=10):
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(o); od.text((xy[0], xy[1] + sh), s, font=font, fill=(0, 0, 0, 200), anchor='mm')
    im.alpha_composite(o.filter(ImageFilter.GaussianBlur(9))); ImageDraw.Draw(im).text(xy, s, font=font, fill=fill, anchor='mm')
def fit(s, fn, size, maxw):
    f = F(fn, size)
    while ImageDraw.Draw(Image.new('L', (1, 1))).textlength(s, font=f) > maxw: size -= 4; f = F(fn, size)
    return f
def cover(lang, out):
    base = Image.open('/tmp/cvu/base4.jpg').convert('RGB').filter(ImageFilter.GaussianBlur(1.6)); base = ImageEnhance.Brightness(base).enhance(.78)
    sh = 380; moved = Image.new('RGB', (W, H)); moved.paste(base.crop((0, 40, W, H - sh + 40)), (0, sh))
    fill = base.crop((0, 0, W, 160)).resize((W, sh + 220)).filter(ImageFilter.GaussianBlur(30)); mk_ = Image.new('L', (W, sh + 220), 255); md = ImageDraw.Draw(mk_)
    for y in range(sh - 60, sh + 220): md.line([(0, y), (W, y)], fill=int(255 * max(0, 1 - (y - (sh - 60)) / 280)))
    moved.paste(fill.crop((0, 0, W, sh)), (0, 0)); moved.paste(fill, (0, 0), mk_)
    im = moved.convert('RGBA')   # Ravi's face sits below the headline, left of the phone
    v = Image.new('RGBA', (W, H), (0, 0, 0, 0)); vd = ImageDraw.Draw(v)
    for y in range(H):
        a = int(225 * max(0, 1 - y / 880) ** 1.5 + 150 * max(0, (y - 1500) / 420) ** 1.4); vd.line([(0, y), (W, y)], fill=(8, 9, 11, min(255, a)))
    im.alpha_composite(v)
    ph = phone(lang).rotate(-6, resample=Image.BICUBIC, expand=True)
    shadow = Image.new('RGBA', ph.size, (0, 0, 0, 0)); shadow.putalpha(ph.split()[3].point(lambda a: int(a * .7))); shadow = shadow.filter(ImageFilter.GaussianBlur(40))
    px, py = W // 2 - ph.width // 2 + 150, 830
    im.alpha_composite(shadow, (px - 30, py + 50)); im.alpha_composite(ph, (px, py))
    txt(im, 'UPI', (W // 2, 420), F('ArchivoBlack-Regular.ttf', 270), AMBER, 14)
    wf = F('ArchivoBlack-Regular.ttf', 52); d0 = ImageDraw.Draw(im); d0.text((64, 262), 'WHY', font=wf, fill=CREAM, anchor='lm'); d0.text((64 + wf.getlength('WHY'), 262), '?', font=wf, fill=AMBER, anchor='lm')
    if lang == 'en':
        txt(im, 'WHAT HAPPENS IN', (W // 2, 615), fit('WHAT HAPPENS IN', 'ArchivoBlack-Regular.ttf', 110, 980), CREAM)
        txt(im, '2 SECONDS?', (W // 2, 742), fit('2 SECONDS?', 'ArchivoBlack-Regular.ttf', 136, 980), CREAM)
    else:
        txt(im, 'ఆ 2 సెకన్లలో', (W // 2, 620), fit('ఆ 2 సెకన్లలో', 'WhyTeluguBlack.ttf', 130, 980), CREAM)
        txt(im, 'ఏం జరుగుతుంది?', (W // 2, 760), fit('ఏం జరుగుతుంది?', 'WhyTeluguBlack.ttf', 130, 980), CREAM)
    badge(ImageDraw.Draw(im), 215, 1290, 62)
    im.convert('RGB').save(out, quality=93)
cover('en', '/home/claude/upi/final/cover_UPI_EN.jpg'); cover('te', '/home/claude/upi/final/cover_UPI_TE.jpg')
