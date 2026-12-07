"""Alternative route for the Maps traffic Short (illustrative): from Sandeep's lane to the far side of the jam (past the Ameerpet
junction) without using the congested highway carriageway. Same projection as osm_prep.py. Writes media/city_alt.json.
Data © OpenStreetMap contributors (ODbL)."""
import xml.etree.ElementTree as ET, math, json, glob, os, networkx as nx
OSM = '/home/claude/maps/osm'
N, WAYS = {}, {}
for f in [f'{OSM}/ameerpet.osm'] + sorted(glob.glob(f'{OSM}/t_*.osm')):
    r = ET.parse(f).getroot()
    for n in r.findall('node'): N[n.get('id')] = (float(n.get('lon')), float(n.get('lat')))
    for w in r.findall('way'): WAYS[w.get('id')] = w
lat0, lon0 = 17.437, 78.4445; kx = 111320 * math.cos(math.radians(lat0)); ky = 110540
P = {k: (round((v[0] - lon0) * kx, 2), round(-(v[1] - lat0) * ky, 2)) for k, v in N.items()}
city = json.load(open(os.path.join(os.path.dirname(__file__), 'media/city.json')))
G = nx.DiGraph(); OK = {'primary', 'secondary', 'tertiary', 'residential', 'unclassified', 'living_street', 'trunk_link'}
for w in WAYS.values():
    tg = {t.get('k'): t.get('v') for t in w.findall('tag')}; ids = [nd.get('ref') for nd in w.findall('nd') if nd.get('ref') in P]
    if tg.get('highway') not in OK or len(ids) < 2 or tg.get('bridge') == 'yes': continue
    ow = tg.get('oneway') in ('yes', '-1')
    if tg.get('oneway') == '-1': ids = ids[::-1]
    for a, b in zip(ids, ids[1:]):
        wt = math.dist(P[a], P[b]) * (0.7 if tg['highway'] in ('primary', 'secondary') else 1.0)
        G.add_edge(a, b, weight=wt)
        if not ow: G.add_edge(b, a, weight=wt)
def nearest(x, z):
    return min((k for k in G.nodes), key=lambda k: math.dist(P[k], (x, z)))
home = nearest(*city['home']); jx, jz = city['jam'][-1][:2]
R = nx.descendants(G, home); dest = min(R, key=lambda k: math.dist(P[k], (jx, jz)))
path = nx.shortest_path(G, home, dest, weight='weight'); L = sum(math.dist(P[a], P[b]) for a, b in zip(path, path[1:]))
# the jammed way for comparison: Sandeep's route + the highway to the same destination
via = [p[:2] for p in city['route']] + [p[:2] for p in city['jam'][1:]] + [list(P[dest])]
json.dump({'alt': [list(P[k]) for k in path], 'via_jam': via, 'dest': list(P[dest]), 'alt_m': round(L), 'note': 'illustrative'}, open(os.path.join(os.path.dirname(__file__), 'media/city_alt.json'), 'w'))
print('alt route', round(L), 'm, nodes', len(path), 'dest', P[dest])
