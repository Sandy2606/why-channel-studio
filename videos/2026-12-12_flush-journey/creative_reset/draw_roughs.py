"""Rough composition frames for Concept B "Core Sample" (Claude's own roughs).
These show layout, layering and idea only. They are NOT the intended final look;
final frames come from ChatGPT using the briefs in creative_reset.md.
Run: python3 -I draw_roughs.py <out_dir>
"""
import sys, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 720, 1280
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
FONT = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
FONT_R = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
TE = "/home/claude/fonts/NotoSansTelugu.ttf"
random.seed(7)
np.random.seed(7)


def f(size, path=FONT):
    return ImageFont.truetype(path, size)


def te(size):
    return ImageFont.truetype(TE, size, layout_engine=ImageFont.Layout.RAQM)


def vgrad(img, box, c1, c2):
    x0, y0, x1, y1 = box
    h = max(1, y1 - y0)
    arr = np.zeros((h, x1 - x0, 3), np.uint8)
    for i in range(3):
        arr[:, :, i] = np.linspace(c1[i], c2[i], h)[:, None]
    img.paste(Image.fromarray(arr), (x0, y0))


def grain(img, amt=10):
    a = np.asarray(img).astype(np.int16)
    n = np.random.randint(-amt, amt + 1, a.shape[:2])[:, :, None]
    return Image.fromarray(np.clip(a + n, 0, 255).astype(np.uint8))


def glow(img, xy, r, color, alpha=120):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    x, y = xy
    d.ellipse((x - r, y - r, x + r, y + r), fill=color + (alpha,))
    lay = lay.filter(ImageFilter.GaussianBlur(r * 0.6))
    return Image.alpha_composite(img.convert("RGBA"), lay).convert("RGB")


def blobs(d, cx, cy, rx, ry, n, col, rmin=6, rmax=26):
    for _ in range(n):
        a = random.random() * 2 * math.pi
        rr = random.random() ** 0.6
        x = cx + math.cos(a) * rx * rr
        y = cy + math.sin(a) * ry * rr
        r = random.randint(rmin, rmax)
        c = tuple(max(0, min(255, v + random.randint(-18, 18))) for v in col)
        d.ellipse((x - r, y - r, x + r, y + r), fill=c)


def water_flow(d, pts, width, col, hi):
    d.line(pts, fill=col, width=width, joint="curve")
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        for t in np.linspace(0.1, 0.9, 4):
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            d.line((x - 10, y, x + 10, y), fill=hi, width=2)


def tag(img, text, sub=None):
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 54), fill=(10, 10, 10))
    d.text((18, 12), text, font=f(24), fill=(244, 241, 234))
    d.text((W - 18, 16), "ROUGH · layout only", font=f(17, FONT_R), fill=(255, 178, 36), anchor="ra")
    if sub:
        d.rectangle((0, H - 92, W, H), fill=(10, 10, 10))
        y = H - 82
        for line in sub:
            d.text((18, y), line, font=f(19, FONT_R), fill=(220, 216, 206))
            y += 27
    return img


def caption(img, text, y=1060, font=None):
    d = ImageDraw.Draw(img)
    fo = font or f(30)
    tw = d.textlength(text, font=fo)
    d.rounded_rectangle(((W - tw) / 2 - 16, y - 8, (W + tw) / 2 + 16, y + 44), 10, fill=(10, 10, 10))
    d.text((W / 2, y + 18), text, font=fo, fill=(244, 241, 234), anchor="mm")


def soil(img, y0, y1, base=(74, 60, 48)):
    vgrad(img, (0, y0, W, y1), base, tuple(int(v * 0.6) for v in base))
    d = ImageDraw.Draw(img)
    for _ in range(int((y1 - y0) * 1.2)):
        x, y = random.randint(0, W), random.randint(y0, y1)
        r = random.randint(1, 5)
        c = tuple(int(v * random.uniform(0.7, 1.3)) for v in base)
        d.ellipse((x - r, y - r, x + r, y + r), fill=c)


def seam(img, y, col=(255, 178, 36)):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.line((0, y, W, y), fill=col + (255,), width=3)
    lay2 = lay.filter(ImageFilter.GaussianBlur(6))
    out = Image.alpha_composite(img.convert("RGBA"), lay2)
    return Image.alpha_composite(out, lay).convert("RGB")


