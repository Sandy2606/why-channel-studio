"""WHY? map engine (MAP-3D): real Hyderabad streets (OSM, ODbL) drawn in one daylight look; the same world renders as a flat
map (pitch 90°) or tilts into a 3D city. Cairo, 1080×1920. Also holds the Berlin bridge recreation world."""
import json, math, cairo, numpy as np
REPO = '/home/claude/why-channel-studio'
W, H = 1080, 1920
CITY = json.load(open(f'{REPO}/pipeline/why_engine/productions/maps/media/city.json'))
ALT = json.load(open(f'{REPO}/pipeline/why_engine/productions/maps/media/city_alt.json'))
# ---- one palette (daylight map look) ----
C = dict(ground=(0.925, 0.918, 0.894), road=(1, 1, 1), casing=(0.78, 0.77, 0.74), major=(1.0, 0.96, 0.86), bld_top=(0.86, 0.84, 0.80),
         bld_side=(0.74, 0.72, 0.68), bld_dark=(0.66, 0.64, 0.60), rail=(0.62, 0.60, 0.66), water=(0.62, 0.80, 0.93), park=(0.80, 0.89, 0.76),
         green=(0.22, 0.72, 0.38), orange=(1.0, 0.62, 0.15), red=(0.86, 0.17, 0.17), dred=(0.62, 0.08, 0.08), dot=(0.16, 0.45, 1.0))
class Cam:
    """target (x,y) in metres, dist, yaw (deg, heading the camera looks along), pitch (deg above the ground; 90 = straight down)"""
    def __init__(s, tx, ty, dist, yaw=0, pitch=90, f=1500, cx=540, cy=960, tz=0.0):
        s.t = np.array([tx, ty, tz]); s.d = dist; p = math.radians(min(pitch, 89.9)); y = math.radians(yaw)
        h = np.array([math.sin(y), math.cos(y), 0.])
        s.pos = s.t - h * dist * math.cos(p) + np.array([0, 0, dist * math.sin(p)])
        fw = s.t - s.pos; s.fw = fw / np.linalg.norm(fw)
        s.r = np.array([h[1], -h[0], 0.]); s.up = np.cross(s.r, s.fw); s.f = f; s.cx = cx; s.cy = cy
    def P(s, pts):
        """pts: (N,2) or (N,3) → screen (N,2), depth (N,)"""
        a = np.asarray(pts, float)
        if a.shape[1] == 2: a = np.c_[a, np.zeros(len(a))]
        v = a - s.pos; zc = v @ s.fw; xc = v @ s.r; yc = v @ s.up
        zc = np.maximum(zc, 1.0)
        return np.c_[s.cx + s.f * xc / zc, s.cy - s.f * yc / zc], zc
    def scale_at(s, z): return s.f / z
    def PP(s, pts, near=0.5):
        """polygon (N,2|3) → clipped against the near plane, projected (M,2) or None"""
        a = np.asarray(pts, float)
        if a.shape[1] == 2: a = np.c_[a, np.zeros(len(a))]
        v = a - s.pos; z = v @ s.fw
        if np.all(z > near): out = a
        else:
            out = []
            for i in range(len(a)):
                p, q = a[i], a[(i + 1) % len(a)]; zp, zq = z[i], z[(i + 1) % len(a)]
                if zp > near: out.append(p)
                if (zp > near) != (zq > near): t = (near - zp) / (zq - zp); out.append(p + (q - p) * t)
            if len(out) < 3: return None
            out = np.array(out)
        return s.P(out)[0]
def offset_poly(p, w):
    """polyline (N,2) → quad strip polygon of width w (metres)"""
    p = np.asarray(p, float); n = len(p)
    d = np.diff(p, axis=0); L = np.linalg.norm(d, axis=1)[:, None] + 1e-9; d = d / L
    nrm = np.c_[-d[:, 1], d[:, 0]]; nv = np.zeros((n, 2)); nv[:-1] += nrm; nv[1:] += nrm
    nv /= np.linalg.norm(nv, axis=1)[:, None] + 1e-9
    return np.r_[p + nv * w / 2, (p - nv * w / 2)[::-1]]
def clamp_(x, a, b): return max(a, min(b, x))
def fill(cr, pts, col, a=1.):
    if pts is None or len(pts) < 3: return
    cr.move_to(*pts[0])
    for q in pts[1:]: cr.line_to(*q)
    cr.close_path(); cr.set_source_rgba(*col, a); cr.fill()
def near(c, pts, R):
    p = np.asarray(pts)[:, :2]; return np.min(np.hypot(p[:, 0] - c[0], p[:, 1] - c[1])) < R
