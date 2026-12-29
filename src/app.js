/* ===================================================================
   CardioSport Quiz – lógica da aplicação
   =================================================================== */
const BANK = JSON.parse(document.getElementById('bank').textContent);
const QS = BANK.questions, THEMES = BANK.themes, VERSION = BANK.version;
const byId = Object.fromEntries(QS.map(q => [q.id, q]));
const FREE = QS.filter(q => !q.c);                       // questões avulsas (os passos de casos só aparecem nos casos e na revisão)
const CASES = {}; QS.filter(q => q.c).forEach(q => { (CASES[q.c] = CASES[q.c] || { id: q.c, t: q.t, title: q.cs, steps: [] }).steps.push(q); });
Object.values(CASES).forEach(c => c.steps.sort((a, b) => a.s - b.s));
const $ = s => document.querySelector(s);
const app = $('#app');
const today = () => { const d = new Date(); return Math.floor((d - d.getTimezoneOffset() * 6e4) / 864e5); };
const ICON = { 1: '🫀', 2: '⚡', 3: '🩺', 4: '📈', 5: '💥', 6: '🧬', 7: '🔌', 8: '🔥', 9: '🌀', 10: '🫁', 11: '💊', 12: '🚑', 13: '🔋', 14: '💉', 15: '🧒' };
const GUIDE = [
  ['AHA – Atualização da doença de Kawasaki', 'Jone et al. – Circulation, 2024', 'Risco elevado, IgIV resistente, seguimento ecocardiográfico'],
  ['ESC – Desporto com cardiopatia congénita (adolescentes e adultos)', 'Budts et al. – Eur Heart J, 2020', 'Avaliação individualizada a partir dos 16 anos'],
  ['ACC/AHA – Cardiopatia congénita no adulto', 'Gurvitz et al. – JACC/Circulation, 2025', 'Substitui a versão de 2018'],
  ['ISHLT – Insuficiência cardíaca pediátrica', '2025 (primeira revisão desde 2014)', 'ARNI e iSGLT2 em crianças selecionadas'],
  ['Critérios Internacionais de ECG em atletas (IC25)', 'Drezner JA et al. – BJSM 2026;60:1690–1715', 'ECG do atleta, semáforo verde/amarelo/vermelho (regras de 2026)'],
  ['EAPC/AEPC – Avaliação cardíaca de atletas pediátricos (< 16 anos)', 'Pieles, Cavarretta et al. – Eur Heart J, 2026', 'Rastreio, ECG e eco pediátricos, z-scores'],
  ['ERC – Diretrizes de ressuscitação', 'Resuscitation, 2025', 'SBV, DAE, SAV e cuidados pós-reanimação'],
  ['AHA – Diretrizes de RCP e cuidados cardiovasculares de emergência', 'Circulation, 2025', 'SAV, bradicardia e taquicardia (tema 14)'],
  ['ESC – Insuficiência cardíaca', 'Eur Heart J, 2026', 'FEVE < 50% vs ≥ 50%, terapêutica fundacional, ARM qualquer FEVE'],
  ['EAPC – Achados anormais do ECG em atletas', 'Finocchiaro, Zorzi, Sharma, D\'Ascenzi et al. – Eur Heart J, 2026 (47:152)', 'Avaliação de TWI, BCRE, BCRD, PR longo, baixa voltagem, EV, QT longo e Brugada'],
  ['FIFA – Rastreio cardíaco e plano de emergência no futebol profissional adulto', 'Consenso FIFA, 2026', 'História, exame e ECG; DAE em todos os treinos e jogos'],
  ['ACC/AHA – Cuidados ao atleta tático com doença CV', 'Dineen et al., 2026', 'Militares, bombeiros e forças de segurança; Gestão Clínica Tática'],
  ['5.ª Definição Universal de Enfarte do Miocárdio', 'ESC/ACC/AHA/WHF, 2026', 'Enfarte primário, secundário e de procedimento'],
  ['ESC – Síndromes coronárias agudas', '2023', 'Antiagregação, reperfusão, prevenção secundária'],
  ['ESC – Síndromes coronárias crónicas', '2024', 'Antianginosos, colquicina'],
  ['ACC/AHA – Dislipidemia', '2026', 'Alvos de LDL, PREVENT, Lp(a)'],
  ['HRS – Arritmias no atleta: avaliação, tratamento e regresso ao desporto', 'Lampert et al. – Heart Rhythm, 2024', 'Síncope, EV, canalopatias, FA, WPW, CDI e pacemaker'],
  ['Heart Rhythm vol. 21 (2024) – artigos originais', 'Micra AV, Aveir DR, LEADR, PFA, FV idiopática, mapas de voltagem', 'Tema 13: eletrofisiologia e dispositivos'],
  ['AHA/ACC – Desporto competitivo em atletas com doença CV', 'Kim, Baggish, Levine et al. – JACC/Circulation, 2025', 'Elegibilidade e decisão partilhada'],
  ['ESC – Miocardite e pericardite', 'Eur Heart J, 2025', 'IMPS, RMC, regresso ao exercício'],
  ['EAPC/ACC – Atletas masters com achados CV anormais', 'Eur Heart J, 2026', 'Atletas ≥ 35 anos'],
  ['ESC – Reabilitação cardíaca', '2026 (primeiras diretrizes)', 'Prescrição de exercício'],
  ['ESC/EACTS – Valvulopatias', '2025', 'Doença valvular'],
  ['ESC – Fibrilhação auricular', '2024', 'CHA₂DS₂-VA, ablação'],
  ['ESC – Hipertensão arterial', '2024', 'PA elevada vs HTA'],
  ['ESC – Miocardiopatias', '2023', 'MCH, CAVD, NDLVC'],
  ['ESC – Arritmias ventriculares e morte súbita', '2022', 'SQTL, Brugada, TVPC'],
  ['ESC – Cardiologia desportiva', '2020', 'Prescrição e elegibilidade'],
  ['Zorzi et al. – Extrassístoles ventriculares em atletas (SIC Sport)', 'Int J Cardiol, 2023', 'Algoritmo das EV'],
  ['Manual de Cardiologia Desportiva do COI', 'Wilson, Drezner, Sharma (eds.)', 'Base de todos os temas'],
];
const CHANGELOG = [
  ['3.11.0', 'Siglas: cada secção de estudo (questões, casos, atlas de ECG, lições, SAV, fármacos e doenças) tem um painel "Siglas desta secção" com o significado das siglas que aparecem no texto. Atualiza-se sozinho ao responder ou ao mudar de secção.'],
  ['3.10.0', 'IC25 atualizado segundo o consenso BJSM 2026 (Drezner et al.): aumento auricular passa a verde, desvio do eixo isolado amarelo, BCRD com TWI até V4 vermelho, onda épsilon e fragmentação fora dos critérios, V1 excluída das Q patológicas, TWI feminina até V4 investigada, IMC ≥ 30 com cautela, regra dos 50% dos batimentos, WPW no atleta com menos de 18 anos com estudo eletrofisiológico. +14 questões de ECG. Total: 667 questões.'],
  ['3.9.0', 'Novo tema 15: cardiologia pediátrica e congénita (59 itens), com 4 casos clínicos pediátricos por fases. Diretrizes atualizadas: Kawasaki AHA 2024, cardiopatia congénita no adulto ACC/AHA 2025, IC pediátrica ISHLT 2025, desporto com cardiopatia congénita ESC 2020 e rastreio da tensão arterial desde os 3 anos (ACC/AHA 2026).'],
  ['3.8.0', 'Consenso EAPC 2025 sobre achados anormais do ECG em atletas, consenso FIFA 2026 (futebol profissional) e declaração ACC/AHA 2026 sobre o atleta tático. +56 questões (total: 595) e 5 casos clínicos novos (27). Novos ECG de 12 derivações (BCRE, Brugada, WPW, CAVD, QT longo) e traçado de flutter. Novo Atlas de ECG com todos os traçados e filtro por semáforo.'],
  ['3.7.0', 'Dois botões novos: Fármacos (86 fichas com família, mecanismo, semivida, eliminação, dose, uso por doença, complicações e associações a evitar) e Doenças cardíacas (25 doenças com diagnóstico, tratamento por fases ligado às fichas, complicações e desporto).'],
  ['3.6.1', 'Três lições animadas de SAV: algoritmo da paragem cardíaca, bradicardia e taquicardia com pulso, e cuidados após o ROSC. Também acessíveis no guia SAV e fármacos.'],
  ['3.6.0', 'Nova secção SAV e fármacos: algoritmos ERC/AHA 2025 por fases, doses de urgência e combinações das diretrizes por doença. Novo tema 14 com 56 questões e 3 casos. Revisão de todos os temas e do Quiz Harrison com as diretrizes ESC 2024–2026 (IC 2026, 5.ª Definição de EAM, valvulopatias 2025).'],
  ['3.5.1', 'Correção do traçado de BAV de 2.º grau Mobitz I: a onda P bloqueada passa a estar bem visível e o que falta é o QRS (não a P).'],
  ['3.5.0', 'Novo consenso EAPC/AEPC 2026 sobre atletas pediátricos e diretrizes ERC 2025 de ressuscitação. +54 questões (total: 471), incluindo 7 novos casos clínicos por fases. ECG de 12 derivações, novos traçados (FV, TV, pericardite, enfarte) e ilustrações (válvula bicúspide, derrame). Toque numa imagem para a ampliar. Nova lição: o ECG do atleta jovem.'],
  ['3.4.0', 'Novo Atlas 3D do coração (anatomia real, BodyParts3D) com quiz de localização por casos clínicos.'],
  ['3.3.0', 'Novo modo Casos clínicos: 12 casos por fases (3–4 passos encadeados, com ECG e imagens). +17 questões nos temas de miocardite/pericardite, coronárias, valvulopatias e emergência. Total: 417 questões. Correções na navegação.'],
  ['3.2.0', 'Versão para PC: Windows (instalador ou portátil), Mac (.dmg) e Linux (.AppImage), na página Releases do GitHub.'],
  ['3.1.1', 'Versão para iPhone/iPad: abrir no Safari e adicionar ao ecrã principal. Funciona sem internet.'],
  ['3.1.0', 'Consenso HRS 2024 sobre arritmias no atleta e 18 artigos da Heart Rhythm 2024: +85 questões, novo tema 13 (eletrofisiologia, dispositivos e ablação) e nova lição animada sobre WPW no atleta.'],
  ['3.0.0', 'Nova app de Cardiologia Desportiva: 276 questões (85 com ECG ou ilustração), 12 temas, IC25 e AHA/ACC 2025, 6 lições animadas, mascote, XP, níveis, medalhas, repetição espaçada, exame simulado e desafio de ECG. O quiz de Harrison continua disponível.'],
];
const BADGES = [
  ['first', '🎯', 'Primeiro passo', 'Responder à 1.ª questão', s => s.answered >= 1],
  ['c50', '💯', 'Meio cento', '50 respostas certas', s => s.correct >= 50],
  ['c250', '🏅', 'Veterano', '250 respostas certas', s => s.correct >= 250],
  ['ecg20', '📈', 'Olho clínico', '20 ECG/imagens certos', s => s.imgOk >= 20],
  ['streak3', '🔥', 'Em chama', '3 dias seguidos', s => s.streak >= 3],
  ['streak7', '🌋', 'Imparável', '7 dias seguidos', s => s.streak >= 7],
  ['exam8', '🎓', 'Aprovado com distinção', 'Exame simulado ≥ 8/10', s => s.bestExam >= 8],
  ['perfect', '⭐', 'Perfeito', 'Uma sessão com 10/10', s => s.perfect],
  ['allthemes', '🗺️', 'Explorador', 'Responder em todos os ' + Object.keys(THEMES).length + ' temas', s => Object.keys(s.th).length >= Object.keys(THEMES).length],
  ['lessons', '🎬', 'Cinéfilo', 'Ver todas as lições', s => (s.lessons || []).length >= LESSONS.list.length],
];
const LEVELS = ['Estagiário', 'Interno', 'Interno sénior', 'Especialista', 'Cardiologista desportivo', 'Consultor', 'Mestre do ECG', 'Lenda do Desporto'];
/* ---------- estado ---------- */
const KEY = 'cardiosport-v3';
let S = load();
function load() {
  let s; try { s = JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) { s = null; }
  return Object.assign({ xp: 0, answered: 0, correct: 0, imgOk: 0, streak: 0, lastDay: null, days: {}, box: {}, th: {}, badges: [], hist: [], bestExam: 0, perfect: false, lessons: [], sound: true, dark: null }, s || {});
}
function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { } }
function applyTheme() { const d = S.dark == null ? matchMedia('(prefers-color-scheme: dark)').matches : S.dark; document.documentElement.dataset.theme = d ? 'dark' : 'light'; }
applyTheme();
const level = xp => Math.floor(Math.sqrt(xp / 60));
const lvlXp = l => 60 * l * l;
/* ---------- som ---------- */
let AC = null;
function tone(ok) {
  if (!S.sound) return; try {
    AC = AC || new (window.AudioContext || window.webkitAudioContext)();
    const notes = ok ? [660, 880, 1320] : [300, 220]; let t = AC.currentTime;
    notes.forEach((f, i) => { const o = AC.createOscillator(), g = AC.createGain(); o.type = ok ? 'triangle' : 'sawtooth'; o.frequency.value = f; g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(ok ? .18 : .08, t + .02); g.gain.exponentialRampToValueAtTime(.0001, t + .16); o.connect(g).connect(AC.destination); o.start(t); o.stop(t + .18); t += .09; });
  } catch (e) { }
}
/* ---------- seleção de questões ---------- */
const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
function weight(q) { const b = S.box[q.id]; if (!b) return 3; if (b.d <= today()) return 6 - Math.min(b.b, 4); return .3; }
function pick(pool, n) {
  const out = [], P = pool.map(q => ({ q, w: weight(q) * (0.5 + Math.random()) }));
  P.sort((a, b) => b.w - a.w);
  const perTheme = {};
  for (const { q } of P) { if (out.length >= n) break; perTheme[q.t] = (perTheme[q.t] || 0) + 1; if (perTheme[q.t] > Math.ceil(n / 5)) continue; out.push(q); }
  for (const { q } of P) { if (out.length >= n) break; if (!out.includes(q)) out.push(q); }
  return shuffle(out);
}
/* ---------- navegação ---------- */
let route = 'home';
function nav(r) { route = r; window.scrollTo(0, 0); render(); }
function render() { drawNav(); ({ home, lessons: lessonsView, progress, more })[route]?.(); sigAuto(); }
/* Siglas (v3.11): painel no fim de cada secção de estudo, com as siglas que aparecem no texto visível.
   Recalcula após cada render e após cada clique dentro da app (respostas, abrir secções, separadores). */