# ---------------- NEW YORK ----------------
def nyc1():
    img = Image.new("RGB", (W, H))
    vgrad(img, (0, 54, W, 600), (232, 228, 218), (196, 190, 178))
    d = ImageDraw.Draw(img)
    for y in range(70, 600, 28):  # subway tile
        off = 0 if (y // 28) % 2 else 28
        for x in range(-28 + off, W, 56):
            d.rectangle((x, y, x + 54, y + 26), outline=(205, 200, 190))
    d.rounded_rectangle((250, 250, 470, 330), 14, fill=(250, 250, 248), outline=(150, 150, 150), width=3)  # tank
    d.line((262, 270, 300, 262), fill=(190, 190, 195), width=9)  # chrome lever
    d.ellipse((295, 255, 309, 269), fill=(220, 220, 225))
    d.polygon([(270, 330), (450, 330), (430, 470), (290, 470)], fill=(248, 248, 246), outline=(150, 150, 150))
    d.ellipse((265, 340, 455, 420), fill=(236, 240, 242), outline=(150, 150, 150), width=3)
    d.rectangle((310, 470, 410, 600), fill=(240, 240, 238), outline=(150, 150, 150))
    d.text((60, 120), "2:07 AM", font=f(26, FONT_R), fill=(120, 116, 110))
    # floor slab
    vgrad(img, (0, 600, W, 640), (230, 226, 216), (200, 196, 186))
    vgrad(img, (0, 640, W, 700), (130, 120, 108), (100, 92, 82))
    d = ImageDraw.Draw(img)
    for x in range(30, W, 120):  # joists
        d.rectangle((x, 700, x + 36, 990), fill=(70, 50, 34))
    vgrad(img, (0, 700, W, 1188), (20, 18, 16), (8, 8, 8))
    d = ImageDraw.Draw(img)
    for x in range(30, W, 120):
        d.rectangle((x, 700, x + 36, 990), fill=(58, 42, 28))
    d.line([(360, 600), (360, 820), (520, 980), (700, 1060)], fill=(52, 52, 56), width=46, joint="curve")
    water_flow(d, [(360, 640), (360, 820), (520, 980), (700, 1060)], 22, (205, 225, 235), (255, 255, 255))
    img = glow(img, (360, 760), 90, (190, 220, 240), 90)
    img = seam(img, 600)
    caption(img, "You flush. The water disappears.", 1110)
    return tag(img, "NYC · 0:00  The floor is the frame's horizon",
               ["Top: the ordinary room. Below the seam: the cavity no one sees.",
                "Press above → one beat of silence → the pipe below convulses."])


def nyc2():
    img = Image.new("RGB", (W, H))
    vgrad(img, (0, 54, W, 330), (18, 22, 34), (52, 40, 30))
    d = ImageDraw.Draw(img)
    for x in range(0, W, 140):  # brownstone stoops / facades
        d.rectangle((x, 90, x + 120, 300), fill=(60, 36, 28))
        for wy in range(110, 280, 50):
            d.rectangle((x + 20, wy, x + 50, wy + 30), fill=(232, 170, 70))
            d.rectangle((x + 70, wy, x + 100, wy + 30), fill=(120, 90, 60))
    img = glow(img, (600, 120), 60, (232, 162, 58), 150)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 300, W, 330), fill=(40, 40, 44))
    d.rounded_rectangle((120, 262, 300, 305), 10, fill=(240, 190, 30))  # cab
    d.ellipse((140, 292, 170, 322), fill=(15, 15, 15)); d.ellipse((250, 292, 280, 322), fill=(15, 15, 15))
    soil(img, 330, 1188, (78, 66, 54))
    d = ImageDraw.Draw(img)
    for y, c in [(370, (90, 90, 95)), (395, (150, 60, 40)), (420, (60, 90, 120))]:  # utility lines
        d.line((0, y, W, y), fill=c, width=10)
    d.rounded_rectangle((-20, 500, W + 20, 700), 90, fill=(36, 36, 40))  # L train tunnel
    for x in range(40, W, 170):
        d.rounded_rectangle((x, 560, x + 150, 660), 14, fill=(170, 175, 182))
        for wx in range(x + 12, x + 140, 34):
            d.rectangle((wx, 575, wx + 22, 610), fill=(255, 230, 160))
    img = glow(img, (360, 600), 160, (255, 220, 150), 50)
    d = ImageDraw.Draw(img)
    d.text((24, 470), "L train", font=f(18, FONT_R), fill=(200, 190, 175))
    # brick egg sewer
    d.ellipse((160, 820, 560, 1120), fill=(96, 52, 36))
    d.ellipse((182, 842, 538, 1098), fill=(26, 20, 18))
    for a in range(0, 360, 12):
        x = 360 + 190 * math.cos(math.radians(a)); y = 970 + 140 * math.sin(math.radians(a))
        d.rectangle((x - 9, y - 5, x + 9, y + 5), outline=(130, 72, 50))
    d.chord((182, 842, 538, 1098), 20, 160, fill=(92, 80, 56))
    water_flow(d, [(200, 1040), (520, 1040)], 6, (92, 80, 56), (170, 150, 110))
    d.line([(560, 760), (470, 880)], fill=(60, 60, 64), width=26)  # lateral joining
    water_flow(d, [(560, 770), (480, 870)], 10, (120, 104, 76), (190, 170, 130))
    img = seam(img, 330)
    caption(img, "…joins wastewater from thousands of other homes", 1120, f(25))
    return tag(img, "NYC · 0:15  Under 14th Street, East Village",
               ["The city stacked: street, cables, the L train, and at the very bottom,",
                "a century-old brick sewer. The camera cranes down through all of it."])


