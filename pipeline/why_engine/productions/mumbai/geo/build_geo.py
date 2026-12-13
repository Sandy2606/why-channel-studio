"""Mumbai world geography from real data.
Modern Island City outline = union of BMC wards A–G (DataMeet, CC BY-SA 2.5 IN).
The seven islands and the reclamation zones are hand-drawn reconstructions inside that outline (approximate, see sources in
videos/2026-12-19_mumbai-islands/production_brief.md); they are clipped to the modern coast so everything we build ends on the real shape.
Writes ../media/geo.js: grid heights/masks (base64) and world-space polygons for the film.
World units: 1 unit = 10 m; x east, z south; origin at 72.838 E, 18.975 N."""
import json, base64, sys
import numpy as np
from shapely.geometry import shape, Polygon, MultiPolygon, LineString, Point, box, mapping
from shapely.ops import unary_union
from shapely.prepared import prep
from scipy import ndimage
from matplotlib.path import Path as MPath

WARDS = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/datameet/municipal_spatial_data/Mumbai/BMC_Wards.geojson'
LON0, LAT0, KX, KZ = 72.838, 18.975, 10530.0, 11070.0
def w(lon, lat): return ((lon - LON0) * KX, -(lat - LAT0) * KZ)
def W(poly): return Polygon([w(*c) for c in poly])
def to_world(g):
    from shapely.ops import transform
    return transform(lambda x, y, z=None: ((np.asarray(x) - LON0) * KX, -(np.asarray(y) - LAT0) * KZ), g)

d = json.load(open(WARDS))
city_ll = unary_union([shape(f['geometry']).buffer(0) for f in d['features'] if f['properties']['name'] in ('A', 'B', 'C', 'D', 'E', 'F/N', 'F/S', 'G/N', 'G/S')])
city_ll = city_ll.buffer(.0004).buffer(-.0004)
city = to_world(city_ll).simplify(2.0)
if city.geom_type == 'MultiPolygon': city = max(city.geoms, key=lambda g: g.area)

# --- the seven islands (approximate reconstruction, lon/lat)
ISL_LL = {
    'colaba':   [(72.806, 18.900), (72.812, 18.892), (72.822, 18.896), (72.829, 18.905), (72.827, 18.913), (72.818, 18.914), (72.810, 18.908)],
    'owi':      [(72.822, 18.9175), (72.830, 18.9165), (72.834, 18.922), (72.829, 18.926), (72.822, 18.9235)],
    'bombay':   [(72.836, 18.926), (72.842, 18.935), (72.845, 18.950), (72.842, 18.962), (72.833, 18.964), (72.822, 18.967), (72.812, 18.972),
                 (72.804, 18.968), (72.798, 18.958), (72.792, 18.948), (72.800, 18.946), (72.808, 18.951), (72.815, 18.949), (72.821, 18.943),
                 (72.825, 18.935), (72.830, 18.928)],
    'mazagaon': [(72.844, 18.966), (72.852, 18.963), (72.858, 18.972), (72.854, 18.982), (72.846, 18.980), (72.843, 18.972)],
    'worli':    [(72.810, 18.990), (72.819, 18.991), (72.823, 19.004), (72.822, 19.019), (72.815, 19.025), (72.809, 19.011), (72.808, 18.999)],
    'parel':    [(72.834, 18.988), (72.848, 18.985), (72.858, 18.992), (72.866, 19.010), (72.871, 19.030), (72.867, 19.044), (72.855, 19.045),
                 (72.845, 19.034), (72.838, 19.015), (72.833, 19.000)],
    'mahim':    [(72.829, 19.030), (72.840, 19.034), (72.846, 19.046), (72.842, 19.053), (72.834, 19.051), (72.827, 19.041)],
}
def organic(poly, amp, wl, seed, step=3.0):
    """Resample the outline and push it in/out with smooth noise, then round it: no straight ruler edges."""
    r = np.random.default_rng(seed); ring = LineString(poly.exterior.coords); n = max(24, int(ring.length / step))
    ph = r.uniform(0, 6.28, 3); out = []
    for i in range(n):
        u = i / n; p0 = ring.interpolate(u, normalized=True); p1 = ring.interpolate((u + 1e-3) % 1, normalized=True)
        tx, tz = p1.x - p0.x, p1.y - p0.y; L = np.hypot(tx, tz) or 1; nx, nz_ = -tz / L, tx / L
        s_ = u * ring.length / wl * 6.28
        off = amp * (.55 * np.sin(s_ + ph[0]) + .3 * np.sin(2.3 * s_ + ph[1]) + .15 * np.sin(5.1 * s_ + ph[2]))
        out.append((p0.x + nx * off, p0.y + nz_ * off))
    g = Polygon(out).buffer(0)
    g = g.buffer(amp * .6).buffer(-amp * 1.2).buffer(amp * .6)
    return max(g.geoms, key=lambda q: q.area) if g.geom_type == 'MultiPolygon' else g