function sigAuto() {
  if (['home', 'progress', 'more', 'result'].includes(route)) { app.querySelector('.sig-auto')?.remove(); return; }
  const old = app.querySelector('.sig-auto');
  if (old) old.style.display = 'none';   // fora do texto medido
  const txt = app.innerText;
  if (old) old.style.display = '';
  const key = siglasEm(txt).join(',');
  if (old && old.dataset.k === key) return;   // mesmas siglas: mantém o painel como estava (aberto ou fechado)
  old?.remove();
  if (key) app.insertAdjacentHTML('beforeend', sigBox(txt));
}
app.addEventListener('click', e => { if (!e.target.closest('.sig-auto')) setTimeout(sigAuto, 0); });
function drawNav() {
  $('#nav').style.display = route === 'quiz' ? 'none' : 'flex';
  $('#nav').innerHTML = [['home', '🏠', 'Início'], ['lessons', '🎬', 'Lições'], ['progress', '📊', 'Progresso'], ['more', '⚙️', 'Mais']]
    .map(([r, i, l]) => `<button class="${route === r ? 'on' : ''}" data-r="${r}"><span class="i">${i}</span>${l}</button>`).join('');
  $('#nav').querySelectorAll('button').forEach(b => b.onclick = () => nav(b.dataset.r));
}
/* ---------- início ---------- */
function greet() {
  const h = new Date().getHours(), lv = level(S.xp);
  const hi = h < 12 ? 'Bom dia' : h < 20 ? 'Boa tarde' : 'Boa noite';
  const due = QS.filter(q => S.box[q.id] && S.box[q.id].d <= today()).length;
  if (!S.answered) return `${hi}! Sou o Batimento ❤️ Vamos treinar cardiologia desportiva?`;
  if (due) return `${hi}! Tens ${due} questões para rever hoje. Bora? 💪`;
  return `${hi}! Nível ${lv + 1}: ${LEVELS[Math.min(lv, LEVELS.length - 1)]}. Continua assim!`;
}
function home() {
  const lv = level(S.xp), a = lvlXp(lv), b = lvlXp(lv + 1), pct = (S.xp - a) / (b - a) * 100;
  const todayN = (S.days[today()] || {}).n || 0;
  app.innerHTML = `
  <div class="hero">${GFX.mascot(S.answered ? 'idle' : 'happy', 116)}<div class="bubble">${greet()}</div></div>
  <div class="card" style="padding:14px 16px"><div class="row"><b>Nível ${lv + 1} · ${LEVELS[Math.min(lv, LEVELS.length - 1)]}</b><span class="sp"></span><span class="chip">${S.xp} XP</span></div>
  <div class="xp"><i style="width:0" data-w="${pct}"></i></div><div class="small" style="margin-top:4px">${b - S.xp} XP para o próximo nível</div></div>
  <div class="stats"><div class="stat"><b>🔥 ${S.streak}</b><span>dias seguidos</span></div><div class="stat"><b>${todayN}/20</b><span>hoje</span></div><div class="stat"><b>${S.answered ? Math.round(S.correct / S.answered * 100) : 0}%</b><span>acerto</span></div></div>
  <div class="tiles">
    <button class="tile big t-red" data-m="daily"><span class="ic">🏃</span><b>Treino diário</b><small>20 questões · repetição espaçada</small></button>
    <button class="tile t-blue" data-m="ecg"><span class="ic">📈</span><b>Desafio ECG</b><small>15 traçados e imagens</small></button>
    <button class="tile t-purple" data-m="exam"><span class="ic">🎓</span><b>Exame simulado</b><small>40 questões · 50 min</small></button>
    <button class="tile big t-pink" data-m="cases"><span class="ic">🩺</span><b>Casos clínicos</b><small>${Object.keys(CASES).length} casos por fases · decisões passo a passo</small></button>
    <button class="tile big t-navy" data-m="sav"><span class="ic">💉</span><b>SAV e fármacos</b><small>algoritmos ERC/AHA 2025 · doses de urgência · combinações das diretrizes por doença</small></button>
    <button class="tile t-plum" data-m="farm"><span class="ic">💊</span><b>Fármacos</b><small>${FARM.list.length} fichas: ação, semivida, interações</small></button>
    <button class="tile t-crim" data-m="doen"><span class="ic">🫀</span><b>Doenças cardíacas</b><small>diagnóstico e tratamento por fases</small></button>
    <button class="tile t-green" data-m="themes"><span class="ic">🗂️</span><b>Por tema</b><small>${Object.keys(THEMES).length} temas</small></button>
    <button class="tile t-orange" data-m="review"><span class="ic">🔁</span><b>Rever erros</b><small>${QS.filter(q => S.box[q.id] && S.box[q.id].b === 0).length} por rever</small></button>
    <button class="tile t-blue" data-m="atlasecg"><span class="ic">🗃️</span><b>Atlas de ECG</b><small>${(BANK.atlas || []).length} traçados com semáforo IC25</small></button>
    <button class="tile t-teal" data-m="lessons"><span class="ic">🎬</span><b>Lições animadas</b><small>${LESSONS.list.length} vídeos com legendas</small></button>
    <button class="tile big t-blue" data-m="atlas"><span class="ic">🫀</span><b>Atlas 3D do coração</b><small>anatomia real · câmaras, válvulas e coronárias · quiz de localização</small></button>
    <button class="tile t-grey" data-m="harrison"><span class="ic">📚</span><b>Quiz Harrison</b><small>cardiologia geral (v2)</small></button>
  </div>
  <p class="small" style="text-align:center;margin-top:16px">${QS.length} questões · v${VERSION} · atualizado com IC25, EAPC 2025–2026, HRS 2024, AHA/ACC 2025–2026, FIFA 2026, ERC/AHA 2025 e ESC 2026</p>`;
  requestAnimationFrame(() => { const x = app.querySelector('.xp i'); if (x) x.style.width = x.dataset.w + '%'; });
  app.querySelectorAll('.tile').forEach(t => t.onclick = () => {
    const m = t.dataset.m;
    if (m === 'themes') return themesView();
    if (m === 'cases') return casesView();
    if (m === 'atlasecg') return ecgAtlas('all');
    if (m === 'sav') return savView();
    if (m === 'farm') { route = 'farm'; drawNav(); return FARM.view(app, () => nav('home')); }
    if (m === 'doen') { route = 'doen'; drawNav(); return DOEN.view(app, () => nav('home')); }
    if (m === 'lessons') return nav('lessons');
    if (m === 'harrison') return location.href = 'harrison.html';
    if (m === 'atlas') return location.href = 'atlas.html';
    start(m);
  });
}
function savView(tab) { route = 'sav'; drawNav(); SAVG.view(app, tab, () => nav('home'), () => start('theme', 14), id => markLesson(id)); window.scrollTo(0, 0); }
function themesView() {
  app.innerHTML = `<div class="row" style="margin-bottom:12px"><button class="ghost" id="bk">← Voltar</button><h2 style="margin:0">Escolha um tema</h2></div>` +
    Object.entries(THEMES).map(([t, n]) => { const s = S.th[t] || { n: 0, c: 0 }, tot = FREE.filter(q => q.t == t).length, p = s.n ? Math.round(s.c / s.n * 100) : 0;
      return `<button class="card" data-t="${t}" style="display:flex;gap:12px;align-items:center;width:100%;text-align:left;padding:14px"><span style="font-size:28px">${ICON[t]}</span><span style="flex:1"><b>${n}</b><div class="small">${tot} questões · ${s.n ? p + '% acerto' : 'por começar'}</div><div class="bar" style="margin-top:6px"><i style="width:${p}%;background:${p >= 70 ? 'var(--ok)' : p >= 50 ? 'var(--yel)' : 'var(--acc)'}"></i></div></span></button>`; }).join('');
  $('#bk').onclick = () => nav('home');
  app.querySelectorAll('[data-t]').forEach(b => b.onclick = () => start('theme', +b.dataset.t));
}
/* ---------- sessão de quiz ---------- */
let Z = null;
function start(mode, t) {
  let pool = FREE, n = 20, title = 'Treino diário';
  if (mode === 'ecg') { pool = FREE.filter(q => q.img); n = 15; title = 'Desafio ECG'; }
  if (mode === 'theme') { pool = FREE.filter(q => q.t === t); n = Math.min(15, pool.length); title = THEMES[t]; }
  if (mode === 'exam') { n = 40; title = 'Exame simulado'; }
  if (mode === 'review') { pool = QS.filter(q => S.box[q.id] && S.box[q.id].b <= 1); n = Math.min(20, pool.length); title = 'Rever erros';
    if (!n) { app.innerHTML = `<div class="card" style="text-align:center">${GFX.mascot('happy', 120)}<h2>Sem erros para rever!</h2><p class="sub">Responde a mais questões e volta aqui.</p><button class="pri" onclick="nav('home')">Voltar</button></div>`; return; } }
  if (mode === 'case') { const c = CASES[t]; pool = c.steps; n = pool.length; title = '🩺 ' + c.title; }
  const list = mode === 'case' ? pool.slice() : mode === 'exam' ? shuffle(pool).slice(0, n) : pick(pool, n);
  Z = { mode, title, list, i: 0, ok: 0, combo: 0, xp: 0, ans: [], t0: Date.now(), limit: mode === 'exam' ? 50 * 60 : 0 };
  route = 'quiz'; render(); question();
}
function question() {
  const q = Z.list[Z.i], order = shuffle([0, 1, 2, 3]); Z.order = order;
  const exam = Z.mode === 'exam';
  app.innerHTML = `<div class="qtop"><button class="ghost" id="quit" aria-label="Sair">✕</button><div class="prog"><i style="width:${Z.i / Z.list.length * 100}%"></i></div>
    <span class="hearts">${exam ? '<span class="timer" id="tm"></span>' : (Z.combo >= 2 ? '🔥×' + Z.combo : (Z.i + 1) + '/' + Z.list.length)}</span></div>
  <div class="card qcard"><div class="row"><span class="chip">${ICON[q.t]} ${THEMES[q.t]}</span><span class="chip">${'●'.repeat(q.l)}${'○'.repeat(3 - q.l)}</span></div>
  ${q.c ? caseBox(q) : ''}<div class="qtext">${q.q}</div>${q.img ? `<div class="media" role="button" tabindex="0" aria-label="Ampliar imagem">${GFX.render(q.img)}<span class="zhint" aria-hidden="true">🔍 ampliar</span></div>` : ''}
  <div id="opts">${order.map((k, j) => `<button class="opt" data-k="${k}"><span class="k">${'ABCD'[j]}</span><span>${q.o[k]}</span></button>`).join('')}</div><div id="fb"></div></div>`;
  $('#quit').onclick = () => { if (confirm('Sair desta sessão? O progresso das respostas já dadas fica guardado.')) { Z = null; nav('home'); } };
  app.querySelectorAll('.opt').forEach(b => b.onclick = () => answer(+b.dataset.k, b));
  if (exam) tickTimer();
}
function caseBox(q) {
  const prev = CASES[q.c].steps.filter(x => x.s <= q.s);
  return `<div class="casebox"><b>🩺 ${q.cs}</b><span class="small"> · passo ${q.s + 1} de ${CASES[q.c].steps.length}</span>${prev.map((x, i) => `<p class="${i === prev.length - 1 ? 'now' : ''}">${x.st}</p>`).join('')}</div>`;
}
function casesView() {
  app.innerHTML = `<div class="row" style="margin-bottom:12px"><button class="ghost" id="bk">← Voltar</button><h2 style="margin:0">Casos clínicos</h2></div><p class="sub" style="margin-bottom:10px">Cada caso avança por fases: diagnóstico, exames, decisão e regresso ao desporto.</p>` +
    Object.values(CASES).map(c => { const done = c.steps.filter(q => S.box[q.id] && S.box[q.id].b > 0).length;
      return `<button class="card" data-c="${c.id}" style="display:flex;gap:12px;align-items:center;width:100%;text-align:left;padding:14px"><span style="font-size:28px">${ICON[c.t]}</span><span style="flex:1"><b>${c.title}</b><div class="small">${THEMES[c.t]} · ${c.steps.length} passos ${done === c.steps.length ? '· ✔ resolvido' : ''}</div></span>▶</button>`; }).join('');
  $('#bk').onclick = () => nav('home');
  app.querySelectorAll('[data-c]').forEach(b => b.onclick = () => start('case', b.dataset.c));
}
/* ---------- Atlas de ECG (v3.8): biblioteca de traçados para estudo livre ---------- */
const ACAT = { v: ['Verde', 'var(--ok)'], a: ['Amarelo', 'var(--yel)'], r: ['Vermelho / anormal', 'var(--ko)'], '': ['Sem classificação', 'var(--mut)'] };
const AFIL = [['all', 'Todos'], ['v', '🟢 Verde'], ['a', '🟡 Amarelo'], ['r', '🔴 Vermelho'], ['12', '12 derivações'], ['ev', 'Extrassístoles']];
function ecgAtlas(f) {
  route = 'atlasecg'; drawNav();
  const items = (BANK.atlas || []).filter(x => f === 'all' || x.c === f || x.g === f);
  app.innerHTML = `<div class="row" style="margin-bottom:8px"><button class="ghost" id="bk">← Voltar</button><h2 style="margin:0">Atlas de ECG</h2></div>
  <p class="sub" style="margin-bottom:8px">Todos os traçados da app, com a classificação IC25 e a atitude. Toque num traçado para o ampliar.</p>
  <div class="afil" role="group" aria-label="Filtrar traçados">${AFIL.map(([k, n]) => `<button class="chip${k === f ? ' on' : ''}" data-f="${k}" aria-pressed="${k === f}">${n}</button>`).join('')}</div>
  <p class="small" style="margin:6px 0 10px">${items.length} traçados</p>
  ${items.map((x, i) => `<div class="card acard"><div class="row"><b style="flex:1">${x.n}</b><span class="chip" style="color:#fff;background:${ACAT[x.c][1]}">${ACAT[x.c][0]}</span></div>
    <div class="media" role="button" tabindex="0" aria-label="Ampliar: ${x.n}" data-i="${i}"><div class="aph"></div></div><p class="small">${x.e}</p></div>`).join('')}`;
  $('#bk').onclick = () => nav('home');
  app.querySelectorAll('[data-f]').forEach(b => b.onclick = () => { ecgAtlas(b.dataset.f); window.scrollTo(0, 0); });
  const draw = el => { if (el.dataset.done) return; el.dataset.done = 1; el.innerHTML = GFX.render(items[+el.dataset.i].k) + '<span class="zhint" aria-hidden="true">🔍 ampliar</span>'; };
  const ms = app.querySelectorAll('.acard .media');
  if ('IntersectionObserver' in window) { const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { draw(e.target); io.unobserve(e.target); } }), { rootMargin: '400px' }); ms.forEach(m => io.observe(m)); }
  else ms.forEach(draw);
}
function tickTimer() {
  const el = $('#tm'); if (!el || !Z) return;
  const left = Z.limit - Math.floor((Date.now() - Z.t0) / 1000);
  if (left <= 0) return finish();
  el.textContent = `⏱ ${Math.floor(left / 60)}:${String(left % 60).padStart(2, '0')}`; setTimeout(tickTimer, 1000);
}
function record(q, ok) {
  const d = today();
  S.answered++; if (ok) S.correct++; if (ok && q.img) S.imgOk++;
  S.th[q.t] = S.th[q.t] || { n: 0, c: 0 }; S.th[q.t].n++; if (ok) S.th[q.t].c++;
  S.days[d] = S.days[d] || { n: 0, c: 0 }; S.days[d].n++; if (ok) S.days[d].c++;
  if (S.lastDay !== d) { S.streak = S.lastDay === d - 1 ? S.streak + 1 : 1; S.lastDay = d; }
  const b = S.box[q.id] || { b: 0, d };
  if (ok) { b.b = Math.min(5, b.b + 1); b.d = d + [1, 2, 4, 8, 16, 32][b.b]; } else { b.b = 0; b.d = d; }
  S.box[q.id] = b;
}
function answer(k, btn) {
  const q = Z.list[Z.i], ok = k === 0, exam = Z.mode === 'exam';
  app.querySelectorAll('.opt').forEach(b => b.disabled = true);
  record(q, ok); Z.ans.push({ id: q.id, k, ok });
  if (ok) { Z.ok++; Z.combo++; } else Z.combo = 0;
  const gain = ok ? 10 + (Z.combo >= 3 ? 5 : 0) + (q.l - 1) * 2 : 2;
  Z.xp += gain; S.xp += gain; save();
  if (exam) { btn.style.borderColor = 'var(--blue)'; setTimeout(next, 350); return; }
  tone(ok);
  btn.classList.add(ok ? 'ok' : 'ko');
  if (!ok) app.querySelector('.opt[data-k="0"]').classList.add('ok');
  const fx = document.createElement('div'); fx.className = 'floatxp'; fx.textContent = '+' + gain + ' XP'; document.body.appendChild(fx); setTimeout(() => fx.remove(), 1000);
  if (ok && Z.combo >= 3) GFX.confetti($('#cf'), 26);
  const ls = LESSONS.byTheme(q.t);
  const cheers = ['Boa!', 'Excelente!', 'Na mouche!', 'Isso mesmo!', 'Grande diagnóstico!'], oops = ['Quase!', 'Não foi desta.', 'Atenção a este detalhe.'];
  $('#fb').innerHTML = `<div class="fb ${ok ? 'ok' : 'ko'}"><div class="row" style="align-items:flex-start;flex-wrap:nowrap">${GFX.mascot(ok ? 'happy' : 'sad', 62)}<div><b class="h">${ok ? cheers[Math.floor(Math.random() * cheers.length)] : oops[Math.floor(Math.random() * oops.length)]}</b>${q.e}<span class="ref">📖 ${q.ref}</span></div></div>
    <div class="row" style="margin-top:12px">${ls && !ok ? `<button id="lsn">🎬 Ver lição</button>` : ''}<span class="sp"></span><button class="pri" id="nx">${Z.i + 1 < Z.list.length ? 'Continuar →' : 'Ver resultado'}</button></div></div>`;
  $('#nx').onclick = next;
  if ($('#lsn')) $('#lsn').onclick = () => lessonModal(ls);
  $('#fb').scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}