def nyc3():
    img = Image.new("RGB", (W, H))
    vgrad(img, (0, 54, W, 420), (8, 12, 28), (30, 36, 64))
    d = ImageDraw.Draw(img)
    for x in range(0, W, 46):  # skyline
        h = random.randint(80, 300)
        d.rectangle((x, 400 - h, x + 40, 400), fill=(16, 18, 26))
        for wy in range(400 - h + 10, 395, 18):
            for wx in range(x + 6, x + 36, 12):
                if random.random() < 0.45:
                    d.rectangle((wx, wy, wx + 5, wy + 8), fill=(255, 214, 140))
    vgrad(img, (0, 420, W, 760), (24, 40, 58), (10, 18, 28))
    d = ImageDraw.Draw(img)
    for y in range(430, 760, 22):
        d.line((random.randint(0, 300), y, random.randint(400, W), y), fill=(60, 84, 104), width=1)
    d.polygon([(250, 412), (470, 412), (450, 440), (270, 440)], fill=(230, 230, 236))  # ferry
    d.rectangle((300, 388, 420, 412), fill=(210, 212, 220))
    for wx in range(308, 414, 16):
        d.rectangle((wx, 394, wx + 9, 404), fill=(255, 220, 150))
    img = glow(img, (360, 430), 80, (255, 220, 150), 80)
    soil(img, 760, 840, (60, 54, 48))
    vgrad(img, (0, 840, W, 1188), (64, 66, 70), (30, 32, 36))
    d = ImageDraw.Draw(img)
    for _ in range(140):
        x, y = random.randint(0, W), random.randint(850, 1180)
        d.line((x, y, x + random.randint(-30, 30), y + random.randint(5, 30)), fill=(80, 82, 88), width=2)
    d.rounded_rectangle((-30, 960, W + 30, 1060), 50, fill=(22, 22, 24))
    water_flow(d, [(0, 1030), (W, 1030)], 20, (110, 96, 70), (180, 160, 120))
    img = glow(img, (360, 1030), 70, (255, 178, 36), 70)
    d = ImageDraw.Draw(img)
    d.line((360, 450, 360, 1000), fill=(255, 178, 36), width=1)
    img = seam(img, 420, (140, 180, 220))
    caption(img, "…beneath the East River", 1110)
    return tag(img, "NYC · 0:26  Signature shot",
               ["A lit ferry crosses above at the exact moment our water crosses below.",
                "One frame: Manhattan night, a river, bedrock, a tunnel. No labels needed."])


