/* ===================================================================
   Lições animadas (SVG + legendas sincronizadas)
   Cada lição: { title, t (tema), dur (s), build(svg) -> update(tSeg), caps: [[s, texto]] }
   =================================================================== */
const LESSONS = (() => {
const NS = 'http://www.w3.org/2000/svg';
const C = { red: '#e53935', red2: '#ffcdd2', blue: '#1e88e5', blue2: '#bbdefb', ink: '#1d1d1f', mut: '#7a7a80', grn: '#43a047', yel: '#fdd835', org: '#fb8c00' };
function mk(p, tag, at, txt) { const e = document.createElementNS(NS, tag); for (const k in at) e.setAttribute(k, at[k]); if (txt != null) e.textContent = txt; p.appendChild(e); return e; }
const lerp = (a, b, f) => a + (b - a) * Math.max(0, Math.min(1, f));
const ease = f => f < 0 ? 0 : f > 1 ? 1 : f * f * (3 - 2 * f);
function strip(g, key, x, y, w, h, durMs) { // ECG que se desenha progressivamente
  const st = GFX.S[key](); const n = Math.round(durMs / 8), pts = [];
  for (let i = 0; i <= n; i++) { const t = i * 8; pts.push([x + w * t / durMs, y + h * .6 - GFX.value(st, t) * h * .26]); }
  mk(g, 'rect', { x, y, width: w, height: h, fill: '#fff7f6', stroke: '#f2c4bf', rx: 6 });
  const p = mk(g, 'path', { fill: 'none', stroke: C.ink, 'stroke-width': 1.5, 'stroke-linejoin': 'round' });
  const dot = mk(g, 'circle', { r: 3, fill: C.red });
  return f => { const k = Math.max(1, Math.floor(f * n)); p.setAttribute('d', 'M' + pts.slice(0, k + 1).map(q => q[0].toFixed(1) + ' ' + q[1].toFixed(1)).join('L')); dot.setAttribute('cx', pts[k][0]); dot.setAttribute('cy', pts[k][1]); };
}
function pill(g, x, y, w, txt, fill, col = '#fff') { const e = mk(g, 'g', {}); mk(e, 'rect', { x: x - w / 2, y: y - 12, width: w, height: 24, rx: 12, fill }); mk(e, 'text', { x, y: y + 4, 'text-anchor': 'middle', 'font-size': 11, 'font-weight': 700, fill: col }, txt); return e; }

const L = [
/* 1 ------------------------------------------------------------- */
{ id: 'atleta', t: 1, title: 'Coração de atleta ou miocardiopatia hipertrófica?', dur: 36,
  build(svg) {
    const g = mk(svg, 'g', {});
    const ttl = mk(svg, 'text', { x: 200, y: 26, 'text-anchor': 'middle', 'font-size': 15, 'font-weight': 800, fill: C.ink }, '');
    const sept = mk(g, 'path', { fill: C.red }), post = mk(g, 'path', { fill: C.red }), cav = mk(g, 'ellipse', { cx: 200, cy: 120, fill: '#fff3f0' });
    const lab1 = mk(g, 'text', { x: 200, y: 66, 'text-anchor': 'middle', 'font-size': 12, 'font-weight': 700, fill: '#fff' }, '');
    const lab2 = mk(g, 'text', { x: 200, y: 122, 'text-anchor': 'middle', 'font-size': 12, 'font-weight': 700, fill: C.blue }, '');
    const sam = mk(g, 'path', { stroke: '#6d4c41', 'stroke-width': 5, fill: 'none', 'stroke-linecap': 'round', opacity: 0 });
    const clues = ['Cavidade > 54 mm', "e' normal", 'VO₂máx > 50 mL/kg/min', 'Regride com destreino', 'TWI lateral / Q patológica', 'LGE na RMC', 'História familiar', 'SAM / obstrução'];
    const cg = clues.map((c, i) => pill(svg, i < 4 ? 92 : 308, 196 + (i % 4) * 0, 150, c, i < 4 ? C.grn : C.red));
    return t => {
      const hcm = t > 16 ? ease((t - 16) / 3) : 0;
      ttl.textContent = t < 16 ? 'Coração de atleta (endurance)' : t < 30 ? 'Miocardiopatia hipertrófica' : 'Pistas para decidir na zona cinzenta';
      const beat = .5 + .5 * Math.sin(t * 5);
      const sT = lerp(14, 40, hcm), pT = lerp(13, 12, hcm), cavR = lerp(118, 82, hcm) * (1 - .08 * beat), cavRy = lerp(34, 22, hcm) * (1 - .12 * beat);
      sept.setAttribute('d', `M60 ${84 - sT} Q200 ${70 - sT} 340 ${84 - sT * (1 - hcm * .5)} L340 84 Q200 70 60 84 Z`);
      post.setAttribute('d', `M60 156 Q200 170 340 156 L340 ${156 + pT} Q200 ${170 + pT} 60 ${156 + pT} Z`);
      cav.setAttribute('rx', cavR); cav.setAttribute('ry', cavRy); cav.setAttribute('cy', lerp(120, 126, hcm));
      lab1.setAttribute('y', 82 - sT / 2 + 2); lab1.textContent = `septo ${Math.round(lerp(12, 22, hcm))} mm`;
      lab2.textContent = `cavidade ${Math.round(lerp(60, 42, hcm))} mm`;
      sam.setAttribute('opacity', hcm); const sw = Math.sin(t * 5);
      sam.setAttribute('d', `M300 120 q-20 ${-6 - sw * 8} -36 ${-4 - sw * 14}`);
      const show = t > 30 ? 1 : 0; g.setAttribute('opacity', 1 - .75 * show);
      cg.forEach((e, i) => { e.setAttribute('opacity', t > 30 + i * .5 ? 1 : 0); e.setAttribute('transform', `translate(0 ${-(i % 4) * 30 - 24})`); });
    };
  },
  caps: [[0, 'No atleta de endurance o VE dilata e a parede espessa pouco e de forma simétrica: é remodelagem para mais volume sistólico.'],
         [8, 'A cavidade é grande (muitas vezes > 54 mm) e a função diastólica é normal. Raramente a espessura passa de 12 mm.'],
         [16, 'Na miocardiopatia hipertrófica o septo espessa de forma assimétrica e a cavidade fica pequena.'],
         [23, 'O movimento sistólico anterior da mitral (SAM) pode obstruir o trato de saída. O sopro aumenta com Valsalva.'],
         [30, 'Na zona cinzenta (13–16 mm), junte as pistas: a verde as que favorecem atleta, a vermelho as que favorecem MCH.']] },

/* 2 ------------------------------------------------------------- */
{ id: 'ic25', t: 4, title: 'O semáforo do ECG do atleta (IC25)', dur: 36,
  build(svg) {
    const box = mk(svg, 'rect', { x: 18, y: 40, width: 56, height: 150, rx: 16, fill: '#263238' });
    const lights = [C.grn, C.yel, C.red].map((c, i) => mk(svg, 'circle', { cx: 46, cy: 70 + i * 46, r: 17, fill: c, opacity: .15 }));
    const ttl = mk(svg, 'text', { x: 96, y: 30, 'font-size': 15, 'font-weight': 800, fill: C.ink }, '');
    const g = mk(svg, 'g', {}); let cur = '', upd = null;
    const sub = mk(svg, 'text', { x: 96, y: 186, 'font-size': 12, 'font-weight': 700, fill: C.mut }, '');
    const plan = [[0, 'erp', 0, 'VERDE – adaptação ao treino', 'Repolarização precoce'], [6, 'av1', 0, 'VERDE – adaptação ao treino', 'BAV 1.º grau (PR < 400 ms)'],
      [12, 'twifem', 1, 'AMARELO – pode requerer avaliação', 'TWI V1–V3 em atleta ♀ ≥ 16 anos'], [18, 'pvc1i', 1, 'AMARELO – pode requerer avaliação', '1 EV com eixo inferior'],
      [24, 'twilat', 2, 'VERMELHO – avaliação adicional', 'TWI lateral'], [30, 'pvcsc', 2, 'VERMELHO – avaliação adicional', 'EV de acoplamento curto (≤ 350 ms)']];
    return t => {
      let p = plan[0]; for (const q of plan) if (t >= q[0]) p = q;
      if (p[1] !== cur) { g.replaceChildren(); upd = strip(g, p[1], 96, 46, 290, 120, 5000); cur = p[1]; }
      upd(Math.min(1, (t - p[0]) / 5));
      lights.forEach((l, i) => { l.setAttribute('opacity', i === p[2] ? .95 : .15); l.setAttribute('r', i === p[2] ? 17 + Math.sin(t * 6) * 1.5 : 17); });
      ttl.textContent = p[3]; ttl.setAttribute('fill', [C.grn, '#b7950b', C.red][p[2]]); sub.textContent = p[4];
    };
  },
  caps: [[0, 'Verde: achados do treino que não precisam de mais exames, como a repolarização precoce e as voltagens altas isoladas.'],
         [6, 'Também verde: bradicardia ≥ 30 bpm, BAV de 1.º grau com PR < 400 ms, Mobitz I e BCRD < 140 ms.'],
         [12, 'Amarelo, novo no IC25: TWI em V1–V3 numa atleta com ≥ 16 anos, TWI inferior, baixa voltagem e desvio do eixo.'],
         [18, 'Uma única EV com eixo inferior é amarela. Dois ou mais achados amarelos levam a avaliação.'],
         [24, 'Vermelho: TWI lateral, depressão de ST, Q patológicas, BCRE, pré-excitação, QT longo, Brugada tipo 1 e BAV avançado.'],
         [30, 'Também vermelho: ≥ 2 EV, EV com eixo não-inferior e EV de acoplamento curto (≤ 350 ms).']] },

/* 3 ------------------------------------------------------------- */
{ id: 'ev', t: 5, title: 'De onde vem a extrassístole?', dur: 40,
  build(svg) {
    mk(svg, 'path', { d: 'M100 40 Q50 60 52 120 Q60 180 140 200 Q220 180 230 120 Q236 60 180 40 Z', fill: '#fdecea', stroke: C.red, 'stroke-width': 2 });
    mk(svg, 'path', { d: 'M100 40 Q60 70 68 130 Q80 175 140 196 L140 60 Z', fill: C.blue2, opacity: .6 });
    mk(svg, 'text', { x: 88, y: 120, 'font-size': 11, fill: C.blue, 'font-weight': 700 }, 'VD'); mk(svg, 'text', { x: 180, y: 120, 'font-size': 11, fill: C.red, 'font-weight': 700 }, 'VE');
    const spots = { rvot: [108, 52], lvot: [160, 50], lpf: [166, 150], lvlat: [222, 120], rvinf: [94, 178] };
    const dots = {}; for (const k in spots) dots[k] = mk(svg, 'circle', { cx: spots[k][0], cy: spots[k][1], r: 7, fill: '#bbb' });
    const ring = mk(svg, 'circle', { r: 7, fill: 'none', stroke: C.org, 'stroke-width': 3 });
    const panel = mk(svg, 'g', {}); let cur = '';
    const ttl = mk(svg, 'text', { x: 270, y: 28, 'font-size': 13, 'font-weight': 800, fill: C.ink, 'text-anchor': 'middle' }, '');
    const risk = mk(svg, 'g', {});
    const plan = [[0, 'rvot', 'Trato de saída VD', 0], [8, 'lvot', 'Trato de saída VE', 0], [16, 'lpf', 'Fascicular', 0], [24, 'lvlat', 'Parede lateral VE', 1], [32, 'rvinf', 'VD inferior/ápex', 1]];
    return t => {
      let p = plan[0]; for (const q of plan) if (t >= q[0]) p = q;
      if (p[1] !== cur) { cur = p[1]; panel.innerHTML = GFX.pvcPanel(cur).replace(/<svg[^>]*>/, '').replace('</svg>', ''); panel.setAttribute('transform', 'translate(248 40) scale(1.24)'); ttl.textContent = p[2];
        risk.replaceChildren(); pill(risk, 330, 186, 130, p[3] ? 'ALTO RISCO → RMC' : 'Baixo risco', p[3] ? C.red : C.grn); }
      for (const k in dots) dots[k].setAttribute('fill', k === cur ? C.org : '#ccc');
      const [x, y] = spots[cur]; const f = (t * 1.5) % 1; ring.setAttribute('cx', x); ring.setAttribute('cy', y); ring.setAttribute('r', 7 + f * 18); ring.setAttribute('opacity', 1 - f);
    };
  },
  caps: [[0, 'Trato de saída do VD: BCRE, eixo inferior e transição depois de V3. É a origem idiopática mais comum.'],
         [8, 'Trato de saída do VE / anel mitral anterior: eixo inferior, negativa só em V1–V2 ou positiva em todas as precordiais.'],
         [16, 'Fascicular (fascículo posterior): BRD incompleto com eixo superior e QRS mais estreito. Comum em jovens, tende a desaparecer.'],
         [24, 'Parede lateral do VE: positiva em V1 e aVR, negativa em aVF. É a mais preocupante, porque aponta para cicatriz não isquémica.'],
         [32, 'VD fora do trato de saída: BCRE com eixo superior. Pensar em cardiomiopatia arritmogénica e pedir RMC.']] },

/* 4 ------------------------------------------------------------- */
{ id: 'pcr', t: 12, title: 'Paragem cardíaca em campo: cada minuto conta', dur: 34,
  build(svg) {
    const steps = ['Reconhecer', 'Ligar 112', 'RCP', 'DAE', 'SAV'];
    const st = steps.map((s, i) => { const g = mk(svg, 'g', { opacity: .25 }); mk(g, 'circle', { cx: 44 + i * 78, cy: 52, r: 24, fill: [C.org, C.blue, C.red, C.yel, C.grn][i] }); mk(g, 'text', { x: 44 + i * 78, y: 92, 'text-anchor': 'middle', 'font-size': 11, 'font-weight': 700, fill: C.ink }, s); mk(g, 'text', { x: 44 + i * 78, y: 57, 'text-anchor': 'middle', 'font-size': 15, 'font-weight': 800, fill: '#fff' }, String(i + 1)); return g; });
    for (let i = 0; i < 4; i++) mk(svg, 'line', { x1: 70 + i * 78, y1: 52, x2: 96 + i * 78, y2: 52, stroke: '#ccc', 'stroke-width': 3 });
    const chest = mk(svg, 'rect', { x: 60, y: 120, width: 120, height: 60, rx: 18, fill: '#ffe0b2' });
    const hands = mk(svg, 'rect', { x: 104, y: 104, width: 32, height: 16, rx: 6, fill: '#8d6e63' });
    const flash = mk(svg, 'path', { d: 'M260 110 l-20 36 h16 l-10 34 l30 -44 h-16 l12 -26z', fill: C.yel, opacity: 0 });
    const clock = mk(svg, 'text', { x: 300, y: 160, 'font-size': 26, 'font-weight': 800, fill: C.red }, '');
    const lab = mk(svg, 'text', { x: 300, y: 182, 'font-size': 10, fill: C.mut }, 'desde o colapso');
    const cnt = mk(svg, 'text', { x: 120, y: 200, 'text-anchor': 'middle', 'font-size': 11, fill: C.mut }, '');
    return t => {
      const k = t < 6 ? 0 : t < 11 ? 1 : t < 20 ? 2 : t < 28 ? 3 : 4;
      st.forEach((g, i) => g.setAttribute('opacity', i <= k ? 1 : .25));
      const comp = k >= 2 ? Math.abs(Math.sin(t * Math.PI * 1.85)) : 0; // ~110/min
      hands.setAttribute('y', 104 + comp * 12); chest.setAttribute('height', 60 - comp * 8); chest.setAttribute('y', 120 + comp * 8);
      cnt.textContent = k >= 2 ? '100–120/min · 5–6 cm' : '';
      flash.setAttribute('opacity', k >= 3 && (t % 2) < .35 ? 1 : 0);
      const sim = Math.min(300, t * 9); clock.textContent = `${Math.floor(sim / 60)}:${String(Math.floor(sim % 60)).padStart(2, '0')}`;
      clock.setAttribute('fill', sim < 180 ? C.grn : C.red);
    };
  },
  caps: [[0, 'Atleta colapsa e não responde. A respiração agónica (gasping) ou movimentos tipo convulsão NÃO excluem PCR.'],
         [6, 'Ligue 112 (ou peça a alguém) e mande trazer o DAE já. O plano de emergência define quem faz o quê.'],
         [11, 'Comprima com força e depressa: 100–120/min, 5–6 cm, deixando o tórax subir. Minimize as pausas.'],
         [20, 'O DAE deve chegar em menos de 3–5 minutos. Seque o tórax se estiver molhado e retire o equipamento que impeça a colocação das pás.'],
         [28, 'Continue até chegar o suporte avançado. Depois de uma PCR revertida, segue-se investigação completa.']] },

/* 5 ------------------------------------------------------------- */
{ id: 'tvpc', t: 7, title: 'TVPC na prova de esforço', dur: 30,
  build(svg) {
    const hr = mk(svg, 'text', { x: 330, y: 34, 'text-anchor': 'middle', 'font-size': 26, 'font-weight': 800, fill: C.red }, '');
    mk(svg, 'text', { x: 330, y: 50, 'text-anchor': 'middle', 'font-size': 10, fill: C.mut }, 'bpm');
    const heart = mk(svg, 'path', { d: 'M0 10 C-14 0 -12 -12 -5 -12 C-2 -12 0 -9 0 -7 C0 -9 2 -12 5 -12 C12 -12 14 0 0 10Z', fill: C.red });
    const ttl = mk(svg, 'text', { x: 20, y: 34, 'font-size': 14, 'font-weight': 800, fill: C.ink }, '');
    const g = mk(svg, 'g', {}); let cur = '', upd = null;
    const plan = [[0, 'brady', 'Repouso – ECG normal', 70], [8, 'pvc1i', 'FC > 120: surgem EV', 125], [15, 'pvc2', 'EV mais frequentes e polimórficas', 140], [22, 'bidir', 'TV bidirecional!', 160]];
    return t => {
      let p = plan[0]; for (const q of plan) if (t >= q[0]) p = q;
      if (p[1] !== cur) { g.replaceChildren(); upd = strip(g, p[1], 20, 62, 370, 130, 5000); cur = p[1]; ttl.textContent = p[2]; }
      upd(Math.min(1, (t - p[0]) / 6));
      const v = Math.round(lerp(65, 165, t / 26)); hr.textContent = v;
      const s = 1 + .15 * Math.abs(Math.sin(t * Math.PI * v / 60)); heart.setAttribute('transform', `translate(280 28) scale(${s * 1.3})`);
    };
  },
  caps: [[0, 'Na TVPC o ECG de repouso é normal. Por isso o diagnóstico escapa ao rastreio só com ECG.'],
         [8, 'Com a subida da FC (tipicamente > 120 bpm) aparecem EV.'],
         [15, 'Com mais esforço surgem EV polimórficas, pares e TVNS.'],
         [22, 'A TV bidirecional (eixo que alterna 180°) é a assinatura. O teste genético (RYR2) rende > 70%. Nadolol ± flecainida.']] },

/* 6 ------------------------------------------------------------- */
{ id: 'miocardite', t: 8, title: 'Regresso ao desporto após miocardite', dur: 30,
  build(svg) {
    mk(svg, 'line', { x1: 50, y1: 110, x2: 350, y2: 110, stroke: '#ccc', 'stroke-width': 6, 'stroke-linecap': 'round' });
    const prog = mk(svg, 'line', { x1: 50, y1: 110, x2: 50, y2: 110, stroke: C.blue, 'stroke-width': 6, 'stroke-linecap': 'round' });
    const run = mk(svg, 'text', { x: 30, y: 96, 'font-size': 22, 'text-anchor': 'middle' }, '🏃');
    const marks = [[50, 'Diagnóstico', 'sem desporto'], [150, '3–6 meses', 'reavaliação'], [250, 'Testes OK?', ''], [350, 'Regresso', 'gradual']];
    marks.forEach(([x, a, b]) => { mk(svg, 'circle', { cx: x, cy: 110, r: 7, fill: '#fff', stroke: C.blue, 'stroke-width': 3 }); mk(svg, 'text', { x, y: 136, 'text-anchor': 'middle', 'font-size': 11, 'font-weight': 700, fill: C.ink }, a); mk(svg, 'text', { x, y: 150, 'text-anchor': 'middle', 'font-size': 10, fill: C.mut }, b); });
    const checks = ['Sem sintomas', 'Troponina normal', 'FEVE normal', 'Sem arritmias (Holter + esforço)', 'RMC: edema resolvido'];
    const ck = checks.map((c, i) => { const g = mk(svg, 'g', { opacity: 0 }); mk(g, 'text', { x: 24 + (i % 2) * 190, y: 30 + Math.floor(i / 2) * 20, 'font-size': 11, fill: C.grn, 'font-weight': 700 }, '✔ ' + c); return g; });
    return t => {
      const f = Math.min(1, t / 24), x = lerp(50, 350, f);
      prog.setAttribute('x2', x); run.setAttribute('x', x);
      ck.forEach((g, i) => g.setAttribute('opacity', t > 12 + i * 2 ? 1 : 0));
    };
  },
  caps: [[0, 'Na fase aguda (miocardite ou miopericardite), suspende-se o exercício competitivo e intenso.'],
         [6, 'A ESC 2020 indicava 3–6 meses. As diretrizes ESC 2025 individualizam a decisão, com papel central da RMC.'],
         [12, 'Antes de regressar: sem sintomas, troponina e FEVE normais e sem arritmias no Holter de 24 h e na prova de esforço.'],
         [20, 'Repetir a RMC se a inicial mostrou edema ou fibrose. Com LGE persistente, a decisão é partilhada e o regresso progressivo.']] },
/* 7 ------------------------------------------------------------- */
{ id: 'wpw', t: 7, title: 'WPW no atleta (consenso HRS 2024)', dur: 36,
  build(svg) {
    const g = mk(svg, 'g', {}); let cur = '', upd = null;
    const boxes = [['Padrão WPW no ECG', 200, 22, C.blue], ['Eco + história familiar', 200, 62, C.blue], ['Joga durante a avaliação', 200, 102, C.grn],
      ['Estudo EF (< 18 a: classe 1)', 104, 146, C.org], ['Marcadores de alto risco?', 296, 146, C.red], ['Ablação (crio se septal)', 200, 190, C.red]];
    const els = boxes.map(([t, x, y, c]) => { const e = mk(svg, 'g', { opacity: .12 }); mk(e, 'rect', { x: x - 86, y: y - 15, width: 172, height: 28, rx: 14, fill: c }); mk(e, 'text', { x, y: y + 4, 'text-anchor': 'middle', 'font-size': 10.5, 'font-weight': 700, fill: '#fff' }, t); return e; });
    const wrap = mk(svg, 'g', { opacity: 0 });
    const tag = mk(svg, 'text', { x: 200, y: 22, 'text-anchor': 'middle', 'font-size': 13, 'font-weight': 800, fill: C.ink }, '');
    return t => {
      const strips = t < 8;
      if (strips) { const k = t < 4 ? 'wpw' : 'wpwloss'; if (k !== cur) { g.replaceChildren(); upd = strip(g, k, 20, 40, 360, 150, 5000); cur = k; } upd(Math.min(1, (t % 4) / 3.5)); tag.textContent = t < 4 ? 'PR curto + onda delta' : 'Perda abrupta no esforço: tranquilizadora, mas imperfeita'; }
      g.setAttribute('opacity', strips ? 1 : 0); tag.setAttribute('opacity', strips ? 1 : 0);
      els.forEach((e, i) => e.setAttribute('opacity', strips ? 0 : t > 8 + i * 4 ? 1 : .12));
    };
  },
  caps: [[0, 'Pré-excitação: PR curto, onda delta e QRS largo. O risco é a FA conduzir muito rápido pela via e degenerar em FV.'],
         [4, 'A perda abrupta da onda delta no esforço sugere via de baixo risco, mas o HRS 2024 lembra que estes marcadores não invasivos são imperfeitos.'],
         [8, 'Todos fazem eco e história familiar (Ebstein, PRKAG2, dissincronia). Se assintomático, continua a jogar durante a avaliação.'],
         [16, 'Estudo eletrofisiológico: recomendado com < 18 anos e padrão persistente, razoável nos adultos.'],
         [22, 'Alto risco: TSV induzível, ERP da via ≤ 250 ms, SPERRI ≤ 250 ms ou vias múltiplas → ablação. Sem alto risco, a ablação continua a ser razoável.'],
         [28, 'Nas vias septais, a crioablação protege o sistema de condução. Nas vias fasciculoventriculares não se ablaciona. Seguimento ≥ 1 ano: recorrência ~8%.']] },
/* 8 ------------------------------------------------------------- */
{ id: 'jovem', t: 3, title: 'O ECG do atleta jovem (EAPC/AEPC 2026)', dur: 36,
  build(svg) {
    const box = mk(svg, 'rect', { x: 18, y: 40, width: 56, height: 150, rx: 16, fill: '#263238' });
    const lights = [C.grn, C.yel, C.red].map((c, i) => mk(svg, 'circle', { cx: 46, cy: 70 + i * 46, r: 17, fill: c, opacity: .15 }));
    const age = mk(svg, 'text', { x: 386, y: 30, 'text-anchor': 'end', 'font-size': 13, 'font-weight': 800, fill: C.blue }, '');
    const ttl = mk(svg, 'text', { x: 96, y: 30, 'font-size': 14, 'font-weight': 800, fill: C.ink }, '');
    const g = mk(svg, 'g', {}); let cur = '', upd = null;
    const sub = mk(svg, 'text', { x: 96, y: 186, 'font-size': 12, 'font-weight': 700, fill: C.mut }, '');
    const plan = [[0, 'juv', 0, 'NORMAL', 'TWI V1–V3: padrão juvenil', '13 anos'],
      [7, 'twifem', 1, 'CRITÉRIOS DE ADULTO', 'TWI V1–V3 numa atleta ≥ 16 anos: amarelo', '17 anos'],
      [14, 'pvc1i', 2, 'INVESTIGAR', 'Qualquer EV no ECG de repouso', '12 anos'],
      [21, 'lqt', 2, 'ANORMAL', 'QTc ≥ 460 ms (ambos os sexos)', '14 anos'],
      [28, 'twilat', 2, 'ANORMAL', 'TWI lateral (V5–V6, DI, aVL)', '15 anos']];
    return t => {
      let p = plan[0]; for (const q of plan) if (t >= q[0]) p = q;
      if (p[1] !== cur) { g.replaceChildren(); upd = strip(g, p[1], 96, 46, 290, 120, 5000); cur = p[1]; }
      upd(Math.min(1, (t - p[0]) / 5));
      lights.forEach((l, i) => { l.setAttribute('opacity', i === p[2] ? .95 : .15); l.setAttribute('r', i === p[2] ? 17 + Math.sin(t * 6) * 1.5 : 17); });
      ttl.textContent = p[3]; ttl.setAttribute('fill', [C.grn, '#b7950b', C.red][p[2]]); sub.textContent = p[4]; age.textContent = p[5];
    };
  },
  caps: [[0, 'Rastreio a partir dos 12 anos (no máximo): história, exame e ECG de 12 derivações, de 2 em 2 anos até aos 16.'],
         [3.5, 'Abaixo dos 16 anos, a TWI em V1–V3 é normal. Abaixo dos 12 anos, até V4 é normal; dos 12 aos 14, V1–V4 é limítrofe.'],
         [7, 'A partir dos 16 anos usam-se os critérios de adulto (IC25): numa atleta, a TWI em V1–V3 passa a amarela.'],
         [14, 'Na criança, qualquer número de EV no ECG de repouso leva a eco, prova de esforço e Holter de 24 h.'],
         [21, 'QT longo: QTc ≥ 460 ms em ambos os sexos. QT curto: < 320 ms. Usar Fridericia se a FC for < 60 ou > 80 bpm.'],
         [28, 'TWI em 2 ou mais derivações entre V4–V6, DI, DII, aVL e aVF é anormal: eco e, se preciso, RMC.']] }
];
function play(host, lesson, onEnd) {
  host.innerHTML = `<div class="lesson"><svg viewBox="0 0 400 210" class="lsvg"></svg><div class="cap"></div>
    <div class="lbar"><button class="lp">⏸</button><div class="ltrack"><div class="lfill"></div></div><button class="lr">↺</button></div></div>`;
  const svg = host.querySelector('svg'), cap = host.querySelector('.cap'), fill = host.querySelector('.lfill');
  const upd = lesson.build(svg); let t = 0, last = performance.now(), run = true, raf;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const tick = now => {
    const dt = (now - last) / 1000; last = now; if (run) t += dt;
    if (t >= lesson.dur) { t = lesson.dur; run = false; host.querySelector('.lp').textContent = '▶'; onEnd && onEnd(); }
    upd(t); let c = lesson.caps[0][1]; for (const [ct, tx] of lesson.caps) if (t >= ct) c = tx;
    if (cap.textContent !== c) { cap.textContent = c; cap.classList.remove('in'); void cap.offsetWidth; cap.classList.add('in'); }
    fill.style.width = (t / lesson.dur * 100) + '%';
    if (host.isConnected) raf = requestAnimationFrame(tick);
  };
  host.querySelector('.lp').onclick = e => { if (t >= lesson.dur) t = 0; run = !run; e.target.textContent = run ? '⏸' : '▶'; };
  host.querySelector('.lr').onclick = () => { t = 0; run = true; host.querySelector('.lp').textContent = '⏸'; };
  host.querySelector('.ltrack').onclick = e => { const r = e.currentTarget.getBoundingClientRect(); t = (e.clientX - r.left) / r.width * lesson.dur; };
  if (reduce) { run = false; t = lesson.dur * .5; host.querySelector('.lp').textContent = '▶'; }
  raf = requestAnimationFrame(tick);
}
return { list: L, play, byTheme: t => L.find(l => l.t === t) };
})();
