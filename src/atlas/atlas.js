/* CardioSport — Atlas 3D do coração.
 * Geometria: BodyParts3D, (c) 2008 Life Science Integrated Database Center, licença CC BY-SA 2.1 Japão
 * (recortada, simplificada; a parede do coração foi dividida em câmaras por regiões aproximadas).
 * A válvula aórtica não existe no BodyParts3D: é um anel esquemático desenhado por código.
 * Eixos: x = esquerda do doente (+), y = cranial (+), z = anterior (+). 1 unidade = 35 mm. */
(function () {
  const COR = { camara: 0xc9665b, valvula: 0xf1e3c4, arteria: 0xe0392b, aorta: 0xd9533f, venoso: 0x5f82c4, papilar: 0xb04a42 };
  const CAMADAS = { camaras: 'Câmaras', valvulas: 'Válvulas', coronarias: 'Coronárias', vasos: 'Grandes vasos e veias' };
  const E = [
    { id: 'ad', nome: 'Aurícula direita', camada: 'camaras', cor: 'camara',
      desc: 'Recebe o sangue venoso sistémico (VCS, VCI) e do seio coronário. Contém o nó sinusal (junção com a VCS) e o nó AV (triângulo de Koch).',
      lesao: 'Flutter auricular típico: macrorreentrada dependente do istmo cavotricúspide (alvo da ablação). Dilata nos atletas de resistência e na sobrecarga de volume direita.' },
    { id: 'vd', nome: 'Ventrículo direito', camada: 'camaras', cor: 'camara',
      desc: 'Câmara anterior, de parede fina, com via de saída para o tronco pulmonar. Muito solicitado no exercício de resistência prolongado.',
      lesao: 'Miocardiopatia arritmogénica (CAVD): TWI V1–V3 para além dos 14 anos, EV com morfologia de BRE, ε. Diferenciar da dilatação fisiológica do coração de atleta.' },
    { id: 'ae', nome: 'Aurícula esquerda', camada: 'camaras', cor: 'camara',
      desc: 'Recebe as quatro veias pulmonares. Dilatação moderada é frequente no atleta de resistência.',
      lesao: 'Substrato da FA no atleta veterano (dilatação, fibrose, tónus vagal); o isolamento das veias pulmonares é o pilar da ablação.' },
    { id: 've', nome: 'Ventrículo esquerdo', camada: 'camaras', cor: 'camara',
      desc: 'Parede espessa; bombeia para a aorta. No coração de atleta: dilatação e/ou hipertrofia moderadas, com função diastólica normal ou supranormal.',
      lesao: 'MCH: hipertrofia assimétrica (sobretudo septal) ≥ 15 mm, disfunção diastólica, possível obstrução da câmara de saída. “Zona cinzenta” 13–15 mm vs coração de atleta.' },
    { id: 'papilares', nome: 'Músculos papilares', camada: 'camaras', cor: 'papilar',
      desc: 'Ancoram as cordas tendinosas das válvulas AV (no VE: anterolateral e posteromedial; no VD: anterior, posterior e septal).',
      lesao: 'Anomalias dos papilares (inserção apical, hipertrofia) e fibrose junto ao papilar posteromedial associam-se a arritmias ventriculares e a MCH.' },
    { id: 'tricuspide', nome: 'Válvula tricúspide', camada: 'valvulas', cor: 'valvula',
      desc: 'Válvula AV direita, com três folhetos.',
      lesao: 'Anomalia de Ebstein: deslocamento apical do folheto septal; associa-se a vias acessórias (WPW). Insuficiência ligeira é comum e fisiológica no atleta.' },
    { id: 'mitral', nome: 'Válvula mitral', camada: 'valvulas', cor: 'valvula',
      desc: 'Válvula AV esquerda, com dois folhetos (anterior e posterior).',
      lesao: 'Prolapso mitral “arritmogénico”: degenerescência bifolheto, disjunção do anel mitral (MAD), TWI inferolateral, EV complexas e fibrose dos papilares na RMC.' },
    { id: 'valv_pulmonar', nome: 'Válvula pulmonar', camada: 'valvulas', cor: 'valvula',
      desc: 'Separa a câmara de saída do VD do tronco pulmonar; três cúspides semilunares.',
      lesao: 'Estenose pulmonar congénita: sopro sistólico de ejeção no 2.º espaço esquerdo; a gravidade (gradiente) orienta a participação desportiva.' },
    { id: 'valv_aortica', nome: 'Válvula aórtica', camada: 'valvulas', cor: 'valvula', esq: 1,
      desc: 'Três cúspides semilunares na raiz da aorta; os seios de Valsalva direito e esquerdo dão origem às coronárias.',
      lesao: 'Válvula aórtica bicúspide: a cardiopatia congénita mais frequente; pode evoluir para estenose/insuficiência e associa-se a aortopatia (vigiar a aorta ascendente).' },
    { id: 'tce', nome: 'Tronco comum da coronária esquerda', camada: 'coronarias', cor: 'arteria',
      desc: 'Nasce do seio de Valsalva esquerdo e divide-se em descendente anterior e circunflexa.',
      lesao: 'Origem anómala do seio oposto (direito) com trajeto interarterial entre aorta e tronco pulmonar: uma das principais causas de morte súbita em jovens atletas, sobretudo em esforço.' },
    { id: 'da', nome: 'Descendente anterior (DA)', camada: 'coronarias', cor: 'arteria',
      desc: 'Percorre o sulco interventricular anterior; irriga a parede anterior, o ápex e os 2/3 anteriores do septo.',
      lesao: 'Causa mais frequente de morte súbita no atleta master: doença coronária aterosclerótica (oclusão da DA → enfarte anterior, supra-ST V1–V4). Pontes miocárdicas no seu trajeto.' },
    { id: 'cx', nome: 'Circunflexa (Cx)', camada: 'coronarias', cor: 'arteria',
      desc: 'Percorre o sulco AV esquerdo; irriga a parede lateral (ramos marginais obtusos).',
      lesao: 'Oclusão da Cx: enfarte lateral/posterior, por vezes “silencioso” no ECG de 12 derivações (pedir V7–V9).' },
    { id: 'cd', nome: 'Coronária direita (CD)', camada: 'coronarias', cor: 'arteria',
      desc: 'Nasce do seio direito e percorre o sulco AV direito; irriga o VD, os nós sinusal (≈60%) e AV (≈80–90%, dominância direita).',
      lesao: 'Oclusão da CD: enfarte inferior (supra-ST II, III, aVF), bradicardia/bloqueio AV e envolvimento do VD (V4R).' },
    { id: 'dp', nome: 'Descendente posterior (DP)', camada: 'coronarias', cor: 'arteria',
      desc: 'No sulco interventricular posterior; nasce da CD na dominância direita. Irriga o terço inferior do septo e a parede inferior.',
      lesao: 'Define a dominância coronária (direita na maioria). Envolvida no enfarte inferior.' },
    { id: 'aorta', nome: 'Aorta (raiz, ascendente, arco e descendente)', camada: 'vasos', cor: 'aorta',
      desc: 'A dimensão da raiz e da aorta ascendente aumenta ligeiramente com o treino, raramente acima de 40 mm.',
      lesao: 'Marfan, bicúspide e outras aortopatias: risco de disseção. Raiz/ascendente ≥ 40 mm num atleta exige investigação; desportos isométricos intensos e de contacto podem ser desaconselhados.' },
    { id: 'supraaorticos', nome: 'Troncos supra-aórticos', camada: 'vasos', cor: 'aorta',
      desc: 'Tronco braquiocefálico, carótida comum esquerda e subclávia esquerda, a partir do arco aórtico.',
      lesao: 'Coartação da aorta (distal à subclávia esquerda): HTA nos membros superiores com pulsos femorais diminuídos — rastrear no atleta jovem hipertenso.' },
    { id: 'tronco_pulmonar', nome: 'Tronco e artérias pulmonares', camada: 'vasos', cor: 'venoso',
      desc: 'Leva o sangue venoso do VD aos pulmões; divide-se nas artérias pulmonares direita e esquerda.',
      lesao: 'Tromboembolismo pulmonar no atleta (viagens longas, imobilização, contraceção hormonal, trombofilia): dispneia súbita e dor pleurítica.' },
    { id: 'veias_pulm', nome: 'Veias pulmonares', camada: 'vasos', cor: 'aorta',
      desc: 'Quatro veias que trazem sangue oxigenado à aurícula esquerda; as mangas musculares nos seus óstios geram focos ectópicos.',
      lesao: 'Origem dos gatilhos da FA; isolamento elétrico das veias pulmonares (ablação) é tratamento de 1.ª linha possível no atleta com FA sintomática.' },
    { id: 'vcs', nome: 'Veia cava superior', camada: 'vasos', cor: 'venoso',
      desc: 'Drena a metade superior do corpo para a aurícula direita; o nó sinusal fica na junção com a AD.',
      lesao: 'Via de acesso para elétrodos de pacemaker/CDI transvenoso.' },
    { id: 'vci', nome: 'Veia cava inferior', camada: 'vasos', cor: 'venoso',
      desc: 'Drena a metade inferior do corpo para a aurícula direita.',
      lesao: 'O istmo cavotricúspide (entre a VCI e a tricúspide) é a linha de ablação do flutter típico; o acesso femoral sobe pela VCI.' },
    { id: 'seio_coronario', nome: 'Seio coronário e grande veia cardíaca', camada: 'vasos', cor: 'venoso',
      desc: 'Recolhe a drenagem venosa do coração e desemboca na aurícula direita.',
      lesao: 'Via para o elétrodo do VE na terapêutica de ressincronização (TRC) e para mapeamento/ablação de vias acessórias esquerdas.' }
  ];
  const CASOS = [
    { p: 'Futebolista de 17 anos com síncope em esforço; ECG com TWI inferolateral profunda e ecocardiograma com septo de 18 mm. Toque na câmara afetada.', alvo: 've' },
    { p: 'Ciclista com EV frequentes de morfologia BRE e eixo superior, TWI V1–V3 e ε em V1. Toque na câmara afetada.', alvo: 'vd' },
    { p: 'Basquetebolista de 15 anos morre durante um treino; a autópsia mostra uma coronária com origem no seio oposto e trajeto entre a aorta e o tronco pulmonar. Toque nessa artéria.', alvo: 'tce' },
    { p: 'Maratonista de 52 anos com dor torácica aos 30 km; supra-ST V1–V4. Toque na artéria ocluída.', alvo: 'da' },
    { p: 'Ciclista veterano com supra-ST em II, III e aVF e bloqueio AV. Toque na artéria mais provavelmente ocluída (dominância direita).', alvo: 'cd' },
    { p: 'Enfarte com ECG de 12 derivações quase normal e alterações só em V7–V9. Toque na artéria mais provável.', alvo: 'cx' },
    { p: 'Remador alto, com ectopia do cristalino e aracnodactilia; a raiz mede 44 mm. Toque na estrutura a vigiar.', alvo: 'aorta' },
    { p: 'Sopro sistólico de ejeção e clique protossistólico; a ecocardiografia mostra duas cúspides fundidas. Toque na válvula afetada.', alvo: 'valv_aortica' },
    { p: 'Mulher atleta com palpitações, TWI inferolateral e prolapso bifolheto com disjunção do anel. Toque na válvula envolvida.', alvo: 'mitral' },
    { p: 'Atleta de resistência de 55 anos com FA paroxística sintomática; propõe-se ablação. Toque nas estruturas cujos óstios se isolam.', alvo: 'veias_pulm' },
    { p: 'Flutter auricular típico em triatleta veterano; a ablação faz-se no istmo cavotricúspide. Toque na câmara onde fica o circuito.', alvo: 'ad' },
    { p: 'Adolescente com pré-excitação no ECG e anomalia de Ebstein. Toque na válvula com deslocamento apical do folheto septal.', alvo: 'tricuspide' },
    { p: 'Na terapêutica de ressincronização, o elétrodo do VE avança por uma estrutura venosa até à parede lateral. Toque nela.', alvo: 'seio_coronario' },
    { p: 'Atleta de 22 anos com dispneia súbita e dor pleurítica após voo transatlântico. Toque no vaso onde se aloja o êmbolo.', alvo: 'tronco_pulmonar' },
    { p: 'Atleta com sopro sistólico de ejeção no 2.º espaço intercostal esquerdo e estenose congénita valvular direita. Toque na válvula.', alvo: 'valv_pulmonar' },
    { p: 'Nadador de 16 anos com HTA nos braços e pulsos femorais fracos. A coartação fica distal ao ramo que irriga o membro superior esquerdo. Toque nos troncos que nascem do arco.', alvo: 'supraaorticos' },
    { p: 'Triatleta veterano com FA: qual das câmaras está tipicamente dilatada e é o substrato da arritmia? Toque nela.', alvo: 'ae' },
    { p: 'Na dominância direita, que artéria do sulco interventricular posterior irriga o terço inferior do septo? Toque nela.', alvo: 'dp' }
  ];
  const VISTAS = {
    anterior: { nome: 'Anterior', th: 0, ph: 1.5, r: 10 }, esquerda: { nome: 'Lateral esq.', th: Math.PI / 2, ph: 1.5, r: 10 },
    posterior: { nome: 'Posterior', th: Math.PI, ph: 1.5, r: 10 }, direita: { nome: 'Lateral dir.', th: -Math.PI / 2, ph: 1.5, r: 10 },
    base: { nome: 'Base (válvulas)', th: 0.2, ph: 0.35, r: 8, ocultar: ['ad', 'ae', 'aorta', 'tronco_pulmonar', 'supraaorticos', 'vcs', 'vci', 'veias_pulm'] }
  };
  function esquema(h) { h.anel('valv_aortica', [-0.36, 0.55, 0.17], [0.05, 1, 0.05], 0.36, 0.36, 0.07); }

  /* ---------- motor (igual ao do MedDesp Quiz) ---------- */
  function ajudantes(T, partes) {
    const V = (p) => new T.Vector3(p[0], p[1], p[2]);
    const add = (id, g) => (partes[id] = partes[id] || []).push(g);
    return {
      anel(id, c, normal, ry, rz, tubo) {
        const g = new T.TorusGeometry(1, tubo, 10, 64); g.scale(rz, ry, 1);
        g.applyQuaternion(new T.Quaternion().setFromUnitVectors(new T.Vector3(0, 0, 1), V(normal).normalize())); g.translate(c[0], c[1], c[2]); add(id, g);
      }
    };
  }
  function geometriaReal(T, dados, parte) {
    const bin = (s) => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return u.buffer; };
    const q = new Int16Array(bin(parte.p)), lo = dados.lo, hi = dados.hi, pos = new Float32Array(q.length);
    for (let i = 0; i < q.length; i++) { const k = i % 3; pos[i] = lo[k] + (q[i] + 32768) / 65535 * (hi[k] - lo[k]); }
    const idx = parte.u32 ? new Uint32Array(bin(parte.i)) : new Uint16Array(bin(parte.i));
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(pos, 3)); g.setIndex(new T.BufferAttribute(idx, 1)); g.computeVertexNormals(); return g;
  }
  function criar(caixa, opt = {}) {
    const T = window.THREE, dados = window.A3D_DADOS.coracao;
    const W = () => caixa.clientWidth || 360, H = () => caixa.clientHeight || 420;
    let renderer;
    try { renderer = new T.WebGLRenderer({ antialias: true, alpha: true }); }
    catch (e) { caixa.innerHTML = '<p class="small" style="padding:16px">Este dispositivo não suporta WebGL (gráficos 3D).</p>'; return null; }
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); renderer.setSize(W(), H()); caixa.append(renderer.domElement);
    const cena = new T.Scene(), cam = new T.PerspectiveCamera(38, W() / H(), 0.1, 100);
    cena.add(new T.HemisphereLight(0xffffff, 0x665555, 1.6));
    const luz = new T.DirectionalLight(0xffffff, 2.2); luz.position.set(3, 5, 8); cam.add(luz); cena.add(cam);
    const partes = {}; esquema(ajudantes(T, partes));
    Object.entries(dados.partes).forEach(([id, ps]) => ps.forEach(p => (partes[id] = partes[id] || []).push(geometriaReal(T, dados, p))));
    const meshes = {}, todos = [], mats = {};
    E.forEach(e => {
      const mat = new T.MeshStandardMaterial({ color: COR[e.cor], roughness: 0.55, metalness: 0.05, side: T.DoubleSide }); mats[e.id] = mat;
      meshes[e.id] = (partes[e.id] || []).map(g => { const m = new T.Mesh(g, mat); m.userData.id = e.id; cena.add(m); todos.push(m); return m; });
    });
    const ancora = {};
    E.forEach(e => { const b = new T.Box3(); meshes[e.id].forEach(m => b.expandByObject(m)); ancora[e.id] = b.isEmpty() ? new T.Vector3() : b.getCenter(new T.Vector3()); });
    const legs = document.createElement('div'); legs.className = 'a3d-legendas'; caixa.append(legs);
    const st = { th: 0.25, ph: 1.45, r: 10, dy: 0, sel: null, legendas: false, marcas: {} };
    const pedir = (() => { let p = false; return () => { if (p) return; p = true; requestAnimationFrame(() => { p = false; desenhar(); }); }; })();
    const visivel = (id) => meshes[id].some(m => m.visible);
    function desenhar() {
      st.ph = Math.max(0.08, Math.min(Math.PI - 0.08, st.ph)); st.r = Math.max(3, Math.min(22, st.r));
      cam.position.set(st.r * Math.sin(st.ph) * Math.sin(st.th), st.dy + st.r * Math.cos(st.ph), st.r * Math.sin(st.ph) * Math.cos(st.th));
      cam.lookAt(0, st.dy, 0); renderer.render(cena, cam);
      legs.innerHTML = ''; const pos = [];
      const ids = st.legendas ? E.filter(e => visivel(e.id)).map(e => e.id) : (st.sel && visivel(st.sel) ? [st.sel] : []);
      ids.map(id => { const p = ancora[id].clone().project(cam); return { id, p, x: (p.x + 1) / 2 * W(), y: (1 - p.y) / 2 * H() }; }).filter(o => o.p.z <= 1).sort((a, b) => a.y - b.y).forEach(o => {
        const txt = E.find(e => e.id === o.id).nome.replace(/ \(.*\)$/, ''), w = txt.length * 6 + 18; let y = o.y;
        for (let k = 0; k < 12 && pos.some(q => Math.abs(q.x - o.x) < (q.w + w) / 2 && Math.abs(q.y - y) < 19); k++) y += 19;
        pos.push({ x: o.x, y, w }); const d = document.createElement('span'); d.className = 'a3d-leg' + (o.id === st.sel ? ' on' : ''); d.textContent = txt; d.style.left = o.x + 'px'; d.style.top = y + 'px'; legs.append(d);
      });
    }
    function cores() { E.forEach(e => { const m = st.marcas[e.id], mat = mats[e.id]; mat.emissive.setHex(m === 'ok' ? 0x2e9e5b : m === 'ko' ? 0x1e88e5 : e.id === st.sel ? 0xffb300 : 0); mat.emissiveIntensity = m || e.id === st.sel ? 0.7 : 0; }); pedir(); }
    const ptrs = new Map(); let dist0 = 0, mov = 0; const cv = renderer.domElement; cv.style.touchAction = 'none';
    cv.addEventListener('pointerdown', e => { try { cv.setPointerCapture(e.pointerId); } catch (x) {} ptrs.set(e.pointerId, [e.clientX, e.clientY]); if (ptrs.size === 1) mov = 0; if (ptrs.size === 2) { const [a, b] = [...ptrs.values()]; dist0 = Math.hypot(a[0] - b[0], a[1] - b[1]); mov = 99; } });
    cv.addEventListener('pointermove', e => {
      if (!ptrs.has(e.pointerId)) return; const [x0, y0] = ptrs.get(e.pointerId), dx = e.clientX - x0, dy = e.clientY - y0; ptrs.set(e.pointerId, [e.clientX, e.clientY]); mov += Math.abs(dx) + Math.abs(dy);
      if (ptrs.size === 1) { st.th -= dx * 0.01; st.ph -= dy * 0.01; } else if (ptrs.size === 2) { const [a, b] = [...ptrs.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (dist0) st.r *= dist0 / d; dist0 = d; st.dy = Math.max(-2.5, Math.min(2.5, st.dy + dy * 0.004)); }
      pedir();
    });
    const fim = e => { const um = ptrs.size === 1; ptrs.delete(e.pointerId); if (ptrs.size < 2) dist0 = 0; if (um && mov < 8 && e.type === 'pointerup' && opt.aoTocar) opt.aoTocar(escolherEm(e.clientX, e.clientY)); };
    cv.addEventListener('pointerup', fim); cv.addEventListener('pointercancel', fim);
    cv.addEventListener('wheel', e => { e.preventDefault(); st.r *= e.deltaY > 0 ? 1.1 : 0.9; pedir(); }, { passive: false });
    const ray = new T.Raycaster(), ndc = new T.Vector2();
    function escolherEm(cx, cy) { const r = cv.getBoundingClientRect(); ndc.set(((cx - r.left) / r.width) * 2 - 1, -((cy - r.top) / r.height) * 2 + 1); ray.setFromCamera(ndc, cam); const h = ray.intersectObjects(todos.filter(m => m.visible), false)[0]; return h ? h.object.userData.id : null; }
    const ro = window.ResizeObserver ? new ResizeObserver(() => { renderer.setSize(W(), H()); cam.aspect = W() / H(); cam.updateProjectionMatrix(); pedir(); }) : null; if (ro) ro.observe(caixa);
    cam.aspect = W() / H(); cam.updateProjectionMatrix(); desenhar();
    return {
      selecionar(id) { st.sel = id; cores(); }, marcar(id, t) { st.marcas[id] = t; cores(); }, limparMarcas() { st.marcas = {}; cores(); },
      camada(c, on) { E.filter(e => e.camada === c).forEach(e => meshes[e.id].forEach(m => m.visible = on)); pedir(); },
      ocultar(id) { meshes[id].forEach(m => m.visible = false); if (st.sel === id) st.sel = null; cores(); },
      isolar(id) { todos.forEach(m => m.visible = m.userData.id === id); pedir(); }, mostrarTudo() { todos.forEach(m => m.visible = true); pedir(); },
      legendas(on) { st.legendas = on; pedir(); },
      vista(k) { const v = VISTAS[k]; Object.assign(st, { th: v.th, ph: v.ph, r: v.r, dy: 0 }); todos.forEach(m => m.visible = !(v.ocultar || []).includes(m.userData.id)); pedir(); },
      pontoDe(id) { const p = ancora[id].clone().project(cam), r = cv.getBoundingClientRect(); return [r.left + (p.x + 1) / 2 * r.width, r.top + (1 - p.y) / 2 * r.height]; }, escolherEm
    };
  }

  /* ---------- interface ---------- */
  const $ = (s) => document.querySelector(s), app = $('#app');
  const esc = (s) => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const baralhar = (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const est = (id) => E.find(e => e.id === id);
  const CH = 'cardiosport_atlas3d'; let P = { melhor: 0, sessoes: 0 };
  try { P = Object.assign(P, JSON.parse(localStorage.getItem(CH) || '{}')); } catch (e) {}
  try { const S = JSON.parse(localStorage.getItem(window.CS_KEY) || 'null') || {}; const d = S.dark == null ? matchMedia('(prefers-color-scheme: dark)').matches : S.dark; document.documentElement.dataset.theme = d ? 'dark' : 'light'; } catch (e) {}
  let v = null;
  function barra() {
    const b = document.createElement('div'); b.className = 'a3d-barra';
    b.innerHTML = `<div class="chips">${Object.entries(VISTAS).map(([k, x]) => `<button class="ch" data-v="${k}">${esc(x.nome)}</button>`).join('')}</div>
      <div class="chips">${Object.entries(CAMADAS).map(([k, n]) => `<button class="ch on cam" data-c="${k}">${esc(n)}</button>`).join('')}<button class="ch" data-t="1">Mostrar tudo</button><button class="ch" data-l="1">Legendas</button></div>`;
    b.querySelectorAll('[data-v]').forEach(x => x.onclick = () => { v.vista(x.dataset.v); b.querySelectorAll('.cam').forEach(c => c.classList.add('on')); });
    b.querySelectorAll('[data-c]').forEach(x => x.onclick = () => { x.classList.toggle('on'); v.camada(x.dataset.c, x.classList.contains('on')); });
    b.querySelector('[data-t]').onclick = () => { v.mostrarTudo(); b.querySelectorAll('.cam').forEach(c => c.classList.add('on')); };
    b.querySelector('[data-l]').onclick = (e) => { e.target.classList.toggle('on'); v.legendas(e.target.classList.contains('on')); };
    return b;
  }
  function explorar() {
    app.innerHTML = `<div class="row" style="margin-bottom:8px"><a class="ghost" href="index.html">← CardioSport</a><span class="sp"></span><span class="chip">${E.length} estruturas</span></div>
      <h1>Atlas 3D do coração</h1><p class="sub">Anatomia real (BodyParts3D). Arraste para rodar, dois dedos para zoom, toque numa estrutura.</p>
      <div class="a3d" id="cx"></div><div id="bar"></div><div class="card" id="info"></div>
      <button class="pri" id="bq" style="width:100%">🎯 Quiz 3D: 10 casos de cardiologia desportiva</button>
      <p class="small" style="text-align:center">Melhor resultado: ${P.melhor}/10 · Geometria: BodyParts3D © 2008 DBCLS, CC BY-SA 2.1 JP · Válvula aórtica esquemática. Divisão das câmaras aproximada.</p>`;
    const info = $('#info');
    const mostrar = (id) => {
      v.selecionar(id);
      if (!id) { info.innerHTML = '<p class="small" style="margin:0">Toque numa estrutura. Desligue “Câmaras” para ver as válvulas, ou use a vista “Base”.</p>'; return; }
      const e = est(id);
      info.innerHTML = `<span class="chip">${esc(CAMADAS[e.camada])}${e.esq ? ' · esquemático' : ''}</span><h2 style="margin:6px 0">${esc(e.nome)}</h2><p><b>Anatomia e função:</b> ${esc(e.desc)}</p><p><b>Clínica no desporto:</b> ${esc(e.lesao)}</p>
        <div class="row"><button id="bo">Ocultar</button><button id="bi">Isolar</button></div>`;
      $('#bo').onclick = () => { v.ocultar(id); mostrar(null); }; $('#bi').onclick = () => v.isolar(id);
    };
    v = criar($('#cx'), { aoTocar: mostrar }); window.__a3d = v; if (!v) return;
    $('#bar').append(barra()); mostrar(null); $('#bq').onclick = quiz;
  }
  function quiz() {
    const lista = baralhar(CASOS).slice(0, 10); let i = 0, certas = 0, resp = false;
    app.innerHTML = `<div class="row" style="margin-bottom:8px"><button class="ghost" id="bk">← Atlas</button><span class="sp"></span><span class="chip" id="qn"></span></div>
      <div class="bar"><i id="qb"></i></div><div class="card caso" id="qp"></div><div class="a3d" id="cx"></div><div id="bar"></div><div id="fb"></div>`;
    $('#bk').onclick = explorar;
    v = criar($('#cx'), { aoTocar: responder }); window.__a3d = v; if (!v) return; $('#bar').append(barra());
    function mostrarQ() {
      resp = false; v.limparMarcas(); v.selecionar(null); v.mostrarTudo();
      $('#qn').textContent = `${i + 1}/${lista.length}`; $('#qb').style.width = (100 * i / lista.length) + '%'; $('#qp').textContent = lista[i].p;
      $('#fb').innerHTML = '<p class="small">Toque na estrutura no modelo. Estruturas internas: desligue camadas ou use a vista “Base”.</p>';
    }
    function responder(id) {
      if (resp || !id) return; const c = lista[i], ok = id === c.alvo, e = est(c.alvo); resp = true; if (ok) certas++;
      v.marcar(c.alvo, 'ok'); if (!ok) v.marcar(id, 'ko');
      $('#fb').innerHTML = `<div class="card fbk ${ok ? 'ok' : 'ko'}"><h2 style="margin:0 0 6px">${ok ? '✅ Correto!' : '❌ Tocou em: ' + esc(est(id).nome)}</h2><p><b>${esc(e.nome)}.</b> ${esc(e.desc)}</p><p>${esc(e.lesao)}</p>
        ${ok ? '' : '<button id="bv">Ver a resposta isolada</button> '}<button class="pri" id="bn">${i + 1 < lista.length ? 'Seguinte →' : 'Ver resultado'}</button></div>`;
      if (!ok) $('#bv').onclick = () => { v.isolar(c.alvo); v.selecionar(c.alvo); };
      $('#bn').onclick = () => { i++; if (i < lista.length) { mostrarQ(); scrollTo(0, 0); } else fim(); };
      $('#fb').scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }
    function fim() {
      P.sessoes++; P.melhor = Math.max(P.melhor, certas); try { localStorage.setItem(CH, JSON.stringify(P)); } catch (e) {}
      app.innerHTML = `<div class="card" style="text-align:center"><h1>Quiz 3D</h1><p style="font-size:42px;margin:10px 0;font-weight:850">${certas}/${lista.length}</p><p class="sub">Melhor resultado: ${P.melhor}/10</p>
        <div class="row" style="justify-content:center;margin-top:12px"><button class="pri" id="bn">Novo quiz 3D</button><button id="ba">Voltar ao atlas</button></div></div>`;
      $('#bn').onclick = quiz; $('#ba').onclick = explorar;
    }
    mostrarQ();
  }
  window.ATLAS_CORACAO = { E, CASOS, esquema };
  explorar();
})();