def micro(top_kind):
    img = Image.new("RGB", (W, H))
    if top_kind == "nyc":
        vgrad(img, (0, 54, W, 560), (70, 74, 80), (96, 78, 52))
    else:
        vgrad(img, (0, 54, W, 560), (226, 186, 110), (120, 92, 52))
    d = ImageDraw.Draw(img)
    for _ in range(900):  # churning surface
        x, y = random.randint(0, W), random.randint(200, 560)
        r = random.randint(2, 10)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(236, 230, 214) if random.random() < .5 else (150, 120, 80))
    d.rectangle((0, 150, W, 162), fill=(40, 40, 40))  # railing
    for x in range(0, W, 90):
        d.rectangle((x, 150, x + 8, 230), fill=(40, 40, 40))
    # lens seam
    vgrad(img, (0, 560, W, 1188), (14, 12, 10), (4, 4, 4))
    d = ImageDraw.Draw(img)
    blobs(d, 360, 860, 230, 150, 420, (122, 86, 52), 4, 18)
    blobs(d, 360, 860, 150, 100, 160, (150, 110, 68), 3, 10)
    for _ in range(9):  # filaments
        x0, y0 = random.randint(150, 570), random.randint(720, 1000)
        pts = [(x0 + i * 12, y0 + 14 * math.sin(i / 2.0)) for i in range(14)]
        d.line(pts, fill=(190, 160, 120), width=2)
    for cx, cy in [(600, 760), (150, 980)]:  # vorticella
        d.line([(cx, cy + 90), (cx + 8, cy + 50), (cx - 6, cy + 20), (cx, cy)], fill=(210, 200, 180), width=2)
        d.pieslice((cx - 22, cy - 30, cx + 22, cy + 14), 180, 360, fill=(200, 190, 170))
    img = glow(img, (520, 650), 60, (200, 220, 230), 60)
    d = ImageDraw.Draw(img)
    for x, y, r in [(520, 650, 26), (200, 640, 14), (430, 700, 10)]:
        d.ellipse((x - r, y - r, x + r, y + r), outline=(220, 235, 240), width=3)
    img = seam(img, 560, (220, 240, 255))
    d = ImageDraw.Draw(img)
    d.text((W - 20, 572), "× 1000", font=f(22), fill=(220, 240, 255), anchor="ra")
    return img


def nyc4():
    img = micro("nyc")
    caption(img, "Microorganisms.", 1110)
    return tag(img, "NYC · 0:41  The scale seam",
               ["Same water, two scales. Above: the tank. Below the seam: ×1000.",
                "Opens on REAL microscope footage, then into the generated floc world."])


def nyc5():
    img = Image.new("RGB", (W, H))
    vgrad(img, (0, 54, W, 620), (250, 196, 150), (170, 190, 210))
    d = ImageDraw.Draw(img)
    for x in range(0, W, 40):
        h = random.randint(60, 240)
        d.rectangle((x, 560 - h, x + 34, 560), fill=(110, 116, 132))
    for i, x in enumerate([60, 120, 180]):  # digester eggs, Greenpoint side
        d.ellipse((x, 470, x + 54, 600), fill=(196, 200, 206), outline=(150, 154, 160), width=2)
    vgrad(img, (0, 600, W, 1188), (120, 150, 170), (40, 70, 90))
    d = ImageDraw.Draw(img)
    for y in range(610, 1180, 16):
        d.line((random.randint(0, 200), y, random.randint(300, W), y), fill=(170, 196, 210), width=1)
    img = glow(img, (520, 300), 120, (255, 210, 150), 120)
    caption(img, "…the treated water returns to the river.", 1110, f(26))
    return tag(img, "NYC · 0:58  The seam is gone",
               ["First full frame without a seam: the worlds rejoin at dawn.",
                "Real East River footage at Greenpoint; the digester eggs on the bank."])


def nyc6():
    img = nyc2_rain()
    caption(img, "But not every drop makes it…", 1110)
    return tag(img, "NYC · 1:02  The seam breaks",
               ["Same 14th St slice, now in a storm. The sewer fills, then the flow",
                "spills over a weir sideways, out to the river: combined sewer overflow."])


