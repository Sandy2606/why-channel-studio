"""Newton's cannonball, native Manim Community (pinned 637c86f, v0.22.1).

Physics: point mass under inverse-square gravity, integrated with scipy's RK45
(rtol 1e-9). Launch is horizontal from a mountain top at r0. Speeds are fractions
of the circular speed v1 = sqrt(GM/r0). Below v1 the path meets the ground;
at v1 it is a circle; above v1 (and below sqrt(2) v1) it is an ellipse.
Render: manim -qm --resolution 720,1280 --fps 30 orbit.py Cannonball
"""
import numpy as np
from scipy.integrate import solve_ivp
from manim import *

config.frame_width = 9
config.frame_height = 16
config.background_color = "#0d1420"

GM = 1.0
R_EARTH = 2.6
R0 = 3.0                       # mountain top
V1 = np.sqrt(GM / R0)          # circular speed at R0
CENTER = np.array([0.0, -0.4, 0.0])
SHOTS = [(0.55, "#f2a65a"), (0.75, "#f2c65a"), (0.90, "#e8e36a"), (1.00, "#6ad1e3"), (1.12, "#b48cf2")]


def trajectory(frac, t_max=60.0, n=900):
    def rhs(t, s):
        x, y, vx, vy = s
        r3 = (x * x + y * y) ** 1.5
        return [vx, vy, -GM * x / r3, -GM * y / r3]

    def hit_ground(t, s):
        return np.hypot(s[0], s[1]) - R_EARTH
    hit_ground.terminal, hit_ground.direction = True, -1

    v = frac * V1
    if frac >= 1.0:  # one full period (Kepler): a = 1/(2/r - v^2/GM)
        a = 1.0 / (2.0 / R0 - v * v / GM)
        t_max = 2 * np.pi * np.sqrt(a ** 3 / GM)
    sol = solve_ivp(rhs, (0, t_max), [0.0, R0, v, 0.0], events=hit_ground, rtol=1e-9, atol=1e-11,
                    dense_output=True)
    t_end = sol.t[-1]
    ts = np.linspace(0, t_end, n)
    xy = sol.sol(ts)[:2].T
    return np.c_[xy, np.zeros(len(xy))] + CENTER


class Cannonball(Scene):
    def construct(self):
        # Earth with a soft atmosphere and a mountain
        glow = VGroup(*[Circle(R_EARTH + 0.05 * i, stroke_width=0, fill_color="#3d8bd9", fill_opacity=0.06)
                        for i in range(1, 7)]).move_to(CENTER)
        earth = Circle(R_EARTH, fill_color="#1f5fa8", fill_opacity=1, stroke_color="#7fb7ff", stroke_width=2).move_to(CENTER)
        land = VGroup(*[Circle(r, fill_color="#2f8f5b", fill_opacity=0.9, stroke_width=0).move_to(CENTER + off)
                        for r, off in [(0.85, [-1.0, 0.7, 0]), (0.7, [1.1, -0.6, 0]), (0.55, [0.4, 1.5, 0])]])
        land = Intersection(land[0], earth, fill_color="#2f8f5b", fill_opacity=0.9, stroke_width=0).add(
            Intersection(land[1], earth, fill_color="#2f8f5b", fill_opacity=0.9, stroke_width=0),
            Intersection(land[2], earth, fill_color="#2f8f5b", fill_opacity=0.9, stroke_width=0))
        mountain = Polygon(CENTER + [-0.4, R_EARTH - 0.08, 0], CENTER + [0, R0 - 0.04, 0], CENTER + [0.4, R_EARTH - 0.08, 0],
                           fill_color="#8a7a66", fill_opacity=1, stroke_width=0)
        rng = np.random.default_rng(3)
        stars = VGroup(*[Dot([x, y, 0], radius=r, color=WHITE, fill_opacity=o) for x, y, r, o in
                         zip(*[rng.uniform(a, b, 110) for a, b in [(-4.4, 4.4), (-7.9, 7.9), (0.008, 0.025), (0.2, 0.8)]])])
        title = Text("Why doesn't the Moon fall?", font="DejaVu Sans", weight=BOLD).scale(0.72).to_edge(UP, buff=0.9)
        self.add(stars, glow, earth, land, mountain)
        self.play(FadeIn(title, shift=DOWN * 0.3), run_time=0.6)

        speed_lbl = Text("", font="DejaVu Sans Mono")
        ball = Dot(CENTER + [0, R0, 0], radius=0.07, color=WHITE)
        self.add(ball)

        def fire(frac, color, run_time, keep=True):
            pts = trajectory(frac)
            path = VMobject(stroke_color=color, stroke_width=4).set_points_smoothly(pts[::3])
            lbl = Text(f"launch speed {frac:.2f} × v₁", font="DejaVu Sans Mono", color=color).scale(0.5).to_edge(DOWN, buff=0.9)
            state = {"a": 0.0}

            def tangent():
                a = state["a"]
                i = min(int(a * (len(pts) - 2)), len(pts) - 2)
                return normalize(pts[i + 1] - pts[i])

            def follow(m, a):
                state["a"] = a
                m.move_to(pts[min(int(a * (len(pts) - 1)), len(pts) - 1)])

            ball.move_to(pts[0])
            vel = always_redraw(lambda: Arrow(ball.get_center(), ball.get_center() + 1.1 * tangent(), buff=0,
                                              color=color, stroke_width=5, max_tip_length_to_length_ratio=0.25))
            grav = always_redraw(lambda: Arrow(ball.get_center(), ball.get_center() + 0.7 * normalize(CENTER - ball.get_center()),
                                               buff=0, color="#ff6b6b", stroke_width=5, max_tip_length_to_length_ratio=0.3))
            self.add(vel, grav)
            self.play(FadeIn(lbl, run_time=0.2))
            self.play(Create(path, rate_func=linear), UpdateFromAlphaFunc(ball, follow, rate_func=linear), run_time=run_time)
            self.remove(vel, grav)
            if not keep:
                self.play(path.animate.set_stroke(opacity=0.35), FadeOut(lbl), run_time=0.2)
            return path, lbl

        legend_g = Text("gravity", font="DejaVu Sans", color="#ff6b6b").scale(0.48)
        legend_v = Text("velocity", font="DejaVu Sans", color=WHITE).scale(0.48)
        legend = VGroup(legend_g, legend_v).arrange(RIGHT, buff=0.6).next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(legend), run_time=0.3)

        for frac, color in SHOTS[:3]:
            fire(frac, color, run_time=0.55 + 0.9 * frac, keep=False)
            ball.move_to(CENTER + [0, R0, 0])
        circ, lbl = fire(*SHOTS[3], run_time=2.4)
        note = Text("It keeps falling…\nand keeps missing the Earth.", font="DejaVu Sans", line_spacing=0.8).scale(0.55)
        note.next_to(legend, DOWN, buff=0.45)
        self.play(FadeIn(note, shift=UP * 0.2), FadeOut(lbl), run_time=0.5)
        ball.move_to(CENTER + [0, R0, 0])
        self.play(circ.animate.set_stroke(opacity=0.45), run_time=0.2)
        fire(*SHOTS[4], run_time=2.2)
        self.wait(0.4)