# v3: the islands are traced from the 1843 Murphy map (public domain; ref/fit1843.py registers it onto today's coast, IoU 0.73 with the
# first fit). The hand-drawn ISL_LL above only names the islands.
SVGI = json.load(open(sys.argv[4] if len(sys.argv) > 4 else '/home/claude/mumbai/ref/islands_1843_world.json'))['islands']   # traced from the public-domain 1843 map, registered onto the ward outline
isl = {k: Polygon(SVGI[k]).buffer(3).buffer(-3).intersection(city.buffer(6)).buffer(0) for k in ISL_LL}
isl = {k: (max(g.geoms, key=lambda q: q.area) if g.geom_type == 'MultiPolygon' else g) for k, g in isl.items()}
rocks = Polygon()
# keep the islands apart (the 1843 map's dotted joins and labels can touch): every pair gets a channel of open water
names_ = list(isl)
for ia in range(len(names_)):
    for ib in range(ia + 1, len(names_)):
        a_, b_ = names_[ia], names_[ib]
        if isl[a_].distance(isl[b_]) < 14:
            cut = isl[a_].buffer(7).intersection(isl[b_].buffer(7)).buffer(10)
            isl[a_] = isl[a_].difference(cut).buffer(0); isl[b_] = isl[b_].difference(cut).buffer(0)
            isl[a_] = max(isl[a_].geoms, key=lambda q: q.area) if isl[a_].geom_type == 'MultiPolygon' else isl[a_]
            isl[b_] = max(isl[b_].geoms, key=lambda q: q.area) if isl[b_].geom_type == 'MultiPolygon' else isl[b_]
            print('separated', a_, b_)
isl = {k: (max(g.geoms, key=lambda q: q.area) if g.geom_type == 'MultiPolygon' else g) for k, g in isl.items()}
islands = unary_union(list(isl.values()) + [rocks])
reclaim = city.difference(islands).buffer(0)

# --- reclamation zones, in order of precedence (each takes what the earlier ones left)
coast = city.exterior
bb_band = city.intersection(coast.buffer(24)).intersection(W([(72.80, 18.921), (72.829, 18.921), (72.829, 18.957), (72.80, 18.957)]))
# derived from the islands: the wall closes the Great Breach between Bombay's north-west arm and Worli's south tip
bw = [c for c in isl['bombay'].exterior.coords if c[0] < -120]; A = min(bw, key=lambda c: c[1])
B = max(isl['worli'].exterior.coords, key=lambda c: c[1])
WALL = [(A[0] - 6, A[1] + 4), (B[0] - 6, B[1] - 4)]
from shapely.geometry import box as _box
def near(a, b):
    from shapely.ops import nearest_points
    p1, p2 = nearest_points(a, b); return ((p1.x + p2.x) / 2, (p1.y + p2.y) / 2)
G1P = near(isl['bombay'], isl['mazagaon'])
bz = isl['bombay'].bounds
FLATS_W = float(sys.argv[3]) if len(sys.argv) > 3 else 150
ZW = [
    ('bb', bb_band),
    ('cause', _box(-700, bz[3] - 70, 200, 1100)),
    ('g1', Point(G1P).buffer(70)),
    ('flats', _box(min(A[0], B[0]) - 20, B[1] - 10, min(A[0], B[0]) + FLATS_W, A[1] + 10)),
    ('docks', _box(0, 150, 400, bz[3] - 70)),
    ('marsh', _box(-700, -1100, 60, 1100)),
    ('marsh2', _box(0, -1100, 800, 1100)),
]
left = reclaim; zones = {}
for k_, (name, g) in enumerate(ZW):
    g = g if name == 'bb' else organic(g, 14, 240, 40 + k_)
    z = left.intersection(g).buffer(0); zones[name] = z; left = left.difference(z).buffer(0)
zones['misc'] = left
for k, z in zones.items(): print(f'{k:7s} {z.area / 1e4 * 1e2:8.1f} ha')   # unit^2 = 100 m^2
print('wall land', round(zones['flats'].area * 100 / 4046.86), 'acres')