def nyc2_rain():
    img = nyc2()
    img = img.crop((0, 0, W, H))
    d = ImageDraw.Draw(img)
    d.rectangle((0, H - 92, W, H), fill=(0, 0, 0))
    d.rectangle((0, 1100, W, 1180), fill=(0, 0, 0))
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    for _ in range(500):
        x, y = random.randint(0, W), random.randint(54, 330)
        dl.line((x, y, x - 6, y + 26), fill=(200, 210, 230, 140), width=1)
    dl.rectangle((0, 54, W, 330), fill=(20, 30, 50, 90))
    img = Image.alpha_composite(img.convert("RGBA"), lay).convert("RGB")
    d = ImageDraw.Draw(img)
    d.chord((182, 842, 538, 1098), 200, 340, fill=(92, 80, 56))
    d.ellipse((182, 842, 538, 1098), outline=(92, 80, 56), width=40)
    d.line([(538, 960), (720, 960)], fill=(60, 60, 64), width=60)
    water_flow(d, [(520, 960), (720, 960)], 40, (110, 92, 60), (200, 180, 140))
    return img


# ---------------- HYDERABAD ----------------
def hyd1():
    img = Image.new("RGB", (W, H))
    vgrad(img, (0, 54, W, 600), (214, 206, 190), (176, 166, 150))
    d = ImageDraw.Draw(img)
    for y in range(54, 600, 60):
        for x in range(0, W, 60):
            d.rectangle((x, y, x + 58, y + 58), outline=(190, 182, 166))
    d.rounded_rectangle((300, 200, 420, 232), 6, fill=(230, 230, 232), outline=(140, 140, 140))  # flush plate
    d.rounded_rectangle((318, 206, 356, 226), 4, fill=(200, 200, 205)); d.rounded_rectangle((362, 206, 400, 226), 4, fill=(200, 200, 205))
    d.rounded_rectangle((280, 330, 450, 440), 40, fill=(248, 248, 246), outline=(140, 140, 140), width=3)  # wall-hung
    d.line((470, 300, 520, 300), fill=(170, 170, 175), width=6)  # health faucet
    d.rounded_rectangle((515, 290, 545, 340), 8, fill=(190, 190, 196))
    d.polygon([(90, 470), (200, 470), (188, 590), (102, 590)], fill=(170, 176, 184), outline=(120, 124, 130))  # steel bucket
    d.rounded_rectangle((210, 540, 262, 590), 8, fill=(40, 120, 200))  # plastic mug
    d.text((40, 90), "6:40 AM", font=f(26, FONT_R), fill=(120, 110, 96))
    vgrad(img, (0, 600, W, 660), (150, 146, 140), (120, 116, 110))  # RCC slab
    # outside: the exterior duct wall with grey PVC pipes, balcony below
    vgrad(img, (0, 660, W, 1188), (236, 214, 168), (206, 186, 150))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 660, 330, 1188), fill=(222, 210, 190))
    for x in (380, 440):
        d.rectangle((x, 660, x + 34, 1188), fill=(140, 144, 150))
    water_flow(d, [(397, 680), (397, 1180)], 14, (205, 225, 235), (255, 255, 255))
    d.rectangle((0, 900, 330, 916), fill=(110, 100, 90))  # balcony rail
    for i, c in enumerate([(200, 60, 60), (60, 120, 200), (240, 190, 40), (90, 160, 90)]):
        d.rectangle((40 + i * 70, 916, 90 + i * 70, 1010), fill=c)  # washing on the line
    img = glow(img, (397, 760), 90, (200, 230, 245), 90)
    img = seam(img, 600)
    caption(img, "ఫ్లష్ కొట్టగానే మన పని అయిపోయింది.", 1110, te(30))
    return tag(img, "HYD · 0:00  Inside, then outside the wall",
               ["Top: a Telugu bathroom (bucket, mug, health faucet). Below: the same",
                "water racing down the grey PVC pipes on the outer wall, past drying clothes."])


