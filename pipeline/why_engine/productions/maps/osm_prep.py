"""OSM (© OpenStreetMap contributors, ODbL) → scene JSON for the Maps traffic city: Erragadda → SR Nagar → Ameerpet, Hyderabad.
Metres, x east, z south. Drivable roads with widths, building footprints (levels from OSM where tagged, otherwise a plausible
Hyderabad mix), shop flags near main roads, the metro viaduct, Sandeep's route (≈2 km) and the illustrative jam stretch."""
import xml.etree.ElementTree as ET, math, json, random, glob, networkx as nx
from shapely.geometry import Polygon, LineString, Point, box
from shapely.strtree import STRtree
random.seed(4)
N, WAYS = {}, {}
for f in ['ameerpet.osm'] + sorted(glob.glob('t_*.osm')):
    r = ET.parse(f).getroot()
    for n in r.findall('node'): N[n.get('id')] = (float(n.get('lon')), float(n.get('lat')))
    for w in r.findall('way'): WAYS[w.get('id')] = w
lat0, lon0 = 17.437, 78.4445; kx = 111320 * math.cos(math.radians(lat0)); ky = 110540
P = {k: (round((v[0] - lon0) * kx, 2), round(-(v[1] - lat0) * ky, 2)) for k, v in N.items()}
CLIP = box(-2300, -2700, 1300, 900)
WID = {'trunk': 22, 'trunk_link': 9, 'primary': 16, 'secondary': 13, 'tertiary': 10, 'residential': 6.5, 'living_street': 5, 'service': 4.5, 'unclassified': 7}
roads, blds, rails, G, U = [], [], [], nx.DiGraph(), nx.Graph()
for w in WAYS.values():
    tg = {t.get('k'): t.get('v') for t in w.findall('tag')}; ids = [nd.get('ref') for nd in w.findall('nd') if nd.get('ref') in P]
    if len(ids) < 2: continue
    pts = [P[i] for i in ids]
    if tg.get('railway') in ('subway', 'light_rail', 'rail', 'monorail'):
        ls = LineString(pts).intersection(CLIP)
        for g in getattr(ls, 'geoms', [ls]):
            if not g.is_empty and g.length > 30: rails.append([list(map(lambda v: round(v, 1), c)) for c in g.coords])
        continue
    if tg.get('highway') in WID:
        if tg.get('bridge') == 'yes' or tg.get('layer', '0') not in ('0',) : continue
        ow = tg.get('oneway') in ('yes', '-1') or tg.get('junction') == 'roundabout'
        if tg.get('oneway') == '-1': ids, pts = ids[::-1], pts[::-1]
        wd = WID[tg['highway']] * (0.55 if ow and tg['highway'] in ('trunk', 'primary', 'secondary') else 1)
        roads.append({'t': tg['highway'], 'w': round(wd, 1), 'p': pts, 'name': tg.get('name', ''), 'o': 1 if ow else 0})
        if tg['highway'] != 'service':
            for a, b in zip(ids, ids[1:]):
                wt = math.dist(P[a], P[b]) * (0.6 if tg['highway'] in ('trunk', 'primary', 'secondary') else 1.25)
                G.add_edge(a, b, weight=wt, w=wd, t=tg['highway'], n=tg.get('name', ''))
                if not ow: G.add_edge(b, a, weight=wt, w=wd, t=tg['highway'], n=tg.get('name', ''))
                U.add_edge(a, b, t=tg['highway'], n=tg.get('name', ''))
    elif 'building' in tg and len(pts) >= 4:
        poly = Polygon(pts)
        if not poly.is_valid or poly.area < 25 or not CLIP.contains(poly.centroid): continue
        lv = None
        if 'building:levels' in tg:
            try: lv = max(1, min(30, int(float(tg['building:levels']))))
            except ValueError: pass
        if lv is None: lv = random.choice([2, 3, 3, 4, 4, 5]) + (2 if poly.area > 600 else 0) + (random.choice([0, 3, 6]) if poly.area > 1500 else 0)
        if not poly.exterior.is_ccw: pts = pts[::-1]
        blds.append({'p': [list(p) for p in pts[:-1]], 'h': round(lv * 3.1 + random.uniform(0, 1.0), 1), 'a': round(poly.area), 'c': [poly.centroid.x, poly.centroid.y]})
main = [LineString(r['p']) for r in roads if r['t'] in ('trunk', 'primary', 'secondary', 'tertiary')]
tree = STRtree(main)
for b in blds:
    c = Point(b['c']); i = tree.nearest(c); d = main[i].distance(c)
    b['shop'] = 1 if d < 28 else 0
    del b['c']
def near(x, z, types):
    best = None
    for rd in roads:
        if rd['t'] not in types: continue
        for p in rd['p']:
            d = math.dist(p, (x, z))
            if best is None or d < best[0]: best = (d, p)
    return [k for k, v in P.items() if v == best[1] and k in G][0]
import sys
hx, hz = float(sys.argv[1]), float(sys.argv[2])
def near_dir(x, z, t='trunk'):
    best = None
    for a, b, d in G.edges(data=True):
        if d['t'] != t: continue
        (ax, az), (bx, bz) = P[a], P[b]
        if bx - ax <= 0 or bz - az <= 0: continue          # carriageway heading south-east, towards Ameerpet
        dd = math.dist(P[a], (x, z))
        if best is None or dd < best[0]: best = (dd, a)
    return best[1]
home = near(hx, hz, ('residential',)); jam0 = near_dir(-250, -450); jam1 = near_dir(250, 330)
route = nx.shortest_path(G, home, jam0, weight='weight'); jam = nx.shortest_path(G, jam0, jam1, weight='weight')
pl = lambda ids: [[*P[a], G[a][b]['w']] for a, b in zip(ids, ids[1:])] + [[*P[ids[-1]], G[ids[-2]][ids[-1]]['w']]]
MAINT = ('trunk', 'primary', 'secondary', 'tertiary'); sig = []
for k in route + jam:
    if U.degree(k) < 3: continue
    names = {d['n'] for _, _, d in U.edges(k, data=True) if d['t'] in MAINT}
    if len(names) >= 2 and all(math.dist(P[k], q) > 70 for q in sig): sig.append(P[k])
L = lambda ids: sum(math.dist(P[a], P[b]) for a, b in zip(ids, ids[1:]))
print('signals', len(sig)); print('buildings', len(blds), 'roads', len(roads), 'rails', len(rails), 'route m', round(L(route)), 'jam m', round(L(jam)), 'home', P[home], 'jam0', P[jam0])
json.dump({'roads': roads, 'blds': blds, 'rails': rails, 'route': pl(route), 'jam': pl(jam), 'signals': sig, 'home': P[home],
           'attribution': '© OpenStreetMap contributors (ODbL). Erragadda – SR Nagar – Ameerpet, Hyderabad. Traffic is illustrative.'},
          open(__import__('os').path.join(__import__('os').path.dirname(__file__), 'media/city.json'), 'w'), separators=(',', ':'))