# --- grid
X0, X1, Z0, Z1, STEP = -620, 620, -960, 1000, 5
xs = np.arange(X0, X1 + .1, STEP); zs = np.arange(Z0, Z1 + .1, STEP); NX, NZ = len(xs), len(zs)
GX, GZ = np.meshgrid(xs, zs); pts = np.c_[GX.ravel(), GZ.ravel()]
def raster(g):
    m = np.zeros(len(pts), bool)
    for p in (g.geoms if hasattr(g, 'geoms') else [g]):
        if p.is_empty or p.geom_type != 'Polygon': continue
        path = MPath(np.asarray(p.exterior.coords)); m |= path.contains_points(pts)
        for h in p.interiors: m &= ~MPath(np.asarray(h.coords)).contains_points(pts)
    return m.reshape(NZ, NX)
def soft(m, feather):  # 1 inside, fading to 0 over `feather` units outside
    dist = ndimage.distance_transform_edt(~m) * STEP
    return np.clip(1 - dist / feather, 0, 1)
def inside_dist(m): return ndimage.distance_transform_edt(m) * STEP

m_isl = raster(islands); m_city = raster(city)
d_out = ndimage.distance_transform_edt(~m_isl) * STEP; d_in = inside_dist(m_isl)
rng = np.random.default_rng(7)
nz = (np.sin(GX * .031) * np.cos(GZ * .027) * .5 + np.sin(GX * .09 + GZ * .07) * .25)
# islands: gentle land; sea: shallow shelf around the coast, then deeper
h = np.where(m_isl, 1.7 + np.minimum(d_in, 30) * .03 + nz * .35, np.maximum(-7.5, 1.2 - d_out * .09 - np.maximum(0, d_out - 25) * .05))
# the reclaimable shallows between the islands are tidal flats (just below normal water, exposed at low tide)
m_rec = raster(reclaim)
flat = np.where(m_rec, -1.05 + nz * .2, 0)
fsoft = soft(m_rec, 30)
h = np.where(m_isl, h, np.where(m_rec, flat, h * (1 - fsoft) + (-1.1) * fsoft))
HILLS_LL = [(72.799, 18.953, 70, 24), (72.808, 18.966, 42, 15), (72.840, 18.960, 28, 7), (72.816, 19.015, 34, 9), (72.850, 18.972, 26, 8),
            (72.857, 19.001, 38, 10), (72.862, 19.031, 30, 7), (72.818, 18.900, 22, 3)]
for lon, lat, r, hh in HILLS_LL:
    x, z = w(lon, lat); q = np.hypot(GX - x, GZ - z) / r
    h += np.where((q < 1) & m_isl, hh * (np.cos(q * np.pi) * .5 + .5), 0)
# the hill we cut for fill (Parel side, next to the marsh) — illustrative
pc = isl['parel']; cx_, cz_ = pc.centroid.x, pc.centroid.y
HCR, HCH = 40, 20
inner = pc.buffer(-HCR * .8); cands = [(cx_ - dx, cz_ + dz) for dx in range(0, 200, 10) for dz in range(-60, 140, 20)]
HC = next((c for c in sorted(cands, key=lambda c: -(cx_ - c[0]) + .2 * abs(c[1] - cz_ - 40)) if inner.contains(Point(c))), (cx_, cz_))
q = np.hypot(GX - HC[0], GZ - HC[1]) / HCR; m_hill = np.where(q < 1, np.cos(q * np.pi) * .5 + .5, 0) * m_isl
h += HCH * m_hill
# the Great Breach: a deeper channel through the gap between Bombay and Worli
BR = organic(W([(72.800, 18.9725), (72.816, 18.9745), (72.816, 18.9835), (72.800, 18.9885)]), 8, 120, 5).intersection(reclaim.union(box(-700, -500, -240, 200).difference(city)))
m_br = raster(BR); br_soft = soft(m_br, 18) * (~m_isl)
h = h * (1 - br_soft) + (-3.2 + nz * .3) * br_soft

masks = {k: soft(raster(z), 6) * (~m_isl) for k, z in zones.items()}
# --- the land around the story (Salsette to the north, the mainland to the east): fixed, muted, from Natural Earth 10m
ne = json.load(open('/home/claude/mumbai/ref/ne_10m_admin_0_countries.geojson'))
ind = next(shape(f['geometry']).buffer(0) for f in ne['features'] if f['properties'].get('ADM0_A3') == 'IND')
from shapely.geometry import box as bbox
outer_ll = ind.intersection(bbox(72.70, 18.80, 73.35, 19.45)).difference(city_ll.buffer(.0045))
outer_ll = unary_union([q for q in (outer_ll.geoms if hasattr(outer_ll, 'geoms') else [outer_ll]) if (q.centroid.y > 19.045 or q.centroid.x > 72.89) and q.area > 2e-5])
outer = to_world(outer_ll).buffer(0)
outer_coords = [[[round(x, 1), round(y, 1)] for x, y in p.exterior.coords] for p in (outer.geoms if hasattr(outer, 'geoms') else [outer]) if p.area > 500]
print('outer polys', len(outer_coords), [len(p) for p in outer_coords])
# --- export
def b64(a, dt): return base64.b64encode(np.ascontiguousarray(a, dt).tobytes()).decode()
def coords(g, tol=1.5):
    g = g.simplify(tol); out = []
    for p in (g.geoms if hasattr(g, 'geoms') else [g]):
        if p.geom_type == 'Polygon' and p.area > 40: out.append([[round(x, 1), round(y, 1)] for x, y in p.exterior.coords])
    return out
