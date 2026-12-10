"""Maps (fresh) covers EN/TE (BR-08): the hook frame (Berlin, 99 phones in a cart, man from behind: no face), WHY? logo, the question,
a red 'jam' pill over the empty road. No Google logo or UI. Key content inside the Instagram 3:4 crop (y 240–1680)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import os
W, H = 1080, 1920; REPO = '/home/claude/why-channel-studio'; OUT = '/home/claude/maps2/final'; os.makedirs(OUT, exist_ok=True)
FONT = {'archivo': f'{REPO}/brand/fonts/ArchivoBlack-Regular.ttf', 'mono': f'{REPO}/brand/fonts/SpaceMono-Bold.ttf', 'te': f'{REPO}/pipeline/why_engine/engine/fonts/WhyTeluguBlack.ttf'}
F = lambda n, s: ImageFont.truetype(FONT[n], s)
AMBER, CREAM, RED, BLUE = (255, 178, 36), (244, 241, 234), (232, 57, 46), (76, 141, 255)
def txt(im, s, xy, font, fill, sh=10):
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(o).text((xy[0], xy[1] + sh), s, font=font, fill=(0, 0, 0, 230), anchor='mm')
    im.alpha_composite(o.filter(ImageFilter.GaussianBlur(10))); ImageDraw.Draw(im).text(xy, s, font=font, fill=fill, anchor='mm')
def fit(s, fn, size, maxw):
    f = F(fn, size)
    while ImageDraw.Draw(Image.new('L', (1, 1))).textlength(s, font=f) > maxw: size -= 4; f = F(fn, size)
    return f
def pill(im, t, x, y, font, fill):
    d = ImageDraw.Draw(im); tw = d.textlength(t, font=font); w, h = tw + 80, font.size + 52
    sh = Image.new('RGBA', (W, H)); ImageDraw.Draw(sh).rounded_rectangle([x - w / 2, y - h / 2 + 14, x + w / 2, y + h / 2 + 14], h / 2, fill=(0, 0, 0, 170)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], h / 2, fill=fill, outline=(255, 255, 255), width=6); d.text((x, y + 2), t, font=font, fill=(255, 255, 255), anchor='mm')
def cover(lang):
    base = Image.open('/home/claude/private_refs/maps2/R1_frame.png').convert('RGB').resize((W, H), Image.LANCZOS)
    base = ImageEnhance.Contrast(ImageEnhance.Color(base).enhance(1.08)).enhance(1.05); im = base.convert('RGBA')
    v = Image.new('RGBA', (W, H)); vd = ImageDraw.Draw(v)
    for y in range(H): a = int(235 * max(0, 1 - y / 980) ** 1.5 + 150 * max(0, (y - 1560) / 360) ** 1.4); vd.line([(0, y), (W, y)], fill=(8, 9, 11, min(255, a)))
    im.alpha_composite(v); d = ImageDraw.Draw(im); wf = F('archivo', 52)
    d.text((64, 290), 'WHY', font=wf, fill=CREAM, anchor='lm'); d.text((64 + wf.getlength('WHY'), 290), '?', font=wf, fill=AMBER, anchor='lm')
    if lang == 'en':
        txt(im, '99 PHONES.', (W // 2, 430), fit('99 PHONES.', 'archivo', 130, 990), CREAM)
        txt(im, 'ZERO CARS.', (W // 2, 565), fit('ZERO CARS.', 'archivo', 130, 990), CREAM)
        txt(im, 'A TRAFFIC JAM?', (W // 2, 705), fit('A TRAFFIC JAM?', 'archivo', 140, 990), AMBER, 14)
        pill(im, 'JAM', 830, 960, F('mono', 64), RED)
    else:
        txt(im, '99 ఫోన్లు.', (W // 2, 440), fit('99 ఫోన్లు.', 'te', 140, 990), CREAM)
        txt(im, 'ఒక్క కారూ లేదు.', (W // 2, 590), fit('ఒక్క కారూ లేదు.', 'te', 130, 990), CREAM)
        txt(im, 'ట్రాఫిక్ జామ్?', (W // 2, 745), fit('ట్రాఫిక్ జామ్?', 'te', 150, 990), AMBER, 14)
        pill(im, 'జామ్', 830, 960, F('te', 64), RED)
    d = ImageDraw.Draw(im); d.text((W // 2, H - 60), 'RECREATION · BERLIN 2020' if lang == 'en' else 'పునఃసృష్టి · బెర్లిన్ 2020', font=F('mono' if lang == 'en' else 'te', 22), fill=(225, 225, 225), anchor='mm')
    im.convert('RGB').save(f'{OUT}/cover_Maps_{lang.upper()}.jpg', quality=92)
for l in ('en', 'te'): cover(l)
print('covers ok')
