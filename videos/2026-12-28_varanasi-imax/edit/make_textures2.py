"""Screen pictures made from renders: graded B2 for the D2 cinema screen, and the director's-monitor picture
(B2 with true-width frame guides for 2.39, 1.90 and 1.43)."""
import sys, numpy as np, cv2
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from grade import grade, to8, load
from PIL import Image, ImageDraw, ImageFont
T = sys.argv[1]
b2 = to8(grade(load(f"{T}/../b2.raw", 1500, 1049), 1.5, .15, .25, .02))
Image.fromarray(b2).save(f"{T}/b2.ppm"); Image.fromarray(b2).save(f"{T}/b2.png")
m = b2.astype(np.float32) / 255 * .92
W, H = 1500, 1049
def band(ratio): h = W / ratio; return int(round((H - h) / 2)), int(round((H + h) / 2))
im = Image.fromarray((m * 255).astype(np.uint8)); d = ImageDraw.Draw(im)
f = ImageFont.truetype("/home/claude/fonts/library/English/Montserrat/Montserrat[wght].ttf", 36)
try: f.set_variation_by_name(b"SemiBold")
except Exception: pass
for ratio, col in ((2.39, (255, 255, 255)), (1.90, (255, 214, 64)), (1.43, (90, 200, 255))):
    y0, y1 = band(ratio); y1 -= 1
    lw = 5
    d.rectangle([lw // 2, y0 + lw // 2, W - 1 - lw // 2, y1 - lw // 2], outline=col, width=lw)
    d.text((W - 24, y0 + 14), f"{ratio:.2f}", font=f, fill=col, anchor="ra")
# monitor HUD
d.text((24, 18), "A CAM", font=f, fill=(230, 230, 230)); d.text((24, H - 54), "1.43  FULL FRAME", font=f, fill=(90, 200, 255))
im.save(f"{T}/monitor.ppm"); im.save(f"{T}/monitor.png")
print("ok")