_RANK = {'trunk': 5, 'primary': 4, 'secondary': 3, 'tertiary': 2}
ROADS = sorted([(np.array(r['p']), r['w'], r['t']) for r in CITY['roads']], key=lambda r: _RANK.get(r[2], 0))   # major roads drawn on top
BLDS = [(np.array(b['p']), b['h']) for b in CITY['blds']]
RAILS = [np.array(r) for r in CITY['rails']]
BC = np.array([b[0].mean(0) for b in BLDS])
def draw_city(cr, cam, R=600, bld_k=1.0, traffic=None, flat=False):
    """ground, roads, rails, buildings (extruded × bld_k). traffic: list of (polyline, colour, alpha, width)"""
    cr.set_source_rgb(*C['ground']); cr.paint()
    c = cam.t[:2]
    for p, w, t in ROADS:
        if not near(c, p, R): continue
        fill(cr, cam.PP(offset_poly(p, w + 3)), C['casing'])
    for p, w, t in ROADS:
        if not near(c, p, R): continue
        fill(cr, cam.PP(offset_poly(p, w)), C['major'] if t in ('trunk', 'primary', 'secondary') else C['road'])
    if traffic:
        for p, col, a, w in traffic:
            fill(cr, cam.PP(offset_poly(p, w)), col, a)
    for r in RAILS:
        if not near(c, r, R): continue
        q, _ = cam.P(np.c_[r, np.full(len(r), 9.0)]); cr.set_source_rgba(*C['rail'], .5); cr.set_line_width(clamp_(cam.scale_at(np.mean(_)) * 6, 2, 16))
        cr.move_to(*q[0]); [cr.line_to(*x) for x in q[1:]]; cr.stroke()
    idx = np.where(np.hypot(BC[:, 0] - c[0], BC[:, 1] - c[1]) < R)[0]
    if len(idx) == 0: return
    dist = np.hypot(*(BC[idx].T - cam.pos[:2, None]))
    for i in idx[np.argsort(-dist)]:
        p, h = BLDS[i]; h = h * bld_k
        if flat or h < .5:
            fill(cr, cam.PP(p), C['bld_top']); continue
        top, _ = cam.P(np.c_[p, np.full(len(p), h)]); base, _ = cam.P(p)
        n = len(p)
        for j in range(n):
            k = (j + 1) % n; e = p[k] - p[j]; nx, ny = e[1], -e[0]
            mid = (p[j] + p[k]) / 2; tocam = cam.pos[:2] - mid
            if nx * tocam[0] + ny * tocam[1] < 0: continue
            shade = C['bld_side'] if (nx * .6 + ny * .8) > 0 else C['bld_dark']
            fill(cr, [base[j], base[k], top[k], top[j]], shade)
        fill(cr, top, C['bld_top'])
def surface():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)
def to_rgb(s):
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()); return a[..., [2, 1, 0]].copy()
# ---- primitives ----
def box(cr, cam, x, y, l, w, h, yaw, col, z0=0.0, top=None):
    """oriented box (l along heading yaw radians), visible faces only"""
    ca, sa = math.cos(yaw), math.sin(yaw)
    corners = np.array([[l / 2, w / 2], [l / 2, -w / 2], [-l / 2, -w / 2], [-l / 2, w / 2]])
    p = np.c_[x + corners[:, 0] * ca - corners[:, 1] * sa, y + corners[:, 0] * sa + corners[:, 1] * ca]
    b, _ = cam.P(np.c_[p, np.full(4, z0)]); t, _ = cam.P(np.c_[p, np.full(4, z0 + h)])
    for j in range(4):
        k = (j + 1) % 4; e = p[k] - p[j]; nx, ny = e[1], -e[0]; mid = (p[j] + p[k]) / 2; tc = cam.pos[:2] - mid
        if nx * tc[0] + ny * tc[1] < 0: continue
        sh = .82 if (nx * .6 + ny * .8) > 0 else .7
        fill(cr, [b[j], b[k], t[k], t[j]], tuple(c * sh for c in col))
    fill(cr, t, top or col)