def hyd2():
    img = Image.new("RGB", (W, H))
    vgrad(img, (0, 54, W, 520), (250, 214, 150), (236, 196, 140))
    img = glow(img, (560, 160), 110, (255, 236, 190), 160)
    d = ImageDraw.Draw(img)
    for x in (110, 520):  # metro viaduct pillars
        d.rectangle((x, 300, x + 70, 520), fill=(176, 170, 160))
    d.rectangle((0, 260, W, 300), fill=(190, 184, 174))
    d.rounded_rectangle((60, 196, 660, 262), 18, fill=(244, 244, 240), outline=(150, 150, 150))  # metro train
    for wx in range(90, 640, 46):
        d.rectangle((wx, 210, wx + 28, 236), fill=(90, 120, 150))
    d.rectangle((60, 242, 660, 250), fill=(40, 100, 180))
    d.text((24, 160), "LB Nagar · Metro Red Line", font=f(18, FONT_R), fill=(110, 90, 60))
    d.rectangle((0, 520, W, 560), fill=(70, 70, 72))  # road
    for x, c in [(80, (240, 200, 40)), (300, (60, 160, 80)), (510, (240, 200, 40))]:  # autos
        d.rounded_rectangle((x, 470, x + 90, 522), 16, fill=c)
        d.rectangle((x + 10, 480, x + 60, 500), fill=(30, 30, 30))
    soil(img, 560, 1188, (132, 98, 70))
    d = ImageDraw.Draw(img)
    d.line((0, 640, W, 640), fill=(60, 110, 170), width=12)  # water main
    d.rectangle((140, 820, 580, 1010), fill=(150, 146, 140))  # RCC sewer
    d.rectangle((160, 840, 560, 990), fill=(30, 28, 26))
    water_flow(d, [(160, 960), (560, 960)], 34, (112, 96, 66), (180, 160, 120))
    d.line([(620, 700), (540, 860)], fill=(150, 146, 140), width=30)
    water_flow(d, [(615, 712), (548, 852)], 10, (120, 104, 76), (190, 170, 130))
    img = seam(img, 560)
    caption(img, "దారిలో పక్కింటి నుంచి… కలుస్తాయి.", 1110, te(28))
    return tag(img, "HYD · 0:18  Three rivers of the city",
               ["Metro above, autos on the road, our water below: one vertical frame,",
                "the way only 9:16 can show it. Morning gold, dust, horns, Metro chime."])


def hyd3():
    img = Image.new("RGB", (W, H))
    vgrad(img, (0, 54, W, 1188), (238, 208, 150), (190, 170, 140))
    d = ImageDraw.Draw(img)
    for i in range(3):  # 3 SBR modules
        x = 70 + i * 200
        d.rectangle((x, 140, x + 170, 420), fill=(150, 144, 134))
        d.rectangle((x + 10, 150, x + 160, 410), fill=(110, 94, 70) if i != 1 else (150, 168, 176))
    d.text((W / 2, 445), "Nagole · 3 SBR modules", font=f(20, FONT_R), fill=(90, 70, 50), anchor="mm")
    # rows of tankers receding
    for row in range(9):
        y = 520 + row * 64
        s = 1 - row * 0.07
        for k in range(int(6 / s)):
            x = 30 + k * 118 * s
            if x > W: break
            d.rounded_rectangle((x, y, x + 100 * s, y + 40 * s), 8, fill=(40, 110, 170))
            d.rectangle((x + 74 * s, y + 4, x + 100 * s, y + 40 * s), fill=(230, 230, 230))
    caption(img, "ఒక్క రోజు = 64,000 ట్యాంకర్లు", 1080, te(34))
    return tag(img, "HYD · 0:31  A Hyderabad unit of measure",
               ["320 MLD ÷ 5,000 L (HMWSSB domestic tanker) = 64,000 tankers, every day.",
                "A unit every Hyderabadi knows, not a number on a card."])


def hyd4():
    img = micro("hyd")
    caption(img, "మన కంటికి కూడా కనిపించని సూక్ష్మజీవులు!", 1110, te(28))
    return tag(img, "HYD · 0:44  The scale seam",
               ["Top: Nagole's open SBR basin in Deccan sun. Below: the same ×1000 world.",
                "The micro layer is shared with NYC; everything above the seam is local."])


