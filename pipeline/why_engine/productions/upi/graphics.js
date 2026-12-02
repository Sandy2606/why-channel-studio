/* WHY? · UPI · v4 premium 2D motion graphics (Visual Clarity First, DIR-15). Page time = video time.
   Two windows are rendered: the payment journey (L2 → soundbox callback) and the settlement + scale (after "But wait…" → "So the next time").
   One hero: the UPI payment request (a digital message, not a coin). Components appear as the narration introduces them; one focal point at a time
   (inactive components dim). Customer payment = warm charcoal; bank-to-bank settlement = navy, its own identity. */
(() => {
const Q = new URLSearchParams(location.search), RENDER = Q.get('render') === '1', LANG = Q.get('lang') || 'en';
if (RENDER) document.body.classList.add('render');
const B = window.MW_BEATS[LANG], TE = LANG === 'te';
const stage = document.getElementById('stage'), ui = document.getElementById('ui'), svg = document.getElementById('svg'), bg = document.getElementById('bg');
stage.style.setProperty('--tf', TE ? "'WhyTelugu'" : "'Archivo Black'");
const C = { amber: '#FFB224', cream: '#F4F1EA', green: '#7CE38B', blue: '#8FC3FF', red: '#FF8A6A', grey: '#9a9a9a', card: '#161A20' };
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), sm = x => { x = cl(x); return x * x * (3 - 2 * x); };
const win = (t, a, b) => sm((t - a) / (b - a)), lin = (t, a, b) => cl((t - a) / (b - a));
const bump = (t, a, b, f = .3) => win(t, a - f, a) * (1 - win(t, b, b + f));
const lerp = (a, b, k) => a + (b - a) * k;
const X = TE ? {
  simp: 'సరళంగా చూపిస్తున్నాం · నిజమైన నెట్‌వర్క్ లేఅవుట్ కాదు', lookT: 'UPI ID వెతుకుతోంది', illus: 'ఉదాహరణ స్క్రీన్ · సరళంగా', raviA: 'రవి అకౌంట్ · ఉదాహరణ స్క్రీన్', sellA: 'చాయ్ స్టాల్ అకౌంట్ · ఉదాహరణ స్క్రీన్', req: 'వచ్చిన రిక్వెస్ట్', pinchk: 'PIN చెక్', balchk: 'బ్యాలెన్స్ చెక్', enough: '₹15 కి సరిపడా ఉంది ✓', debit: 'డెబిట్', credit: 'క్రెడిట్', fromR: 'రవి నుంచి · UPI', toS: 'చాయ్ స్టాల్‌కి · UPI', notify: 'స్టాల్ స్పీకర్‌కి చెప్పు 🔊', search: 'వెతకండి', result: 'ఫలితం', ours: 'మన ₹5 ఉదాహరణ', lab: 'ఉదాహరణ · నెమ్మదిగా', phone: 'రవి ఫోన్', enter: 'UPI PIN ఎంటర్ చేయండి', paid: '₹15 పే అయింది',
  msgH: 'UPI పేమెంట్ రిక్వెస్ట్', to: 'ఎవరికి', pin: 'PIN · ఎన్‌క్రిప్ట్ అయింది', deb: '₹15 డెబిట్ ✓',
  app: 'యాప్ బ్యాంక్', appS: 'పేమెంట్ యాప్ భాగస్వామి బ్యాంక్', npci: 'NPCI · UPI స్విచ్', npciS: 'నేషనల్ పేమెంట్స్ కార్పొరేషన్ ఆఫ్ ఇండియా', npciS2: 'ప్రతి UPI పేమెంట్‌నీ దారి చూపిస్తుంది',
  ravi: 'రవి బ్యాంక్', sell: 'చాయ్‌వాలా బ్యాంక్', found: 'దొరికింది ✓', pinok: 'PIN సరైనదే ✓', bal: 'బ్యాలెన్స్ ఉంది ✓', racc: 'రవి అకౌంట్', sacc: 'చాయ్‌వాలా అకౌంట్', spk: 'స్టాల్ స్పీకర్‌కి 🔊',
  later: 'తర్వాత · బ్యాంక్ నుంచి బ్యాంక్ సెటిల్‌మెంట్', cust: 'కస్టమర్ పేమెంట్', custW: 'రవి → చాయ్‌వాలా', done: 'అయిపోయింది ✓ · సెకన్లలో', between: 'బ్యాంకుల మధ్య', betweenW: 'రవి బ్యాంక్ → చాయ్‌వాలా బ్యాంక్', notyet: 'ఇంకా కట్టలేదు ⏳',
  owes: 'బాకీ ₹15', ex: 'సరళమైన ఉదాహరణ · ఊహాజనిత మొత్తాలు', both: 'విడివిడిగా పంపరు', hundreds: 'వందల బ్యాంకులు', netting: 'NPCI అన్నీ కలిపి లెక్కేస్తుంది', net1: 'ప్రతి బ్యాంక్‌కి దాని సొంత నెట్ మొత్తం',
  rbi: 'రిజర్వ్ బ్యాంక్ ఆఫ్ ఇండియా', acct: 'సెటిల్‌మెంట్ అకౌంట్లు · సరళంగా', others: '+ ప్రతి బ్యాంక్ నెట్ మొత్తం',
  st0: 'UPI · నవంబర్ 2026 · NPCI', st1: '2,471.5 కోట్ల పేమెంట్లు', st2: 'రోజుకి దాదాపు 82.4 కోట్లు', st3: 'సెకనుకు దాదాపు 9,535'
} : {
  simp: 'SIMPLIFIED · NOT THE REAL NETWORK LAYOUT', lookT: 'UPI ID LOOKUP', illus: 'ILLUSTRATIVE SCREEN · SIMPLIFIED', raviA: "RAVI'S ACCOUNT · ILLUSTRATIVE SCREEN", sellA: 'CHAI STALL ACCOUNT · ILLUSTRATIVE SCREEN', req: 'INCOMING REQUEST', pinchk: 'PIN CHECK', balchk: 'BALANCE CHECK', enough: 'ENOUGH FOR ₹15 ✓', debit: 'DEBIT', credit: 'CREDIT', fromR: 'FROM RAVI · UPI', toS: 'TO CHAI STALL · UPI', notify: 'NOTIFY THE STALL SPEAKER 🔊', search: 'SEARCH', result: 'RESULT', ours: 'OUR ₹5 EXAMPLE', lab: 'ILLUSTRATIVE · SLOWED DOWN', phone: "RAVI'S PHONE", enter: 'ENTER UPI PIN', paid: '₹15 PAID',
  msgH: 'UPI PAYMENT REQUEST', to: 'TO', pin: 'PIN · ENCRYPTED', deb: '₹15 DEBITED ✓',
  app: "APP'S BANK", appS: "THE PAYMENT APP'S PARTNER BANK", npci: 'NPCI · UPI SWITCH', npciS: 'NATIONAL PAYMENTS CORPORATION OF INDIA', npciS2: 'ROUTES EVERY UPI PAYMENT',
  ravi: "RAVI'S BANK", sell: "SELLER'S BANK", found: 'FOUND ✓', pinok: 'PIN CORRECT ✓', bal: 'BALANCE OK ✓', racc: "RAVI'S ACCOUNT", sacc: "SELLER'S ACCOUNT", spk: 'TO THE STALL SPEAKER 🔊',
  later: 'LATER · BANK-TO-BANK SETTLEMENT', cust: 'CUSTOMER PAYMENT', custW: 'RAVI → SELLER', done: 'DONE ✓ · IN SECONDS', between: 'BETWEEN THE BANKS', betweenW: "RAVI'S BANK → SELLER'S BANK", notyet: 'NOT PAID YET ⏳',
  owes: 'OWES ₹15', ex: 'SIMPLIFIED EXAMPLE · HYPOTHETICAL AMOUNTS', both: 'NOT SENT SEPARATELY', hundreds: 'HUNDREDS OF BANKS', netting: 'NPCI ADDS IT ALL UP', net1: 'EVERY BANK GETS ITS OWN NET AMOUNT',
  rbi: 'RESERVE BANK OF INDIA', acct: 'SETTLEMENT ACCOUNTS · SIMPLIFIED', others: "+ EVERY OTHER BANK'S NET AMOUNT",
  st0: 'UPI · NOVEMBER 2026 · NPCI', st1: '24.715 BILLION PAYMENTS', st2: 'ABOUT 824 MILLION A DAY', st3: 'ABOUT 9,535 EVERY SECOND'
};
const fz = n => TE ? n * 1.12 : n;   // Telugu glyphs read smaller at the same size
/* ---------- DOM helpers ---------- */
const mk = (cls, html, css = '') => { const d = document.createElement('div'); d.className = cls; d.innerHTML = html; d.style.cssText = css; ui.appendChild(d); return d; };
function place(el, cx, cy, s = 1, op = 1, extra = '') {
  el.style.display = op < .005 ? 'none' : 'flex'; if (op < .005) return;
  el.style.left = (cx - el.offsetWidth / 2).toFixed(1) + 'px'; el.style.top = (cy - el.offsetHeight / 2).toFixed(1) + 'px';
  el.style.transform = `scale(${s.toFixed(4)})`; el.style.opacity = op.toFixed(3); el.style.display = op < .005 ? 'none' : 'flex'; if (extra) el.style.boxShadow = extra;
}
const fit = (el, maxW) => { el.style.transform = ''; const w = el.scrollWidth; if (w > maxW) el.style.fontSize = (parseFloat(getComputedStyle(el).fontSize) * maxW / w) + 'px'; };
const ICON = {
  bank: c => `<svg width="70" height="62" viewBox="0 0 70 62"><path d="M35 4 L66 20 H4 Z" fill="none" stroke="${c}" stroke-width="5" stroke-linejoin="round"/><path d="M12 26v22M26 26v22M44 26v22M58 26v22" stroke="${c}" stroke-width="6" stroke-linecap="round"/><path d="M5 56h60" stroke="${c}" stroke-width="6" stroke-linecap="round"/></svg>`,
  sw: c => `<svg width="76" height="76" viewBox="0 0 76 76"><circle cx="38" cy="38" r="13" fill="none" stroke="${c}" stroke-width="5"/><g stroke="${c}" stroke-width="5" stroke-linecap="round"><path d="M38 4v14M38 58v14M4 38h14M58 38h14"/></g><g fill="${c}"><path d="M38 2l-6 8h12z"/><path d="M38 74l-6-8h12z"/><path d="M2 38l8-6v12z"/><path d="M74 38l-8-6v12z"/></g></svg>`,
  lock: c => `<svg width="26" height="30" viewBox="0 0 26 30"><rect x="2" y="13" width="22" height="15" rx="4" fill="${c}"/><path d="M7 13V9a6 6 0 0 1 12 0v4" fill="none" stroke="${c}" stroke-width="4"/></svg>`,
  qr: c => `<svg width="34" height="34" viewBox="0 0 34 34" fill="${c}"><rect x="1" y="1" width="12" height="12"/><rect x="21" y="1" width="12" height="12"/><rect x="1" y="21" width="12" height="12"/><rect x="18" y="18" width="5" height="5"/><rect x="26" y="22" width="7" height="5"/><rect x="20" y="27" width="5" height="6"/></svg>`
};
/* ---------- background: two identities ---------- */
bg.innerHTML = `<div id="bgA" style="position:absolute;inset:0;background:radial-gradient(1200px 900px at 50% 38%,#1a1d23 0%,#0B0D10 70%)"></div>
<div id="bgB" style="position:absolute;inset:0;opacity:0;background:radial-gradient(1200px 900px at 50% 40%,#13213a 0%,#08101e 72%)"></div>
<div style="position:absolute;inset:0;opacity:.35;background-image:radial-gradient(rgba(255,255,255,.07) 1.5px,transparent 1.6px);background-size:36px 36px"></div>`;
const bgB = document.getElementById('bgB');
/* ---------- arrows (SVG) ---------- */
const NS = 'http://www.w3.org/2000/svg';
const gJ = document.createElementNS(NS, 'g'), gS = document.createElementNS(NS, 'g'); svg.appendChild(gJ); svg.appendChild(gS); let GRP = gJ;
function arrow(d, col, w = 7, dash = '') {
  const g = document.createElementNS(NS, 'g'), p = document.createElementNS(NS, 'path'), h = document.createElementNS(NS, 'path');
  p.setAttribute('d', d); p.setAttribute('fill', 'none'); p.setAttribute('stroke', C[col]); p.setAttribute('stroke-width', w); p.setAttribute('stroke-linecap', 'round'); p.setAttribute('stroke-linejoin', 'round');
  const a = w * 2.6 + 6; h.setAttribute('d', `M${a} 0 L${-a * .55} ${a * .62} L${-a * .25} 0 L${-a * .55} ${-a * .62} Z`); h.setAttribute('fill', C[col]); h.setAttribute('stroke', C[col]); h.setAttribute('stroke-width', 2); h.setAttribute('stroke-linejoin', 'round');
  g.appendChild(p); g.appendChild(h); GRP.appendChild(g); p.dataset.L = p.getTotalLength(); p.dataset.dash = dash; p.head = h; p.grp = g; return p; }
function draw(p, k, op = 1) {
  const L = +p.dataset.L; k = cl(k); const vis = k > .015 && op > .005; p.grp.style.display = vis ? '' : 'none'; if (!vis) return;
  if (p.dataset.dash) { p.style.strokeDasharray = p.dataset.dash; p.style.strokeDashoffset = (-(performance.now ? 0 : 0)).toString(); }
  else { p.style.strokeDasharray = `${L} ${L + 10}`; p.style.strokeDashoffset = (L * (1 - k)).toFixed(2); }
  const at = Math.max(.5, L * (p.dataset.dash ? 1 : k)), q = p.getPointAtLength(at), q0 = p.getPointAtLength(Math.max(0, at - 6));
  const ang = Math.atan2(q.y - q0.y, q.x - q0.x) * 180 / Math.PI; p.head.setAttribute('transform', `translate(${q.x.toFixed(1)} ${q.y.toFixed(1)}) rotate(${ang.toFixed(1)})`);
  p.grp.style.opacity = op.toFixed(3); }
/* ---------- the journey: layout ---------- */
const N = { phone: [230, 462], app: [800, 462], npci: [540, 760], ravi: [262, 1200], sell: [818, 1200] };
const card = (w, h, html) => mk('n', html, `width:${w}px;height:${h}px;padding:18px`);
const title = (txt, sz = 38, col = C.cream) => `<div class="t" style="font-size:${fz(sz)}px;color:${col};white-space:nowrap">${txt}</div>`;
const sub = (txt, sz = 21) => `<div class="t" style="font-size:${fz(sz)}px;color:${C.grey};margin-top:8px;white-space:nowrap">${txt}</div>`;
const phone = mk('n', '', `width:236px;height:430px;border-radius:40px;background:#0f1114;border:6px solid #2a2e36;padding:0;box-shadow:0 30px 60px rgba(0,0,0,.5)`);
phone.innerHTML = `<div style="position:absolute;top:14px;width:70px;height:10px;border-radius:6px;background:#2a2e36"></div>
<div id="ph_scr" style="display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%"></div>
<div class="t" style="position:absolute;bottom:-46px;font-size:${fz(22)}px;color:${C.grey};white-space:nowrap">${X.phone}</div>`;
const phScr = phone.querySelector('#ph_scr');
const appC = card(400, 210, ICON.bank(C.amber) + title(X.app, 36) + sub(X.appS, 19));
const npciC = card(640, 210, `<div style="display:flex;align-items:center;gap:22px">${ICON.sw(C.blue)}<div>${title(X.npci, 42, C.blue)}<div id="npciS">${sub(X.npciS, 18)}</div><div>${sub(X.npciS2, 21)}</div></div></div>`);
const rows = id => `<div id="${id}" style="margin-top:10px;width:100%"></div>`;
const raviC = card(430, 290, ICON.bank(C.amber) + title(X.ravi, 36) + rows('rv_rows'));
const sellC = card(430, 290, ICON.bank(C.green) + title(X.sell, 36) + rows('sl_rows'));
['npciS'].forEach(id => {});
const row = (txt, col, big) => `<div class="t" style="display:flex;justify-content:space-between;align-items:center;font-size:${fz(big ? 28 : 25)}px;color:${col};margin:5px 6px;width:calc(100% - 12px);gap:18px;white-space:nowrap">${txt}</div>`;
/* the hero: the payment request */
const msg = mk('n', '', `width:350px;height:184px;padding:14px 20px;border-radius:24px;background:#1f2430;border:3px solid ${C.amber};align-items:stretch`);
msg.innerHTML = `<div class="t" id="mh" style="font-size:${fz(20)}px;color:${C.amber};text-align:left;white-space:nowrap">${X.msgH}</div>
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:4px"><span class="m" style="font-size:58px;color:${C.cream}">₹15</span><span id="mlock">${ICON.lock(C.blue)}</span></div>
<div class="m" id="mto" style="font-size:19px;color:${C.cream};text-align:left;white-space:nowrap"></div>
<div class="t" id="mpin" style="font-size:${fz(18)}px;color:${C.blue};text-align:left;white-space:nowrap;margin-top:3px">${X.pin}</div>`;
const mh = msg.querySelector('#mh'), mto = msg.querySelector('#mto'), mpin = msg.querySelector('#mpin');
/* arrows of the journey */
const A1 = arrow('M350 462 L590 462', 'amber'), A2 = arrow('M800 572 C800 615 765 630 725 650', 'amber'), A3 = arrow('M390 870 C320 930 280 990 270 1046', 'amber');
const A4 = arrow('M340 1046 C360 990 420 930 460 875', 'amber'), A5 = arrow('M640 870 C730 930 800 990 810 1046', 'amber'), LK = arrow('M700 870 C790 920 840 990 850 1046', 'blue', 5, '4 14');
const G = [arrow('M770 1046 C750 990 690 930 655 875', 'green', 6), arrow('M300 1046 C320 990 380 930 425 875', 'green', 6), arrow('M745 652 C785 630 822 610 822 577', 'green', 6), arrow('M590 497 L355 497', 'green', 6)];
const tickDot = [0, 1, 2, 3].map(() => mk('n', '✓', `width:54px;height:54px;border-radius:50%;background:${C.green};color:#0b0d10;font:900 32px 'Archivo Black';border:none;padding:0`));
GRP = gS;
const wJ = document.createElement('div'); wJ.style.cssText = 'position:absolute;inset:0;transform-origin:0 0'; ui.prepend(wJ);
[phone, appC, npciC, raviC, sellC, msg, ...tickDot].forEach(e => wJ.appendChild(e));
/* close-ups: account interfaces the camera zooms through into */
const scr = (w, h, html, edge) => mk('n', html, `width:${w}px;height:${h}px;padding:34px 40px;justify-content:flex-start;align-items:stretch;border-radius:36px;background:#12161c;border:3px solid ${edge};box-shadow:0 30px 90px rgba(0,0,0,.6)`);
const hdr = (icon, t1, t2, col) => `<div style="display:flex;align-items:center;gap:22px">${icon}<div style="text-align:left"><div class="t" style="font-size:${fz(40)}px;color:${col};white-space:nowrap">${t1}</div><div class="t" style="font-size:${fz(19)}px;color:${C.grey};margin-top:6px;white-space:nowrap">${t2}</div></div></div><div style="height:2px;background:rgba(255,255,255,.1);margin:26px 0 18px"></div>`;
const cuN = scr(920, 660, hdr(ICON.sw(C.blue), X.lookT, X.illus, C.blue) + '<div id="cuN"></div>', 'rgba(143,195,255,.6)');
const cuR = scr(940, 760, hdr(ICON.bank(C.amber), X.ravi, X.raviA, C.amber) + '<div id="cuR"></div>', 'rgba(255,178,36,.6)');
const cuS = scr(940, 560, hdr(ICON.bank(C.green), X.sell, X.sellA, C.green) + '<div id="cuS"></div>', 'rgba(124,227,139,.6)');
const cuNb = cuN.querySelector('#cuN'), cuRb = cuR.querySelector('#cuR'), cuSb = cuS.querySelector('#cuS');
const line = (l, r, col = C.cream, sz = 36) => `<div style="display:flex;justify-content:space-between;align-items:center;margin:24px 0;gap:20px"><span class="t" style="font-size:${fz(sz)}px;color:${col};white-space:nowrap;text-align:left;line-height:1.15">${l}</span>${r}</div>`;
const pill = (txt, col) => `<span class="t" style="font-size:${fz(32)}px;color:#0b0d10;background:${col};padding:10px 22px;border-radius:14px;white-space:nowrap">${txt}</span>`;
/* shared chrome */
const tag = mk('n', `<span class="t" style="font-size:${fz(19)}px;color:#cfcfcf;white-space:nowrap">${X.simp}</span>`, `padding:10px 18px;border-radius:14px;background:rgba(10,11,13,.85);border:2px solid rgba(255,255,255,.12)`);
const timer = mk('n', '', `padding:14px 26px;border-radius:26px;background:rgba(10,11,13,.92);border:3px solid rgba(255,178,36,.35)`);
/* ---------- settlement: layout ---------- */
const head = mk('n', `<span class="t" style="font-size:${fz(26)}px;color:${C.blue};white-space:nowrap">${X.later}</span>`, `padding:14px 26px;border-radius:18px;background:rgba(143,195,255,.1);border:2px solid rgba(143,195,255,.4)`);
const pan1 = card(880, 230, title(X.cust, 24, C.grey) + title(X.custW, 46) + `<div class="t" style="font-size:${fz(38)}px;color:${C.green};margin-top:10px;white-space:nowrap">${X.done}</div>`);
const pan2 = card(880, 230, title(X.between, 24, C.grey) + title(X.betweenW, 40) + `<div class="t" style="font-size:${fz(38)}px;color:${C.amber};margin-top:10px;white-space:nowrap">${X.notyet}</div>`);
const bkR = card(310, 240, ICON.bank(C.amber) + title(X.ravi, 34)), bkS = card(310, 240, ICON.bank(C.green) + title(X.sell, 34));
const exTag = mk('n', `<span class="t" style="font-size:${fz(21)}px;color:${C.amber};white-space:nowrap">${X.ex}</span>`, `padding:10px 20px;border-radius:14px;background:rgba(255,178,36,.1);border:2px solid rgba(255,178,36,.45)`);
const S15 = arrow('M355 655 C450 560 630 560 725 655', 'amber', 10), S10 = arrow('M725 810 C630 905 450 905 355 810', 'blue', 10), S5 = arrow('M355 732 L725 732', 'amber', 18);
const l15 = mk('n', `<span class="m" style="font-size:64px;color:${C.amber}">₹15</span>`, 'background:none;border:none;padding:0'), l10 = mk('n', `<span class="m" style="font-size:64px;color:${C.blue}">₹10</span>`, 'background:none;border:none;padding:0');
const owe = mk('n', `<span class="t" style="font-size:${fz(36)}px;color:${C.amber};white-space:nowrap">${X.owes}</span>`, 'padding:12px 22px;border-radius:18px;background:#1f2430;border:3px solid ' + C.amber);
const xA = mk('n', `<span class="m" style="font-size:70px;color:${C.red}">✕</span>`, 'background:none;border:none;padding:0'), xB = mk('n', `<span class="m" style="font-size:70px;color:${C.red}">✕</span>`, 'background:none;border:none;padding:0');
const bothT = mk('n', `<span class="t" style="font-size:${fz(28)}px;color:${C.red};white-space:nowrap">${X.both}</span>`, 'background:none;border:none;padding:0');
const eq = mk('n', '', 'background:none;border:none;padding:0;flex-direction:row;gap:26px');
const big5 = mk('n', `<span class="m" style="font-size:250px;color:${C.amber};line-height:1">₹5</span>`, 'background:none;border:none;padding:0');
/* hundreds of banks */
const RING = 16, ring = [], NETV = ['−₹5', '+₹5', '+₹40', '−₹12', '+₹7', '−₹30', '+₹18', '−₹9', '+₹3', '−₹21', '+₹11', '−₹2', '+₹26', '−₹14', '+₹6', '−₹27'];
for (let i = 0; i < RING; i++) { const a = -Math.PI / 2 + (i / RING) * Math.PI * 2 - Math.PI / 2 + .2; const lab = i === 0 ? X.ravi : i === 1 ? X.sell : '';
  const el = mk('n', `${ICON.bank(i < 2 ? (i ? C.green : C.amber) : '#8a93a3').replace('width="70" height="62"', 'width="40" height="35"')}${lab ? `<div class="t" style="font-size:${fz(15)}px;margin-top:4px;white-space:nowrap">${lab}</div>` : ''}<div class="m netv" style="font-size:22px;margin-top:3px"></div>`, `padding:10px 12px;border-radius:18px;min-width:${lab ? 150 : 84}px`);
  ring.push({ el, a, x: 540 + Math.cos(a) * 360, y: 860 + Math.sin(a) * 360 }); }
const pairs = []; for (let i = 0; i < 26; i++) { const a = (i * 5) % RING, b = (i * 11 + 3) % RING; if (a !== b) pairs.push([a, b]); }
const pairP = pairs.map(([a, b]) => { const A = ring[a], Bq = ring[b]; return arrow(`M${A.x} ${A.y} Q540 860 ${Bq.x} ${Bq.y}`, 'grey', 3); });
const spokeP = ring.map(r => arrow(`M${r.x} ${r.y} L${lerp(r.x, 540, .62)} ${lerp(r.y, 860, .62)}`, 'blue', 4));
const hub = card(300, 170, ICON.sw(C.blue) + title('NPCI', 40, C.blue));
const ours = mk('n', `<span class="t" style="font-size:${fz(22)}px;color:${C.amber};white-space:nowrap">${X.ours} ↓</span>`, 'padding:8px 16px;border-radius:12px;background:rgba(255,178,36,.12);border:2px dashed rgba(255,178,36,.6)');
const hundT = mk('n', `<span class="t" style="font-size:${fz(30)}px;color:${C.cream};white-space:nowrap"></span>`, 'background:none;border:none;padding:0');
/* RBI */
const rbiC = card(700, 220, `<svg width="120" height="92" viewBox="0 0 120 92"><path d="M60 6 L112 30 H8 Z" fill="none" stroke="${C.cream}" stroke-width="6" stroke-linejoin="round"/><path d="M22 38v34M42 38v34M60 38v34M78 38v34M98 38v34" stroke="${C.cream}" stroke-width="8" stroke-linecap="round"/><path d="M8 82h104" stroke="${C.cream}" stroke-width="8" stroke-linecap="round"/></svg>` + title(X.rbi, 38));
const ledger = card(860, 330, '');
/* scale */
const statC = card(900, 330, `<div class="t" style="font-size:${fz(22)}px;color:${C.grey}">${X.st0}</div><div class="t" style="font-size:${fz(54)}px;margin-top:12px;white-space:nowrap">${X.st1}</div><div class="t" style="font-size:${fz(34)}px;color:${C.amber};margin-top:12px;white-space:nowrap">${X.st2}</div><div class="t" id="st3" style="font-size:${fz(34)}px;color:${C.amber};margin-top:6px;white-space:nowrap">${X.st3}</div>`);
const st3 = statC.querySelector('#st3');
const wS = document.createElement('div'); wS.style.cssText = 'position:absolute;inset:0;transform-origin:0 0'; ui.insertBefore(wS, ui.children[1] || null);
const flow = []; for (let i = 0; i < 48; i++) flow.push({ el: mk('n', '', `width:30px;height:20px;border-radius:6px;padding:0;background:${[C.amber, C.green, C.blue][i % 3]};border:none`), r: i % RING, ph: (i * .618) % 1, sp: .5 + (i % 5) * .12, out: i % 2 });
[pan1, pan2, bkR, bkS, appC, npciC, raviC, sellC, statC, ledger, rbiC].forEach(e => e.querySelectorAll('.t').forEach(t => fit(t, e.offsetWidth - 40)));
[head, pan1, pan2, bkR, bkS, exTag, l15, l10, owe, xA, xB, bothT, eq, big5, ...ring.map(r => r.el), hub, ours, hundT, rbiC, ledger, statC, ...flow.map(f => f.el)].forEach(e => wS.appendChild(e));
/* ---------- timings ---------- */
const END = B.box2 - .35;   // journey lens-out
const ROUT = Math.max(B.L6 - .15, B.takes + 1.2);   // leave Ravi's bank only after the debit has been seen
const tv = t => 2 * lin(t, B.L2, B.box2);
const DK = { phone: [230, 790], app: [800, 630], npci: [540, 978], ravi: [250, 965], sell: [830, 965] };
const KEY = [[B.L2, 'phone', 0], [B.request - .1, 'phone', 1], [B.appbank, 'phone', 1], [B.appbank + .9, 'app', 1], [B.npci - .1, 'app', 1], [B.npci + .8, 'npci', 1],
  [B.where, 'npci', 1], [B.where + .4, 'npci', 1.15], [B.sellerbank + .2, 'npci', 1.15], [B.sellerbank + .9, 'npci', 1], [B.asks, 'npci', 1], [B.asks + .9, 'ravi', 1],
  [ROUT, 'ravi', 1], [ROUT + .7, 'npci', .9], [B.adds - .5, 'sell', 1], [B.report, 'sell', 1], [B.report + .4, 'sell', 0]];
function msgAt(t) {
  let i = 0; while (i < KEY.length - 1 && t > KEY[i + 1][0]) i++;
  const a = KEY[i], b = KEY[Math.min(i + 1, KEY.length - 1)], k = b[0] > a[0] ? sm((t - a[0]) / (b[0] - a[0])) : 0;
  const pa = DK[a[1]], pb = DK[b[1]]; const bend = a[1] !== b[1] ? Math.sin(k * Math.PI) * 30 : 0;
  return [lerp(pa[0], pb[0], k), lerp(pa[1], pb[1], k) - bend, lerp(a[2], b[2], k)];
}
function phoneScreen(t) {
  const done = t > B.done - .1;
  const h = done ? `<div style="width:110px;height:110px;border-radius:50%;background:${C.green};display:flex;align-items:center;justify-content:center;font:900 64px 'Archivo Black';color:#0b0d10">✓</div><div class="t" style="font-size:${fz(26)}px;color:${C.cream};margin-top:18px;white-space:nowrap">${X.paid}</div>`
    : `<div class="m" style="font-size:46px;color:${C.cream}">₹15.00</div><div class="t" style="font-size:${fz(18)}px;color:${C.grey};margin-top:18px;white-space:nowrap">${X.enter}</div><div style="display:flex;gap:12px;margin-top:16px">${[0, 1, 2, 3].map(() => `<div style="width:18px;height:18px;border-radius:50%;background:${C.cream}"></div>`).join('')}</div>`;
  if (phScr.dataset.h !== h) { phScr.innerHTML = h; phScr.dataset.h = h; }
}
function setRows(el, html) { if (el.dataset.h !== html) { el.innerHTML = html; el.dataset.h = html; } }
const rvRows = raviC.querySelector('#rv_rows'), slRows = sellC.querySelector('#sl_rows');
const glow = col => `0 0 0 3px ${col}, 0 0 50px ${col}55`;
/* ---------- frame ---------- */
function frame(t) {
  /* journey camera: zoom-through into account interfaces (close-ups), then back out */
  const CU = [['npci', N.npci, B.where + .15, B.where + .75, B.sellerbank + .35, B.sellerbank + .95, cuN],
              ['ravi', N.ravi, Math.min(B.asks + .75, B.pinok - .75), Math.min(B.asks + 1.3, B.pinok - .2), ROUT - .6, ROUT, cuR],
              ['sell', N.sell, B.adds - .85, B.adds - .3, B.report - .65, B.report - .1, cuS],
              ['phone', [N.phone[0], N.phone[1] + 20], B.done - .55, B.done, END + 1.0, END + 1.3, null]];
  let zk = 0, tgt = N.npci, panel = null, pk_ = 0;
  CU.forEach(([n, p, a, b, c, d, pnl]) => { const k = win(t, a, b) * (1 - win(t, c, d)); if (k > zk) { zk = k; tgt = p; panel = pnl; } if (pnl) { const kk = sm((k - .55) / .45); place(pnl, 540, 860, lerp(.9, 1, kk) * (1 + .035 * lin(t, b, c)), kk); } });
  const drift = 1 + .045 * sm(lin(t, B.report - .1, B.done - .55)) * (1 - win(t, B.done - .55, B.done));   // slow push while the confirmations race back
  const isPhone = tgt === CU[3][1], Z = lerp(drift, isPhone ? 2.1 + .3 * lin(t, B.done, END + .5) : 2.8, zk), cx0 = 540, cy0 = isPhone ? 900 : 860;
  const ox = zk > 0 ? lerp(tgt[0], cx0, zk) - tgt[0] * Z : N.phone[0] * (1 - Z), oy = zk > 0 ? lerp(tgt[1], cy0, zk) - tgt[1] * Z : (N.phone[1] + 20) * (1 - Z);
  const Wb = 1 + .03 * Math.sin(.6 * t), Wc = `translate(540px,800px) scale(${Wb.toFixed(4)}) translate(-540px,-800px) `, Wcs = `translate(540 800) scale(${Wb.toFixed(4)}) translate(-540 -800) `;   // slow breathing push: never a dead hold
  const M = `translate(${ox.toFixed(2)}px,${oy.toFixed(2)}px) scale(${Z.toFixed(4)})`; wJ.style.transform = Wc + M; gJ.setAttribute('transform', Wcs + `translate(${ox.toFixed(2)} ${oy.toFixed(2)}) scale(${Z.toFixed(4)})`);
  wS.style.transform = Wc; gS.setAttribute('transform', Wcs);
  const wop = isPhone ? 1 : 1 - win(zk, .3, .7); wJ.style.opacity = wop; gJ.style.opacity = wop;
  /* close-up contents */
  if (t > B.where && t < B.sellerbank + 1) {
    const typed = 'chaistall@yourbank'.slice(0, Math.round(18 * lin(t, B.qr - .1, B.upiid + .4)));
    setRows(cuNb, line(X.to, `<span class="m" style="font-size:44px;color:${C.cream}">₹15</span>`) +
      `<div style="margin:18px 0 8px;font-size:${fz(22)}px;color:${C.grey}" class="t">${X.search}</div><div class="m" style="font-size:40px;color:${typed ? C.amber : C.grey};background:#0b0d10;border:2px solid rgba(255,178,36,.5);border-radius:18px;padding:18px 22px;text-align:left;min-height:52px">${typed || '?'}${t < B.upiid + .4 && Math.floor(t * 3) % 2 ? '|' : ''}</div>` +
      (t > B.sellerbank - .2 ? `<div style="margin:30px 0 8px;font-size:${fz(22)}px;color:${C.grey}" class="t">${X.result}</div>` + line(`${ICON.bank(C.green).replace('width="70" height="62"', 'width="46" height="40"')} &nbsp;${X.sell}`, pill(X.found, C.green), C.cream, 36) : ''));
  }
  if (t > B.asks && t < ROUT) {
    const ph = t > B.pinok - .05; const glyph = i => '✱#@%&$*'.charAt((Math.floor(t * 14) + i * 3) % 7);
    setRows(cuRb, line(X.req, `<span class="m" style="font-size:30px;color:${C.amber}">₹15 → chaistall@yourbank</span>`, C.grey, 28) +
      line(X.pinchk, `<span style="display:flex;gap:12px">${[0, 1, 2, 3].map(i => `<span class="m" style="width:76px;height:86px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:46px;background:${ph ? 'rgba(124,227,139,.18)' : '#0b0d10'};border:2px solid ${ph ? C.green : 'rgba(143,195,255,.5)'};color:${ph ? C.green : C.blue}">${ph ? '✓' : glyph(i)}</span>`).join('')}</span>`) +
      (t > B.money - .3 ? line(X.balchk, t > B.money + .2 ? pill(X.enough, C.green) : `<span style="width:300px;height:34px;border-radius:17px;background:#0b0d10;overflow:hidden;border:2px solid rgba(255,255,255,.15)"><span style="display:block;height:100%;width:${(100 * lin(t, B.money - .3, B.money + .2)).toFixed(0)}%;background:${C.green}"></span></span>`) : '') +
      (t > B.takes - .05 ? `<div style="height:2px;background:rgba(255,255,255,.1);margin:20px 0"></div>` + line(`${X.debit}<br><span style="font-size:.7em;color:${C.grey}">${X.toS}</span>`, `<span class="m" style="font-size:${(86 + 16 * bump(t, B.takes, B.takes + .5, .15)).toFixed(0)}px;color:${C.red}">−₹15.00</span>`, C.cream, 26) : ''));
  }
  if (t > B.adds - 1 && t < B.report) {
    setRows(cuSb, line(X.req, `<span class="m" style="font-size:32px;color:${C.amber}">₹15 · ${X.deb}</span>`, C.grey, 28) +
      (t > B.adds - .05 ? line(`${X.credit}<br><span style="font-size:.7em;color:${C.grey}">${X.fromR}</span>`, `<span class="m" style="font-size:${(86 + 16 * bump(t, B.adds, B.adds + .5, .15)).toFixed(0)}px;color:${C.green}">+₹15.00</span>`, C.cream, 26) : '') +
      (t > B.adds + 1 ? line(X.notify, '', C.green, 28) : ''));
  }
  const J = t < END + 1.2, Sx = t > B.wait - .5;
  /* backgrounds */
  bgB.style.opacity = win(t, B.wait, B.wait + .6) * (1 - win(t, B.L10 + .2, B.L10 + .8));
  /* ---- journey ---- */
  const on = (a, f = .35) => win(t, a - f, a + .15);
  const jv = J ? 1 : 0;
  const focus = t < B.appbank ? 'phone' : t < B.npci - .1 ? 'app' : t < B.asks ? 'npci' : t < ROUT ? 'ravi' : t < B.report ? 'sell' : t < B.done - .2 ? 'npci' : 'phone';
  const dimOf = k => (focus === k ? 1 : .42);
  /* phone: lands from the lens */
  const pk = win(t, B.L2 + .1, B.L2 + 1.3); phoneScreen(t);
  place(phone, lerp(760, N.phone[0], pk), lerp(1060, N.phone[1], pk), lerp(1.7, 1, pk), jv * lerp(1, dimOf('phone'), win(t, B.appbank - .2, B.appbank + .3)) * (t > B.done - .3 ? 1 / dimOf('phone') : 1), focus === 'phone' && pk > .9 ? glow(C.amber) : 'none');
  place(appC, ...N.app, lerp(.9, 1, on(B.appbank)), jv * on(B.appbank) * dimOf('app'), focus === 'app' ? glow(C.amber) : 'none');
  place(npciC, ...N.npci, lerp(.9, 1, on(B.switch)), jv * on(B.switch) * dimOf('npci'), focus === 'npci' ? glow(C.blue) : 'none');
  npciC.querySelector('#npciS').style.opacity = win(t, B.npci - .2, B.npci + .2);
  place(sellC, ...N.sell, lerp(.9, 1, on(B.sellerbank)), jv * on(B.sellerbank) * (focus === 'sell' ? 1 : t < B.asks ? .7 : .42), focus === 'sell' ? glow(C.green) : 'none');
  place(raviC, ...N.ravi, lerp(.9, 1, on(B.asks)), jv * on(B.asks) * dimOf('ravi'), focus === 'ravi' ? glow(C.amber) : 'none');
  setRows(rvRows, (t > B.pinok ? row(X.pinok, C.green) : '') + (t > B.money ? row(X.bal, C.green) : '') + (t > B.takes ? row(`<span>${X.racc}</span><span class="m" style="font-size:34px;color:${C.red}">−₹15</span>`, C.cream, 1) : ''));
  setRows(slRows, (t > B.sellerbank && t < B.adds ? row(X.found, C.blue) : '') + (t > B.adds ? row(`<span>${X.sacc}</span><span class="m" style="font-size:34px;color:${C.green}">+₹15</span>`, C.cream, 1) : '') + (t > B.done ? row(X.spk, C.green) : ''));
  draw(A1, jv * win(t, B.appbank - .1, B.appbank + .6), .9); draw(A2, jv * win(t, B.npci - .1, B.npci + .6), .9); draw(LK, jv * win(t, B.sellerbank - .2, B.sellerbank + .4), (1 - win(t, B.asks, B.asks + .4)) * .9);
  draw(A3, jv * win(t, B.asks, B.asks + .6), .9); draw(A4, jv * win(t, ROUT - .05, ROUT + .4), .9); draw(A5, jv * win(t, ROUT + .4, ROUT + .9), .9);
  [[0, B.report, B.report + .5], [1, B.report + .1, B.report + .6], [2, B.report + .6, B.report + 1.1], [3, B.report + 1.1, B.done - .1]].forEach(([i, a, z]) => {
    draw(G[i], jv * win(t, a, z), 1);
    const P = G[i], k = lin(t, a, z), pt = P.getPointAtLength(+P.dataset.L * sm(k)); place(tickDot[i], pt.x, pt.y, 1, jv * (k > 0 && k < 1 ? 1 : 0)); });
  if (isPhone && zk > 0) [appC, npciC, raviC, sellC, ...tickDot].forEach(e => e.style.opacity = (+e.style.opacity * (1 - zk)).toFixed(3));
  if (isPhone) gJ.style.opacity = (1 - zk).toFixed(3);
  /* the hero message */
  const [mx, my, ms] = msgAt(t); const mOp = jv * win(t, B.request - .3, B.request + .1) * (1 - win(t, B.report + .1, B.report + .5));
  mto.innerHTML = t < B.qr - .1 ? `${X.to}: ?` : `${ICON.qr(C.amber).replace('width="34" height="34"', 'width="16" height="16"')} ${X.to}: chaistall@yourbank`;
  mto.style.color = t > B.qr - .1 && t < B.sellerbank + .9 ? C.amber : C.cream;
  mh.textContent = t > B.takes ? X.deb : X.msgH; mh.style.color = t > B.takes ? C.green : C.amber;
  mpin.style.opacity = .6 + .4 * bump(t, B.encrypted, B.encrypted + 1.2);
  place(msg, mx, my, ms * (1 + .06 * bump(t, B.encrypted, B.encrypted + .6, .2)), mOp, `0 18px 50px rgba(0,0,0,.55), 0 0 ${30 + 30 * bump(t, B.encrypted, B.encrypted + .8)}px rgba(255,178,36,.35)`);
  /* chrome */
  tag.style.display = 'flex'; place(tag, 60 + tag.offsetWidth / 2, 128, 1, (J ? win(t, B.L2, B.L2 + .4) : 0) + (t > B.L10 + .3 ? win(t, B.L10 + .3, B.L10 + .7) : 0));
  if (t >= B.L2 && t < END + .8) { timer.innerHTML = `<div class="m" style="font-size:56px;color:${C.cream};line-height:1.1">⏱ ${tv(t).toFixed(2)} s</div><div class="t" style="font-size:${fz(18)}px;color:${C.blue};margin-top:4px;white-space:nowrap">${X.lab}</div>`;
    place(timer, 1080 - 60 - timer.offsetWidth / 2, 269, 1, 1); } else place(timer, 0, 0, 1, 0);
  /* ---- settlement ---- */
  const sv = Sx && t < B.L10 + .6 ? 1 : 0;
  place(head, 540, 270, 1, sv * win(t, B.wait + .1, B.wait + .5) * (1 - win(t, B.rbi - 1.4, B.rbi - 1.0)));
  const p1 = win(t, B.L8, B.L8 + .4) * (1 - win(t, B.owes - .5, B.owes - .2)), p2 = win(t, B.different - .2, B.different + .2) * (1 - win(t, B.owes - .5, B.owes - .2));
  place(pan1, 540, 640, 1 + .04 * lin(t, B.L8, B.owes), sv * p1 * (t > B.notyet - .1 ? .45 : 1), t < B.notyet - .1 ? glow(C.green) : 'none');
  place(pan2, 540, 960, lerp(.94, 1, p2) * (1 + .03 * lin(t, B.different, B.owes)), sv * p2, t > B.notyet - .1 ? glow(C.amber) : 'none');
  const bk = win(t, B.owes - .4, B.owes) * (1 - win(t, B.hundreds - .3, B.hundreds + .3));
  const zo = win(t, B.hundreds - .3, B.hundreds + .5);   // zoom out into the ring
  place(bkR, lerp(185, ring[0].x, zo), lerp(732, ring[0].y, zo), lerp(1, .5, zo), sv * Math.max(bk, 0) * (t > B.n5 + .2 ? .8 : 1));
  place(bkS, lerp(895, ring[1].x, zo), lerp(732, ring[1].y, zo), lerp(1, .5, zo), sv * Math.max(bk, 0) * (t > B.n5 + .2 ? .8 : 1));
  place(owe, 540, 600, lerp(.9, 1, win(t, B.owes - .1, B.owes + .2)), sv * win(t, B.owes - .1, B.owes + .2) * (1 - win(t, B.n15 - .3, B.n15)));
  draw(S15, sv * (win(t, B.owes - .1, B.owes + .4) * (1 - win(t, B.L9 + .2, B.n15 - .2)) + win(t, B.n15, B.n15 + .5)), (1 - .7 * win(t, B.nboth, B.nboth + .3)) * (1 - win(t, B.n5 - .1, B.n5 + .2)) * (1 - zo));
  draw(S10, sv * win(t, B.n10, B.n10 + .5), (1 - .7 * win(t, B.nboth, B.nboth + .3)) * (1 - win(t, B.n5 - .1, B.n5 + .2)) * (1 - zo));
  draw(S5, sv * win(t, B.n5, B.n5 + .4), 1 - zo);
  place(l15, 540, 545, 1, sv * win(t, B.n15, B.n15 + .3) * (1 - .6 * win(t, B.nboth, B.nboth + .3)) * (1 - win(t, B.n5 - .1, B.n5 + .2)));
  place(l10, 540, 925, 1, sv * win(t, B.n10, B.n10 + .3) * (1 - .6 * win(t, B.nboth, B.nboth + .3)) * (1 - win(t, B.n5 - .1, B.n5 + .2)));
  const xk = sv * win(t, B.nboth, B.nboth + .3) * (1 - win(t, B.n5 - .1, B.n5 + .2));
  place(xA, 540, 588, lerp(1.4, 1, xk), xk); place(xB, 540, 876, lerp(1.4, 1, xk), xk); place(bothT, 540, 1010, 1, xk * (1 - win(t, B.ndiff - .2, B.ndiff)));
  const eqs = t > B.n5 - .05 ? '' : `<span class="m" style="font-size:96px;color:${C.amber}">₹15</span><span class="m" style="font-size:96px;color:${C.cream}">−</span><span class="m" style="font-size:96px;color:${C.blue}">₹10</span>`;
  if (eq.dataset.h !== eqs) { eq.innerHTML = eqs; eq.dataset.h = eqs; }
  place(eq, 540, 1110, 1, sv * win(t, B.ndiff - .1, B.ndiff + .2) * (t > B.n5 - .05 ? 0 : 1));
  place(big5, 540, 1100, lerp(.6, 1, win(t, B.n5 - .05, B.n5 + .35)) * (1 + .04 * Math.sin((t - B.n5) * 3)), sv * win(t, B.n5 - .05, B.n5 + .2) * (1 - zo));
  place(exTag, 540, 380, 1, sv * win(t, B.L9 - .1, B.L9 + .3) * (1 - win(t, B.rbi - 1.4, B.rbi - 1.0))); place(ours, (ring[0].x + ring[1].x) / 2 + 40, ring[1].y - 120, 1, sv * win(t, B.hundreds + .3, B.hundreds + .7) * (1 - win(t, B.rbi - 1.4, B.rbi - 1.0)));
  /* hundreds of banks → NPCI nets → one amount each */
  const R0 = B.rbi - 1.0; const rv = sv * zo * (1 - win(t, R0 - .4, R0));
  ring.forEach((r, i) => { const nv = r.el.querySelector('.netv'); const show = t > B.total + i * .04;
    nv.textContent = show ? NETV[i] : ''; nv.style.color = NETV[i][0] === '+' ? C.green : C.red;
    place(r.el, r.x, r.y, (i < 2 ? 1 : .9) * lerp(.6, 1, win(t, B.hundreds + i * .03, B.hundreds + .4 + i * .03)), (i < 2 ? rv : rv * win(t, B.hundreds + i * .03, B.hundreds + .4 + i * .03)) * (i < 2 && t > B.total ? 1 : t > B.total ? .75 : 1), i < 2 && t > B.total ? glow(i ? C.green : C.red) : 'none'); });
  pairP.forEach((p, i) => { const a = B.hundreds + .2 + i * .05; draw(p, rv > 0 ? win(t, a, a + .4) : 0, .55 * (1 - win(t, B.addup - .1, B.addup + .4))); });
  spokeP.forEach((p, i) => { const k = rv > 0 ? win(t, B.addup + i * .03, B.addup + .4 + i * .03) : 0; draw(p, k, .9 * (1 - win(t, B.total + .4, B.total + .9))); if (k >= 1) { p.style.strokeDasharray = '18 12'; p.style.strokeDashoffset = (-(t - B.addup) * 70).toFixed(1); } });
  place(hub, 540, 860, lerp(.85, 1, win(t, B.several - .1, B.several + .3)) * (1 + .05 * Math.sin((t - B.several) * 3.2) * win(t, B.addup, B.addup + .3)), rv * win(t, B.several - .1, B.several + .3), t > B.addup ? glow(C.blue) : 'none');
  const hText = t < B.several ? X.hundreds : t < B.total ? X.netting : X.net1; const hs = hundT.querySelector('span'); if (hs.textContent !== hText) hs.textContent = hText;
  place(hundT, 540, 455, 1, rv);
  /* RBI: the settlement accounts are the focus */
  const rb = sv * win(t, R0 - .2, R0 + .3) * (1 - win(t, B.L10 + .1, B.L10 + .5));
  place(rbiC, 540, 460, lerp(.92, 1, rb), rb);
  const lg = `<div class="t" style="font-size:${fz(22)}px;color:${C.grey};margin-bottom:14px;white-space:nowrap">${X.acct}</div>`
    + (t > R0 + .5 ? row(`<span>${X.ravi}</span><span class="m" style="font-size:52px;color:${C.red}">−₹5</span>`, C.cream, 1) : '')
    + (t > R0 + .9 ? row(`<span>${X.sell}</span><span class="m" style="font-size:52px;color:${C.green}">+₹5</span>`, C.cream, 1) : '')
    + (t > R0 + 1.3 ? row(`<span style="color:${C.grey}">${X.others}</span>`, C.grey) : '');
  setRows(ledger, lg); place(ledger, 540, 880, 1, rb, rb > .5 ? glow(C.blue) : 'none');
  /* ---- scale ---- */
  const sc = win(t, B.L10 + .3, B.L10 + .8);
  if (!J) { place(npciC, 540, 1000, 1, sc, glow(C.blue)); npciC.style.zIndex = 5; } else npciC.style.zIndex = '';
  if (t > B.L10) { npciC.querySelector('#npciS').style.opacity = 0; }
  flow.forEach(f => { const r = ring[f.r]; const u = (t * f.sp * .5 + f.ph) % 1; const k = f.out ? u : 1 - u; const x = lerp(540, r.x, k), y = lerp(1000, r.y + 140, k);
    place(f.el, x, y, 1, sc * Math.sin(u * Math.PI) * .9); });
  place(statC, 540, 470, lerp(.94, 1, sc), sc, t > B.seconds - .1 ? glow(C.amber) : 'none');
  st3.style.transform = `scale(${1 + .08 * bump(t, B.seconds, B.seconds + 1.2)})`;
  const el = document.getElementById('time'); if (el) el.textContent = t.toFixed(2) + ' s';
}
const D = B.L10e + 6;
Promise.all([document.fonts.load("52px 'Archivo Black'"), document.fonts.load("700 40px 'Space Mono'"), document.fonts.load("900 56px 'WhyTelugu'").catch(() => {})]).then(() => setTimeout(() => {
  [pan1, pan2, bkR, bkS, appC, npciC, raviC, sellC, statC, rbiC].forEach(e => e.querySelectorAll('.t').forEach(t => fit(t, e.offsetWidth - 40)));
  frame(B.L2 + 1);
  window.WHY_RENDER = { ready: true, duration: D, start: 0, cues: () => [], seek: t => { frame(t); return true; } };
  if (!RENDER) {
    const seek = document.getElementById('seek'); seek.max = D; seek.oninput = () => frame(+seek.value);
    let t0 = null, playing = false; const loop = () => { if (!playing) return; const t = (performance.now() - t0) / 1000; seek.value = t; frame(t); requestAnimationFrame(loop); };
    document.getElementById('play').onclick = () => { playing = !playing; t0 = performance.now() - seek.value * 1000; loop(); };
    const fs = () => { const s = Math.min(innerWidth / 1080, (innerHeight - 50) / 1920); stage.style.transform = `scale(${s})`; }; fs(); addEventListener('resize', fs);
  }
}, 300));
})();
