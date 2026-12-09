"""Flush covers (EN/TE): the toilet swirl with the amber YOUR WATER drop (the film's one subject), WHY? logo, the question, and the
plant route as a strip. No face. Key content inside the Instagram 3:4 grid crop (y 240–1680)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import cairo, numpy as np, math
W, H = 1080, 1920; FD = '/home/claude/bag/work/fonts/'; OUT = '/home/claude/flush/final'
F = lambda n, s: ImageFont.truetype(FD + n, s)
AMBER, CREAM = (255, 178, 36), (244, 241, 234)
def txt(im, s, xy, font, fill, sh=10):
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(o).text((xy[0], xy[1] + sh), s, font=font, fill=(0, 0, 0, 230), anchor='mm')
    im.alpha_composite(o.filter(ImageFilter.GaussianBlur(10))); ImageDraw.Draw(im).text(xy, s, font=font, fill=fill, anchor='mm')
def fit(s, fn, size, maxw):
    f = F(fn, size)
    while ImageDraw.Draw(Image.new('L', (1, 1))).textlength(s, font=f) > maxw: size -= 4; f = F(fn, size)
    return f
def drop(x, y, r):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    g = cairo.RadialGradient(x, y, 0, x, y, r * 4); g.add_color_stop_rgba(0, 1, .7, .14, .6); g.add_color_stop_rgba(1, 1, .7, .14, 0); c.set_source(g); c.arc(x, y, r * 4, 0, 6.3); c.fill()
    c.move_to(x, y - r * 1.65); c.curve_to(x + r * .55, y - r * .7, x + r * 1.05, y - r * .1, x + r * 1.05, y + r * .45); c.arc(x, y + r * .45, r * 1.05, 0, math.pi)
    c.curve_to(x - r * 1.05, y - r * .1, x - r * .55, y - r * .7, x, y - r * 1.65); c.close_path(); c.set_source_rgb(1, .7, .14); c.fill()
    c.arc(x - r * .35, y + r * .35, r * .25, 0, 6.3); c.set_source_rgba(1, .95, .85, .85); c.fill()
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy(); return Image.fromarray(a[:, :, [2, 1, 0, 3]], 'RGBA')
def cover(lang, out):
    base = Image.open('/home/claude/flush/assets/F1_flush.png').convert('RGB').resize((W, H), Image.LANCZOS)
    base = ImageEnhance.Contrast(base).enhance(1.08); im = base.convert('RGBA'); v = Image.new('RGBA', (W, H)); vd = ImageDraw.Draw(v)
    for y in range(H): a = int(240 * max(0, 1 - y / 950) ** 1.3 + 200 * max(0, (y - 1450) / 470) ** 1.3); vd.line([(0, y), (W, y)], fill=(8, 9, 11, min(255, a)))
    im.alpha_composite(v); im.alpha_composite(drop(540, 1180, 62))
    d = ImageDraw.Draw(im); wf = F('ArchivoBlack-Regular.ttf', 52)
    d.text((64, 290), 'WHY', font=wf, fill=CREAM, anchor='lm'); d.text((64 + wf.getlength('WHY'), 290), '?', font=wf, fill=AMBER, anchor='lm')
    if lang == 'en':
        txt(im, 'WHERE DOES', (W // 2, 450), fit('WHERE DOES', 'ArchivoBlack-Regular.ttf', 130, 980), CREAM)
        txt(im, 'YOUR FLUSH', (W // 2, 590), fit('YOUR FLUSH', 'ArchivoBlack-Regular.ttf', 140, 990), CREAM)
        txt(im, 'GO?', (W // 2, 750), F('ArchivoBlack-Regular.ttf', 170), AMBER, 14); chip = 'YOUR WATER'; cf = F('SpaceMono-Bold.ttf', 40)
        route = 'PUMPS → SCREENS → BACTERIA → RIVER'; rf = fit(route, 'SpaceMono-Bold.ttf', 34, 960)
    else:
        txt(im, 'ఫ్లష్ నీళ్లు', (W // 2, 460), fit('ఫ్లష్ నీళ్లు', 'WhyTeluguBlack.ttf', 150, 990), CREAM)
        txt(im, 'ఎక్కడికి', (W // 2, 620), fit('ఎక్కడికి', 'WhyTeluguBlack.ttf', 160, 990), CREAM)
        txt(im, 'వెళ్తాయి?', (W // 2, 790), fit('వెళ్తాయి?', 'WhyTeluguBlack.ttf', 160, 990), AMBER, 14); chip = 'మీ నీళ్లు'; cf = F('WhyTeluguBlack.ttf', 44)
        route = 'పంపులు · స్క్రీన్లు · బ్యాక్టీరియా · నది'; rf = fit(route, 'WhyTeluguBlack.ttf', 40, 960)
    d = ImageDraw.Draw(im); tw = d.textlength(chip, font=cf); x, y = 540 + 62 + 40, 1185
    d.rounded_rectangle([x, y - 40, x + tw + 44, y + 40], 18, fill=(10, 11, 13, 235)); d.text((x + 22, y + 2), chip, font=cf, fill=AMBER, anchor='lm')
    rw = d.textlength(route, font=rf); d.rounded_rectangle([540 - rw / 2 - 30, 1560, 540 + rw / 2 + 30, 1640], 20, fill=(10, 11, 13, 220)); d.text((540, 1602), route, font=rf, fill=CREAM, anchor='mm')
    im.convert('RGB').save(out, quality=93)
cover('en', f'{OUT}/cover_Flush_EN.jpg'); cover('te', f'{OUT}/cover_Flush_TE.jpg'); print('covers ok')
