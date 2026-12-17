/* ===================================================================
   CardioSport – Doenças cardíacas e seus tratamentos
   Cada doença: definição, causas, clínica, diagnóstico, estratificação,
   tratamento por fases, complicações, desporto e diretriz de referência.
   [[id]] liga à ficha do fármaco (farmacos.js).
   =================================================================== */
const DOEN = (() => {
const CAT = { cor: '🫀 Doença coronária', ic: '💔 Insuficiência cardíaca e miocárdio', arr: '⚡ Arritmias', val: '🔧 Valvulopatias e infeção',
  vas: '🩸 Vascular, pulmonar e fatores de risco', peri: '🔥 Pericárdio', trop: '🌍 Doenças frequentes em África' };
// [id, nome, categoria, {campos}]
const L = [
['hta', 'Hipertensão arterial', 'vas', {
  def: 'PA de consultório ≥ 140/90 mmHg (confirmada fora do consultório: MAPA ≥ 130/80 nas 24 h ou AMPA ≥ 135/85). A ESC 2024 criou a categoria "PA elevada" (120–139/70–89).',
  causas: 'Primária (~90%). Secundária: hiperaldosteronismo primário, doença renal, estenose da artéria renal, apneia do sono, feocromocitoma, coartação, fármacos (AINE, corticoides, contracetivos, anabolizantes, descongestionantes).',
  clin: 'Assintomática. Lesão de órgão-alvo: HVE, retinopatia, albuminúria, DRC, AVC, IC, enfarte.',
  dx: 'MAPA ou AMPA; análises (creatinina/TFG, K⁺, Na⁺, glicemia, perfil lipídico, urina com albumina/creatinina), ECG; eco se suspeita de HVE. Rastrear causas secundárias nos jovens (< 40 anos), HTA resistente ou hipocaliemia.',
  estrat: 'Risco CV global (SCORE2/SCORE2-OP; PREVENT nos EUA). Tratar com fármacos se ≥ 140/90, ou ≥ 130/80 com risco CV alto após 3 meses de estilo de vida.',
  fases: [['Estilo de vida (todos)', 'Sal < 5 g/dia, potássio na dieta, perder peso, exercício aeróbio e dinâmico de resistência, álcool reduzido, deixar de fumar.'],
    ['Passo 1', 'Associação dupla em dose baixa num só comprimido: [[ramipril]]/[[perindopril]] ou [[losartan]]/[[valsartan]] + [[amlodipina]] ou [[indapamida]]/[[clortalidona]]. Monoterapia só no idoso frágil ou na PA elevada.'],
    ['Passo 2', 'Tripla associação em dose plena (IECA/ARA + BCC + tiazida).'],
    ['Passo 3 (resistente)', '+ [[espironolactona]] (ou [[eplerenona]], amilorida, β-bloqueante, α-bloqueante). Desnervação renal em centros. Alvo: PAS 120–129 mmHg se tolerada.'],
    ['Emergência hipertensiva', 'Com lesão aguda de órgão: [[labetalol]], nicardipina, [[ntg]] IV (EAP/SCA), [[esmolol]] (disseção). Baixar a PAM ≤ 25% na 1.ª hora (exceto disseção e eclâmpsia).']],
  compl: 'AVC, enfarte, IC, FA, DRC, disseção aórtica, demência.',
  sport: 'HTA controlada não limita o desporto. Com PA não controlada (≥ 160/100), evitar esforço máximo até controlar. β-bloqueantes e diuréticos são proibidos em alguns desportos (WADA).',
  ref: 'ESC 2024 – Hipertensão · AHA/ACC 2025' }],

['scc', 'Síndrome coronária crónica (angina estável)', 'cor', {
  def: 'Fases estáveis da doença coronária: angina de esforço por estenose epicárdica, INOCA/ANOCA (disfunção microvascular, vasoespasmo) e o período após SCA.',
  causas: 'Aterosclerose (tabaco, HTA, dislipidemia, diabetes, obesidade, sedentarismo, história familiar, Lp(a)); vasoespasmo; disfunção microvascular.',
  clin: 'Dor ou aperto retrosternal com esforço ou emoção, que alivia com repouso ou nitrato em < 5 min. Equivalentes: dispneia, fadiga.',
  dx: 'ECG, eco, análises. Probabilidade clínica → angio-TC coronária (probabilidade baixa a intermédia) ou teste funcional (eco de sobrecarga, cintigrafia, RMC de stress). Coronariografia com FFR/iFR se alto risco.',
  estrat: 'Alto risco: tronco comum, doença de 3 vasos, isquemia extensa (≥ 10% do VE), FEVE reduzida.',
  fases: [['Prevenção de eventos', '[[aas]] 75–100 mg (ou [[clopidogrel]] 75 mg) + [[atorvastatina]]/[[rosuvastatina]] (LDL < 55 mg/dL) ± [[ezetimiba]] · [[colquicina]] 0,5 mg (IIa) · IECA se HTA, diabetes, DRC ou FEVE ≤ 40%.'],
    ['Anti-anginosos de 1.ª linha', '[[bisoprolol]] ou outro β-bloqueante, ou BCC ([[amlodipina]], [[diltiazem]]); associar BB + DHP se necessário. [[ntg]] SL nas crises.'],
    ['2.ª linha', '[[mononitrato]], [[ranolazina]], [[ivabradina]], [[trimetazidina]], [[nicorandil]].'],
    ['Revascularização', 'ICP ou cirurgia se angina refratária ou anatomia de alto risco (tronco, multivaso com FEVE reduzida, diabetes); decisão em Heart Team.']],
  compl: 'SCA, IC isquémica, arritmias ventriculares, morte súbita.',
  sport: 'Atletas masters: prova de esforço e estratificação. Sem isquemia induzível e com baixo risco, desporto competitivo é possível (ESC 2020), com controlo dos fatores de risco.',
  ref: 'ESC 2024 – Síndromes coronárias crónicas' }],

['nstemi', 'SCA sem elevação do ST (EAM sem supra e angina instável)', 'cor', {
  def: 'Dor isquémica aguda sem supra persistente do ST. EAM sem supra se troponina com subida/descida acima do percentil 99; angina instável se troponina normal.',
  causas: 'Rotura ou erosão de placa com trombo não oclusivo; também enfarte secundário (desequilíbrio oferta-consumo: anemia, taquiarritmia, hipotensão).',
  clin: 'Dor torácica em repouso > 20 min, de novo ou em crescendo. Idosos, mulheres e diabéticos: dispneia, fadiga, sintomas atípicos.',
  dx: 'ECG em < 10 min (infra de ST, T invertidas, ou normal). Troponina de alta sensibilidade 0 h/1 h ou 0 h/2 h. Eco. Excluir disseção, TEP, pericardite.',
  estrat: 'Muito alto risco (instabilidade, dor refratária, arritmias, IC, complicações mecânicas): coronariografia < 2 h. Alto risco (EAM sem supra confirmado, alterações dinâmicas de ST, GRACE > 140): < 24 h.',
  fases: [['Fase aguda', '[[aas]] carga 150–300 mg; anticoagulação parentérica ([[hnf]], [[enoxaparina]] ou [[fondaparinux]]); estatina de alta intensidade; [[ntg]] se dor; β-bloqueante se taquicardia/HTA sem IC.'],
    ['Na coronariografia', 'P2Y12 após conhecer a anatomia: [[prasugrel]] preferido se ICP, ou [[ticagrelor]]; [[clopidogrel]] se alto risco hemorrágico ou anticoagulante oral.'],
    ['Alta e prevenção', 'DAPT 12 meses (1–3 meses se alto risco hemorrágico) · LDL < 55 mg/dL ([[atorvastatina]] + [[ezetimiba]] → [[ipcsk9]]) · IECA/β-bloqueante/[[eplerenona]] se FEVE ≤ 40% · iSGLT2 ([[dapagliflozina]]) ou [[glp1]] se diabetes ou IC · reabilitação cardíaca.']],
  compl: 'Reenfarte, IC, arritmias, hemorragia dos antitrombóticos.',
  sport: 'Regresso progressivo após reabilitação, sem isquemia residual nem arritmias, com FEVE preservada (ESC 2020).',
  ref: 'ESC 2023 – SCA · 5.ª Definição Universal de EAM (2026)' }],

['stemi', 'EAM com elevação do ST (STEMI)', 'cor', {
  def: 'Oclusão coronária aguda com supra de ST em ≥ 2 derivações contíguas (V2–V3: ≥ 2 mm nos homens ≥ 40 anos, ≥ 2,5 mm < 40, ≥ 1,5 mm nas mulheres; outras: ≥ 1 mm) ou equivalentes (bloqueio de ramo com isquemia, enfarte posterior, de Winter, ST elevado em aVR com depressão difusa).',
  causas: 'Rotura de placa com trombo oclusivo. Menos frequente: disseção coronária espontânea (mulheres jovens, periparto), embolia, vasoespasmo (cocaína).',
  clin: 'Dor torácica intensa > 20 min, sudorese, náuseas, dispneia; síncope ou PCR (FV) nas primeiras horas.',
  dx: 'ECG imediato (derivações V7–V9 e direitas se suspeita). Não esperar pela troponina.',
  estrat: 'Killip (I–IV). Choque cardiogénico, complicações mecânicas.',
  fases: [['Reperfusão', '<b>ICP primária</b> se diagnóstico → fio ≤ 120 min (radial, stent farmacológico). Senão, fibrinólise ([[trombol]]: tenecteplase) em ≤ 10 min e coronariografia em 2–24 h; ICP de recurso se falhar.'],
    ['Antitrombóticos', '[[aas]] + [[prasugrel]] ou [[ticagrelor]] (com fibrinólise: [[clopidogrel]]); [[hnf]] na ICP ([[enoxaparina]] com fibrinólise).'],
    ['Primeiros dias', 'Estatina de alta intensidade; β-bloqueante oral se sem IC; IECA se FEVE ≤ 40%, IC, diabetes; [[eplerenona]] se FEVE ≤ 40% com IC ou diabetes. Revascularização completa (lesões não culpadas) no internamento ou em 45 dias.'],
    ['Choque cardiogénico', 'ICP só da lesão culpada (CULPRIT-SHOCK); [[noradrenalina]] + [[dobutamina]]; bomba microaxial em selecionados (DanGer Shock).']],
  compl: 'Arritmias (FV nas 1.ªs horas), BAV (enfarte inferior), IC/choque, rotura de parede livre ou do septo, IM aguda por rotura de músculo papilar, trombo VE, aneurisma, pericardite (precoce e Dressler).',
  sport: 'Ver SCA sem supra. CDI se FEVE ≤ 35% após ≥ 6 semanas de terapêutica otimizada.',
  ref: 'ESC 2023 – SCA' }],

['icfer', 'Insuficiência cardíaca com FEVE reduzida (< 50%)', 'ic', {
  def: 'Síndrome clínica (sintomas e sinais) por disfunção cardíaca com FEVE < 50%. A ESC 2026 eliminou a categoria "ligeiramente reduzida" (41–49%). IC com FEVE melhorada: FEVE prévia reduzida que subiu.',
  causas: 'Cardiopatia isquémica, HTA, miocardiopatia dilatada (genética, alcoólica, periparto, tóxica: antraciclinas, cocaína), miocardite, valvulopatias, taquicardiomiopatia.',
  clin: 'Dispneia de esforço, ortopneia, dispneia paroxística noturna, fadiga, edemas, turgescência jugular, 3.º som, crepitações.',
  dx: 'NT-proBNP (≥ 125 pg/mL em ambulatório; ≥ 300 no agudo), ECG, eco. Investigar a causa: coronariografia/angio-TC, RMC, genética, análises (ferro, tiroide).',
  estrat: 'Estádios A–D; classe NYHA I–IV.',
  fases: [['Fundacional (iniciar cedo, em paralelo)', '[[sacval]] (ou IECA/ARA) + [[bisoprolol]]/[[carvedilol]]/[[metoprolol]] + [[espironolactona]]/[[eplerenona]] + [[dapagliflozina]]/[[empagliflozina]]. Titular a cada 1–2 semanas.'],
    ['Congestão', '[[furosemida]] ou [[torasemida]] na dose mínima eficaz.'],
    ['Adicional', '[[ivabradina]] (RS, FC ≥ 70) · [[vericiguat]] (descompensação recente) · [[digoxina]] · [[hidralazina]] · ferro EV se défice.'],
    ['Intervenção', 'CDI (FEVE ≤ 35% após ≥ 3 meses) · TRC (QRS ≥ 150 ms com BRE) · TEER mitral na IM secundária · revascularização · suporte mecânico/transplante.']],
  compl: 'Descompensação, morte súbita, FA, AVC, DRC (síndrome cardiorrenal), caquexia.',
  sport: 'Exercício aeróbio regular e treino de força em programa de reabilitação. Desporto competitivo intenso desaconselhado com FEVE reduzida ou arritmias.',
  ref: 'ESC 2026 – Insuficiência cardíaca' }],

['icfep', 'Insuficiência cardíaca com FEVE preservada (≥ 50%)', 'ic', {
  def: 'Sintomas e sinais de IC com FEVE ≥ 50% e evidência de disfunção diastólica ou pressões de enchimento elevadas (NT-proBNP, eco, prova de esforço diastólica).',
  causas: 'Idade, HTA, obesidade, diabetes, FA, DRC. Procurar causas específicas: amiloidose ATTR, MCH, doença pericárdica, valvulopatia.',
  clin: 'Dispneia de esforço, intolerância ao exercício, edemas; frequentemente mulheres idosas, obesas, hipertensas.',
  dx: 'Eco (HVE, aurícula esquerda dilatada, E/e′ > 14, PSAP elevada), NT-proBNP; scores H₂FPEF ou HFA-PEFF; eco de esforço ou cateterismo se dúvida.',
  estrat: 'Fenótipos: obeso/metabólico, cardiorrenal, amiloidose, FA.',
  fases: [['Fármacos com benefício', '[[dapagliflozina]]/[[empagliflozina]] (I) · ARM: [[finerenona]] ou [[espironolactona]] (ESC 2026, I) · [[glp1]] se obesidade (IIa).'],
    ['Sintomas', '[[furosemida]] para a congestão.'],
    ['Comorbilidades', 'Controlar a PA, a FA (considerar ablação), apneia do sono, perder peso, reabilitação/exercício.']],
  compl: 'Hospitalizações, FA, hipertensão pulmonar, DRC.',
  sport: 'O treino aeróbio melhora a capacidade e a qualidade de vida.',
  ref: 'ESC 2026 – Insuficiência cardíaca' }],

['icaguda', 'IC descompensada e choque cardiogénico', 'ic', {
  def: 'Aparecimento ou agravamento rápido de sintomas de IC que obriga a tratamento urgente (a ESC 2026 chama-lhe IC descompensada). Choque: hipoperfusão (PAS < 90 com sinais de hipoperfusão, lactato > 2) de causa cardíaca.',
  causas: 'Desencadeantes (CHAMPIT): SCA, crise Hipertensiva, Arritmia, causa Mecânica, TEP, Infeção; má adesão, sal, AINE.',
  clin: 'Perfis: quente-húmido (o mais comum), frio-húmido, frio-seco, quente-seco. EAP: dispneia súbita, hipoxemia, crepitações.',
  dx: 'ECG, troponina, NT-proBNP, gasimetria, lactato, eco urgente, radiografia/eco pulmonar.',
  estrat: 'SCAI A–E no choque.',
  fases: [['Descongestão', '[[furosemida]] IV 1–2,5 × a dose oral; natriurese às 2 h (< 50–70 mmol/L → duplicar); juntar [[acetazolamida]] ou tiazida. [[ntg]] IV se PAS > 110. VNI no EAP.'],
    ['Hipoperfusão/choque', '[[noradrenalina]] + [[dobutamina]] ou [[levosimendan]]/[[milrinona]] (doente sob β-bloqueante); suporte mecânico (ECMO, bomba microaxial) em centro especializado; tratar a causa (ICP no SCA).'],
    ['Antes da alta', 'Iniciar/otimizar os 4 pilares e titular rapidamente (STRONG-HF); consulta em 1–2 semanas.']],
  compl: 'Lesão renal, arritmias, falência multiorgânica, morte.',
  sport: 'Não aplicável na fase aguda.',
  ref: 'ESC 2021/2023/2026 – Insuficiência cardíaca' }],

['fa', 'Fibrilhação auricular', 'arr', {
  def: 'Taquiarritmia supraventricular com ativação auricular descoordenada: ECG sem ondas P, RR irregularmente irregular. Paroxística (< 7 dias), persistente, permanente.',
  causas: 'Idade, HTA, obesidade, apneia do sono, diabetes, álcool, valvulopatia mitral, IC, hipertiroidismo; nos atletas de endurance, volume de treino elevado (masters).',
  clin: 'Palpitações, dispneia, fadiga, intolerância ao esforço, síncope rara; muitas vezes assintomática (AVC como 1.ª manifestação).',
  dx: 'ECG (≥ 30 s ou ECG de 12 derivações). Eco, TSH, função renal; procurar fatores de risco.',
  estrat: 'CHA₂DS₂-VA (C IC, H HTA, A₂ ≥ 75, D diabetes, S₂ AVC/AIT, V vascular, A 65–74); risco hemorrágico (fatores modificáveis).',
  fases: [['C – comorbilidades', 'Tratar HTA, obesidade, apneia, diabetes, reduzir álcool, exercício regular.'],
    ['A – anticoagular', 'CHA₂DS₂-VA ≥ 2: DOAC ([[apixabano]], [[rivaroxabano]], [[edoxabano]], [[dabigatrano]]); = 1: considerar. [[varfarina]] se prótese mecânica ou estenose mitral moderada-grave.'],
    ['R – reduzir sintomas', 'FC (alvo < 110 em repouso): [[bisoprolol]], [[diltiazem]]/[[verapamil]] (FEVE > 40%), [[digoxina]]. Ritmo: cardioversão (< 24 h ou após 3 semanas de anticoagulação/ETE), [[flecainida]]/[[propafenona]] sem cardiopatia estrutural, [[amiodarona]], [[dronedarona]]; ablação por isolamento das veias pulmonares.'],
    ['E – reavaliar', 'Eco, sintomas, risco tromboembólico e hemorrágico periodicamente.']],
  compl: 'AVC e embolia sistémica, IC, taquicardiomiopatia, demência.',
  sport: 'Atletas: ablação como 1.ª linha razoável (HRS 2024). Na FA com flecainida, o flutter 1:1 no esforço é um risco: associar bloqueador do nó AV. Desportos de contacto com anticoagulante: risco hemorrágico.',
  ref: 'ESC 2024 – Fibrilhação auricular · HRS 2024' }],

['tsv', 'Taquicardias supraventriculares e WPW', 'arr', {
  def: 'TRNAV (reentrada nodal, a mais comum), TRAV (via acessória), taquicardia auricular, flutter. WPW: pré-excitação (PR curto, onda delta, QRS largo) + arritmias.',
  causas: 'Substrato congénito (dupla via nodal, via acessória); flutter típico associado a doença auricular.',
  clin: 'Palpitações de início e fim súbitos, sensação de pulsação no pescoço, poliúria após a crise; síncope rara. WPW + FA: pode degenerar em FV.',
  dx: 'ECG na crise e em ritmo sinusal; Holter/monitor de eventos; estudo eletrofisiológico.',
  estrat: 'WPW: risco alto se RR pré-excitado mais curto ≤ 250 ms na FA, perda abrupta da pré-excitação no esforço favorece via de baixo risco.',
  fases: [['Agudo', 'Valsalva modificada → [[adenosina]] 6/12/18 mg → [[verapamil]]/[[diltiazem]]/β-bloqueante; instável: cardioversão sincronizada. FA pré-excitada: cardioversão ou procainamida; nunca bloqueadores do nó.'],
    ['Definitivo', '<b>Ablação por cateter</b> (sucesso > 95% na TRNAV e vias acessórias); no WPW sintomático é a 1.ª escolha.'],
    ['Profilaxia se sem ablação', 'β-bloqueante, [[verapamil]]/[[diltiazem]] (sem pré-excitação), [[flecainida]].']],
  compl: 'Taquicardiomiopatia (incessante), morte súbita no WPW (rara).',
  sport: 'WPW em atleta: estratificação invasiva; ablação se via de alto risco. Após ablação bem-sucedida, regresso em ~1 semana a 1 mês.',
  ref: 'ESC 2019 – TSV · HRS 2024' }],

['tv', 'Arritmias ventriculares e morte súbita', 'arr', {
  def: 'TV sustentada (> 30 s ou instável), TV não sustentada, FV. Morte súbita cardíaca: morte inesperada de causa cardíaca em < 1 h após os sintomas.',
  causas: '> 35 anos: doença coronária. Jovens e atletas: miocardiopatias (MCH, MAVD/MCA), canalopatias (QT longo, Brugada, TVPC), miocardite, anomalias coronárias, commotio cordis; muitas autópsias normais (SADS).',
  clin: 'Palpitações, pré-síncope, síncope (sobretudo de esforço), PCR.',
  dx: 'ECG, eco, RMC (cicatriz/LGE), prova de esforço, Holter, coronariografia; genética e rastreio familiar nas causas hereditárias.',
  estrat: 'CDI em prevenção primária: FEVE ≤ 35% isquémica (I); MCH (score HCM Risk-SCD), MAVD, laminopatias, etc.',
  fases: [['Agudo', 'Sem pulso: SAV. Com pulso instável: cardioversão sincronizada. Estável: [[amiodarona]] ou procainamida; TV fascicular: [[verapamil]]; torsades: [[magnesio]].'],
    ['Prevenção secundária', '<b>CDI</b> após FV/TV hemodinamicamente mal tolerada sem causa reversível.'],
    ['Reduzir recorrências', 'β-bloqueante, [[amiodarona]], [[sotalol]]; <b>ablação</b> (cicatriz, EV/TV idiopáticas do trato de saída).']],
  compl: 'Choques do CDI, tempestade arrítmica, IC.',
  sport: 'Decisão partilhada; CDI não impede todo o desporto (registo ICD Sports). EV frequentes no atleta exigem eco, RMC e prova de esforço.',
  ref: 'ESC 2022 – Arritmias ventriculares e MSC' }],

['bav', 'Bradiarritmias e bloqueios AV', 'arr', {
  def: 'Disfunção sinusal; BAV 1.º grau (PR > 200 ms), 2.º grau Mobitz I (PR progressivamente mais longo até P bloqueada) e Mobitz II (P bloqueada súbita com PR constante), 3.º grau (dissociação AV).',
  causas: 'Degenerativa (idade), isquemia (inferior: nodal, transitório), fármacos (β-bloqueante, BCC, digoxina, amiodarona), hipercaliemia, Lyme, sarcoidose, pós-cirurgia/TAVI, hipotiroidismo. Atletas: tónus vagal (bradicardia sinusal, BAV 1.º e Mobitz I noturnos são normais).',
  clin: 'Fadiga, intolerância ao esforço, tonturas, síncope (Stokes-Adams), IC.',
  dx: 'ECG, Holter, prova de esforço (o vagal melhora com esforço), análises (K⁺, TSH), eco; estudo eletrofisiológico se dúvida.',
  estrat: 'Mobitz II, BAV de alto grau e completo são infranodais na maioria: risco de assistolia.',
  fases: [['Agudo', '[[atropina]] 500 µg até 3 mg → [[adrenalina]] ou isoprenalina → pacing transcutâneo/transvenoso. Suspender fármacos e corrigir K⁺.'],
    ['Definitivo', 'Pacemaker na disfunção sinusal sintomática, Mobitz II, BAV de alto grau ou completo (mesmo assintomático, exceto causas reversíveis).']],
  compl: 'Síncope com trauma, morte súbita, IC.',
  sport: 'Pacemaker: desporto possível, evitando contacto que lese o dispositivo. Bradicardia vagal do atleta não precisa de tratamento.',
  ref: 'ESC 2021 – Pacing e TRC' }],

['ea', 'Estenose aórtica', 'val', {
  def: 'Obstrução à ejeção do VE pela válvula aórtica. Grave: Vmáx ≥ 4 m/s, gradiente médio ≥ 40 mmHg, área ≤ 1 cm² (≤ 0,6 cm²/m²); baixo fluxo/baixo gradiente com FEVE reduzida ou preservada.',
  causas: 'Calcificação degenerativa (idosos), válvula bicúspide (< 65 anos), reumática.',
  clin: 'Tríade: angina, síncope de esforço, dispneia/IC. Sopro sistólico ejetivo rude no foco aórtico irradiando ao pescoço, pulso parvus et tardus, S2 diminuído.',
  dx: 'Eco transtorácico; eco de sobrecarga com dobutamina (baixo fluxo, FEVE reduzida); score de cálcio por TC (baixo gradiente com FEVE preservada); prova de esforço nos assintomáticos.',
  estrat: 'Sintomas, FEVE < 50%, prova de esforço anormal, Vmáx ≥ 5 m/s, progressão rápida, BNP elevado.',
  fases: [['Assintomática', 'Vigilância (eco a cada 6–12 meses se grave). ESC/EACTS 2025: intervenção precoce (IIa) na grave de alto gradiente se risco baixo.'],
    ['Sintomática ou FEVE < 50%', '<b>Intervenção</b>: TAVI (≥ 70 anos com válvula tricúspide e anatomia adequada) ou cirurgia (< 70 anos, baixo risco, bicúspide); Heart Team.'],
    ['Médico', 'Tratar HTA (sem hipotensão), diuréticos com cautela; evitar vasodilatadores potentes e [[ntg]] em dose alta. Não há fármaco que atrase a progressão.']],
  compl: 'IC, síncope, morte súbita, FA, endocardite, hemorragia digestiva (síndrome de Heyde).',
  sport: 'Ligeira: sem restrições. Moderada: desporto de intensidade baixa a moderada se prova de esforço normal. Grave: desporto competitivo contraindicado.',
  ref: 'ESC/EACTS 2025 – Valvulopatias' }],

['im', 'Insuficiência mitral', 'val', {
  def: 'Primária (degenerativa: prolapso, flail; reumática; endocardite) ou secundária/funcional (dilatação do VE ou da aurícula).',
  causas: 'Doença degenerativa (prolapso, Barlow), cardiopatia reumática, endocardite, isquemia (músculo papilar), miocardiopatia dilatada, FA.',
  clin: 'Dispneia, fadiga, FA. Sopro holossistólico apical irradiando à axila; S3.',
  dx: 'Eco transtorácico e transesofágico (quantificação: orifício regurgitante, volume regurgitante), RMC.',
  estrat: 'Primária grave: cirurgia se sintomas, FEVE ≤ 60%, DTSVE ≥ 40 mm, FA ou PSAP > 50 mmHg.',
  fases: [['Primária grave', '<b>Reparação cirúrgica</b> (preferível à substituição); TEER (MitraClip) se risco cirúrgico alto.'],
    ['Secundária', 'Otimizar a IC: 4 pilares ([[sacval]], β-bloqueante, ARM, iSGLT2), TRC se indicada; depois TEER em doentes selecionados (COAPT).'],
    ['FA associada', 'Anticoagular com DOAC (exceto estenose mitral moderada-grave ou prótese mecânica).']],
  compl: 'IC, FA, hipertensão pulmonar, endocardite, morte súbita (prolapso arrítmico).',
  sport: 'Ligeira a moderada com VE e PA normais: sem restrições. Prolapso arrítmico (disjunção do anel, LGE, EV complexas): avaliar com RMC e Holter.',
  ref: 'ESC/EACTS 2025 – Valvulopatias' }],

['ei', 'Endocardite infeciosa', 'val', {
  def: 'Infeção do endocárdio valvular, de próteses ou dispositivos.',
  causas: '<i>Staphylococcus aureus</i> (o mais frequente; toxicodependentes EV, dispositivos), estreptococos orais (má dentição), enterococos (idosos, GU), estafilococos coagulase-negativos (próteses precoces). Predisposição: próteses, EI prévia, cardiopatia congénita, cardiopatia reumática.',
  clin: 'Febre, sopro de novo, embolias (AVC, baço, rim), fenómenos imunológicos (nódulos de Osler, manchas de Roth, glomerulonefrite), lesões de Janeway, IC.',
  dx: 'Critérios de Duke-ISCVID 2023 / ESC 2023: hemoculturas (3 pares antes do antibiótico) + imagem (eco TT/TE, PET-TC nas próteses, TC cardíaca).',
  estrat: 'Indicações cirúrgicas: IC (urgente), infeção não controlada (abcesso, fístula, organismo resistente), prevenção de embolia (vegetação ≥ 10 mm com embolia).',
  fases: [['Antibiótico', 'IV 4–6 semanas, dirigido ao agente (equipa multidisciplinar de endocardite); parte pode ser oral em doentes estáveis (POET).'],
    ['Cirurgia', 'Emergente/urgente nas indicações acima.'],
    ['Prevenção', 'Higiene oral; profilaxia antibiótica antes de procedimentos dentários só nos de alto risco (próteses, EI prévia, cardiopatia congénita cianótica não corrigida, dispositivos de assistência).']],
  compl: 'IC por destruição valvular, embolias, abcesso perivalvular, BAV, aneurismas micóticos, insuficiência renal.',
  sport: 'Regresso só após cura e avaliação da lesão valvular residual.',
  ref: 'ESC 2023 – Endocardite' }],

['peric', 'Pericardite aguda, recorrente e tamponamento', 'peri', {
  def: 'Pericardite: ≥ 2 de dor pleurítica que alivia ao inclinar para a frente, atrito, supra de ST difuso/infra de PR, derrame pericárdico. A ESC 2025 agrupa-a com a miocardite nas síndromes inflamatórias miopericárdicas.',
  causas: 'Idiopática/viral (países desenvolvidos); <b>tuberculose</b> (em África, causa frequente de derrame e constrição), pós-enfarte, pós-cirurgia, autoimune, urémica, neoplásica.',
  clin: 'Dor torácica pleurítica, febre, atrito. Tamponamento: hipotensão, turgescência jugular, sons abafados (tríade de Beck), pulso paradoxal.',
  dx: 'ECG, PCR, troponina (miopericardite), eco; RMC se dúvida. Tamponamento: colapso diastólico da AD/VD, variação respiratória dos fluxos.',
  estrat: 'Alto risco (internar): febre > 38 °C, derrame grande ou tamponamento, sem resposta aos AINE em 1 semana, imunossupressão, anticoagulação, trauma, miocardite.',
  fases: [['1.º episódio', '[[aas]] 750–1000 mg 8/8 h ou ibuprofeno 600 mg 8/8 h 1–2 semanas com redução + [[colquicina]] 3 meses; proteção gástrica.'],
    ['Recorrente', 'AINE + [[colquicina]] 6 meses; corticoide em dose baixa se necessário; anti-IL-1 (anacinra, rilonacept) se dependência de corticoide.'],
    ['Tamponamento', '<b>Pericardiocentese</b> urgente (ou drenagem cirúrgica); não dar diuréticos nem vasodilatadores.'],
    ['Tuberculosa', 'Antituberculosos 6 meses; corticoide adjuvante discutível (reduz constrição).']],
  compl: 'Recorrência (15–30%), tamponamento, pericardite constritiva.',
  sport: 'Sem exercício intenso até remissão completa (sintomas, PCR, ECG, eco); se miopericardite, como na miocardite.',
  ref: 'ESC 2025 – Miocardite e pericardite' }],

['miocardite', 'Miocardite', 'ic', {
  def: 'Inflamação do miocárdio. Diagnóstico por RMC (critérios de Lake Louise) ou biópsia endomiocárdica.',
  causas: 'Vírus (parvovírus B19, HHV-6, SARS-CoV-2, enterovírus), vacinas mRNA (raro, jovens do sexo masculino), autoimune, inibidores de checkpoint, células gigantes, eosinofílica, sarcoidose.',
  clin: 'Dor torácica, dispneia, palpitações, síncope; desde formas ligeiras (troponina elevada) até choque fulminante.',
  dx: 'ECG, troponina, PCR, eco, <b>RMC</b> (edema T2 + LGE não isquémico subepicárdico); coronariografia se necessário; biópsia nas formas graves ou com arritmias.',
  estrat: 'Alto risco: FEVE reduzida, arritmias ventriculares, BAV, choque, LGE extenso.',
  fases: [['Agudo', 'Tratar a IC (4 pilares se FEVE reduzida) e as arritmias; choque: suporte mecânico. Imunossupressão nas formas de células gigantes, eosinofílica, sarcoidose, checkpoint.'],
    ['Repouso desportivo', 'Sem desporto competitivo 3–6 meses.'],
    ['Seguimento', 'Antes de regressar: troponina e PCR normais, FEVE normal, sem arritmias no Holter e na prova de esforço; RMC.']],
  compl: 'Miocardiopatia dilatada, arritmias ventriculares, morte súbita (sobretudo no esforço).',
  sport: 'Causa importante de morte súbita no atleta jovem: regresso só com os critérios acima (ESC 2025).',
  ref: 'ESC 2025 – Miocardite e pericardite' }],

['mch', 'Miocardiopatia hipertrófica', 'ic', {
  def: 'Espessura do VE ≥ 15 mm (≥ 13 mm com história familiar ou genética positiva) não explicada por sobrecarga. Obstrutiva se gradiente do TSVE ≥ 30 mmHg (≥ 50 mmHg significativo).',
  causas: 'Variantes nos genes do sarcómero (MYH7, MYBPC3), autossómica dominante. Fenocópias: amiloidose, Fabry, Danon, RASopatias.',
  clin: 'Dispneia, angina, síncope de esforço, palpitações; sopro sistólico que aumenta com Valsalva e ortostatismo; morte súbita.',
  dx: 'ECG (HVE, T invertidas, Q profundas), eco, <b>RMC</b> (espessura, LGE), Holter, prova de esforço, genética e rastreio familiar.',
  estrat: 'HCM Risk-SCD a 5 anos; modificadores: LGE ≥ 15%, aneurisma apical, FEVE < 50%.',
  fases: [['Obstrução sintomática', 'β-bloqueante não vasodilatador → [[verapamil]]/[[diltiazem]] → disopiramida ou [[mavacamten]]/[[aficamten]].'],
    ['Refratária', 'Miectomia septal ou ablação septal com álcool em centro experiente.'],
    ['Prevenção de morte súbita', 'CDI se risco a 5 anos ≥ 6% (considerar 4–6%) ou após PCR/TV sustentada.'],
    ['FA', 'Anticoagular sempre (independentemente do CHA₂DS₂-VA).'],
    ['Evitar', 'Vasodilatadores, [[ntg]], iPDE-5, [[digoxina]] e desidratação na forma obstrutiva.']],
  compl: 'Morte súbita, FA e AVC, IC (fase "burn-out"), endocardite.',
  sport: 'Decisão partilhada: desporto possível nos de baixo risco sem sintomas, obstrução ou arritmias (ESC 2020, AHA/ACC 2024–2025).',
  ref: 'ESC 2023 – Miocardiopatias' }],

['attr', 'Amiloidose cardíaca por transtirretina (ATTR-CM)', 'ic', {
  def: 'Depósito de transtirretina no miocárdio: miocardiopatia restritiva com paredes espessas.',
  causas: 'Selvagem (homens > 70 anos) ou hereditária (variante V122I frequente em pessoas de ascendência africana; V30M em Portugal — Póvoa de Varzim).',
  clin: 'IC com FEVE preservada, intolerância aos anti-hipertensores, baixa voltagem no ECG apesar de paredes espessas, túnel cárpico bilateral, estenose lombar, rotura do bicípite, BAV, EA de baixo fluxo.',
  dx: 'Eco (strain com preservação apical), RMC (LGE difuso, volume extracelular elevado), <b>cintigrafia com DPD/PYP</b> (grau 2–3) com exclusão de cadeias leves (amiloidose AL); genética.',
  estrat: 'Estádios NAC (NT-proBNP e TFG).',
  fases: [['Específico', '[[tafamidis]] ou acoramidis (estabilizadores); vutrisiran (silenciador).'],
    ['IC', 'Diuréticos ([[furosemida]], [[torasemida]]) e [[espironolactona]]; [[dapagliflozina]]. Mal tolerados: β-bloqueantes, IECA/ARA, [[digoxina]], BCC.'],
    ['Arritmias', 'Anticoagular sempre na FA; pacemaker se BAV.']],
  compl: 'IC progressiva, FA com trombos, BAV, morte súbita.',
  sport: 'Atividade adaptada à capacidade funcional.',
  ref: 'ESC 2023 – Miocardiopatias · ESC 2026 – IC' }],

['tep', 'Tromboembolismo pulmonar', 'vas', {
  def: 'Obstrução das artérias pulmonares por trombos, quase sempre de TVP dos membros inferiores.',
  causas: 'Tríade de Virchow: imobilização, cirurgia, trauma, cancro, gravidez/puerpério, estrogénios, trombofilia, viagens longas.',
  clin: 'Dispneia súbita, dor pleurítica, taquicardia, hemoptise, síncope, choque.',
  dx: 'Probabilidade clínica (Wells/Genebra) → D-dímeros ajustados à idade se probabilidade baixa/intermédia → angio-TC pulmonar. Instável: eco à cabeceira (dilatação do VD).',
  estrat: 'Alto risco (choque); intermédio-alto (sPESI ≥ 1 + disfunção do VD + troponina); intermédio-baixo; baixo (sPESI 0, tratamento ambulatório).',
  fases: [['Alto risco', '[[hnf]] + trombólise ([[trombol]]: alteplase 100 mg em 2 h); se contraindicada: embolectomia cirúrgica ou por cateter.'],
    ['Intermédio-alto', 'Anticoagulação parentérica e vigilância; trombólise de recurso se deteriorar.'],
    ['Intermédio-baixo e baixo', 'DOAC: [[apixabano]] 10 mg 2×/dia 7 d → 5 mg 2×/dia ou [[rivaroxabano]] 15 mg 2×/dia 21 d → 20 mg/dia.'],
    ['Duração', '3 meses se fator transitório major; prolongar se não provocado ou fator persistente (doses reduzidas após 6 meses).']],
  compl: 'Morte, recorrência, HPTEC (hipertensão pulmonar tromboembólica crónica), síndrome pós-TEP.',
  sport: 'Sem desporto de contacto durante a anticoagulação; exercício aeróbio pode retomar-se progressivamente.',
  ref: 'ESC 2019 – TEP' }],

['hp', 'Hipertensão pulmonar', 'vas', {
  def: 'PAP média > 20 mmHg em repouso (cateterismo direito). Pré-capilar: PCP ≤ 15 mmHg e RVP > 2 UW.',
  causas: 'Grupo 1: HAP (idiopática, hereditária, fármacos, doença do tecido conjuntivo, VIH, <b>esquistossomose</b> e cardiopatias congénitas, relevantes em África); 2: doença cardíaca esquerda (a mais frequente); 3: doença pulmonar/hipoxia; 4: HPTEC; 5: multifatorial (anemia falciforme).',
  clin: 'Dispneia de esforço progressiva, fadiga, síncope, dor torácica, sinais de IC direita.',
  dx: 'Eco (velocidade de regurgitação tricúspide > 2,8 m/s), cintigrafia V/Q (excluir HPTEC), cateterismo direito com teste de vasorreatividade.',
  estrat: 'Risco ESC/ERS de 4 estratos (classe funcional, 6MWD, NT-proBNP).',
  fases: [['Grupo 1 (HAP)', 'Risco baixo/intermédio: [[are]] + [[sildenafil]] de início; risco alto: tripla com prostanoide EV; [[selexipag]]/[[riociguat]]/[[sotatercept]] se resposta insuficiente. BCC só nos vasorreativos.'],
    ['Grupo 2', 'Tratar a doença esquerda; fármacos de HAP não indicados.'],
    ['Grupo 4 (HPTEC)', 'Anticoagulação; endarterectomia; angioplastia por balão; [[riociguat]].'],
    ['Geral', 'Diuréticos, O₂ se hipoxemia, vacinação, contraceção eficaz (gravidez desaconselhada), reabilitação supervisionada.']],
  compl: 'IC direita, arritmias, hemoptise, morte súbita.',
  sport: 'Exercício supervisionado de baixa intensidade; evitar esforço máximo e isométrico intenso.',
  ref: 'ESC/ERS 2022 – Hipertensão pulmonar' }],

['aorta', 'Disseção e aneurisma da aorta', 'vas', {
  def: 'Disseção: rotura da íntima com falso lúmen (Stanford A: aorta ascendente; B: distal à subclávia esquerda). Aneurisma: dilatação ≥ 50% do diâmetro normal.',
  causas: 'HTA, aterosclerose, válvula bicúspide, síndromes genéticas (Marfan, Loeys-Dietz, Ehlers-Danlos vascular, Turner), cocaína, gravidez, levantamento de pesos máximo.',
  clin: 'Dor torácica/dorsal súbita, lancinante, migratória; défices de pulso, sopro de IA, AVC, isquemia de membros ou visceral.',
  dx: 'Angio-TC da aorta (eco TE se instável); D-dímeros baixos tornam a disseção improvável.',
  estrat: 'Tipo A: emergência cirúrgica. Tipo B complicada (rotura, má perfusão, dor refratária): TEVAR.',
  fases: [['Controlo imediato', '[[esmolol]] (ou [[labetalol]]) para FC < 60 e PAS < 120 → depois vasodilatador; analgesia com opioide.'],
    ['Tipo A', '<b>Cirurgia emergente</b>.'],
    ['Tipo B não complicada', 'Tratamento médico; TEVAR precoce em selecionados.'],
    ['Aneurisma', 'Controlar PA (β-bloqueante, [[losartan]] no Marfan); cirurgia da raiz/ascendente se ≥ 55 mm (≥ 50 mm no Marfan ou bicúspide com fatores de risco); abdominal ≥ 55 mm (homens) / ≥ 50 mm (mulheres) ou crescimento ≥ 10 mm/ano.']],
  compl: 'Rotura, tamponamento, IA aguda, enfarte (coronária direita), AVC, isquemia visceral e de membros.',
  sport: 'Marfan: evitar desportos de contacto e isométricos de alta intensidade; diâmetro aórtico orienta a elegibilidade (ESC 2020).',
  ref: 'ESC 2024 – Doença arterial periférica e aórtica' }],

['lip', 'Dislipidemia', 'vas', {
  def: 'Alterações do perfil lipídico que aumentam o risco aterosclerótico, sobretudo o LDL-C e a Lp(a).',
  causas: 'Dieta, obesidade, sedentarismo, diabetes, hipotiroidismo, síndrome nefrótico, fármacos; hipercolesterolemia familiar (LDL > 190 mg/dL, xantomas tendinosos, DCV precoce).',
  clin: 'Assintomática; arco corneano e xantomas na hipercolesterolemia familiar.',
  dx: 'Perfil lipídico; Lp(a) uma vez na vida; score de cálcio coronário para reclassificar o risco.',
  estrat: 'Risco muito alto (ASCVD, diabetes com lesão de órgão, DRC grave): LDL < 55 mg/dL e redução ≥ 50%; alto < 70; moderado < 100; baixo < 116 (ESC). ACC/AHA 2026: < 55 / < 70 / < 100.',
  fases: [['Estilo de vida', 'Dieta mediterrânica, gorduras saturadas < 10%, exercício, perder peso.'],
    ['Escada farmacológica', '[[atorvastatina]]/[[rosuvastatina]] alta intensidade → + [[ezetimiba]] → + [[ipcsk9]] ou [[inclisiran]]. Intolerância a estatinas: [[bempedoico]].'],
    ['Triglicéridos', '135–499 mg/dL sob estatina com risco alto: [[icosapento]]; > 500: fibrato e dieta (pancreatite).']],
  compl: 'Doença coronária, AVC, doença arterial periférica; pancreatite (TG > 880 mg/dL).',
  sport: 'O exercício sobe o HDL e baixa os TG; atletas masters com risco alto devem ter avaliação CV.',
  ref: 'ESC/EAS 2019 (atualização 2025) · ACC/AHA 2026' }],

['canal', 'Canalopatias: QT longo, Brugada, TVPC', 'arr', {
  def: 'Doenças elétricas hereditárias com coração estruturalmente normal. QT longo: QTc ≥ 480 ms (ou ≥ 460 com síncope). Brugada: supra de ST coved ≥ 2 mm em V1–V2 (tipo 1). TVPC: TV bidirecional/polimórfica com o esforço.',
  causas: 'QT longo: KCNQ1 (LQT1: natação e esforço), KCNH2 (LQT2: ruído, pós-parto), SCN5A (LQT3: sono). Brugada: SCN5A. TVPC: RYR2. QT adquirido: fármacos, hipocaliemia, hipomagnesemia.',
  clin: 'Síncope, convulsões, PCR, morte súbita (desencadeantes típicos de cada forma).',
  dx: 'ECG (repouso e esforço), prova de esforço (QTc na recuperação; TVPC), teste com ajmalina/flecainida (Brugada), genética e rastreio familiar.',
  estrat: 'Síncope arrítmica, PCR prévia, QTc > 500 ms, LQT2/3, Brugada tipo 1 espontâneo com síncope.',
  fases: [['QT longo', '<b>[[nadolol]]</b> ou [[propranolol]]; evitar fármacos que prolongam o QT (crediblemeds.org) e hipocaliemia; mexiletina no LQT3; CDI se PCR ou síncope apesar de β-bloqueante; simpatectomia cardíaca esquerda.'],
    ['Brugada', 'Tratar a febre de imediato; evitar fármacos de risco (brugadadrugs.org), álcool e refeições copiosas; CDI se PCR ou síncope arrítmica; quinidina ou ablação epicárdica nas tempestades.'],
    ['TVPC', '[[nadolol]] + [[flecainida]]; simpatectomia; CDI nos casos selecionados (choques podem desencadear tempestade).']],
  compl: 'Torsades, FV, morte súbita.',
  sport: 'Decisão partilhada (HRS 2024): QT longo tratado e assintomático pode competir com plano de emergência e DAE; LQT1 com cautela na natação; TVPC: evitar desporto competitivo intenso.',
  ref: 'ESC 2022 – Arritmias ventriculares e MSC · HRS 2024' }],

['reum', 'Febre reumática e cardiopatia reumática', 'trop', {
  def: 'Complicação imunológica de faringite por estreptococo do grupo A. A cardiopatia reumática é a valvulopatia adquirida mais frequente em África subsariana (incluindo Angola), em crianças e adultos jovens.',
  causas: 'Pobreza, sobrelotação, faringites não tratadas; suscetibilidade genética.',
  clin: 'Febre reumática aguda (critérios de Jones 2015): cardite, poliartrite migratória, coreia de Sydenham, nódulos subcutâneos, eritema marginado. Crónica: IM (a mais precoce), estenose mitral, IA.',
  dx: 'Critérios de Jones (ASLO, PCR, VS, PR longo); <b>eco</b> (critérios da World Heart Federation 2023), útil também no rastreio escolar.',
  estrat: 'Gravidade da lesão valvular; FA; hipertensão pulmonar; gravidez (estenose mitral mal tolerada).',
  fases: [['Agudo', 'Erradicação do estreptococo (penicilina); [[aas]] ou naproxeno para artrite; corticoides na cardite grave (benefício incerto); haloperidol/valproato na coreia.'],
    ['Profilaxia secundária', '<b>Penicilina G benzatina 1,2 MU IM a cada 3–4 semanas</b>: sem cardite, 5 anos ou até aos 21 anos; cardite sem lesão residual, 10 anos ou até aos 21; com lesão valvular, 10 anos ou até aos 40 (o que for mais longo).'],
    ['Valvulopatia', 'Estenose mitral: β-bloqueante para a FC, diuréticos, valvuloplastia percutânea por balão ou cirurgia. FA ou estenose mitral moderada-grave: [[varfarina]] (DOAC contraindicados; INVICTUS).']],
  compl: 'IC, FA e AVC, endocardite, hipertensão pulmonar, morte materna na gravidez.',
  sport: 'Conforme a lesão valvular (como EA, IM e estenose mitral).',
  ref: 'WHF 2023 · AHA – critérios de Jones (2015) · ESC/EACTS 2025' }],

['emf', 'Endomiocardiofibrose', 'trop', {
  def: 'Miocardiopatia restritiva tropical: fibrose do endocárdio do ápex e das câmaras de entrada de um ou ambos os ventrículos, com obliteração apical e regurgitação AV. Frequente em regiões tropicais de África (Uganda, Nigéria, Moçambique).',
  causas: 'Desconhecida: hipóteses de eosinofilia (parasitas), malnutrição, toxinas e infeções; crianças e adultos jovens de meios rurais pobres.',
  clin: 'IC direita marcada (ascite desproporcionada aos edemas), turgescência jugular, regurgitação tricúspide/mitral, derrame pericárdico.',
  dx: 'Eco (obliteração apical, aurículas gigantes, padrão restritivo), RMC; excluir constrição e outras restritivas.',
  estrat: 'Formas direita, esquerda ou biventricular; classe funcional.',
  fases: [['Médico', 'Diuréticos ([[furosemida]], [[espironolactona]]), controlo da FC na FA ([[digoxina]], β-bloqueante), anticoagulação se FA ou trombo.'],
    ['Cirúrgico', 'Endocardiectomia com reparação/substituição valvular em centros experientes (sintomas graves).'],
    ['Geral', 'Paracenteses de alívio; tratar parasitoses e malnutrição.']],
  compl: 'IC refratária, FA, tromboembolismo, morte precoce.',
  sport: 'Atividade limitada pela capacidade funcional.',
  ref: 'Literatura africana de miocardiopatias (PAN-African; Mocumbi et al.)' }],
];
const BY = {}; L.forEach(d => BY[d[0]] = d);
const link = s => s.replace(/\[\[([a-z0-9]+)\]\]/g, (m, id) => {
  if (FARM.has(id)) return `<a href="#" class="dl" data-drug="${id}">${FARM.name(id)}</a>`;
  return id;
});
const row = (k, v) => v ? `<tr><td data-l="">${k}</td><td data-l="">${link(v)}</td></tr>` : '';
function card(d) {
  const x = d[3];
  return `<div class="dh" style="border-left:6px solid var(--acc)"><div class="dn">${d[1]}</div><div class="small">${CAT[d[2]]}</div></div>
  <div class="tscroll kv"><table class="gt kv"><tbody>${row('Definição', x.def)}${row('Causas e fatores de risco', x.causas)}${row('Clínica', x.clin)}${row('Diagnóstico', x.dx)}${row('Estratificação', x.estrat)}</tbody></table></div>
  <div class="small" style="font-weight:800;margin:10px 2px 6px">💊 Tratamento por fases</div>
  ${x.fases.map(([f, t], i) => `<div class="phase${/choque|emerg|tamponamento|alto risco|agudo/i.test(f) ? ' red' : ''}"><div class="ph"><span class="pn">${i + 1}</span><b>${f}</b></div><div style="font-size:14.5px">${link(t)}</div></div>`).join('')}
  <div class="tscroll kv"><table class="gt kv"><tbody>${row('Complicações', x.compl)}${row('Desporto', x.sport)}</tbody></table></div>
  <p class="src">📖 ${x.ref}. Toque num fármaco sublinhado para abrir a ficha.</p>`;
}
function view(app, onBack, sel, q) {
  q = q || '';
  if (sel && BY[sel]) {
    app.innerHTML = `<div class="row" style="margin-bottom:10px"><button class="ghost" id="bk">← Lista</button><h2 style="margin:0;font-size:19px">Doença e tratamento</h2></div><div class="card guide" id="dc">${card(BY[sel])}</div>`;
    app.querySelector('#bk').onclick = () => view(app, onBack, null, q);
    app.querySelectorAll('[data-drug]').forEach(a => a.onclick = e => { e.preventDefault();
      app.querySelector('#dc').innerHTML = FARM.card(FARM.list.find(z => z[0] === a.dataset.drug));
      app.querySelector('#bk').textContent = '← Doença'; app.querySelector('#bk').onclick = () => view(app, onBack, sel, q); window.scrollTo(0, 0); });
    window.scrollTo(0, 0); return;
  }
  const norm = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  const list = L.filter(d => !q || norm(d[1] + ' ' + d[3].def).includes(norm(q)));
  app.innerHTML = `<div class="row" style="margin-bottom:10px"><button class="ghost" id="bk">← Voltar</button><h2 style="margin:0">Doenças cardíacas</h2></div>
  <p class="sub" style="margin:0 0 10px">${L.length} doenças: definição, diagnóstico, tratamento por fases com ligação às fichas dos fármacos, complicações e desporto.</p>
  <input id="dq" class="search" type="search" placeholder="Procurar doença…" value="${q.replace(/"/g, '&quot;')}">
  ${Object.entries(CAT).map(([c, nm]) => { const it = list.filter(d => d[2] === c); return it.length ? `<div class="card" style="padding:8px 10px"><div class="small" style="font-weight:800;margin:2px 4px 6px">${nm}</div>
    <div class="list">${it.map(d => `<button data-s="${d[0]}"><span style="flex:1"><b>${d[1]}</b><div class="small">${d[3].fases.map(f => f[0]).slice(0, 3).join(' · ')}</div></span>›</button>`).join('')}</div></div>` : ''; }).join('') || '<p class="sub">Sem resultados.</p>'}`;
  app.querySelector('#bk').onclick = onBack;
  const inp = app.querySelector('#dq');
  inp.oninput = () => { const p = inp.selectionStart; view(app, onBack, null, inp.value); const n = app.querySelector('#dq'); n.focus(); n.setSelectionRange(p, p); };
  app.querySelectorAll('[data-s]').forEach(b => b.onclick = () => view(app, onBack, b.dataset.s, q));
}
return { view };
})();
