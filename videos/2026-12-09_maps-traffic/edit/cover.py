"""Maps covers (EN/TE): the signature moment, the real OSM city with the jammed road turning red, top-down; WHY? logo, the question,
a +15 MIN pill. No face, no Google logo or UI. Key content inside the Instagram 3:4 grid crop (y 240–1680)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import subprocess
W, H = 1080, 1920; FD = '/home/claude/bag/work/fonts/'; OUT = '/home/claude/maps/final'
F = lambda n, s: ImageFont.truetype(FD + n, s)
AMBER, CREAM, RED = (255, 178, 36), (244, 241, 234), (232, 57, 46)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '33.3', '-i', '/home/claude/maps/sample4/city_en.mp4', '-frames:v', '1', '-q:v', '2', '/tmp/cvm/base.jpg'], check=True)
def txt(im, s, xy, font, fill, sh=10):
    o = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(o).text((xy[0], xy[1] + sh), s, font=font, fill=(0, 0, 0, 220), anchor='mm')
    im.alpha_composite(o.filter(ImageFilter.GaussianBlur(10))); ImageDraw.Draw(im).text(xy, s, font=font, fill=fill, anchor='mm')
def fit(s, fn, size, maxw):
    f = F(fn, size)
    while ImageDraw.Draw(Image.new('L', (1, 1))).textlength(s, font=f) > maxw: size -= 4; f = F(fn, size)
    return f
def cover(lang, out):
    base = Image.open('/tmp/cvm/base.jpg').convert('RGB')
    base = base.crop((100, 200, W - 100, 1764)).resize((W, H), Image.LANCZOS)   # drop the on-screen label strip
    base = ImageEnhance.Contrast(ImageEnhance.Color(base).enhance(1.12)).enhance(1.05)
    im = base.convert('RGBA'); v = Image.new('RGBA', (W, H)); vd = ImageDraw.Draw(v)
    for y in range(H): a = int(235 * max(0, 1 - y / 900) ** 1.4 + 170 * max(0, (y - 1520) / 400) ** 1.4); vd.line([(0, y), (W, y)], fill=(8, 9, 11, min(255, a)))
    im.alpha_composite(v)
    wf = F('ArchivoBlack-Regular.ttf', 52); d = ImageDraw.Draw(im)
    d.text((64, 290), 'WHY', font=wf, fill=CREAM, anchor='lm'); d.text((64 + wf.getlength('WHY'), 290), '?', font=wf, fill=AMBER, anchor='lm')
    if lang == 'en':
        txt(im, 'HOW DOES', (W // 2, 440), fit('HOW DOES', 'ArchivoBlack-Regular.ttf', 120, 980), CREAM)
        txt(im, 'YOUR PHONE KNOW', (W // 2, 565), fit('YOUR PHONE KNOW', 'ArchivoBlack-Regular.ttf', 120, 990), CREAM)
        txt(im, "THERE'S A JAM?", (W // 2, 700), fit("THERE'S A JAM?", 'ArchivoBlack-Regular.ttf', 140, 990), AMBER, 14)
    else:
        txt(im, 'ట్రాఫిక్ జామ్ ఉందని', (W // 2, 450), fit('ట్రాఫిక్ జామ్ ఉందని', 'WhyTeluguBlack.ttf', 130, 990), CREAM)
        txt(im, 'ఫోన్‌కి ఎలా', (W // 2, 600), fit('ఫోన్‌కి ఎలా', 'WhyTeluguBlack.ttf', 140, 990), CREAM)
        txt(im, 'తెలుసు?', (W // 2, 750), fit('తెలుసు?', 'WhyTeluguBlack.ttf', 150, 990), AMBER, 14)
    # +15 MIN pill near the red road
    f = F('SpaceMono-Bold.ttf', 74); t = '+15 MIN' if lang == 'en' else '+15 ని.'
    if lang == 'te': f = F('WhyTeluguBlack.ttf', 70)
    tw = d.textlength(t, font=f); x, y = 760, 1320; w, h = tw + 90, 120
    sh = Image.new('RGBA', (W, H)); ImageDraw.Draw(sh).rounded_rectangle([x - w / 2, y - h / 2 + 14, x + w / 2, y + h / 2 + 14], h / 2, fill=(0, 0, 0, 170)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im); d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], h / 2, fill=RED, outline=(255, 255, 255), width=6)
    d.text((x, y + 2), t, font=f, fill=(255, 255, 255), anchor='mm')
    d.text((W // 2, H - 60), 'MAP DATA © OPENSTREETMAP CONTRIBUTORS (ODbL)', font=F('SpaceMono-Bold.ttf', 20), fill=(220, 220, 220), anchor='mm')
    im.convert('RGB').save(out, quality=93)
cover('en', f'{OUT}/cover_Maps_EN.jpg'); cover('te', f'{OUT}/cover_Maps_TE.jpg')
