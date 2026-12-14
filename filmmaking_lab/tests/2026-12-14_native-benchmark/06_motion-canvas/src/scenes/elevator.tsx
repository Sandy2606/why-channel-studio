// Traction elevator, native Motion Canvas 3.17.2.
// One signal (`lift`, 0..1) drives everything: cabin height, counterweight height,
// sheave rotation (arc length = rope travel), rope motion marks and the floor counter,
// so the mechanism can never drift out of step with itself.
import {Circle, Layout, Line, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, createSignal, easeInOutCubic, easeOutCubic, linear, sequence, waitFor, Vector2, map, delay} from '@motion-canvas/core';

const INK = '#2b2622', STEEL = '#7d8790', ROPE = '#3b3530', ACCENT = '#e0602d', CW = '#5f6b75';
const R = 100;                       // sheave radius
const SHEAVE = new Vector2(0, -455);
const CAB_W = 190, CAB_H = 230;
const CAB_LOW = 380, CAB_HIGH = -120;   // cabin top edge y at ground / top floor
const CW_HIGH = -300, CW_LOW = 200;     // counterweight top edge y
const TRAVEL = CAB_LOW - CAB_HIGH;      // rope travel in px

export default makeScene2D(function* (view) {
  view.scale(view.size().x / 720);   // the layout is authored at 720 wide; a 1080x1920 project scales it up natively
  const lift = createSignal(0);
  const world = createRef<Node>();
  const cabin = createRef<Rect>(), doorL = createRef<Rect>(), doorR = createRef<Rect>();
  const sheave = createRef<Node>(), rotor = createRef<Node>();
  const note = createRef<Txt>(), note2 = createRef<Txt>(), floorTxt = createRef<Txt>();
  const arrowCab = createRef<Line>(), arrowCw = createRef<Line>(), arrowMotor = createRef<Circle>();

  const cabTop = () => map(CAB_LOW, CAB_HIGH, lift());
  const cwTop = () => map(CW_HIGH, CW_LOW, lift());
  const angle = () => (lift() * TRAVEL / R) * 180 / Math.PI;   // degrees, clockwise lifts the left side
  const dash = () => -lift() * TRAVEL;

  const floors = [430, 255, 80, -95];
  view.add(
    <Node ref={world} position={[50, -40]} scale={0.95}>
      {/* building section */}
      <Rect x={-60} y={60} width={470} height={1080} fill={'#e9e1d3'} radius={6} />
      <Rect x={-60} y={-500} width={470} height={190} fill={'#dcd2c1'} radius={6} />
      <Txt x={-200} y={-570} text={'machine room'} fontSize={22} fill={'#8a7f70'} fontFamily={'DejaVu Sans'} />
      {floors.map((y, i) => (
        <Node>
          <Line points={[[-295, y + 175], [175, y + 175]]} stroke={'#b8ad9b'} lineWidth={6} />
          <Txt x={-262} y={y + 60} text={`${i}`} fontSize={30} fontWeight={700} fill={'#b8ad9b'} fontFamily={'DejaVu Sans'} />
        </Node>
      ))}
      {/* guide rails */}
      <Line points={[[-198, -405], [-198, 620]]} stroke={'#c9bfae'} lineWidth={4} />
      <Line points={[[-2, -405], [-2, 620]]} stroke={'#c9bfae'} lineWidth={4} />
      <Line points={[[138, -405], [138, 620]]} stroke={'#c9bfae'} lineWidth={3} />

      {/* ropes: from the cabin up to the sheave's left tangent, and from its right tangent down to the counterweight */}
      <Line points={() => [[-R, cabTop()], [-R, SHEAVE.y]]} stroke={ROPE} lineWidth={7} />
      <Line points={() => [[-R, cabTop()], [-R, SHEAVE.y]]} stroke={'#d9cbb5'} lineWidth={3} lineDash={[10, 26]} lineDashOffset={dash} />
      <Line points={() => [[R, cwTop()], [R, SHEAVE.y]]} stroke={ROPE} lineWidth={7} />
      <Line points={() => [[R, cwTop()], [R, SHEAVE.y]]} stroke={'#d9cbb5'} lineWidth={3} lineDash={[10, 26]} lineDashOffset={() => lift() * TRAVEL} />

      {/* sheave: rope wraps the top half */}
      <Node ref={sheave} position={SHEAVE}>
        <Circle size={2 * R + 18} fill={'#c4ccd2'} stroke={INK} lineWidth={4} />
        <Circle size={2 * R + 18} stroke={ROPE} lineWidth={7} startAngle={180} endAngle={360} />
        <Node rotation={angle}>
          {[0, 60, 120, 180, 240, 300].map((a) => (
            <Line points={[[0, 0], [R - 8, 0]]} rotation={a} stroke={STEEL} lineWidth={10} lineCap={'round'} />
          ))}
          <Circle size={2 * R - 6} stroke={'#d9cbb5'} lineWidth={3} lineDash={[12, 22]} />
          <Circle size={40} fill={INK} />
        </Node>
      </Node>
      {/* motor, coupled to the sheave shaft */}
      <Line points={[[-150, SHEAVE.y], [0, SHEAVE.y]]} stroke={INK} lineWidth={16} />
      <Rect x={-215} y={SHEAVE.y} width={130} height={110} radius={14} fill={'#3d4850'} stroke={INK} lineWidth={4} />
      <Node ref={rotor} x={-215} y={SHEAVE.y} rotation={angle}>
        <Circle size={70} stroke={'#9fb0bb'} lineWidth={6} />
        <Line points={[[-30, 0], [30, 0]]} stroke={ACCENT} lineWidth={8} lineCap={'round'} />
      </Node>
      <Txt x={-215} y={SHEAVE.y - 80} text={'motor'} fontSize={26} fontWeight={700} fill={INK} fontFamily={'DejaVu Sans'} />

      {/* counterweight */}
      <Rect x={R} y={() => cwTop() + 105} width={78} height={210} radius={6} fill={CW} stroke={INK} lineWidth={4}>
        {[-70, -35, 0, 35, 70].map((y) => <Line points={[[-39, y], [39, y]]} stroke={'#46505a'} lineWidth={3} />)}
      </Rect>
      <Txt x={R + 120} y={() => cwTop() + 105} text={'counter-\nweight'} fontSize={24} fontWeight={700} fill={CW} fontFamily={'DejaVu Sans'} />

      {/* cabin */}
      <Rect ref={cabin} x={-R} y={() => cabTop() + CAB_H / 2} width={CAB_W} height={CAB_H} radius={8} fill={'#f7f3ec'} stroke={INK} lineWidth={5} clip>
        <Rect y={-CAB_H / 2 + 12} width={CAB_W} height={24} fill={ACCENT} />
        <Rect ref={doorL} x={-CAB_W / 4} y={14} width={CAB_W / 2 - 4} height={CAB_H - 40} fill={'#cfd7dc'} stroke={'#9aa6ae'} lineWidth={2} />
        <Rect ref={doorR} x={CAB_W / 4} y={14} width={CAB_W / 2 - 4} height={CAB_H - 40} fill={'#cfd7dc'} stroke={'#9aa6ae'} lineWidth={2} />
        <Txt ref={floorTxt} y={-CAB_H / 2 + 12} text={() => `CABIN · ${Math.min(3, Math.floor(lift() * 3 + 0.08))}`} fontSize={18} fontWeight={700} fill={'#fff'} fontFamily={'DejaVu Sans Mono'} />
      </Rect>

      {/* force arrows (shown during the explanation) */}
      <Line ref={arrowCab} points={[[-R - 34, SHEAVE.y + 40], [-R - 34, SHEAVE.y + 200]]} stroke={ACCENT} lineWidth={11} endArrow arrowSize={22} end={0} />
      <Line ref={arrowCw} points={[[R + 34, SHEAVE.y + 40], [R + 34, SHEAVE.y + 175]]} stroke={ACCENT} lineWidth={11} endArrow arrowSize={22} end={0} />
      <Circle ref={arrowMotor} position={SHEAVE} size={2 * R + 70} stroke={'#2f8f6b'} lineWidth={10} startAngle={150} endAngle={210} endArrow arrowSize={20} end={0} />
    </Node>,
  );
  view.add(
    <Layout direction={'column'} gap={8} y={575} alignItems={'center'} layout padding={[14, 26]} radius={18} fill={'#f4efe6e6'}>
      <Txt ref={note} text={''} fontSize={36} fontWeight={700} fill={INK} fontFamily={'DejaVu Sans'} />
      <Txt ref={note2} text={''} fontSize={30} fill={'#5d544b'} fontFamily={'DejaVu Sans'} />
    </Layout>,
  );

  const say = function* (a: string, b: string) {
    yield* all(note().opacity(0, 0.15), note2().opacity(0, 0.15));
    note().text(a); note2().text(b);
    yield* all(note().opacity(1, 0.25), note2().opacity(b ? 1 : 0, 0.25));
  };
  note().text('The motor turns one wheel');
  yield* waitFor(1.6);
  // the ride: the cabin goes up, the counterweight goes down
  yield* all(lift(0.62, 3.0, easeInOutCubic), say('The rope lifts the cabin…', '…and lowers the counterweight'));
  // push in on the wheel: both sides pull down on it
  yield* all(
    world().scale(1.35, 1.0, easeInOutCubic), world().position([90, 290], 1.0, easeInOutCubic),
    say('Both sides pull on the wheel', ''),
    delay(0.3, all(arrowCab().end(1, 0.6, easeOutCubic), arrowCw().end(1, 0.6, easeOutCubic))),
  );
  yield* all(lift(0.8, 1.6, easeInOutCubic), say('They nearly balance,', 'so the motor only adds the difference'),
    delay(0.4, arrowMotor().end(1, 0.6, easeOutCubic)));
  // pull back, the cabin arrives, doors open
  yield* all(
    world().scale(0.95, 1.0, easeInOutCubic), world().position([50, -40], 1.0, easeInOutCubic),
    arrowCab().end(0, 0.4), arrowCw().end(0, 0.4), arrowMotor().end(0, 0.4),
    lift(1, 1.0, easeInOutCubic),
  );
  yield* all(doorL().x(-CAB_W / 2 + 6, 0.5, easeOutCubic), doorR().x(CAB_W / 2 - 6, 0.5, easeOutCubic), say('Floor 3', ''));
  yield* waitFor(0.6);
});