def hyd5():
    img = Image.new("RGB", (W, H))
    vgrad(img, (0, 54, W, 300), (150, 190, 230), (240, 210, 160))
    d = ImageDraw.Draw(img)
    d.rectangle((0, 300, W, 330), fill=(150, 144, 134))
    vgrad(img, (0, 330, W, 560), (240, 212, 166), (150, 188, 226))  # mirror reflection
    d = ImageDraw.Draw(img)
    d.line((120, 250, 600, 360), fill=(70, 70, 74), width=10)  # decanter arm + its reflection
    d.line((120, 410, 600, 520), fill=(110, 120, 130), width=8)
    vgrad(img, (0, 560, W, 1188), (104, 112, 100), (54, 46, 36))
    d = ImageDraw.Draw(img)
    for _ in range(260):  # floc snow
        x, y = random.randint(0, W), random.randint(580, 1080)
        r = random.randint(2, 7)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(168, 128, 84))
        d.line((x, y - r - 8, x, y - r), fill=(140, 120, 96), width=1)
    blobs(d, 360, 1150, 420, 60, 300, (96, 70, 44), 6, 22)
    img = seam(img, 560, (220, 240, 255))
    caption(img, "ఆ తర్వాత మిగిలిన మడ్డి అడుగున కూర్చుంటుంది.", 1100, te(26))
    return tag(img, "HYD · 0:55  Signature: the blowers stop",
               ["Roar → silence. The boiling basin turns to a mirror of the sky,",
                "and underneath, the flocs fall like snow. SBR, honestly shown."])


def hyd6():
    img = Image.new("RGB", (W, H))
    vgrad(img, (0, 54, W, 620), (255, 196, 120), (210, 170, 140))
    img = glow(img, (180, 300), 120, (255, 230, 170), 150)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 470, W, 500), fill=(120, 110, 100))  # Nagole bridge deck
    for x in range(30, W, 110):
        d.rectangle((x, 500, x + 24, 640), fill=(110, 100, 92))
    vgrad(img, (0, 620, W, 1188), (130, 130, 110), (70, 76, 60))
    d = ImageDraw.Draw(img)
    for y in range(630, 1180, 18):
        d.line((random.randint(0, 250), y, random.randint(320, W), y), fill=(170, 166, 140), width=1)
    for x, y in [(120, 760), (220, 800), (520, 740)]:  # egrets
        d.ellipse((x, y, x + 36, y + 20), fill=(250, 250, 248))
        d.line((x + 30, y + 4, x + 44, y - 26), fill=(250, 250, 248), width=4)
        d.line((x + 12, y + 20, x + 10, y + 50), fill=(40, 40, 40), width=2)
    caption(img, "ఇలా శుద్ధి చేసిన నీళ్లు తిరిగి మూసీ నదిలోకి", 1100, te(26))
    return tag(img, "HYD · 1:03  The Musi at golden hour",
               ["The seam is gone. Real Musi footage near Nagole bridge: egrets, haze.",
                "Then the monsoon: the LB Nagar road floods and the seam breaks."])


FRAMES = [("nyc_1_opening", nyc1), ("nyc_2_underground", nyc2), ("nyc_3_east_river", nyc3),
          ("nyc_4_micro", nyc4), ("nyc_5_river", nyc5), ("nyc_6_overflow", nyc6),
          ("hyd_1_opening", hyd1), ("hyd_2_underground", hyd2), ("hyd_3_tankers", hyd3),
          ("hyd_4_micro", hyd4), ("hyd_5_mirror_snow", hyd5), ("hyd_6_musi", hyd6)]

if __name__ == "__main__":
    imgs = {}
    for name, fn in FRAMES:
        im = grain(fn(), 7)
        im.save(f"{OUT}/{name}.png")
        imgs[name] = im
    for city in ("nyc", "hyd"):
        names = [n for n, _ in FRAMES if n.startswith(city)]
        sw, sh = W // 2, H // 2
        sheet = Image.new("RGB", (sw * 3 + 40, sh * 2 + 30), (10, 10, 10))
        for i, n in enumerate(names):
            sheet.paste(imgs[n].resize((sw, sh), Image.LANCZOS), (10 + (i % 3) * (sw + 10), 10 + (i // 3) * (sh + 10)))
        sheet.save(f"{OUT}/storyboard_{city}.png")
