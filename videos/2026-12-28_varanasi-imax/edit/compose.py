"""Composite and finish the Varanasi key stills: crisp screen pictures re-projected over the render (using the renderer's
screen mask and projected corners), grade, phone layout for the battlefield band, and small Telugu labels."""
import sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from grade import grade, to8, load

FL = "/home/claude/fonts/library"
def lin(path):
    a = cv2.cvtColor(cv2.imread(path, cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB).astype(np.float32) / 255
    return a ** 2.2

def crisp(render, mask, corners, tex, k, ss=2):
    h, w = render.shape[:2]
    th, tw = tex.shape[:2]
    src = np.float32([[0, 0], [tw, 0], [tw, th], [0, th]])
    dst = np.float32(corners).reshape(4, 2) * ss
    M = cv2.getPerspectiveTransform(src, dst)
    big = cv2.warpPerspective(tex, M, (w * ss, h * ss), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    warped = cv2.resize(big, (w, h), interpolation=cv2.INTER_AREA) * k
    m = mask[..., None]
    return render * (1 - m) + warped * m

def label(img8, text, y=150, px=44, x=None):
    im = Image.fromarray(img8); d = ImageDraw.Draw(im, "RGBA")
    f = ImageFont.truetype(f"{FL}/Telugu/NotoSansTelugu/NotoSansTelugu[wdth,wght].ttf", px, layout_engine=ImageFont.Layout.RAQM)
    try: f.set_variation_by_name(b"SemiBold")
    except Exception: pass
    tw = d.textlength(text, font=f); x = (im.width - tw) / 2 if x is None else x
    d.rounded_rectangle([x - 22, y - px * .78, x + tw + 22, y + px * .78], radius=px * .8, fill=(0, 0, 0, 150))
    d.text((x, y), text, font=f, fill=(255, 255, 255, 235), anchor="lm")
    return np.asarray(im)

def save(path, img8):
    cv2.imwrite(path, cv2.cvtColor(img8, cv2.COLOR_RGB2BGR))