function lessonModal(ls) {
  const box = document.createElement('div'); box.className = 'card'; box.style.marginTop = '10px';
  box.innerHTML = `<h2>${ls.title}</h2><div id="lh"></div><button style="margin-top:10px" id="lc">Fechar</button>`;
  $('#fb').appendChild(box); LESSONS.play(box.querySelector('#lh'), ls, () => markLesson(ls.id)); box.querySelector('#lc').onclick = () => box.remove();
  box.scrollIntoView({ behavior: 'smooth' });
}
function next() { Z.i++; if (Z.i < Z.list.length) question(); else finish(); }
function finish() {
  const n = Z.ans.length || 1, score = Math.round(Z.ok / Z.list.length * 100) / 10;
  if (Z.mode === 'exam') S.bestExam = Math.max(S.bestExam, score);
  if (score === 10 && Z.list.length >= 10) S.perfect = true;
  S.hist.unshift({ d: Date.now(), m: Z.title, s: score, n: Z.list.length }); S.hist = S.hist.slice(0, 60);
  const newB = BADGES.filter(([id, , , , f]) => !S.badges.includes(id) && f(S)); newB.forEach(b => S.badges.push(b[0])); save();
  const stars = score >= 9 ? 3 : score >= 7 ? 2 : score >= 5 ? 1 : 0;
  const wrong = Z.ans.filter(a => !a.ok).map(a => byId[a.id]);
  route = 'result'; $('#nav').style.display = 'flex';
  app.innerHTML = `<div class="card" style="text-align:center">${GFX.mascot(score >= 5 ? 'happy' : 'sad', 130)}
    <div class="small">${Z.title}</div><div class="score">${score.toFixed(1).replace('.', ',')}</div><div class="small">nota de 0 a 10 · ${Z.ok}/${Z.list.length} certas</div>
    <div class="stars">${[0, 1, 2].map(i => `<span>⭐</span>`).join('')}</div><div class="chip">+${Z.xp} XP</div>
    ${newB.length ? `<h2 style="margin-top:14px">Nova medalha!</h2>${newB.map(b => `<span class="badge">${b[1]} ${b[2]}</span>`).join('')}` : ''}
    <div class="row" style="justify-content:center;margin-top:16px"><button onclick="nav('home')">Início</button><button class="pri" id="again">Nova sessão</button></div></div>
    ${wrong.length ? `<div class="card"><h2>Para rever (${wrong.length})</h2>${wrong.map(q => `<div style="padding:10px 0;border-bottom:1px solid var(--line)">${q.c ? `<div class="small">🩺 ${q.cs}: ${q.st}</div>` : ''}<b>${q.q}</b>${q.img ? `<div class="media">${GFX.render(q.img)}</div>` : ''}<div style="color:var(--ok);font-weight:700;margin-top:4px">✔ ${q.o[0]}</div><div class="small">${q.e}</div></div>`).join('')}</div>` : ''}`;
  const mode = Z.mode, th = mode === 'case' ? Z.list[0].c : Z.list[0].t;
  $('#again').textContent = mode === 'case' ? 'Outro caso' : 'Nova sessão';
  $('#again').onclick = () => mode === 'case' ? casesView() : start(mode, th);
  app.querySelectorAll('.stars span').forEach((s, i) => setTimeout(() => { if (i < stars) s.classList.add('on'); }, 300 + i * 350));
  if (score >= 7) setTimeout(() => GFX.confetti($('#cf'), 70), 400);
  tone(score >= 5); drawNav();
}
/* ---------- lições ---------- */
function markLesson(id) { if (!S.lessons.includes(id)) { S.lessons.push(id); S.xp += 15; save(); } }
function lessonsView(sel) {
  if (sel) {
    const ls = LESSONS.list.find(l => l.id === sel);
    app.innerHTML = `<div class="row" style="margin-bottom:10px"><button class="ghost" id="bk">← Lições</button></div><div class="card"><span class="chip">${ICON[ls.t]} ${THEMES[ls.t]}</span><h2 style="margin-top:8px">${ls.title}</h2><div id="lh"></div>
      <div class="row" style="margin-top:12px"><span class="sp"></span><button class="pri" id="pq">Praticar este tema →</button></div></div>`;
    $('#bk').onclick = () => lessonsView(); $('#pq').onclick = () => start('theme', ls.t);
    LESSONS.play($('#lh'), ls, () => markLesson(ls.id)); return;
  }
  app.innerHTML = `<h1>Lições animadas</h1><p class="sub" style="margin-bottom:12px">Vídeos curtos com legendas. Ver uma lição até ao fim dá +15 XP.</p><div class="card llist">` +
    LESSONS.list.map((l, i) => `<button data-id="${l.id}"><span class="n">${ICON[l.t]}</span><span style="flex:1"><b>${i + 1}. ${l.title}</b><div class="small">${THEMES[l.t]} · ${l.dur} s ${S.lessons.includes(l.id) ? '· ✔ vista' : ''}</div></span>▶</button>`).join('') + '</div>';
  app.querySelectorAll('[data-id]').forEach(b => b.onclick = () => lessonsView(b.dataset.id));
}
/* ---------- progresso ---------- */
function progress() {
  const seen = Object.keys(S.box).length, mastered = Object.values(S.box).filter(b => b.b >= 3).length;
  const last14 = Array.from({ length: 14 }, (_, i) => today() - 13 + i).map(d => S.days[d] || { n: 0, c: 0 });
  const mx = Math.max(20, ...last14.map(d => d.n));
  app.innerHTML = `<h1>Progresso</h1><p class="sub" style="margin-bottom:12px">${S.answered} respostas · ${seen}/${QS.length} questões vistas · ${mastered} dominadas</p>
  <div class="card"><h2>Últimos 14 dias</h2><svg viewBox="0 0 280 90" width="100%">${last14.map((d, i) => { const h = d.n / mx * 70, hc = d.c / mx * 70; return `<rect x="${i * 20 + 3}" y="${80 - h}" width="14" height="${h}" rx="3" fill="var(--chip)"/><rect x="${i * 20 + 3}" y="${80 - hc}" width="14" height="${hc}" rx="3" fill="var(--ok)"><animate attributeName="height" from="0" to="${hc}" dur=".6s"/><animate attributeName="y" from="80" to="${80 - hc}" dur=".6s"/></rect>`; }).join('')}<line x1="0" y1="80" x2="280" y2="80" stroke="var(--line)"/></svg><div class="small">Verde: certas · cinzento: total</div></div>
  <div class="card"><h2>Acerto por tema</h2><table>${Object.entries(THEMES).map(([t, n]) => { const s = S.th[t] || { n: 0, c: 0 }, p = s.n ? Math.round(s.c / s.n * 100) : 0;
    return `<tr><td>${ICON[t]}</td><td style="width:60%">${n}<div class="bar"><i style="width:${p}%;background:${p >= 70 ? 'var(--ok)' : p >= 50 ? 'var(--yel)' : 'var(--acc)'}"></i></div></td><td>${s.n ? p + '%' : '–'}<div class="small">${s.n} resp.</div></td></tr>`; }).join('')}</table></div>
  <div class="card"><h2>Medalhas</h2>${BADGES.map(([id, ic, n, d]) => `<span class="badge ${S.badges.includes(id) ? '' : 'off'}" title="${d}">${ic} ${n}</span>`).join('')}</div>
  <div class="card"><h2>Histórico</h2>${S.hist.length ? `<table><tr><th>Data</th><th>Sessão</th><th>Nota</th></tr>${S.hist.slice(0, 15).map(h => `<tr><td>${new Date(h.d).toLocaleDateString('pt-PT')}</td><td>${h.m}</td><td><b>${h.s.toFixed(1).replace('.', ',')}</b></td></tr>`).join('')}</table>` : '<p class="sub">Ainda sem sessões.</p>'}</div>`;
}
/* ---------- mais ---------- */
function more() {
  app.innerHTML = `<h1>Mais</h1>
  <div class="card"><h2>Definições</h2>
   <div class="toggle"><span>🔊 Sons</span><button id="snd">${S.sound ? 'Ligado' : 'Desligado'}</button></div>
   <div class="toggle"><span>🌙 Tema</span><button id="drk">${S.dark == null ? 'Automático' : S.dark ? 'Escuro' : 'Claro'}</button></div>
   <div class="toggle" style="border:0"><span>🗑️ Apagar progresso</span><button id="rst">Apagar</button></div></div>
  <div class="card"><h2>Diretrizes e fontes (v${VERSION})</h2><p class="small">As questões seguem estas recomendações. Quando sair uma nova diretriz, as questões afetadas são revistas e publicadas numa nova versão no GitHub.</p>
   <table>${GUIDE.map(g => `<tr><td><b>${g[0]}</b><div class="small">${g[1]}</div></td><td class="small">${g[2]}</td></tr>`).join('')}</table></div>
  <div class="card"><h2>Novidades</h2>${CHANGELOG.map(c => `<p><b>v${c[0]}</b> – ${c[1]}</p>`).join('')}</div>
  <div class="card"><h2>Aviso</h2><p class="small">Ferramenta de estudo para médicos e internos. Não substitui as diretrizes originais nem o juízo clínico. As ilustrações e os traçados de ECG são esquemas gerados por computador para fins didáticos.</p></div>`;
  $('#snd').onclick = () => { S.sound = !S.sound; save(); more(); };
  $('#drk').onclick = () => { S.dark = S.dark == null ? true : S.dark ? false : null; save(); applyTheme(); more(); };
  $('#rst').onclick = () => { if (confirm('Apagar todo o progresso (XP, histórico, medalhas)?')) { localStorage.removeItem(KEY); S = load(); save(); nav('home'); } };
}
/* ---------- ampliar imagens (ECG de 12 derivações em ecrãs pequenos) ---------- */
function zoom(media) {
  const svg = media.querySelector('svg'); if (!svg) return;
  const back = document.activeElement, z = document.createElement('div');
  z.className = 'zoom'; z.setAttribute('role', 'dialog'); z.setAttribute('aria-modal', 'true'); z.setAttribute('aria-label', 'Imagem ampliada');
  z.innerHTML = `<div class="zbar"><span class="small">Deslize para ver o traçado completo</span><button class="ghost zx" aria-label="Fechar">✕</button></div><div class="zin ${svg.classList.contains('ecg') ? 'wide' : ''}">${svg.outerHTML}</div>`;
  const close = () => { z.remove(); document.removeEventListener('keydown', key); back && back.focus && back.focus(); };
  const key = e => { if (e.key === 'Escape') close(); };
  z.onclick = e => { if (e.target === z || e.target.closest('.zx')) close(); };
  document.addEventListener('keydown', key); document.body.appendChild(z); z.querySelector('.zx').focus();
}
document.addEventListener('click', e => { const m = e.target.closest('.media'); if (m && !e.target.closest('.zoom')) zoom(m); });
document.addEventListener('keydown', e => { const m = e.target.closest && e.target.closest('.media'); if (m && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); zoom(m); } });
window.nav = nav;
render();
