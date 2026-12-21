"""Screen pictures for the Varanasi IMAX stills: a dawn ghats illustration (our own drawing) and title cards
with Telugu/English lettering. Writes 8-bit PPM (for the renderer) and PNG previews into the given folder."""
import sys, math, os, numpy as np, cairo, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FL = "/home/claude/fonts/library"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/vr/tex"
os.makedirs(OUT, exist_ok=True)
W, H = 1430, 1000                     # 1.43 frame
rng = np.random.default_rng(7)

def font(rel, px, var=None):
    f = ImageFont.truetype(f"{FL}/{rel}", px, layout_engine=ImageFont.Layout.RAQM)
    if var:
        try: f.set_variation_by_name(var)
        except Exception: pass
    return f

def find(dirname, *keys):
    d = f"{FL}/{dirname}"
    files = sorted((fn for fn in os.listdir(d) if fn.lower().endswith((".ttf", ".otf"))), key=lambda n: "italic" in n.lower())
    for fn in files:
        if all(k.lower() in fn.lower() for k in keys):
            return f"{dirname}/{fn}"
    for fn in files:
        if True:
            return f"{dirname}/{fn}"

def ghats(w=W * 2, h=H * 2):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s)
    hz = h * .55                                         # horizon
    g = cairo.LinearGradient(0, 0, 0, hz)
    for t, col in ((0, (.03, .06, .16)), (.45, (.12, .16, .36)), (.78, (.62, .36, .30)), (1, (1.0, .66, .32))):
        g.add_color_stop_rgb(t, *col)
    c.rectangle(0, 0, w, hz); c.set_source(g); c.fill()
    sun = cairo.RadialGradient(w * .62, hz, 0, w * .62, hz, w * .45)
    sun.add_color_stop_rgba(0, 1, .85, .55, .9); sun.add_color_stop_rgba(.15, 1, .62, .3, .35); sun.add_color_stop_rgba(1, 1, .5, .2, 0)
    c.rectangle(0, 0, w, hz); c.set_source(sun); c.fill()
    # temples and buildings along the ghats, back to front
    def tower(x, base, wd, ht, col):
        c.move_to(x - wd / 2, base)
        c.curve_to(x - wd * .52, base - ht * .55, x - wd * .18, base - ht * .92, x, base - ht)
        c.curve_to(x + wd * .18, base - ht * .92, x + wd * .52, base - ht * .55, x + wd / 2, base)
        c.close_path(); c.set_source_rgb(*col); c.fill()
        c.move_to(x, base - ht); c.line_to(x, base - ht - ht * .12); c.set_line_width(max(2, wd * .02)); c.stroke()
        c.move_to(x, base - ht - ht * .12); c.line_to(x + wd * .22, base - ht - ht * .08); c.line_to(x, base - ht - ht * .04)
        c.set_source_rgb(1, .55, .2); c.fill()
    layers = [(hz - 10, .55, (.30, .20, .24)), (hz + 18, .8, (.20, .13, .16)), (hz + 40, 1.0, (.13, .08, .10))]
    for base, sc, col in layers:
        x = -40
        while x < w + 60:
            bw = rng.uniform(60, 150) * sc; bh = rng.uniform(80, 220) * sc
            c.rectangle(x, base - bh, bw, bh + 80); c.set_source_rgb(*col); c.fill()
            for k in range(int(bh // (26 * sc))):                       # lit windows
                if rng.random() < .35:
                    c.rectangle(x + rng.uniform(.1, .7) * bw, base - bh + k * 26 * sc + 8, 7 * sc, 10 * sc)
                    c.set_source_rgba(1, .7, .35, .85); c.fill()
            if rng.random() < .45:
                tower(x + bw / 2, base - bh, bw * rng.uniform(.6, .9), bh * rng.uniform(.7, 1.3), col)
            x += bw + rng.uniform(0, 30) * sc
    # the steps of the ghats
    top = hz + 40
    for k in range(16):
        y0 = top + k * (h * .012); col = .32 + .025 * (k % 2)
        c.rectangle(0, y0, w, h * .012 + 1); c.set_source_rgb(col * 1.25, col * .82, col * .58); c.fill()
    river = top + 16 * h * .012
    g2 = cairo.LinearGradient(0, river, 0, h)
    g2.add_color_stop_rgb(0, .85, .52, .30); g2.add_color_stop_rgb(.35, .28, .20, .30); g2.add_color_stop_rgb(1, .05, .07, .15)
    c.rectangle(0, river, w, h - river); c.set_source(g2); c.fill()
    arr = np.ndarray((h, w, 4), np.uint8, s.get_data()).copy()
    # reflection of the skyline with ripples
    rv = int(river); ref = arr[max(0, 2 * rv - h):rv][::-1].astype(np.float32)
    rows = min(ref.shape[0], h - rv)
    for i in range(rows):
        sh = int(6 * math.sin(i * .25) + 4 * math.sin(i * .07))
        arr[rv + i] = (arr[rv + i] * .55 + np.roll(ref[i], sh, axis=0) * .45 * (1 - i / rows * .7)).astype(np.uint8)
    img = arr[..., :3][..., ::-1].astype(np.float32) / 255     # BGRA -> RGB
    # diyas: lamps on the steps and floating on the river
    glow = np.zeros_like(img)
    for _ in range(420):
        x = rng.uniform(0, w); y = rng.uniform(top, h * .97); r = rng.uniform(1.5, 4.5) * (1 + (y - top) / h)
        cv2.circle(glow, (int(x), int(y)), int(r), (1, .62, .25), -1, cv2.LINE_AA)
    glow = glow + cv2.GaussianBlur(glow, (0, 0), 9) * 2.2
    img = np.clip(img + glow * .9, 0, 1)
    return cv2.resize(img, (W, H), interpolation=cv2.INTER_AREA)

def text_layer(size, items):
    """items: list of (text, fontpath, px, var, y_center, kind) ; kind 'gold' or 'blue' or 'white'. Returns RGB float + alpha."""
    w, h = size
    rgb = np.zeros((h, w, 3), np.float32); alpha = np.zeros((h, w), np.float32)
    for text, fp, px, var, yc, kind, track in items:
        f = font(fp, px, var)
        im = Image.new("L", (w, h), 0); d = ImageDraw.Draw(im)
        if track:
            widths = [d.textlength(ch, font=f) for ch in text]; tw = sum(widths) + track * (len(text) - 1)
            x = (w - tw) / 2
            for ch, cw in zip(text, widths):
                d.text((x, yc), ch, font=f, fill=255, anchor="lm"); x += cw + track
        else:
            d.text((w / 2, yc), text, font=f, fill=255, anchor="mm")
        a = np.asarray(im, np.float32) / 255
        ys, xs = np.where(a > .1)
        y0, y1 = (ys.min(), ys.max()) if len(ys) else (0, 1)
        t = np.clip((np.arange(h) - y0) / max(1, y1 - y0), 0, 1)[:, None]
        if kind == "gold":
            base = np.stack([.98 - .10 * t, .78 - .36 * t, .34 - .24 * t], -1) * .92
            hi = np.exp(-((t - .38) / .08) ** 2)[..., None] * np.array([.25, .22, .14])
            col = np.clip(base + hi, 0, 1) * np.ones((h, w, 1))
            glowc = np.array([1, .55, .15])
        elif kind == "blue":
            col = np.ones((h, w, 3)) * np.array([.55, .80, 1.0]); glowc = np.array([.15, .45, 1.0])
        else:
            col = np.ones((h, w, 3)) * .95; glowc = np.array([.8, .8, .8])
        g = cv2.GaussianBlur(a, (0, 0), px * .18)
        rgb = rgb * (1 - g[..., None] * .35) + g[..., None] * glowc * .35
        rgb = rgb * (1 - a[..., None]) + col * a[..., None]
        alpha = np.maximum(alpha, np.maximum(a, g * .6))
    return rgb, alpha

def card(lang, band, gh):
    """Title card on a 1.43 frame; band = aspect ratio of the lit picture (1.43 = full)."""
    img = gh * .38 + np.array([.0, .02, .06])                      # ghats faint behind the title
    bh = int(round(W / band)); y0 = (H - bh) // 2
    te = lang == "te"
    serif = find("Telugu/NotoSerifTelugu"); sans = find("Telugu/NotoSansTelugu")
    mont = find("English/Montserrat", "Bold") or find("English/Montserrat")
    cy = H / 2
    if te:
        items = [("మహేష్ బాబు  ×  ఎస్.ఎస్. రాజమౌళి", sans, 74, b"Bold", cy - 165, "blue", 0),
                 ("వారణాసి", serif, 265, b"Black", cy + 35, "gold", 0)]
    else:
        items = [("MAHESH BABU  ×  S.S. RAJAMOULI", mont, 62, b"SemiBold", cy - 160, "blue", 0),
                 ("VARANASI", mont, 200, b"Black", cy + 30, "gold", 24)]
    rgb, a = text_layer((W, H), items)
    img = img * (1 - a[..., None]) + rgb * a[..., None]
    out = np.zeros_like(img); out[y0:y0 + bh] = img[y0:y0 + bh]
    return np.clip(out, 0, 1)

def save(name, img):
    u8 = (np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)
    Image.fromarray(u8).save(f"{OUT}/{name}.ppm"); Image.fromarray(u8).save(f"{OUT}/{name}.png")

if __name__ == "__main__":
    gh = ghats(); save("ghats", gh)
    for lang in ("te", "en"):
        save(f"title_{lang}_band", card(lang, 2.2, gh))
        save(f"title_{lang}_full", card(lang, 1.43, gh))
    print("ok", OUT)
