"""Step 2B: grade the master renders, add light shafts from the sun, place them on the 1080x1920 canvas at their TRUE ratios
(one master camera; B1 = rows 152-603 of the same 1080x755 frame), and write the verification images and numbers.
Inputs in /tmp/s2/fin: b1, b2, b1na (.raw + _ax.raw, 1080x755), th_b1 / th_b2 (.raw + _ax.raw, 1080x1920), *.log.
"""
import os, sys, re, json, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__))
VID = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, f"{VID}/edit")
import grade as g
from compose import label, save
from PIL import Image, ImageDraw, ImageFont

F = "/tmp/s2/fin"; OUT = f"{HERE}/out"; os.makedirs(OUT, exist_ok=True)
W, H = 1080, 755
BAND = (152, 604)      # 2.39:1 -> 1080 x 452 (rows 152..603), centred in the 755-row 1.43 frame
B190 = (94, 662)       # 1.90:1 -> 1080 x 568
Y0 = 430               # top row of the screen (and of the 1.43 frame) on the 1080x1920 canvas


def raw(n, w=W, h=H): return np.fromfile(f"{F}/{n}.raw", np.float32).reshape(h, w, 3)
def aux(n, w=W, h=H): return np.fromfile(f"{F}/{n}_ax.raw", np.float32).reshape(h, w, 5)
def proj(log, key):
    m = re.search(rf"PROJ {key} ([\d.\-]+) ([\d.\-]+)", open(f"{F}/{log}.log").read()); return float(m.group(1)), float(m.group(2))


def font(px, w=b"SemiBold"):
    import glob
    f = ImageFont.truetype(glob.glob("/home/claude/**/Montserrat[[]wght[]].ttf", recursive=True)[0], px)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f


