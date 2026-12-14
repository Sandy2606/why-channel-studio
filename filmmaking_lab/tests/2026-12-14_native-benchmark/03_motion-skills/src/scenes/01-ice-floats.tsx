// "Why does ice float?" — one stage (a glass), one organizing idea (the same molecules taking more room as ice).
// Built with the motion-skills explainer method: event table first, Shots with GSAP on the scene clock,
// one focal point per beat, things come from things (the cube opens into its lattice and closes back).
// Fact used: ice is about 9% less dense than liquid water (0.917 vs ~1.000 g/cm³; USGS Water Science School).
import React from "react";
import { AbsoluteFill } from "remotion";
import { Shot, useTime, gsap, SplitText } from "../motion";

export const DURATION = 10.5;
const EVENTS = { drop: 0.25, splash: 0.85, q1: 0.2, q2: 1.5, push: 2.5, lattice: 3.1, l1: 3.4, melt: 5.4, l2: 5.6, l3: 6.9, pull: 8.0, l4: 8.6 };
const PAPER = "#f3ede2", INK = "#23201d", ACCENT = "#d0452f", ICE = "#bfe3f2", WATER = "#3f8fc4";
const SERIF = "'Crimson Text', Georgia, serif", SANS = "'DM Sans', sans-serif";

const clamp = (v: number, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const seg = (t: number, a: number, b: number) => clamp((t - a) / (b - a));
const io = (x: number) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
const lerp = (a: number, b: number, k: number) => a + (b - a) * k;

// ---------- molecules: honeycomb (ice) positions and packed (liquid) positions, same molecules ----------
const A = 66;                          // honeycomb edge
const ice: [number, number][] = [];
for (let r = -5; r <= 5; r++) for (let c = -4; c <= 4; c++) {
  const cx = c * A * Math.sqrt(3) + (r % 2 ? (A * Math.sqrt(3)) / 2 : 0), cy = r * A * 1.5;
  ice.push([cx, cy - A / 2], [cx, cy + A / 2]);   // two vertices per cell -> a honeycomb
}
const BOX = { w: 760, h: 900 };
const inBox = ([x, y]: [number, number]) => Math.abs(x) < BOX.w / 2 - 20 && Math.abs(y) < BOX.h / 2 - 20;
const mol = ice.filter(inBox);
// the open rings themselves (cell centres whose six corners are all present)
const hexPts = (cx: number, cy: number, r: number) => Array.from({ length: 6 }, (_, k) => { const a = Math.PI / 2 + (k * Math.PI) / 3; return `${cx + Math.cos(a) * r},${cy + Math.sin(a) * r}`; }).join(" ");
const has = (x: number, y: number) => mol.some(([px, py]) => Math.hypot(px - x, py - y) < 2);
const cells: [number, number][] = [];
for (let r = -6; r <= 6; r++) for (let c = -5; c <= 5; c++) {
  const cx = c * A * Math.sqrt(3) + (r % 2 ? (A * Math.sqrt(3)) / 2 : 0) + (A * Math.sqrt(3)) / 2, cy = r * A * 1.5 + A;
  if (Array.from({ length: 6 }, (_, k) => { const a = Math.PI / 2 + (k * Math.PI) / 3; return has(cx + Math.cos(a) * A, cy + Math.sin(a) * A); }).every(Boolean)) cells.push([cx, cy]);
}
// honeycomb bonds: neighbours at distance A
const bonds: [number, number][] = [];
mol.forEach((p, i) => mol.forEach((q, j) => { if (j > i && Math.abs(Math.hypot(p[0] - q[0], p[1] - q[1]) - A) < 1) bonds.push([i, j]); }));
// liquid: the same count, packed in a box 9% shorter, jittered from an index (deterministic)
const LIQ_H = BOX.h * 0.91;
const cols = 11, rows = Math.ceil(mol.length / cols);
const liquid: [number, number][] = mol.map((_, i) => {
  const c = i % cols, r = Math.floor(i / cols);
  const jx = Math.sin(i * 12.9898) * 18, jy = Math.cos(i * 78.233) * 16;
  return [(c - (cols - 1) / 2) * ((BOX.w - 100) / cols) + jx + (r % 2 ? 20 : -20), (r - (rows - 1) / 2) * ((LIQ_H - 80) / rows) + jy + (BOX.h - LIQ_H) / 2];
});
// order the move so molecules travel to the nearest packed slot along y (keeps paths short and readable)
const order = mol.map((p, i) => i).sort((a, b) => mol[a][1] - mol[b][1] || mol[a][0] - mol[b][0]);
const target: [number, number][] = [];
order.forEach((mi, k) => { target[mi] = liquid[k]; });

function Molecule({ x, y, rot, s = 1 }: { x: number; y: number; rot: number; s?: number }) {
  const h = (a: number) => [Math.cos(a) * 22, Math.sin(a) * 22];
  const a1 = rot - 0.91, a2 = rot + 0.91;              // 104.5° H–O–H
  const [h1x, h1y] = h(a1), [h2x, h2y] = h(a2);
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      <circle cx={h1x} cy={h1y} r={9} fill="#fff" stroke="#9aa3a8" strokeWidth={2} />
      <circle cx={h2x} cy={h2y} r={9} fill="#fff" stroke="#9aa3a8" strokeWidth={2} />
      <circle r={16} fill={ACCENT} />
      <circle cx={-5} cy={-5} r={5} fill="#ffffff55" />
    </g>
  );
}

