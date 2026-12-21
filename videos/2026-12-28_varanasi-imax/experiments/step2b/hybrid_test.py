"""Step 2B hybrid-plate integration TEST (not for production): the sky and everything beyond ~1.8 km in our B2_v3 render
is replaced by the matching region of the approved Gemini concept, with Gemini's king painted out first (OpenCV inpaint).
Everything nearer (rock, king, both armies, gorge, near plateau) stays our real 3D render."""
import os, sys, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from compose_v3 import aux, OUT, W, H, tag
p2 = cv2.cvtColor(cv2.imread(f"{OUT}/B2_v3_frame_1080x755.png"), cv2.COLOR_BGR2RGB)
gem = cv2.cvtColor(cv2.imread(f"{HERE}/ref/gemini_B2_143.png"), cv2.COLOR_BGR2RGB)
gem = cv2.resize(gem, (W, H), interpolation=cv2.INTER_AREA)
s = W / 2145.0
poly = np.int32([[x * s, y * s] for x, y in [(1585, 60), (1690, 40), (1800, 330), (1790, 470), (2000, 690), (2010, 1010), (1430, 1010), (1440, 440), (1515, 300)]])
km = np.zeros((H, W), np.uint8); cv2.fillPoly(km, [poly], 255)
plate = cv2.inpaint(gem, km, 12, cv2.INPAINT_TELEA)
ax = aux("b2"); far = np.clip(ax[..., 0] + (ax[..., 1] > 1800).astype(np.float32), 0, 1)
far = cv2.GaussianBlur(far, (0, 0), 1.2)[..., None]
hyb = (p2 * (1 - far) + plate * far).astype(np.uint8)
cv2.imwrite(f"{OUT}/TEST_hybrid_plate_B2.png", cv2.cvtColor(tag(hyb, "TEST ONLY: sky + far distance from the Gemini concept (its king painted out); rest is our 3D render", 735, 18), cv2.COLOR_RGB2BGR))
cv2.imwrite(f"{OUT}/TEST_hybrid_standin_plate.png", cv2.cvtColor(plate, cv2.COLOR_RGB2BGR))
print("far-plate coverage of the frame: %.1f%%" % (100 * float(far.mean())))
