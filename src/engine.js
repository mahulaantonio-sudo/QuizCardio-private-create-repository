/* ===================================================================
   CardioSport – motor gráfico: ECG do atleta, painéis de EV,
   ilustrações (eco/RMC/anatomia), mascote e lições animadas.
   Tudo é SVG gerado em código: funciona offline e escala sem perda.
   =================================================================== */
const GFX = (() => {
const G = (x, c, s, a) => a * Math.exp(-((x - c) ** 2) / (2 * s * s));
const sm = (x, a, b) => x <= a ? 0 : x >= b ? 1 : ((x - a) / (b - a)) ** 2 * (3 - 2 * (x - a) / (b - a));
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

/* ---------- modelo de batimento (t em ms desde o início do QRS; devolve mV) ---------- */
const DEF = { p: 1, pA: .15, pD: 100, pr: 160, w: 90, m: 'n', r: 1.1, s: .25, q: .08, tA: .32, tS: 45, qt: 390, u: 0,
  j: 0, st: 0, conv: 0, eps: 0, delta: 0, pInv: 0 };
function beat(t, o) {
  const b = Object.assign({}, DEF, o), W = b.w; let v = 0;
  if (b.p) { const pc = -b.pr + b.pD / 2; v += G(t, pc, b.pD / 5, b.pInv ? -b.pA : b.pA); }
  if (b.prd && b.p) v -= b.prd * sm(t, -b.pr + b.pD * .75, -b.pr + b.pD + 6) * (1 - sm(t, -10, 2));   // depressão do PR (pericardite)
  if (b.delta) v += b.delta * sm(t, -b.delta * 120 - 40, .2 * W) * (1 - sm(t, .3 * W, .5 * W));
  switch (b.m) {
    case 'n': v += G(t, .15 * W, .06 * W, -b.q) + G(t, .42 * W, .1 * W, b.r) + G(t, .72 * W, .09 * W, -b.s); break;
    case 'qw': v += G(t, .2 * W, .1 * W, -b.q) + G(t, .55 * W, .1 * W, b.r) + G(t, .8 * W, .07 * W, -.1); break;
    case 'rS': v += G(t, .2 * W, .08 * W, b.r * .3) + G(t, .58 * W, .13 * W, -b.r * .95); break;
    case 'rbbb': v += G(t, .14 * W, .06 * W, .32) + G(t, .4 * W, .08 * W, -.5) + G(t, .76 * W, .1 * W, .95 * b.r); break;
    case 'lbbb': v += G(t, .32 * W, .15 * W, b.r * .95) + G(t, .7 * W, .13 * W, b.r * .9); break;
    case 'pvcP': v += G(t, .35 * W, .2 * W, b.r) + G(t, .75 * W, .12 * W, b.r * .25); break;   // EV larga positiva
    case 'pvcN': v += G(t, .2 * W, .09 * W, .12 * b.r) + G(t, .55 * W, .2 * W, -b.r); break;   // EV larga negativa (QS/rS)
    case 'brug': v += G(t, .2 * W, .07 * W, .2) + G(t, .5 * W, .1 * W, -.6) + G(t, .86 * W, .1 * W, .6); break;
  }
  if (b.j) v += G(t, W + 6, 9, b.j);                                   // entalhe/ponto J
  const tc = b.qt - 2.1 * b.tS;
  if (b.st) v += b.st * sm(t, W - 5, W + 20) * (1 - sm(t, tc - 10, tc + 1.6 * b.tS));
  if (b.conv) v += b.conv * sm(t, W - 8, W + 8) * (1 - sm(t, W + 40, tc + 20));
  if (b.down) v -= b.down * sm(t, W, W + 40) * (1 - sm(t, tc + 10, tc + 50));
  if (b.eps) v += G(t, W + 22, 5, b.eps) + G(t, W + 36, 4, -b.eps * .7);
  v += G(t, tc, b.tS, b.tA);
  if (b.u) v += G(t, b.qt + 70, 38, b.u);
  return v;
}
const reg = (rr, dur, o, start = 300) => { const a = []; for (let t = start; t < dur - 250; t += rr) a.push({ t, o }); return a; };
const D = 6000;

/* ---------- padrões de ECG do atleta ---------- */
const S = {
  brady: () => ({ lead: 'DII', beats: reg(1450, D, { r: 1.5 }) }),
  sarr: () => { const a = []; let t = 300, i = 0; while (t < D - 300) { a.push({ t, o: { r: 1.4 } }); t += 900 + 330 * Math.sin(i++ / 1.4); } return { lead: 'DII', beats: a }; },
  av1: () => ({ lead: 'DII', beats: reg(1150, D, { pr: 270, r: 1.4 }) }),
  // Mobitz I: PP constante; o PR alonga até uma P NÃO conduzida (P presente, QRS ausente). P bloqueada isolada da T.
  mob1: () => { const a = []; let t = 250; const prs = [180, 280, 340, null]; let i = 0;
    while (t < D - 250) { const pr = prs[i % 4]; if (pr) a.push({ t: t + pr, o: { pr, qt: 360 } }); else a.push({ pOnly: t }); t += 1000; i++; } return { lead: 'DII', beats: a }; },
  mob2: () => { const a = []; let t = 300, i = 0; while (t < D - 300) { if (i % 3 === 2) a.push({ pOnly: t }); else a.push({ t: t + 170, o: { pr: 170 } }); t += 820; i++; } return { lead: 'DII', beats: a }; },
  chb: () => { const a = []; for (let t = 200; t < D - 200; t += 700) a.push({ pOnly: t }); for (let t = 450; t < D - 300; t += 1700) a.push({ t, o: { p: 0, w: 150, m: 'pvcP', r: 1, tA: -.35, tS: 60, qt: 470 } }); return { lead: 'DII', beats: a }; },
  erp: () => ({ lead: 'V4', beats: reg(1150, D, { r: 1.7, s: .1, j: .22, st: .18, tA: .55, tS: 55 }) }),
  aerp: () => ({ lead: 'V3', beats: reg(1150, D, { m: 'rS', r: 1.3, j: .1, conv: .32, tA: -.32, tS: 48, qt: 400 }) }),
  juv: () => ({ lead: 'V2', beats: reg(900, D, { m: 'rS', r: 1.1, tA: -.28, tS: 44 }) }),
  twifem: () => ({ lead: 'V2', beats: reg(1000, D, { m: 'rS', r: 1.0, tA: -.3, tS: 44 }) }),
  lvh: () => ({ lead: 'V5', beats: reg(1100, D, { r: 2.9, s: .15, tA: .5, tS: 50 }) }),
  crbbb: () => ({ lead: 'V1', beats: reg(1000, D, { m: 'rbbb', w: 130, tA: -.2 }) }),
  crbbbw: () => ({ lead: 'V1', beats: reg(1000, D, { m: 'rbbb', w: 165, r: 1.1, tA: -.25 }) }),
  lbbb: () => ({ lead: 'V6', beats: reg(950, D, { m: 'lbbb', w: 160, r: 1.1, tA: -.42, down: .08, tS: 55 }) }),
  twilat: () => ({ lead: 'V5', beats: reg(1050, D, { r: 1.9, tA: -.45, tS: 50 }) }),
  twiinf: () => ({ lead: 'aVF', beats: reg(1050, D, { r: 1.0, tA: -.25, tS: 45 }) }),
  stdep: () => ({ lead: 'V5', beats: reg(1000, D, { r: 1.7, down: .16, tA: -.05, tS: 45 }) }),
  qwave: () => ({ lead: 'DII', beats: reg(1000, D, { m: 'qw', q: .55, r: .8, w: 105, tA: .2 }) }),
  lowv: () => ({ lead: 'DII', beats: reg(950, D, { pA: .05, r: .32, s: .08, q: .02, tA: .08 }) }),
  wpw: () => ({ lead: 'DII', beats: reg(950, D, { pr: 95, w: 135, delta: .45, r: 1.1, tA: -.12 }) }),
  lqt: () => ({ lead: 'DII', beats: reg(1000, D, { qt: 590, tS: 70, tA: .3, r: 1.2 }) }),
  sqt: () => ({ lead: 'DII', beats: reg(1000, D, { qt: 275, tS: 26, tA: .55, r: 1.2 }) }),
  brug1: () => ({ lead: 'V1', beats: reg(950, D, { m: 'brug', w: 110, conv: .4, tA: -.3, tS: 46 }) }),
  epsilon: () => ({ lead: 'V1', beats: reg(950, D, { m: 'rS', r: .9, w: 105, eps: .16, tA: -.28, tS: 45 }) }),
  af: () => { const a = []; let t = 250; while (t < D - 250) { a.push({ t, o: { p: 0, r: 1.2 } }); t += 480 + rnd() * 520; } return { lead: 'DII', beats: a, base: x => .04 * Math.sin(x / 23) + .035 * Math.sin(x / 17 + 1) + .03 * Math.sin(x / 31 + 2) }; },
  pvc1i: () => { const a = reg(1000, D, { r: 1.3 }); a[3] = { t: a[2].t + 560, o: { p: 0, m: 'pvcP', w: 150, r: 1.6, tA: -.45, tS: 60, qt: 430 } }; return { lead: 'DII', beats: a }; },
  pvc2: () => { const a = reg(1000, D, { r: 1.3 }); const pv = { p: 0, m: 'pvcN', w: 150, r: 1.3, tA: .45, tS: 60, qt: 430 };
    a[1] = { t: a[0].t + 580, o: pv }; a[3] = { t: a[2].t + 580, o: pv }; return { lead: 'DII', beats: a }; },
  pvcsc: () => { const a = reg(1000, D, { r: 1.3 }); a[3] = { t: a[2].t + 300, o: { p: 0, m: 'pvcP', w: 140, r: 1.5, tA: -.45, tS: 55, qt: 420 } }; return { lead: 'DII', beats: a }; },
  bidir: () => { const a = []; let i = 0; for (let t = 300; t < D - 250; t += 400) a.push({ t, o: { p: 0, m: i++ % 2 ? 'pvcN' : 'pvcP', w: 130, r: 1.3, tA: i % 2 ? -.35 : .35, tS: 40, qt: 300 } }); return { lead: 'DII', beats: a, tag: 'Prova de esforço – FC ≈ 150 bpm' }; },
  vt: () => ({ lead: 'DII', beats: reg(330, D, { p: 0, m: 'pvcP', w: 160, r: 1.5, tA: -.5, tS: 40, qt: 290 }, 200), tag: 'TV monomórfica ≈ 180 bpm' }),
  vf: () => ({ lead: 'DII', beats: [], base: x => .42 * Math.sin(x / 31) * (.6 + .4 * Math.sin(x / 410)) + .25 * Math.sin(x / 19 + 1.3) + .12 * Math.sin(x / 11 + .4) }),
  peri: () => ({ lead: 'DII', beats: reg(700, D, { r: 1.2, st: .2, prd: .09, tA: .38, tS: 48, qt: 360 }) }),
  stemi: () => ({ lead: 'DIII', beats: reg(900, D, { r: .7, q: .25, st: .38, tA: .5, tS: 50 }) }),
  flutter: () => ({ lead: 'DII', beats: reg(400, D, { p: 0, r: 1.2, tA: .12 }, 260), tag: 'Flutter típico 2:1 – FC ≈ 150 bpm',
    base: x => { const ph = (x % 200) / 200; return ph < .75 ? .13 - .38 * ph / .75 : -.25 + .38 * (ph - .75) / .25; } }),
  wpwloss: () => { const a = []; let i = 0; for (let t = 300; t < D - 200; t += 500) { const pre = i++ < 6; a.push({ t, o: pre ? { pr: 95, w: 130, delta: .45, r: 1.1, tA: -.1, qt: 320, tS: 35 } : { pr: 140, r: 1.2, qt: 320, tS: 35 } }); } return { lead: 'DII', beats: a, tag: 'Prova de esforço – FC ≈ 120 bpm', mark: 3220 }; },
};

function value(st, x) {
  let v = st.base ? st.base(x) : 0;
  for (const b of st.beats) {
    if (b.pOnly != null) { v += G(x, b.pOnly + 50, 20, .15); continue; }
    const t = x - b.t; if (t > -500 && t < 900) v += beat(t, b.o);
  }
  return v;
}
function grid(W, H) {
  let g = '';
  for (let x = 0; x <= W; x++) g += `<line x1="${x}" y1="0" x2="${x}" y2="${H}" stroke="${x % 5 ? '#f7d3cf' : '#eaa39b'}" stroke-width="${x % 5 ? .07 : .15}"/>`;
  for (let y = 0; y <= H; y++) g += `<line x1="0" y1="${y}" x2="${W}" y2="${y}" stroke="${y % 5 ? '#f7d3cf' : '#eaa39b'}" stroke-width="${y % 5 ? .07 : .15}"/>`;
  return g;
}
function ecgSVG(key) {
  seed = 11; const st = S[key](); const dur = D, Wmm = dur / 40, H = 40, mid = H * .58;
  let d = '', pen = false;
  for (let x = 0; x <= dur; x += 4) { const y = mid - value(st, x) * 10; d += (pen ? 'L' : 'M') + (x / 40).toFixed(2) + ' ' + y.toFixed(2); pen = true; }
  let extra = `<text x="1.2" y="4" font-size="3" font-family="sans-serif" fill="#333" font-weight="700">${st.lead}</text>`;
  if (st.tag) extra += `<text x="${Wmm / 2}" y="4" font-size="2.6" font-family="sans-serif" fill="#8a1c15" text-anchor="middle">${st.tag}</text>`;
  if (st.mark) extra += `<line x1="${st.mark / 40}" y1="6" x2="${st.mark / 40}" y2="${H - 4}" stroke="#1565c0" stroke-width=".25" stroke-dasharray="1 1"/>`;
  return `<svg class="ecg" viewBox="0 0 ${Wmm} ${H}" width="100%" preserveAspectRatio="xMidYMid meet" role="img" aria-label="ECG ${st.lead}">${grid(Wmm, H)}${extra}<path class="trace" d="${d}" fill="none" stroke="#111" stroke-width=".34" stroke-linejoin="round"/><text x="${Wmm - 1}" y="${H - 1.2}" text-anchor="end" font-size="2.2" font-family="sans-serif" fill="#777">25 mm/s · 10 mm/mV</text></svg>`;
}

/* ---------- painéis de EV em 4 derivações (batimento sinusal + EV) ---------- */
// pol: amplitude (+/−) da EV em cada derivação; w = largura do QRS
const PVC = {
  rvot:  { w: 150, l: { DII: 1.5, aVF: 1.4, V1: -1.2, V6: 1.1 } },
  lvot:  { w: 140, l: { DII: 1.4, aVF: 1.3, V1: .9, V6: 1.2 } },
  lpf:   { w: 120, l: { DII: -.9, aVF: -1.0, V1: .9, V6: .8 }, rb: 1 },
  lvlat: { w: 175, l: { DII: -1.0, aVF: -1.2, V1: 1.3, aVR: 1.1 } },
  rvinf: { w: 165, l: { DII: -1.2, aVF: -1.3, V1: -1.1, V6: 1.0 } },
};
const SIN = { DII: { r: 1.2 }, aVF: { r: 1.0 }, V1: { m: 'rS', r: 1.0 }, V6: { r: 1.4, tA: .35 }, aVR: { r: -.9, q: 0, s: 0, tA: -.25, pA: -.12 }, DI: { r: .8 } };
function pvcPanel(key) {
  const P = PVC[key], leads = Object.keys(P.l), cw = 60, H = 26;
  let out = '';
  leads.forEach((ld, i) => {
    const x0 = (i % 2) * (cw + 2), y0 = Math.floor(i / 2) * (H + 2);
    const a = P.l[ld];
    const sin = Object.assign({}, SIN[ld]);
    const pv = P.rb && ld === 'V1' ? { p: 0, m: 'rbbb', w: P.w, r: a, tA: -.3, qt: 420 }
      : { p: 0, m: a > 0 ? 'pvcP' : 'pvcN', w: P.w, r: Math.abs(a), tA: a > 0 ? -.4 : .4, tS: 55, qt: 430 };
    const st = { beats: [{ t: 280, o: sin }, { t: 820, o: pv }] };
    let d = '';
    for (let x = 0; x <= 1500; x += 5) d += (x ? 'L' : 'M') + (x0 + x / 25).toFixed(2) + ' ' + (y0 + H * .58 - value(st, x) * 7).toFixed(2);
    out += `<g><rect x="${x0}" y="${y0}" width="${cw}" height="${H}" fill="#fff" stroke="#eaa39b" stroke-width=".25" rx="1.5"/>`
      + `<text x="${x0 + 1.5}" y="${y0 + 4}" font-size="3.2" font-family="sans-serif" font-weight="700" fill="#333">${ld}</text>`
      + `<text x="${x0 + 32.8}" y="${y0 + H - 1.5}" font-size="2.4" font-family="sans-serif" fill="#b3261e" text-anchor="middle">EV</text>`
      + `<path d="${d}" fill="none" stroke="#111" stroke-width=".38" stroke-linejoin="round"/></g>`;
  });
  return `<svg class="ecg" viewBox="0 0 ${2 * cw + 2} ${2 * H + 2}" width="100%" role="img" aria-label="Painel de 4 derivações com extrassístole ventricular">${out}</svg>`;
}

/* ---------- ilustrações (estilo cartoon médico) ---------- */
const MY = '#e57373', MY2 = '#c62828', BLOOD = '#fbe9e7', LGE = '#ffffff';
function frame(inner, label, dark) {
  return `<svg class="ill" viewBox="0 0 320 200" width="100%" role="img" aria-label="${label}"><defs>
  <radialGradient id="bgD" cx="50%" cy="45%" r="70%"><stop offset="0" stop-color="#3a3f4b"/><stop offset="1" stop-color="#16181d"/></radialGradient>
  <linearGradient id="myo" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ef9a9a"/><stop offset="1" stop-color="#c62828"/></linearGradient>
  <filter id="glow"><feGaussianBlur stdDeviation="2.2"/></filter></defs>
  <rect width="320" height="200" rx="14" fill="${dark ? 'url(#bgD)' : '#fff8f3'}"/>${inner}
  <text x="12" y="190" font-size="10" font-family="sans-serif" fill="${dark ? '#cfd3dc' : '#8d6e63'}">${label}</text></svg>`;
}
const ILL = {
  // Eco paraesternal eixo longo – MCH septal assimétrica com SAM
  hcm: () => frame(`<path d="M30 40 L290 40 L290 170 L30 170 Z" fill="none"/>
    <path d="M40 60 Q160 38 250 58 L250 92 Q160 80 40 96 Z" fill="url(#myo)"/><text x="120" y="70" font-size="10" fill="#fff" font-family="sans-serif" font-weight="700">septo 22 mm</text>
    <path d="M40 140 Q160 150 250 138 L250 152 Q160 166 40 158 Z" fill="url(#myo)"/><text x="110" y="155" font-size="9" fill="#fff" font-family="sans-serif" font-weight="700">posterior 10 mm</text>
    <ellipse cx="150" cy="117" rx="95" ry="20" fill="${BLOOD}"/><text x="70" y="121" font-size="10" fill="#8d6e63" font-family="sans-serif">VE</text>
    <path d="M250 100 q-25 4 -38 16" stroke="#6d4c41" stroke-width="4" fill="none" stroke-linecap="round"><animate attributeName="d" dur="1.1s" repeatCount="indefinite" values="M250 100 q-25 4 -38 16;M250 100 q-25 -8 -40 -8;M250 100 q-25 4 -38 16"/></path>
    <text x="214" y="132" font-size="9" fill="#6d4c41" font-family="sans-serif">SAM</text>
    <path d="M250 58 L295 50 L295 100 L250 92" fill="#ffccbc"/><text x="262" y="78" font-size="9" fill="#8d6e63" font-family="sans-serif">Ao</text>`, 'Eco – paraesternal eixo longo'),
  // Coração de atleta: cavidade grande, hipertrofia simétrica ligeira
  athlete: () => frame(`<path d="M40 52 Q160 38 250 52 L250 68 Q160 56 40 70 Z" fill="url(#myo)"/><text x="110" y="61" font-size="9" fill="#fff" font-family="sans-serif" font-weight="700">septo 12 mm</text>
    <path d="M40 152 Q160 166 250 150 L250 164 Q160 180 40 168 Z" fill="url(#myo)"/><text x="100" y="163" font-size="9" fill="#fff" font-family="sans-serif" font-weight="700">posterior 11 mm</text>
    <ellipse cx="148" cy="110" rx="104" ry="38" fill="${BLOOD}"><animate attributeName="ry" dur="1.3s" repeatCount="indefinite" values="38;30;38"/></ellipse>
    <line x1="60" y1="110" x2="240" y2="110" stroke="#1565c0" stroke-width="1.2" stroke-dasharray="4 3"/><text x="118" y="104" font-size="10" fill="#1565c0" font-family="sans-serif" font-weight="700">DTDVE 61 mm</text>
    <text x="262" y="112" font-size="9" fill="#8d6e63" font-family="sans-serif">e' normal</text>`, 'Eco – paraesternal eixo longo'),
  // RMC eixo curto: LGE subepicárdico lateral (cicatriz não isquémica)
  nilvs: () => frame(`<circle cx="160" cy="95" r="62" fill="#5b5f69"/><circle cx="160" cy="95" r="40" fill="#2a2d33"/>
    <path d="M206 60 A62 62 0 0 1 214 130" stroke="${LGE}" stroke-width="7" fill="none" filter="url(#glow)"/><path d="M206 60 A62 62 0 0 1 214 130" stroke="${LGE}" stroke-width="4" fill="none"/>
    <path d="M70 70 Q50 95 72 125 Q88 110 98 95 Q88 78 70 70Z" fill="#5b5f69"/><text x="64" y="100" font-size="9" fill="#cfd3dc" font-family="sans-serif">VD</text>
    <text x="236" y="98" font-size="9" fill="#cfd3dc" font-family="sans-serif">lateral</text>`, 'RMC – eixo curto, realce tardio', 1),
  // RMC eixo curto: LGE mesocárdico em placas nos pontos de inserção do VD (MCH)
  hcmlge: () => frame(`<circle cx="160" cy="95" r="66" fill="#5b5f69"/><circle cx="168" cy="98" r="32" fill="#2a2d33"/>
    <ellipse cx="112" cy="62" rx="9" ry="6" fill="${LGE}" filter="url(#glow)"/><ellipse cx="112" cy="62" rx="6" ry="4" fill="${LGE}"/>
    <ellipse cx="114" cy="130" rx="9" ry="6" fill="${LGE}" filter="url(#glow)"/><ellipse cx="114" cy="130" rx="6" ry="4" fill="${LGE}"/>
    <ellipse cx="124" cy="96" rx="6" ry="10" fill="${LGE}" opacity=".7"/>
    <path d="M60 60 Q36 96 62 132 Q84 112 96 96 Q84 76 60 60Z" fill="#5b5f69"/><text x="54" y="100" font-size="9" fill="#cfd3dc" font-family="sans-serif">VD</text>
    <text x="236" y="80" font-size="9" fill="#fff" font-family="sans-serif">septo muito</text><text x="236" y="92" font-size="9" fill="#fff" font-family="sans-serif">espessado</text>`, 'RMC – eixo curto, realce tardio', 1),
  // RMC: LGE subendocárdico território da DA (enfarte)
  milge: () => frame(`<circle cx="160" cy="95" r="62" fill="#5b5f69"/><circle cx="160" cy="95" r="40" fill="#2a2d33"/>
    <path d="M122 82 A40 40 0 0 1 190 64" stroke="${LGE}" stroke-width="10" fill="none" filter="url(#glow)"/><path d="M124 80 A40 40 0 0 1 188 66" stroke="${LGE}" stroke-width="6" fill="none"/>
    <path d="M70 70 Q50 95 72 125 Q88 110 98 95 Q88 78 70 70Z" fill="#5b5f69"/><text x="64" y="100" font-size="9" fill="#cfd3dc" font-family="sans-serif">VD</text>
    <text x="150" y="24" font-size="9" fill="#cfd3dc" font-family="sans-serif">anterior</text>`, 'RMC – eixo curto, realce tardio', 1),
  // Anomalia coronária: CE do seio direito com trajeto interarterial
  acaoc: () => frame(`<circle cx="150" cy="105" r="42" fill="#ffccbc" stroke="#bf360c" stroke-width="2"/><text x="138" y="109" font-size="11" fill="#bf360c" font-family="sans-serif" font-weight="700">Ao</text>
    <circle cx="222" cy="60" r="30" fill="#bbdefb" stroke="#1565c0" stroke-width="2"/><text x="214" y="64" font-size="11" fill="#1565c0" font-family="sans-serif" font-weight="700">AP</text>
    <text x="96" y="132" font-size="8" fill="#6d4c41" font-family="sans-serif">seio D</text><text x="118" y="78" font-size="8" fill="#6d4c41" font-family="sans-serif">seio E</text>
    <path d="M140 132 C120 160 70 160 50 130" stroke="#c62828" stroke-width="5" fill="none" stroke-linecap="round"/><text x="40" y="168" font-size="9" fill="#c62828" font-family="sans-serif">CD</text>
    <path d="M150 128 C200 118 186 82 192 70 C200 50 250 30 290 40" stroke="#c62828" stroke-width="5" fill="none" stroke-linecap="round" stroke-dasharray="6 0"><animate attributeName="stroke-width" dur="1s" repeatCount="indefinite" values="5;3;5"/></path>
    <text x="236" y="112" font-size="9" fill="#c62828" font-family="sans-serif" font-weight="700">CE entre Ao e AP</text>`, 'Angio-TC coronária – esquema'),
  // Prolapso mitral com disjunção do anel
  mad: () => frame(`<path d="M30 60 Q160 40 290 60 L290 70 Q160 52 30 72Z" fill="url(#myo)"/>
    <rect x="200" y="64" width="80" height="60" rx="16" fill="${BLOOD}"/><text x="228" y="98" font-size="10" fill="#8d6e63" font-family="sans-serif">AE</text>
    <path d="M40 150 Q160 160 200 150 L200 140 Q160 146 40 138Z" fill="url(#myo)"/>
    <line x1="200" y1="150" x2="200" y2="128" stroke="#1565c0" stroke-width="2"/><text x="150" y="176" font-size="9" fill="#1565c0" font-family="sans-serif" font-weight="700">disjunção do anel (MAD)</text>
    <path d="M200 128 Q185 112 198 100" stroke="#6d4c41" stroke-width="4" fill="none" stroke-linecap="round"><animate attributeName="d" dur="1.2s" repeatCount="indefinite" values="M200 128 Q185 112 170 110;M200 128 Q214 112 222 96;M200 128 Q185 112 170 110"/></path>
    <text x="112" y="112" font-size="9" fill="#6d4c41" font-family="sans-serif">folheto posterior</text>`, 'Eco – eixo longo (sístole)'),
  // Aorta: raiz dilatada
  aorta: () => frame(`<path d="M120 180 L120 120 Q110 90 130 70 Q150 50 160 50 Q170 50 190 70 Q210 90 200 120 L200 180" fill="#ffccbc" stroke="#bf360c" stroke-width="2"/>
    <path d="M160 50 Q160 20 230 18 L300 18" stroke="#bf360c" stroke-width="18" fill="none" opacity=".35"/>
    <line x1="112" y1="96" x2="208" y2="96" stroke="#1565c0" stroke-width="1.5"/><text x="214" y="100" font-size="11" fill="#1565c0" font-family="sans-serif" font-weight="700">46 mm</text>
    <text x="134" y="150" font-size="10" fill="#bf360c" font-family="sans-serif">seios de</text><text x="134" y="162" font-size="10" fill="#bf360c" font-family="sans-serif">Valsalva</text>`, 'Raiz da aorta – atleta de 1,98 m'),
  // VD com aneurisma/discinesia
  arvc: () => frame(`<path d="M80 50 Q40 100 70 150 Q100 175 150 160 L150 60 Q120 40 80 50Z" fill="#bbdefb" stroke="#1565c0" stroke-width="2"/>
    <path d="M150 60 Q210 40 250 80 Q270 140 200 168 Q170 172 150 160Z" fill="#ffcdd2" stroke="#c62828" stroke-width="2"/>
    <path d="M70 150 Q55 165 70 175 Q90 178 92 162" fill="#bbdefb" stroke="#1565c0" stroke-width="2"><animate attributeName="d" dur="1.2s" repeatCount="indefinite" values="M70 150 Q55 165 70 175 Q90 178 92 162;M70 150 Q45 172 66 184 Q92 186 92 162;M70 150 Q55 165 70 175 Q90 178 92 162"/></path>
    <text x="96" y="110" font-size="11" fill="#1565c0" font-family="sans-serif" font-weight="700">VD</text><text x="196" y="116" font-size="11" fill="#c62828" font-family="sans-serif" font-weight="700">VE</text>
    <text x="20" y="40" font-size="9" fill="#1565c0" font-family="sans-serif">discinesia/aneurisma regional</text>`, 'RMC cine – 4 câmaras (esquema)'),
  // Eco eixo curto – válvula aórtica bicúspide (abertura em "boca de peixe")
  bav: () => frame(`<circle cx="160" cy="100" r="62" fill="#ffccbc" stroke="#bf360c" stroke-width="2"/>
    <path d="M110 70 Q160 100 210 130" stroke="#6d4c41" stroke-width="3" fill="none"/>
    <ellipse cx="160" cy="100" rx="44" ry="12" transform="rotate(31 160 100)" fill="#2a2d33"><animate attributeName="ry" dur="1.2s" repeatCount="indefinite" values="2;13;2"/></ellipse>
    <path d="M118 98 Q124 110 136 114" stroke="#8d6e63" stroke-width="2" fill="none" stroke-dasharray="3 2"/><text x="96" y="128" font-size="9" fill="#8d6e63" font-family="sans-serif">rafe</text>
    <text x="232" y="60" font-size="9" fill="#bf360c" font-family="sans-serif" font-weight="700">2 folhetos</text><text x="232" y="72" font-size="9" fill="#bf360c" font-family="sans-serif">abertura elíptica</text>`, 'Eco – eixo curto da válvula aórtica'),
  // Eco subcostal – derrame pericárdico
  effusion: () => frame(`<ellipse cx="160" cy="100" rx="112" ry="72" fill="#1b1d22"/>
    <ellipse cx="160" cy="100" rx="88" ry="54" fill="url(#myo)"><animate attributeName="rx" dur="1.1s" repeatCount="indefinite" values="88;82;88"/></ellipse>
    <ellipse cx="160" cy="100" rx="62" ry="34" fill="${BLOOD}"/><text x="146" y="104" font-size="10" fill="#8d6e63" font-family="sans-serif">VE</text>
    <path d="M60 40 Q160 6 262 40" stroke="#cfd3dc" stroke-width="2" fill="none"/><text x="118" y="22" font-size="9" fill="#cfd3dc" font-family="sans-serif" font-weight="700">pericárdio</text>
    <text x="236" y="170" font-size="9" fill="#cfd3dc" font-family="sans-serif">derrame (anecoico)</text>`, 'Eco – derrame pericárdico circunferencial', 1),
  // Posição das pás do DAE
  aed: () => frame(`<path d="M110 30 Q160 10 210 30 L230 70 L230 175 L90 175 L90 70 Z" fill="#ffe0b2" stroke="#8d6e63" stroke-width="2"/>
    <circle cx="160" cy="20" r="0" fill="none"/>
    <rect x="102" y="50" width="38" height="26" rx="5" fill="#ffd54f" stroke="#f57f17" stroke-width="2" transform="rotate(-8 121 63)"><animate attributeName="opacity" dur="1.4s" repeatCount="indefinite" values="1;.5;1"/></rect>
    <rect x="196" y="112" width="26" height="38" rx="5" fill="#ffd54f" stroke="#f57f17" stroke-width="2" transform="rotate(10 209 131)"><animate attributeName="opacity" dur="1.4s" begin=".7s" repeatCount="indefinite" values="1;.5;1"/></rect>
    <path d="M160 40 L160 160" stroke="#bcaaa4" stroke-width="1" stroke-dasharray="3 3"/>
    <text x="20" y="66" font-size="9" fill="#5d4037" font-family="sans-serif">pá 1</text><text x="244" y="134" font-size="9" fill="#5d4037" font-family="sans-serif">pá 2</text>`, 'Colocação das pás do DAE'),
};

/* ---------- ECG de 12 derivações (4 colunas × 3 linhas, 2,5 s por coluna) ---------- */
const N12 = { DI: { r: .8, s: .1, tA: .22 }, DII: { r: 1.3, tA: .3 }, DIII: { r: .6, s: .15, tA: .1 }, aVR: { r: -.95, q: 0, s: 0, tA: -.25, pA: -.12 },
  aVL: { r: .45, q: .05, tA: .12 }, aVF: { r: .95, tA: .2 }, V1: { m: 'rS', r: .9, tA: .08, pA: .08 }, V2: { m: 'rS', r: 1.4, tA: .42, st: .06 },
  V3: { r: .9, s: .9, tA: .48, st: .05 }, V4: { r: 1.5, s: .5, tA: .45 }, V5: { r: 1.6, s: .2, tA: .38 }, V6: { r: 1.3, s: .1, tA: .3 } };
const E12 = {
  normal: { rr: 1200, tag: 'Atleta de endurance, 22 anos – 50 bpm', l: { V2: { r: 1.9 }, V3: { j: .12, st: .12 }, V4: { j: .15, st: .14, r: 1.8 }, V5: { j: .1, r: 2.0 } } },
  juv: { rr: 850, tag: 'Futebolista de 13 anos', l: { V1: { tA: -.22 }, V2: { tA: -.3, st: 0 }, V3: { tA: -.2, st: 0 } } },
  twilat: { rr: 1050, tag: 'Futebolista de 19 anos', l: { DI: { tA: -.25 }, aVL: { tA: -.2 }, V4: { tA: -.22 }, V5: { r: 2.1, tA: -.45, down: .06 }, V6: { r: 1.7, tA: -.4, down: .05 } } },
  peri: { rr: 700, tag: 'Dor torácica pleurítica – 86 bpm', all: { prd: .05 }, l: { DI: { st: .12 }, DII: { st: .18, prd: .08 }, DIII: { st: .08 }, aVL: { st: .06 }, aVF: { st: .14 },
    aVR: { down: .12, prd: -.07 }, V1: { prd: 0 }, V2: { st: .16 }, V3: { st: .2 }, V4: { st: .2 }, V5: { st: .18 }, V6: { st: .14 } } },
  stemi: { rr: 850, tag: 'Atleta masters, 58 anos – dor torácica', l: { DII: { st: .3, tA: .45 }, DIII: { st: .42, q: .25, tA: .5 }, aVF: { st: .36, tA: .48 },
    DI: { down: .12, tA: -.05 }, aVL: { down: .24, tA: -.15 }, V2: { down: .1, st: 0 } } },
  lbbb: { rr: 950, tag: 'Ciclista de 38 anos, assintomático – QRS ≈ 160 ms', all: { w: 160, qt: 440, tS: 55 },
    l: { DI: { m: 'lbbb', r: 1.3, tA: -.3, down: .06 }, aVL: { m: 'lbbb', r: .9, tA: -.28, down: .06 }, V5: { m: 'lbbb', r: 1.4, tA: -.38, down: .08 }, V6: { m: 'lbbb', r: 1.3, tA: -.35, down: .07 },
      DII: { m: 'lbbb', r: .5, tA: -.08 }, DIII: { m: 'pvcN', r: .4, tA: .1 }, aVF: { m: 'pvcN', r: .3, tA: .06 }, aVR: { m: 'pvcN', r: .8, tA: .2, q: 0, s: 0 },
      V1: { m: 'pvcN', r: 1.3, st: .14, tA: .32 }, V2: { m: 'pvcN', r: 1.7, st: .2, tA: .42 }, V3: { m: 'pvcN', r: 1.3, st: .16, tA: .36 }, V4: { m: 'lbbb', r: .8, tA: -.1 } } },
  brug: { rr: 950, tag: 'V1–V2 no 2.º espaço intercostal – judoca de 25 anos', l: { V1: { m: 'brug', w: 110, conv: .7, tA: -.42, tS: 46 }, V2: { m: 'brug', w: 110, conv: .85, tA: -.45, tS: 46 }, V3: { j: .08, st: .06 } } },
  wpw: { rr: 950, tag: 'Nadador de 16 anos, assintomático – PR ≈ 95 ms', all: { pr: 95, w: 135, delta: .42, tA: -.1 },
    l: { aVR: { delta: -.25, tA: .15 }, V1: { delta: .15, tA: .05 }, DIII: { delta: .1 }, V2: { delta: .3, tA: .1 } } },
  arvc: { rr: 900, tag: 'Futebolista de 22 anos com palpitações', l: { V1: { w: 110, eps: .16, tA: -.3 }, V2: { w: 108, eps: .1, tA: -.36, st: 0 }, V3: { tA: -.3, st: 0 }, V4: { tA: -.18 }, DI: { r: .5 }, DII: { r: .7 }, aVF: { r: .5 } } },
  lqt: { rr: 1000, tag: 'Nadadora de 16 anos – QTc ≈ 560 ms', all: { qt: 560, tS: 68 } },
};
function ecg12(key) {
  const P = E12[key], cols = [['DI', 'DII', 'DIII'], ['aVR', 'aVL', 'aVF'], ['V1', 'V2', 'V3'], ['V4', 'V5', 'V6']];
  const CW = 62.5, RH = 32, W = CW * 4, H = RH * 3 + 6; let out = '';
  cols.forEach((col, c) => col.forEach((ld, r) => {
    const o = Object.assign({}, N12[ld], P.all || {}, (P.l || {})[ld] || {});
    const st = { beats: reg(P.rr, 10000, o, 250) }, x0 = c * CW, y0 = r * RH + 6, mid = y0 + RH * .62;
    let d = '';
    for (let t = c * 2500; t <= (c + 1) * 2500; t += 5) d += (d ? 'L' : 'M') + (t / 40).toFixed(2) + ' ' + (mid - value(st, t) * 10).toFixed(2);
    out += `<path d="${d}" fill="none" stroke="#111" stroke-width=".34" stroke-linejoin="round"/><text x="${x0 + 1.2}" y="${y0 + 4}" font-size="3" font-family="sans-serif" font-weight="700" fill="#333">${ld}</text>`;
    if (c) out += `<line x1="${x0}" y1="${mid - 4}" x2="${x0}" y2="${mid + 4}" stroke="#111" stroke-width=".3"/>`;
  }));
  return `<svg class="ecg ecg12" viewBox="0 0 ${W} ${H}" width="100%" role="img" aria-label="ECG de 12 derivações">${grid(W, H)}`
    + `<text x="${W / 2}" y="4" font-size="2.8" font-family="sans-serif" fill="#8a1c15" text-anchor="middle">${P.tag}</text>${out}`
    + `<text x="${W - 1}" y="${H - 1}" text-anchor="end" font-size="2.2" font-family="sans-serif" fill="#777">25 mm/s · 10 mm/mV</text></svg>`;
}

function render(spec) {
  if (!spec) return '';
  const i = spec.indexOf(':'), type = spec.slice(0, i), key = spec.slice(i + 1);
  if (type === 'ecg' && S[key]) return ecgSVG(key);
  if (type === 'pvc' && PVC[key]) return pvcPanel(key);
  if (type === 'ill' && ILL[key]) return ILL[key]();
  if (type === 'e12' && E12[key]) return ecg12(key);
  return '';
}

/* ---------- mascote original: "Batimento", um coração desportista ---------- */
function mascot(mood = 'idle', size = 140) {
  const mouth = mood === 'happy' ? 'M-14 14 Q0 30 14 14' : mood === 'sad' ? 'M-12 22 Q0 12 12 22' : 'M-10 16 Q0 24 10 16';
  const brow = mood === 'sad' ? '<path d="M-24 -12 l10 4 M24 -12 l-10 4" stroke="#5a1410" stroke-width="3" stroke-linecap="round"/>' : '';
  return `<svg class="mascot m-${mood}" viewBox="-80 -80 160 170" width="${size}" height="${size * 1.06}" aria-hidden="true">
  <defs><radialGradient id="hg" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#ff8a80"/><stop offset=".55" stop-color="#e53935"/><stop offset="1" stop-color="#9e1b14"/></radialGradient>
  <radialGradient id="sh" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#000" stop-opacity=".25"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient></defs>
  <ellipse class="shadow" cx="0" cy="80" rx="46" ry="7" fill="url(#sh)"/>
  <g class="body">
    <g class="legs"><path class="legL" d="M-18 46 L-24 70" stroke="#5a1410" stroke-width="6" stroke-linecap="round"/><path class="legR" d="M18 46 L24 70" stroke="#5a1410" stroke-width="6" stroke-linecap="round"/>
    <path d="M-36 70 q8 -8 18 0 l2 6 h-22z" fill="#1e88e5"/><path d="M14 70 q8 -8 18 0 l4 6 h-22z" fill="#1e88e5"/>
    <path d="M-34 75 h20 M16 75 h20" stroke="#fff" stroke-width="2"/></g>
    <g class="arms"><path class="armL" d="M-48 0 Q-66 10 -62 -16" stroke="#5a1410" stroke-width="6" fill="none" stroke-linecap="round"/><path class="armR" d="M48 0 Q66 10 62 -16" stroke="#5a1410" stroke-width="6" fill="none" stroke-linecap="round"/>
    <circle cx="-62" cy="-18" r="7" fill="#fff" stroke="#5a1410" stroke-width="2"/><circle cx="62" cy="-18" r="7" fill="#fff" stroke="#5a1410" stroke-width="2"/></g>
    <path class="heart" d="M0 56 C-70 10 -64 -48 -26 -50 C-10 -51 -2 -40 0 -32 C2 -40 10 -51 26 -50 C64 -48 70 10 0 56Z" fill="url(#hg)" stroke="#7f1510" stroke-width="2.5"/>
    <path d="M-34 -30 q-14 10 -8 30" stroke="#ffcdd2" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>
    <path d="M-50 -30 Q0 -44 50 -30 L48 -22 Q0 -36 -48 -22Z" fill="#1e88e5"/><path d="M46 -28 l14 -8 l2 10z" fill="#1e88e5"/>
    <g class="eyes"><ellipse cx="-17" cy="-4" rx="9" ry="11" fill="#fff"/><ellipse cx="17" cy="-4" rx="9" ry="11" fill="#fff"/>
    <circle class="pupil" cx="-15" cy="-2" r="5" fill="#2b1b17"/><circle class="pupil" cx="19" cy="-2" r="5" fill="#2b1b17"/>
    <circle cx="-13" cy="-5" r="1.8" fill="#fff"/><circle cx="21" cy="-5" r="1.8" fill="#fff"/>
    <rect class="lid" x="-28" y="-16" width="56" height="0" fill="#e53935"/></g>
    ${brow}<path d="${mouth}" stroke="#5a1410" stroke-width="3.2" fill="${mood === 'happy' ? '#7f1510' : 'none'}" stroke-linecap="round"/>
    <circle cx="-30" cy="12" r="5" fill="#ff8a80" opacity=".8"/><circle cx="30" cy="12" r="5" fill="#ff8a80" opacity=".8"/>
  </g></svg>`;
}

/* ---------- confetti (celebração) ---------- */
function confetti(host, n = 40) {
  const cols = ['#e53935', '#1e88e5', '#fdd835', '#43a047', '#8e24aa', '#fb8c00'];
  for (let i = 0; i < n; i++) {
    const s = document.createElement('i'); s.className = 'cf';
    s.style.left = (Math.random() * 100) + '%'; s.style.background = cols[i % cols.length];
    s.style.animationDelay = (Math.random() * .25) + 's'; s.style.setProperty('--dx', ((Math.random() - .5) * 160) + 'px');
    s.style.setProperty('--rot', (Math.random() * 720) + 'deg');
    host.appendChild(s); setTimeout(() => s.remove(), 1700);
  }
}
return { render, ecgSVG, ecg12, E12, pvcPanel, mascot, confetti, S, PVC, ILL, value, beat };
})();