CARCOL = [(.93, .93, .94), (.75, .76, .78), (.2, .22, .26), (.62, .13, .13), (.3, .38, .4), (.9, .9, .88), (.55, .55, .5), (.95, .78, .2)]
def car(cr, cam, x, y, yaw, col, brake=0.0, kind='car'):
    if kind == 'bus':
        box(cr, cam, x, y, 11, 2.6, 3.1, yaw, (.88, .86, .8), top=(.62, .64, .63)); return
    if kind == 'auto':
        box(cr, cam, x, y, 2.7, 1.4, 1.7, yaw, (.98, .8, .1), top=(.1, .3, .15)); return
    box(cr, cam, x, y, 4.3, 1.8, .75, yaw, col, z0=.25)
    box(cr, cam, x - .25 * math.cos(yaw), y - .25 * math.sin(yaw), 2.3, 1.6, .55, yaw, tuple(c * .92 for c in col), z0=1.0, top=(.35, .4, .45))
    if brake > 0:   # brake lights
        bx, by = x - 2.18 * math.cos(yaw), y - 2.18 * math.sin(yaw)
        for s_ in (-.65, .65):
            q, z = cam.P([[bx - s_ * math.sin(yaw), by + s_ * math.cos(yaw), .8]]); r = max(1.5, cam.scale_at(z[0]) * .22)
            g = cairo.RadialGradient(q[0, 0], q[0, 1], 0, q[0, 0], q[0, 1], r * 4); g.add_color_stop_rgba(0, 1, .15, .1, brake); g.add_color_stop_rgba(1, 1, .1, .1, 0)
            cr.set_source(g); cr.arc(q[0, 0], q[0, 1], r * 4, 0, 6.3); cr.fill()
def person(cr, cam, x, y, yaw, step=0.0, col=(.22, .24, .3), z=0.0):
    """solid figure seen in 3D (legs, torso, arms, head), walking phase step"""
    ca, sa = math.cos(yaw), math.sin(yaw)
    for side, ph in ((-.13, 0), (.13, math.pi)):
        off = .25 * math.sin(step + ph); lx, ly = x + off * ca - side * sa, y + off * sa + side * ca
        box(cr, cam, lx, ly, .22, .2, .85, yaw, (.15, .16, .2), z0=z)
    box(cr, cam, x, y, .3, .5, .7, yaw, col, z0=z + .85)
    for side in (-.3, .3):
        box(cr, cam, x + .3 * ca - side * sa, y + .3 * sa + side * ca, .55, .12, .12, yaw, col, z0=z + 1.2)
    q, zz = cam.P([[x, y, z + 1.78]]); r = cam.scale_at(zz[0]) * .13
    cr.arc(q[0, 0], q[0, 1], r, 0, 6.3); cr.set_source_rgb(.36, .26, .2); cr.fill()
def dot(cr, x, y, s=1.0, a=1.0, ring=0.0, label=None):
    """the subject: a phone's blue location dot (screen space)"""
    if a <= .01: return
    r = 15 * s
    if ring > 0:
        rr = r * (1.6 + 2.2 * ring); cr.set_source_rgba(*C['dot'], .35 * (1 - ring) * a); cr.arc(x, y, rr, 0, 6.3); cr.fill()
    g = cairo.RadialGradient(x, y, 0, x, y, r * 2.6); g.add_color_stop_rgba(0, *C['dot'], .35 * a); g.add_color_stop_rgba(1, *C['dot'], 0)
    cr.set_source(g); cr.arc(x, y, r * 2.6, 0, 6.3); cr.fill()
    cr.set_source_rgba(1, 1, 1, a); cr.arc(x, y, r * 1.28, 0, 6.3); cr.fill()
    cr.set_source_rgba(*C['dot'], a); cr.arc(x, y, r, 0, 6.3); cr.fill()
# ---- Berlin bridge (recreation): a four-lane bridge over a river, empty, by day ----
def draw_bridge(cr, cam, traffic_red=0.0):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, .72, .84, .95); g.add_color_stop_rgb(.5, .86, .91, .96); cr.set_source(g); cr.paint()
    fill(cr, cam.PP(np.array([[-400, -300], [400, -300], [400, 300], [-400, 300]])), C['water'])
    for bank in (-1, 1):   # banks with buildings
        fill(cr, cam.PP(np.array([[-400, bank * 300], [400, bank * 300], [400, bank * 900], [-400, bank * 900]])), C['ground'])
    blds = [(bx, by, 28 + (abs(bx) * 7 % 14)) for bx in range(-260, 270, 40) for by in (-340, 340) if abs(bx) > 30]
    blds.sort(key=lambda b: -math.hypot(b[0] - cam.pos[0], b[1] - cam.pos[1]))
    for bx, by, h in blds: box(cr, cam, bx, by, 32, 30, h, 0, C['bld_side'], top=C['bld_top'])
    for py_ in sorted(range(-300, 301, 50), key=lambda v: -abs(v - cam.pos[1])):   # piers, far to near
        box(cr, cam, 0, py_, 2.4, 9, 4.5, math.pi / 2, (.74, .72, .68))
    box(cr, cam, 0, 0, 640, 22.4, 1.5, math.pi / 2, (.8, .78, .74), z0=4.5)          # the deck's edge
    deck = np.array([[-11, -320], [11, -320], [11, 320], [-11, 320]]); fill(cr, cam.PP(np.c_[deck, np.full(4, 6.0)]), C['casing'])
    road = np.array([[-8, -320], [8, -320], [8, 320], [-8, 320]]); fill(cr, cam.PP(np.c_[road, np.full(4, 6.05)]), (.66, .67, .68))
    for ln in (-4, 0, 4):   # lane marks as thin quads
        for yy in range(-320, 320, 12):
            wq = .08 if ln else .12
            fill(cr, cam.PP(np.array([[ln - wq, yy, 6.1], [ln + wq, yy, 6.1], [ln + wq, yy + 6, 6.1], [ln - wq, yy + 6, 6.1]])), (1, 1, 1), .9 if ln == 0 else .65)
    for side in (-10.5, 10.5):   # railings: a top rail and posts, as thin quads
        fill(cr, cam.PP(np.array([[side, -320, 7.0], [side, 320, 7.0], [side, 320, 7.15], [side, -320, 7.15]])), (.35, .36, .4))
        for yy in range(-320, 320, 6):
            fill(cr, cam.PP(np.array([[side, yy, 6.0], [side, yy + .12, 6.0], [side, yy + .12, 7.0], [side, yy, 7.0]])), (.42, .43, .47))