# Marine Drive: the modern Back Bay coastline from Nariman Point to Chowpatty
seg = [c for c in city.exterior.coords if -260 < c[0] < -100 and 200 < c[1] < 560]
# order from south (Nariman Point) to north (Chowpatty) along the coast
cs = list(city.exterior.coords); idx = [i for i, c in enumerate(cs) if -260 < c[0] < -95 and 205 < c[1] < 570]
arc = [cs[i] for i in range(min(idx), max(idx) + 1)]
if arc[0][1] < arc[-1][1]: arc = arc[::-1]
arc = LineString(arc).simplify(2).coords[:]
print('wall', WALL)
geo = {
    'grid': {'X0': X0, 'X1': X1, 'Z0': Z0, 'Z1': Z1, 'STEP': STEP, 'NX': NX, 'NZ': NZ},
    'h': b64(np.round(h * 100), np.int16), 'nz': b64(np.round(nz * 100), np.int16),
    'isl': b64(m_isl, np.uint8), 'city': b64(m_city, np.uint8),
    'hill': b64(np.round(m_hill * 255), np.uint8), 'hillH': HCH, 'hillC': [round(HC[0], 1), round(HC[1], 1)], 'hillR': HCR,
    'masks': {k: b64(np.round(v * 255), np.uint8) for k, v in masks.items()},
    'ISL': {k: coords(g)[0] for k, g in isl.items()},
    'CITY': coords(city, 1.0)[0],
    'ZONES': {k: coords(z, 2) for k, z in zones.items()},
    'ARC': [[round(x, 1), round(y, 1)] for x, y in arc],
    'WALL': [[round(x, 1), round(y, 1)] for x, y in WALL],
    'OUTER': outer_coords,
    'POI': {'fort': [round(v, 1) for v in max(isl['bombay'].exterior.coords, key=lambda c: c[1] + .3 * c[0])], 'g1': [round(v, 1) for v in G1P],
            'mandvi': [round(v, 1) for v in max([c for c in isl['bombay'].exterior.coords if c[1] < G1P[1] + 200], key=lambda c: c[0])],
            'worliN': [round(v, 1) for v in min(isl['worli'].exterior.coords, key=lambda c: c[1])], 'colabaS': [round(v, 1) for v in max(isl['colaba'].exterior.coords, key=lambda c: c[1])],
            'mahim': [round(v, 1) for v in isl['mahim'].centroid.coords[0]], 'bombayS': [round(bz[0], 1), round(bz[3], 1)]},
    'll': {'lon0': LON0, 'lat0': LAT0, 'kx': KX, 'kz': KZ},
}
out = sys.argv[2] if len(sys.argv) > 2 else '../media/geo.js'
open(out, 'w').write('window.MB_GEO=' + json.dumps(geo, separators=(',', ':')) + ';\n')
print('grid', NX, NZ, 'arc pts', len(arc), 'wall', geo['WALL'], 'bytes', len(open(out).read()))
# preview
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6, 9.5))
ax.imshow(h, extent=[X0, X1, Z1, Z0], cmap='terrain', vmin=-8, vmax=26)
cols = {'bb': 'magenta', 'cause': 'orange', 'g1': 'red', 'docks': 'purple', 'flats': 'yellow', 'marsh': 'cyan', 'marsh2': 'blue', 'misc': 'white'}
for k, z in zones.items():
    for p in coords(z, 2): ax.plot(*np.array(p).T, color=cols[k], lw=.8)
for k, p in geo['ISL'].items(): ax.plot(*np.array(p).T, 'k-', lw=1.2); c = np.mean(p, 0); ax.text(c[0], c[1], k, fontsize=7)
ax.plot(*np.array(geo['ARC']).T, 'r-', lw=2); ax.plot(*np.array(geo['WALL']).T, 'k-', lw=3)
fig.savefig(out.replace('.js', '_preview.png'), dpi=100)