function World() {
  const t = useTime();
  // camera: push into the cube (2.5-3.3), stay inside, pull back (8.0-8.8)
  const zin = io(seg(t, EVENTS.push, EVENTS.push + 0.8)), zout = io(seg(t, EVENTS.pull, EVENTS.pull + 0.8));
  const z = zin * (1 - zout);
  const glassScale = lerp(1, 9, z);
  const latticeOn = clamp(seg(t, EVENTS.push + 0.35, EVENTS.lattice + 0.3)) * (1 - seg(t, EVENTS.pull, EVENTS.pull + 0.45));
  // cube drop and bob (damped), settles with ~92% below the waterline (0.917 density)
  const WL = 1130, CUBE = 230;
  const fall = io(seg(t, EVENTS.drop, EVENTS.splash));
  const rest = WL - CUBE * 0.08;                         // top of the cube when floating
  const bob = t > EVENTS.splash ? Math.exp(-(t - EVENTS.splash) * 2.2) * Math.sin((t - EVENTS.splash) * 9) * 38 : 0;
  const cubeY = lerp(380, rest, fall) + bob;
  const tilt = t > EVENTS.splash ? Math.exp(-(t - EVENTS.splash) * 2.5) * Math.sin((t - EVENTS.splash) * 7) * 6 : -8 * (1 - fall);
  const ripple = t > EVENTS.splash ? Math.exp(-(t - EVENTS.splash) * 2) : 0;
  const surf = (x: number) => WL + Math.sin(x / 38 - t * 5) * 10 * ripple + Math.sin(x / 90 + t * 1.3) * 3;
  const wpts = Array.from({ length: 41 }, (_, i) => 300 + i * 12).map((x) => `${x},${surf(x)}`).join(" ");
  // melt progress: lattice -> liquid
  const melt = io(seg(t, EVENTS.melt, EVENTS.melt + 1.4));
  const boxH = lerp(BOX.h, LIQ_H, melt);
  return (
    <AbsoluteFill>
      {/* the glass world, scaled about the cube for the push-in */}
      <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{ position: "absolute", inset: 0 }}>
        <g transform={`translate(540 ${cubeY + CUBE / 2}) scale(${glassScale}) translate(-540 ${-(cubeY + CUBE / 2)})`} opacity={1 - latticeOn * 0.95}>
          <ellipse cx={540} cy={1640} rx={330} ry={40} fill="#00000018" />
          <path d="M290 820 L330 1620 Q540 1660 750 1620 L790 820" fill="#ffffff70" stroke="#b9c3c7" strokeWidth={6} />
          <polygon points={`${wpts} 742,1612 338,1612`} fill={WATER} opacity={0.85} />
          <g transform={`translate(540 ${cubeY + CUBE / 2}) rotate(${tilt})`}>
            <rect x={-CUBE / 2} y={-CUBE / 2} width={CUBE} height={CUBE} rx={28} fill={ICE} stroke="#e9f7fd" strokeWidth={6} />
            {/* the cube already hints at its lattice */}
            {[-1, 0, 1].map((r) => [-1, 0, 1].map((c) => (
              <polygon key={`${r}${c}`} points={Array.from({ length: 6 }, (_, k) => { const a = Math.PI / 6 + (k * Math.PI) / 3; return `${c * 62 + (r % 2 ? 31 : 0) + Math.cos(a) * 26},${r * 54 + Math.sin(a) * 26}`; }).join(" ")}
                fill="none" stroke="#ffffff" strokeWidth={4} opacity={0.6} />
            )))}
            <rect x={-CUBE / 2 + 18} y={-CUBE / 2 + 16} width={60} height={14} rx={7} fill="#ffffffcc" />
          </g>
          {/* water in front of the submerged part */}
          <polygon points={`${wpts} 742,1612 338,1612`} fill={WATER} opacity={0.35} />
          <polyline points={wpts} fill="none" stroke="#ffffffaa" strokeWidth={5} />
        </g>
        {/* inside the ice: the lattice, then the same molecules packed as liquid */}
        <g transform={`translate(540 1010) scale(${lerp(0.55, 1, latticeOn)})`} opacity={latticeOn}>
          <rect x={-BOX.w / 2} y={BOX.h / 2 - boxH} width={BOX.w} height={boxH} rx={30} fill={lerp(0, 1, melt) > 0.5 ? "#dcecf5" : "#eaf6fb"} stroke="#9fc4d6" strokeWidth={5} strokeDasharray="18 14" />
          {cells.map(([cx, cy], k) => (
            <polygon key={`c${k}`} points={hexPts(cx, cy, A * 0.82)} fill="#ffffff" opacity={(1 - melt) * 0.75 * clamp(seg(t, EVENTS.lattice, EVENTS.lattice + 0.6))} />
          ))}
          {bonds.map(([i, j], k) => (
            <line key={k} x1={mol[i][0]} y1={mol[i][1] + BOX.h / 2 * 0} x2={mol[j][0]} y2={mol[j][1]} stroke="#4f86a6" strokeWidth={6} strokeDasharray="8 7" opacity={(1 - melt) * clamp(seg(t, EVENTS.lattice, EVENTS.lattice + 0.8) * 1.2 - (k % 7) * 0.02)} />
          ))}
          {mol.map((p, i) => {
            const wob = Math.sin(t * (6 + (i % 5)) + i) * (2 + 6 * melt);
            const x = lerp(p[0], target[i][0], melt) + wob, y = lerp(p[1], target[i][1], melt) + Math.cos(t * 5 + i * 1.7) * (2 + 6 * melt);
            const rot = (i % 2 ? -Math.PI / 2 : Math.PI / 2) + melt * (i * 2.4) + Math.sin(t * 2 + i) * 0.15 * melt;
            return <Molecule key={i} x={x} y={y} rot={rot} s={0.95} />;
          })}
        </g>
      </svg>
    </AbsoluteFill>
  );
}