def shafts(lin, ax, sun, strength=.42):
    """Screen-space light shafts: bright sky near the sun, zoom-blurred toward the sun so mountains and clouds cut rays."""
    sky = ax[..., 0]; lum = lin.mean(2)
    d = np.hypot(*np.meshgrid(np.arange(W) - sun[0], np.arange(H) - sun[1]))
    src = lin * (sky * np.clip(lum - .55, 0, None) * np.exp(-d / 260.))[..., None]
    s2 = cv2.resize(src, (W // 2, H // 2), interpolation=cv2.INTER_AREA); acc = np.zeros_like(s2); wsum = 0
    sx, sy = sun[0] / 2, sun[1] / 2
    for k in range(48):
        sc = 1 - .0135 * k; wk = .962 ** k
        M = np.float32([[sc, 0, (1 - sc) * sx], [0, sc, (1 - sc) * sy]])
        acc += cv2.warpAffine(s2, M, (W // 2, H // 2), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT) * wk; wsum += wk
    acc = cv2.resize(acc / wsum, (W, H), interpolation=cv2.INTER_LINEAR)
    return lin + acc * strength * np.array([1.0, .82, .6], np.float32)


def finish(n, seed):
    lin = raw(n); ax = aux(n); sun = proj(n, "sun")
    lin = shafts(lin, ax, sun)
    return g.to8(g.grade(lin, 1.28, .16, .14, .05, seed, 1.0))


def canvas(pic, n, band):
    plate = g.to8(g.grade(raw(f"th_{n}", 1080, 1920), 1.15 if n == "b2" else 1.0, 0, .1, 0, 2, .5)).astype(np.float32)
    m = aux(f"th_{n}", 1080, 1920)[..., 4:5]
    scr = np.zeros((1920, 1080, 3), np.float32)
    if band: scr[Y0 + BAND[0]:Y0 + BAND[1]] = pic[BAND[0]:BAND[1]]
    else: scr[Y0:Y0 + H] = pic
    out = (plate * (1 - m) + scr * m).clip(0, 255).astype(np.uint8)
    return label(out, "మన ఉదాహరణ · వారణాసి సీన్ కాదు", 330)


def tag(img, text, y, px=34, x=None):
    im = Image.fromarray(img); d = ImageDraw.Draw(im, "RGBA"); f = font(px)
    tw = d.textlength(text, font=f); x = (im.width - tw) / 2 if x is None else x
    d.rounded_rectangle([x - 16, y - px * .8, x + tw + 16, y + px * .8], radius=px * .6, fill=(0, 0, 0, 185))
    d.text((x, y), text, font=f, fill=(255, 240, 206, 255), anchor="lm"); return np.array(im)


if __name__ == "__main__":
    rep = {}
    p1, p2 = finish("b1", 11), finish("b2", 12)
    save(f"{OUT}/B1_v3_frame_1080x452.png", p1[BAND[0]:BAND[1]]); save(f"{OUT}/B2_v3_frame_1080x755.png", p2)
    c1, c2 = canvas(p1, "b1", True), canvas(p2, "b2", False)
    save(f"{OUT}/B1_v3.png", c1); save(f"{OUT}/B2_v3.png", c2)

    # ---- A. comparison sheet: previous B2_v2, new B2_v3, Gemini reference ----
    v2 = cv2.cvtColor(cv2.imread(f"{VID}/stills/B2_v2.png"), cv2.COLOR_BGR2RGB)
    gem = cv2.cvtColor(cv2.imread(f"{HERE}/ref/gemini_B2_143.png"), cv2.COLOR_BGR2RGB)
    v2frame = v2[296:296 + 1049]          # v2 showed 1080 of the 1500-wide frame (enlarged view)
    fw, fh = 760, 531
    tiles = [cv2.resize(v2frame, (fw, int(fw * 1049 / 1080)), interpolation=cv2.INTER_AREA), cv2.resize(p2, (fw, fh), interpolation=cv2.INTER_AREA),
             cv2.resize(gem, (fw, fh), interpolation=cv2.INTER_AREA)]
    th = max(t.shape[0] for t in tiles); pad = 16
    sheet = np.full((90 + th + 70 + 960 + 40, pad + 3 * (fw + pad), 3), 14, np.uint8)
    for i, t in enumerate(tiles): sheet[90:90 + t.shape[0], pad + i * (fw + pad):pad + i * (fw + pad) + fw] = t
    names = ["Previous: Claude B2_v2 (enlarged 1.03:1 crop)", "New: Claude B2_v3 (true 1.43:1, real 3D)", "Target: Gemini concept (1.43:1, still image)"]
    im = Image.fromarray(sheet); d = ImageDraw.Draw(im)
    d.text((pad, 40), "Varanasi Short · Step 2B · battlefield reveal comparison (Dec 21 2026)", font=font(32, b"Bold"), fill=(255, 240, 206), anchor="lm")
    for i, nm in enumerate(names): d.text((pad + i * (fw + pad) + fw / 2, 90 + th + 30), nm, font=font(24), fill=(230, 230, 230), anchor="mm")
    sheet = np.asarray(im).copy()
    y = 90 + th + 70; cw = 540
    for i, (img, nm) in enumerate([(v2, "B2_v2 on the phone"), (c1, "B1_v3 on the phone (2.39:1)"), (c2, "B2_v3 on the phone (1.43:1)")]):
        x = pad + i * (fw + pad) + (fw - cw) // 2; sheet[y:y + 960, x:x + cw] = cv2.resize(img, (cw, 960), interpolation=cv2.INTER_AREA)
        sheet = tag(sheet, nm, y + 925, 22, None if False else x + 20)
    save(f"{OUT}/Step2B_comparison_sheet.png", sheet)

    # ---- B. geometry verification ----
    lb1, lb2 = raw("b1"), raw("b2"); a1, a2 = aux("b1"), aux("b2")
    moving = (a1[..., 2] + a2[..., 2] + a2[..., 3] + a1[..., 3]) > 0
    moving = cv2.dilate(moving.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    band = np.zeros((H, W), bool); band[BAND[0]:BAND[1]] = True
    dd = np.abs(lb1 - lb2).mean(2)[band & ~moving]
    rep["geometry"] = {"camera": re.search(r"CAM .*", open(f"{F}/b2.log").read()).group(0),
        "king_feet_px_B1": proj("b1", "king_feet"), "king_feet_px_B2": proj("b2", "king_feet"),
        "king_head_top_px_B1": proj("b1", "king_head_top"), "king_head_top_px_B2": proj("b2", "king_head_top"), "sun_px": proj("b2", "sun"),
        "frame_1.43": [W, H], "band_2.39_rows": [BAND[0], BAND[1] - 1, BAND[1] - BAND[0]], "band_1.90_rows": [B190[0], B190[1] - 1, B190[1] - B190[0]],
        "ratios": {"1.43": round(W / H, 4), "1.90": round(W / (B190[1] - B190[0]), 4), "2.39": round(W / (BAND[1] - BAND[0]), 4)},
        "B1_vs_B2_static_band_pixels": int(dd.size), "B1_vs_B2_static_mean_abs": float(dd.mean()), "B1_vs_B2_static_p99": float(np.percentile(dd, 99)), "B1_vs_B2_static_max": float(dd.max())}

    # ---- C. hidden army: same pose, same samples, with and without the army ----
    lna = raw("b1na"); diff = np.abs(lb1 - lna).mean(2); rel = diff / (lna.mean(2) + .05); bd = diff[BAND[0]:BAND[1]]; br = rel[BAND[0]:BAND[1]]
    rep["hidden"] = {"band_max_abs": float(bd.max()), "band_mean_abs": float(bd.mean()), "band_px_over_2pct_rel": int((br > .02).sum()), "band_px_over_10pct_rel": int((br > .10).sum()),
        "army_primary_coverage_in_band_max": float(a1[BAND[0]:BAND[1], :, 3].max()), "army_primary_coverage_in_band_px": int((a1[BAND[0]:BAND[1], :, 3] > 0).sum()),
        "first_row_with_army_pixel": int(np.argmax(a1[..., 3].max(1) > 0))}
    km = cv2.dilate((a1[..., 2] > 0).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0; dep = a1[..., 1]; skyf = a1[..., 0]
    regions = {"king": km, "near_rock_under_20m": (~km) & (dep < 20) & (skyf < .5), "terrain_enemy_sky_beyond_20m": (~km) & ((dep >= 20) | (skyf >= .5))}
    for k, msk in regions.items():
        mb = msk[BAND[0]:BAND[1]]; v = bd[mb]; r = br[mb]
        rep["hidden"]["region_" + k] = {"pixels": int(mb.sum()), "max_abs": float(v.max()) if v.size else 0, "mean_abs": float(v.mean()) if v.size else 0,
                                         "px_over_2pct_rel": int((r > .02).sum()), "px_over_10pct_rel": int((r > .10).sum())}
    hm = np.clip(rel * 10, 0, 1); hmv = (cv2.applyColorMap((hm * 255).astype(np.uint8), cv2.COLORMAP_INFERNO))[..., ::-1]
    base = (cv2.cvtColor(p1, cv2.COLOR_RGB2GRAY)[..., None] * np.ones(3) * .45).astype(np.uint8)
    vis = np.where(hm[..., None] > .02, hmv, base).astype(np.uint8)
    for yy, c in ((BAND[0], (90, 220, 255)), (BAND[1] - 1, (90, 220, 255)), (int(H * (.5 + .5 * 1.43 / 2.39 + .02)), (255, 120, 120))):
        cv2.line(vis, (0, yy), (W, yy), c, 2)
    vis = tag(vis, "B1 render with the army minus without it (x10, relative). Blue: 2.39 band. Red: army limit (band + 2%)", 40, 20)
    save(f"{OUT}/hidden_army_check.png", vis)
    json.dump(rep, open(f"{OUT}/verification.json", "w"), indent=1)
    print(json.dumps(rep, indent=1))
