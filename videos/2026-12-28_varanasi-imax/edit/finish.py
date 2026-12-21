"""Finish the eight key stills (Telugu) and the comparison sheets from the raw renders in R."""
import sys, numpy as np, cv2
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from grade import grade, to8, load
from compose import crisp, lin, label, save
from PIL import Image, ImageDraw, ImageFont
R = sys.argv[1]; O = sys.argv[2]
C = {}
for line in open(f"{R}/corners.txt"):
    p = line.split(); C[p[0]] = [float(v) for v in p[1:]]
def corners(name):
    c = C[name]; q = [(c[0], c[1]), (c[2], c[3]), (c[4], c[5]), (c[6], c[7])]
    return [q[1], q[0], q[3], q[2]] if name == "c2" else q        # the monitor's corners print right-to-left
def still(name, tex, k, ex, bl=.16, vg=.2, wm=0, lab=None, laby=190):
    r = load(f"{R}/{name}.raw", 1080, 1920); m = np.fromfile(f"{R}/{name}_m.raw", np.float32).reshape(1920, 1080)
    r = crisp(r, m, corners(name), lin(f"{R}/tex/{tex}.png"), k)
    img = to8(grade(r, ex, bl, vg, wm))
    if lab: img = label(img, lab, laby)
    save(f"{O}/{name.upper()}.png", img); return img
S = {}
S["A1"] = still("a1", "title_te_band", 3.3, 1.7, .18, .18)
S["A2"] = still("a2", "title_te_full", 3.3, 1.75, .2, .15)
S["C1"] = still("c1", "set", 3.3, 1.5, .15, .2, lab="ఉదాహరణ సెట్")
S["C2"] = still("c2", "monitor", 1.6, 1.6, .12, .25, lab="ఒకే వెడల్పు · మా డెమో")
S["D1"] = still("d1", "ghats", 2.6, 1.6, .22, .2, lab="ఉదాహరణ చిత్రం · హైదరాబాద్ లాంచ్")
S["D2"] = still("d2", "b2", 2.1, 1.6, .2, .15, .03, lab="ఊహ మాత్రమే · మన ఉదాహరణ")
# battlefield: same render camera, B1 = the 2.39 band, B2 = the full 1.43 frame, phone width crop
Y0 = 296
for nm in ("b1", "b2"):
    g = to8(grade(load(f"{R}/{nm}.raw", 1500, 1049), 1.5, .15, .0, .02))[:, 210:1290]
    can = np.full((1920, 1080, 3), 4, np.uint8)
    if nm == "b1": can[Y0 + 210:Y0 + 838] = g[210:838]
    else: can[Y0:Y0 + 1049] = g
    can = label(can, "మన ఉదాహరణ · వారణాసి సీన్ కాదు", 220)
    save(f"{O}/{nm.upper()}.png", can); S[nm.upper()] = can
# B1 vs B2 comparison with the band edges marked across both
def tag(img, text, y):
    im = Image.fromarray(img); d = ImageDraw.Draw(im)
    f = ImageFont.truetype("/home/claude/fonts/library/English/Montserrat/Montserrat[wght].ttf", 44); f.set_variation_by_name(b"Bold")
    d.text((540, y), text, font=f, fill=(255, 255, 255), anchor="mm"); return np.asarray(im)
a = S["B1"].copy(); b = S["B2"].copy()
for img in (a, b):
    for yy in (Y0 + 210, Y0 + 838):
        for x in range(0, 1080, 28): cv2.line(img, (x, yy), (x + 14, yy), (90, 200, 255), 3)
a = tag(a, "B1 · 2.39 band", 1460); b = tag(b, "B2 · 1.43, same camera", 1460)
cmp_ = np.hstack([a, np.full((1920, 24, 3), 40, np.uint8), b])
save(f"{O}/B1_vs_B2.png", cv2.resize(cmp_, (cmp_.shape[1] // 2, 960), interpolation=cv2.INTER_AREA))
# all eight
order = ["A1", "A2", "B1", "B2", "C1", "C2", "D1", "D2"]
tiles = []
for n in order:
    t = cv2.resize(S[n], (360, 640), interpolation=cv2.INTER_AREA); t = t.copy()
    cv2.rectangle(t, (0, 0), (76, 44), (0, 0, 0), -1); cv2.putText(t, n, (8, 33), cv2.FONT_HERSHEY_DUPLEX, 1.1, (255, 255, 255), 2, cv2.LINE_AA)
    tiles.append(t)
row = lambda ts: np.hstack(sum([[x, np.full((640, 12, 3), 30, np.uint8)] for x in ts], [])[:-1])
sheet = np.vstack([row(tiles[:4]), np.full((12, 360 * 4 + 36, 3), 30, np.uint8), row(tiles[4:])])
save(f"{O}/all_eight_sheet.png", sheet)
print("done")