// one line of type: masked line reveal in, quick exit; the key word carries the accent
const Line = ({ start, end, children, top = 250, size = 86 }: { start: number; end: number; children: React.ReactNode; top?: number; size?: number }) => (
  <Shot start={start} end={end} animate={(tl) => {
    const split = new SplitText(".ln", { type: "words", mask: "words" });
    tl.from(split.words, { yPercent: 110, duration: 0.55, ease: "expo.out", stagger: 0.05 }, start);
    tl.from(".acc", { color: INK, duration: 0.3, ease: "power2.out" }, start + 0.45);
    tl.to(".ln", { yPercent: -30, opacity: 0, duration: 0.28, ease: "power2.in" }, end - 0.3);
  }}>
    <div className="ln" style={{ position: "absolute", left: 90, right: 90, top, textAlign: "center", fontFamily: SERIF, fontWeight: 600, fontSize: size, lineHeight: 1.05, color: INK, letterSpacing: "-0.01em" }}>{children}</div>
  </Shot>
);

export const IceFloats = () => (
  <AbsoluteFill style={{ background: PAPER }}>
    <AbsoluteFill style={{ background: "radial-gradient(80% 60% at 50% 55%, #fbf8f2 0%, #f3ede2 60%, #e6dccb 100%)" }} />
    <World />
    <Line start={EVENTS.q1} end={EVENTS.q2}>Ice is <span className="acc" style={{ color: ACCENT }}>solid</span> water.</Line>
    <Line start={EVENTS.q2} end={EVENTS.push + 0.6}>So why does it <span className="acc" style={{ color: ACCENT }}>float</span>?</Line>
    <Line start={EVENTS.l1} end={EVENTS.l2} size={72}>Frozen, its molecules lock into <span className="acc" style={{ color: ACCENT }}>open rings</span>.</Line>
    <Line start={EVENTS.l2} end={EVENTS.l3} size={72}>Melted, they <span className="acc" style={{ color: ACCENT }}>pack closer</span>.</Line>
    <Line start={EVENTS.l3} end={EVENTS.pull + 0.3} size={72}>Ice takes about <span className="acc" style={{ color: ACCENT }}>9% more room</span>.</Line>
    <Line start={EVENTS.l4} end={DURATION + 0.5} size={80}>Lighter for its size, so it <span className="acc" style={{ color: ACCENT }}>floats</span>.</Line>
    <Shot start={EVENTS.lattice} end={EVENTS.pull + 0.2} animate={(tl) => { tl.from(".fn", { opacity: 0, duration: 0.4 }, EVENTS.lattice + 0.3); tl.to(".fn", { opacity: 0, duration: 0.25 }, EVENTS.pull - 0.1); }}>
      <div className="fn" style={{ position: "absolute", left: 0, right: 0, bottom: 380, textAlign: "center", fontFamily: SANS, fontSize: 30, color: "#8b8174" }}>Molecules not to scale · density: USGS</div>
    </Shot>
  </AbsoluteFill>
);