def cart(cr, cam, x, y, phones=0.0, t=0.0):
    """the red handcart, 99 phones inside (dots light up with phones 0..1)"""
    for wx in (-.3, .3):
        for wy in (-.4, .4):
            q, z = cam.P([[x + wx, y + wy, 6.18]]); r = cam.scale_at(z[0]) * .14; cr.set_source_rgb(.12, .12, .14); cr.arc(q[0, 0], q[0, 1], r, 0, 6.3); cr.fill()
    box(cr, cam, x, y, 1.1, .7, .45, math.pi / 2, (.78, .12, .1), z0=6.35)
    q, z = cam.P([[x, y + .55, 6.85], [x, y + 1.0, 7.25]]); cr.set_source_rgb(.2, .2, .22); cr.set_line_width(max(2, cam.scale_at(z[0]) * .05)); cr.move_to(*q[0]); cr.line_to(*q[1]); cr.stroke()
    if phones > 0:
        rs = np.random.RandomState(9); n = int(99 * phones)
        pts = [(x + rs.uniform(-.45, .45), y + rs.uniform(-.25, .25)) for _ in range(99)]
        for i, (px, py) in enumerate(pts[:n]):   # a phone (dark body) with its screen lit, and the location dot on it
            ang = (i * 0.61) % math.pi
            body = np.array([[-.035, -.07], [.035, -.07], [.035, .07], [-.035, .07]]) @ np.array([[math.cos(ang), math.sin(ang)], [-math.sin(ang), math.cos(ang)]])
            fill(cr, cam.PP(np.c_[body + [px, py], np.full(4, 6.84)]), (.08, .08, .1))
            fill(cr, cam.PP(np.c_[body * .82 + [px, py], np.full(4, 6.845)]), (.86, .92, 1.0))
            q, z = cam.P([[px, py, 6.85]]); r = max(1.0, cam.scale_at(z[0]) * .016)
            cr.set_source_rgba(*C['dot'], 1); cr.arc(q[0, 0], q[0, 1], r, 0, 6.3); cr.fill()
# ---- traffic along a polyline ----
class Line:
    def __init__(s, pts):
        s.p = np.asarray(pts, float)[:, :2]; d = np.linalg.norm(np.diff(s.p, axis=0), axis=1); s.cum = np.r_[0, np.cumsum(d)]; s.L = s.cum[-1]
    def at(s, m):
        m = np.clip(m, 0, s.L); i = min(np.searchsorted(s.cum, m, 'right') - 1, len(s.p) - 2)
        t = (m - s.cum[i]) / max(1e-6, s.cum[i + 1] - s.cum[i]); a, b = s.p[i], s.p[i + 1]; v = b - a
        return a + v * t, math.atan2(v[1], v[0])
    def sub(s, m0, m1, n=24):
        return np.array([s.at(m)[0] for m in np.linspace(m0, m1, n)])
JAM = Line(CITY['jam']); ROUTE = Line(CITY['route']); ALTL = Line(ALT['alt'])
def speed_col(v):
    """km/h → the map's colour: green fast, orange slow, red crawl, dark red stopped"""
    return C['green'] if v > 35 else C['orange'] if v > 18 else C['red'] if v > 6 else C['dred']
def jam_speed(m, crash_m=600.0, k=1.0):
    """an illustrative speed profile: free flow, then queue behind a crash at crash_m"""
    q = crash_m - m
    if q < 0: return 45.0
    return 45.0 - k * 41.0 * min(1.0, max(0.0, (300 - q) / 300 + .35))
