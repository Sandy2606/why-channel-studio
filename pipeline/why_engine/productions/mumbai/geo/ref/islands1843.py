"""Island outlines from the 1843 Murphy map (public domain), registered onto the world (fit1843.json). Replaces the CC BY-SA TIFR tracing."""
import cv2, json, numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union
i = cv2.imread('/home/claude/mumbai/assets_in/maps/1843_Murphy_Map_of_Island_of_Bombay_and_Colaba.png'); Hm, Wm = i.shape[:2]
hsv = cv2.cvtColor(i, cv2.COLOR_BGR2HSV)
m = ((hsv[..., 1] > 60) & (hsv[..., 2] < 250)).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
m[:int(Hm * .13)] = 0; m[:, int(Wm * .84):] = 0; m[:int(Hm * .25), :int(Wm * .22)] = 0
m[int(Hm * .74):, :int(Wm * .45)] = 0                                    # title block (Colaba sits right of it)
A = np.array(json.load(open('fit1843.json'))['A'])
cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
polys = []
for c in cs:
    if cv2.contourArea(c) < 1500: continue
    pts = c[:, 0, :].astype(float); w = (A[:, :2] @ pts.T).T + A[:, 2]
    polys.append(Polygon(w).buffer(0).simplify(1.0))
old = json.load(open('svg_islands_world.json'))['islands']
out = {}
for k, v in old.items():
    ref = Polygon(v).buffer(0); best = max(polys, key=lambda p: p.intersection(ref).area)
    if best.intersection(ref).area > .2 * ref.area: out[k] = best
# a 1843 contour can hold two islands joined by the map's dotted lines/labels: cut each back to its own neighbourhood
for k in list(out):
    ref = Polygon(old[k]).buffer(0); out[k] = out[k].intersection(ref.buffer(35)).buffer(0)
    if out[k].geom_type == 'MultiPolygon': out[k] = max(out[k].geoms, key=lambda q: q.area)
for k in old:
    if k not in out: out[k] = Polygon(old[k]).buffer(0); print('fallback', k)
print({k: round(v.area) for k, v in out.items()})
json.dump({'islands': {k: [[round(x, 1), round(y, 1)] for x, y in v.exterior.coords] for k, v in out.items()}, 'source': '1843 Murphy map (public domain), registered to the BMC ward outline'}, open('islands_1843_world.json', 'w'))
