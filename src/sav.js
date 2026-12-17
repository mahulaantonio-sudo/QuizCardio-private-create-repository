/* ===================================================================
   CardioSport – Guia de consulta: SAV e fármacos cardiovasculares
   Fontes: ERC 2025, AHA 2025, ERC-ESICM 2025 (pós-reanimação), ESC 2019–2026,
   ACC/AHA 2025–2026. Guia de estudo: confirmar sempre doses no RCM e no protocolo local.
   =================================================================== */
const SAVG = (() => {
const T = (head, rows) => `<div class="tscroll"><table class="gt"><thead><tr>${head.map(h => `<th>${h}</th>`).join('')}</tr></thead><tbody>${rows.map(r => `<tr>${r.map((c, i) => `<td data-l="${head[i]}">${c}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
const P = (n, title, body, cls = '') => `<div class="phase ${cls}"><div class="ph"><span class="pn">${n}</span><b>${title}</b></div>${body}</div>`;
const SRC = s => `<p class="src">📖 ${s}</p>`;
const D = (title, body, open = false) => `<details class="gd"${open ? ' open' : ''}><summary>${title}</summary><div class="gdb">${body}</div></details>`;

/* ---------------- 1. PCR ---------------- */
const pcr = `
${D('🫀 Algoritmo de SAV no adulto em paragem cardíaca', `
${P(0, 'Reconhecer e alertar', `<ul>
<li>Não responde e respiração ausente ou anormal (gasping, ofegante) = PCR. No desporto, o atleta pode respirar quase normalmente no início (ERC 2025).</li>
<li>Pedir ajuda e o desfibrilhador. Compressões <b>100–120/min, 5–6 cm</b>, recolha completa, trocar de reanimador a cada 2 min.</li>
<li>30:2 com máscara-insuflador até haver via aérea avançada. Pausas para análise e choque <b>&lt; 5 s</b>.</li></ul>`)}
${P(1, 'Analisar o ritmo e seguir o ramo certo', T(['Ciclo de 2 min', 'FV / TV sem pulso (desfibrilhável)', 'AESP / assistolia (não desfibrilhável)'], [
  ['1.º', 'Choque 1 → RCP imediata 2 min, sem pesquisar pulso', 'RCP 2 min · <b>adrenalina 1 mg IV/IO logo que possível</b>'],
  ['2.º', 'Choque 2 → RCP · acesso <b>IV</b> (IO se o IV falhar)', 'Reavaliar o ritmo · procurar causas reversíveis'],
  ['3.º', 'Choque 3 → RCP · <b>adrenalina 1 mg + amiodarona 300 mg</b> (ERC). Na AHA, a 1.ª adrenalina vem após o 2.º choque', 'Adrenalina a cada 3–5 min (ciclos alternados)'],
  ['5.º', 'Choque 5 → <b>amiodarona 150 mg</b> (ou lidocaína 1–1,5 mg/kg, depois 0,5–0,75 mg/kg)', 'Ecografia focada só se não prolongar as pausas'],
  ['Seguintes', 'Adrenalina a cada 3–5 min. FV refratária: confirmar a posição das pás; ILCOR 2025 sugere mudança de vetor ou dupla desfibrilhação sequencial (a AHA 2025 considera a utilidade não estabelecida); ECPR em centros', 'Se o ritmo passar a desfibrilhável, mudar de ramo']]))}
${P(2, 'Desfibrilhação de qualidade', `<ul>
<li>Bifásico: <b>≥ 150 J</b> no 1.º choque (ERC) ou energia do fabricante, 120–200 J (AHA); aumentar se o aparelho permitir.</li>
<li>Pá lateral <b>abaixo da axila, na linha axilar média</b> (ênfase ERC 2025). Anteroposterior como alternativa.</li>
<li>Carregar durante as compressões (carga antecipada) e retomar compressões logo após o choque.</li>
<li>FV presenciada e monitorizada (hemodinâmica, UCI, pós-cirurgia cardíaca): <b>até 3 choques seguidos</b>, que contam como o 1.º choque para o calendário dos fármacos.</li></ul>`)}
${P(3, 'Via aérea, oxigénio e monitorização', `<ul>
<li>Começar com máscara-insuflador. Supraglótico ou intubação por operador experiente, com pausa &lt; 5 s.</li>
<li>Com via aérea avançada: compressões contínuas e <b>10 ventilações/min</b>, O₂ máximo.</li>
<li><b>Capnografia com onda</b>: confirma o tubo e a qualidade da RCP; uma subida brusca do ETCO₂ sugere ROSC. Um ETCO₂ persistentemente baixo é mau sinal, mas não serve sozinho para parar.</li></ul>`)}
${SRC('ERC 2025 – SAV no adulto (Soar et al., Resuscitation 2025) · AHA 2025 – Parte 9: SAV no adulto (Circulation 2025)')}`, true)}

${D('🔍 Causas reversíveis: 4 H e 4 T', T(['Causa', 'O que fazer'], [
  ['<b>H</b>ipoxia', 'Via aérea, ventilação eficaz, O₂ máximo'],
  ['<b>H</b>ipovolemia', 'Controlar a hemorragia, fluidos/sangue'],
  ['<b>H</b>ipo/hipercaliemia e metabólicas', 'Gasimetria. Hipercaliemia: cálcio IV, insulina + glicose, considerar bicarbonato e diálise'],
  ['<b>H</b>ipotermia', 'Reaquecer; ver Situações especiais'],
  ['<b>T</b>rombose coronária', 'Coronariografia (ECPR ou compressão mecânica como ponte)'],
  ['<b>T</b>rombose pulmonar', 'Trombólise (ex.: alteplase 50 mg) e manter a RCP 60–90 min; trombectomia ou ECPR'],
  ['<b>T</b>ensão (pneumotórax hipertensivo)', 'Descompressão (toracostomia)'],
  ['<b>T</b>amponamento', 'Pericardiocentese guiada por eco ou toracotomia de reanimação'],
  ['<b>T</b>óxicos', 'Antídoto específico; RCP prolongada'],
]) + SRC('ERC 2025 – SAV e Situações especiais'))}

${D('🏥 Cuidados pós-reanimação (após ROSC)', T(['Fase', 'Objetivo'], [
  ['A/B', 'SpO₂ <b>94–98%</b> (evitar hiperóxia) · PaCO₂ <b>35–45 mmHg</b> · via aérea definitiva se coma'],
  ['C', 'PAS <b>&gt; 100 mmHg</b> ou PAM <b>&gt; 60–65 mmHg</b> · ECG de 12 derivações e eco'],
  ['Coronárias', 'Supra de ST → <b>coronariografia imediata</b>. Sem supra → adiar, salvo alta probabilidade de oclusão aguda'],
  ['Temperatura', 'Nos doentes em coma, prevenir ativamente a febre (<b>≤ 37,5 °C</b>) durante <b>36–72 h</b>; sem hipotermia de rotina'],
  ['Neuro', 'Convulsões: <b>levetiracetam ou valproato</b>; sem profilaxia. Sedação de curta ação'],
  ['Prognóstico', 'Multimodal, <b>≥ 72 h</b> após o ROSC, sem fatores de confusão'],
  ['Depois', 'Investigar a causa (no atleta jovem: RMC, genética, familiares) · CDI se indicado · reabilitação e seguimento aos 3 meses'],
]) + SRC('ERC-ESICM 2025 – Cuidados pós-reanimação'))}`;

/* ---------------- 2. Peri-paragem ---------------- */
const peri = `
${D('🐢 Bradicardia com pulso', `
${P(1, 'Avaliar (ABCDE) e procurar sinais adversos', `<ul><li>Choque, síncope, isquemia miocárdica, IC grave.</li>
<li>Risco de assistolia: assistolia recente, Mobitz II, BAV completo com QRS largo, pausa ventricular &gt; 3 s.</li>
<li>Corrigir causas: fármacos (β-bloqueante, BCC, digoxina), hipercaliemia, hipotiroidismo, isquemia inferior, hipoxia.</li></ul>`)}
${P(2, 'Fármacos', T(['Fármaco', 'Dose no adulto', 'Notas'], [
  ['Atropina', 'ERC: <b>500 µg IV</b>, repetir até 3 mg · AHA: <b>1 mg</b> a cada 3–5 min, máx. 3 mg', 'Pouco eficaz no bloqueio infranodal. No transplantado pode causar bloqueio paradoxal'],
  ['Isoprenalina', '5 µg/min IV', '2.ª linha'],
  ['Adrenalina', '2–10 µg/min IV', '2.ª linha'],
  ['Dopamina', '5–20 µg/kg/min (AHA)', 'Alternativa'],
  ['Aminofilina', '100–200 mg IV lento', 'EAM inferior, transplante cardíaco, lesão medular'],
  ['Glucagon', '3–10 mg IV', 'Sobredosagem de β-bloqueante ou BCC'],
  ['Fragmentos Fab antidigoxina', 'Segundo a dose ingerida ou a digoxinemia', 'Intoxicação digitálica']]))}
${P(3, 'Pacing', `<ul><li>Transcutâneo (com analgesia e sedação) se não houver resposta, como ponte para pacing transvenoso.</li><li>Pacing definitivo quando a causa não é reversível.</li></ul>`)}
${SRC('ERC 2025 – SAV (bradicardia) · AHA 2025 – Algoritmo de bradicardia')}`, true)}

${D('🐇 Taquicardia com pulso', `
${P(1, 'Instável? (choque, síncope, isquemia, IC grave)', `<ul><li><b>Cardioversão sincronizada</b> sob sedação, até 3 tentativas.</li>
<li>FA e flutter: a AHA 2025 prefere energia inicial <b>≥ 200 J</b>. TSV regular e flutter podem converter com menos.</li>
<li>Se falhar: <b>amiodarona 300 mg IV em 10–20 min</b> e nova cardioversão; depois 900 mg/24 h.</li>
<li>TV polimórfica: tratar como instável e <b>desfibrilhar</b> (choque não sincronizado).</li></ul>`, 'red')}
${P(2, 'Estável: QRS estreito ou largo? Regular ou irregular?', T(['Ritmo', 'Tratamento'], [
  ['QRS estreito regular (TRNAV, TRAV)', '<b>Valsalva modificada</b> → <b>adenosina 6 mg</b> em bólus rápido + flush → 12 mg (ERC: 18 mg na 3.ª). Dose de 3 mg se acesso central, transplante, dipiridamol ou carbamazepina. Alternativas: verapamil, diltiazem, β-bloqueante'],
  ['QRS estreito irregular (FA)', 'Controlo da FC: β-bloqueante ou diltiazem/verapamil (se FEVE &gt; 40%); digoxina ou amiodarona na IC. Anticoagular pelo CHA₂DS₂-VA. Cardioversão se &lt; 24 h ou após anticoagulação/ETE'],
  ['QRS largo regular', 'Presumir <b>TV</b>: amiodarona 300 mg IV em 10–60 min (ERC) ou 150 mg em 10 min (AHA); procainamida 20–50 mg/min (AHA). Adenosina só se regular e monomórfica'],
  ['QRS largo irregular', 'FA com bloqueio de ramo: como FA. <b>FA pré-excitada</b>: evitar adenosina, digoxina, verapamil, diltiazem e β-bloqueante; cardioversão ou procainamida/ibutilida'],
  ['Torsades de pointes', '<b>Sulfato de magnésio 2 g IV</b> em 10 min, corrigir K⁺, parar fármacos que prolongam o QT; isoprenalina ou pacing de sobre-estimulação']]))}
${SRC('ERC 2025 – SAV (taquicardia) · AHA 2025 – Algoritmo de taquiarritmia com pulso')}`)}

${D('⚡ Hipercaliemia ameaçadora (K⁺ ≥ 6,5 mmol/L ou alterações no ECG)', T(['Passo', 'Ação'], [
  ['1. Proteger o miocárdio', '<b>Cálcio IV</b>: 10 mL de cloreto de cálcio 10% ou 30 mL de gluconato de cálcio 10%, repetir se o ECG não melhorar'],
  ['2. Deslocar o K⁺ para as células', '<b>Insulina rápida 10 U + 25 g de glicose IV</b> (vigiar glicemia) · <b>salbutamol 10–20 mg</b> nebulizado · bicarbonato se acidose ou PCR'],
  ['3. Remover o K⁺', 'Quelantes (ciclossilicato de zircónio, patirómero), diuréticos de ansa se houver diurese, <b>diálise</b>'],
  ['4. Prevenir', 'Rever IECA/ARA/ARNI/ARM, AINE e suplementos; monitorização contínua']]) + SRC('ERC 2025 – Situações especiais'))}`;

/* ---------------- 3. Fármacos de urgência ---------------- */
const drugs = `
<p class="small" style="margin:0 0 8px">Doses de adulto. Confirmar sempre no RCM e no protocolo local, sobretudo na doença renal, no idoso e no doente com baixo peso.</p>
${D('🚑 Paragem e arritmias', T(['Fármaco', 'Indicação', 'Dose', 'Notas'], [
  ['Adrenalina', 'PCR', '1 mg IV/IO a cada 3–5 min', 'Não desfibrilhável: logo que possível. FV: após o 3.º choque (ERC) ou o 2.º (AHA)'],
  ['Amiodarona', 'FV/TV refratária · TV estável · FA', 'PCR 300 mg → 150 mg · TV 300 mg em 10–60 min · FA 5–7 mg/kg em 1–2 h', 'Hipotensão, bradicardia; prolonga o QT'],
  ['Lidocaína', 'FV/TV refratária', '1–1,5 mg/kg → 0,5–0,75 mg/kg (AHA) · ERC: 100 mg → 50 mg', 'Alternativa à amiodarona'],
  ['Adenosina', 'TSV regular', '6 → 12 (→ 18) mg em bólus rápido', 'Flush imediato; evitar na asma grave e na FA pré-excitada'],
  ['Atropina', 'Bradicardia', '0,5 mg (ERC) ou 1 mg (AHA), máx. 3 mg', 'Não usar na PCR'],
  ['Sulfato de magnésio', 'Torsades · hipomagnesemia', '2 g IV em 10 min', 'Também útil na FA rápida com Mg baixo'],
  ['Metoprolol', 'FA/TSV, SCA com taquicardia', '2,5–5 mg IV a cada 5 min, máx. 15 mg', 'Evitar na IC aguda, choque, BAV'],
  ['Esmolol', 'Disseção aórtica, FA', '500 µg/kg em 1 min → 50–300 µg/kg/min', 'Semivida muito curta'],
  ['Diltiazem', 'FA/flutter', '0,25 mg/kg em 2 min', 'Evitar se FEVE ≤ 40% ou pré-excitação'],
  ['Verapamil', 'TSV, FA', '2,5–5 mg IV em 2 min', 'Nunca na TV ou FA pré-excitada'],
  ['Digoxina', 'FA com IC', '0,25–0,5 mg IV, repetir 0,25 mg até máx. 1,5 mg/24 h', 'Atenção à função renal e ao K⁺'],
  ['Procainamida', 'TV estável · FA pré-excitada', '20–50 mg/min até máx. 17 mg/kg', 'Evitar com QT longo ou IC']]))}
${D('🫀 Choque, IC descompensada e crise hipertensiva', T(['Fármaco', 'Indicação', 'Dose', 'Notas'], [
  ['Noradrenalina', 'Choque (vasopressor de 1.ª linha)', '0,05–0,5 µg/kg/min', 'Preferida à dopamina no choque cardiogénico'],
  ['Dobutamina', 'Baixo débito', '2–20 µg/kg/min', 'Taquicardia e arritmias'],
  ['Levosimendan', 'Baixo débito, doente sob β-bloqueante', '0,05–0,2 µg/kg/min (sem bólus se hipotensão)', 'Hipotensão'],
  ['Furosemida IV', 'Congestão', '1–2,5 × a dose oral diária (20–40 mg se nunca tomou)', 'Avaliar natriurese às 2 h e débito às 6 h; ajustar'],
  ['Acetazolamida', 'Resistência aos diuréticos', '500 mg IV/dia (ADVOR)', 'Bloqueio sequencial do nefrónio'],
  ['Nitroglicerina IV', 'EAP com PAS &gt; 110 · SCA', '10–20 µg/min, até 200 µg/min', 'Contraindicada com iPDE-5, enfarte do VD e EA grave'],
  ['Labetalol', 'Emergência hipertensiva, eclâmpsia', '20 mg IV, repetir · 1–2 mg/min', 'Evitar na IC aguda e no broncospasmo'],
  ['Nicardipina / clevidipina', 'Emergência hipertensiva', 'Nicardipina 5–15 mg/h', 'Titulação fácil']]))}
${D('🩸 Antitrombóticos e trombólise', T(['Fármaco', 'Indicação', 'Dose', 'Notas'], [
  ['Aspirina', 'SCA', 'Carga 150–300 mg oral (ou 75–250 mg IV) → 75–100 mg/dia', ''],
  ['Ticagrelor', 'SCA', '180 mg → 90 mg 2×/dia', 'Dispneia; evitar com AVC hemorrágico prévio'],
  ['Prasugrel', 'SCA com ICP', '60 mg → 10 mg/dia (5 mg se ≥ 75 anos ou &lt; 60 kg)', 'Contraindicado com AVC/AIT prévio'],
  ['Clopidogrel', 'SCA (alto risco hemorrágico, fibrinólise, com anticoagulante oral)', '300–600 mg → 75 mg/dia', ''],
  ['Heparina não fracionada', 'ICP · TEP', 'ICP 70–100 U/kg · TEP 80 U/kg → 18 U/kg/h', 'Preferida se instabilidade ou possível trombólise'],
  ['Tenecteplase', 'STEMI sem ICP em tempo útil', '30–50 mg por peso (metade se ≥ 75 anos)', 'Nos primeiros 10 min após o diagnóstico'],
  ['Alteplase', 'TEP de alto risco · PCR por TEP', '100 mg em 2 h, ou 0,6 mg/kg em 15 min (máx. 50 mg)', 'Na PCR, manter a RCP 60–90 min'],
  ['Idarucizumab', 'Reverter dabigatrano', '5 g IV', 'Anti-Xa: andexanet alfa ou concentrado de complexo protrombínico']]))}
${D('☠️ Antídotos e situações especiais', T(['Situação', 'Fármaco e dose'], [
  ['Anafilaxia', '<b>Adrenalina 0,5 mg IM</b> (0,5 mL de 1 mg/mL), repetir aos 5 min'],
  ['β-bloqueante / BCC', 'Cálcio IV, glucagon 3–10 mg IV, insulina em dose alta com glicose, vasopressores, pacing; ECLS'],
  ['Antidepressivos tricíclicos (QRS largo)', 'Bicarbonato de sódio 1–2 mmol/kg'],
  ['Anestésicos locais', '<b>Emulsão lipídica 20% 1,5 mL/kg</b> e perfusão; RCP prolongada'],
  ['Digoxina', 'Fragmentos Fab antidigoxina'],
  ['Opioides', 'Naloxona 0,4–2 mg IV/IM/IN']]) + SRC('ERC 2025 – Situações especiais · ESC 2023 SCA · ESC 2019 TEP · ESC 2021/2023/2026 IC'))}`;

/* ---------------- 4. Combinações por doença ---------------- */
const combo = `
${D('💔 IC com FEVE reduzida (&lt; 50%, ESC 2026)', `
${P(1, 'Terapêutica fundacional: os 4 pilares, iniciados cedo e quase em simultâneo', T(['Classe', 'Início → alvo', 'Cuidados'], [
  ['<b>ARNI</b> (sacubitril/valsartan)<br><span class="small">ou IECA/ARA</span>', '24/26 → 97/103 mg 2×/dia', '36 h de intervalo após IECA (angioedema). Vigiar PA, creatinina, K⁺'],
  ['<b>β-bloqueante</b>', 'Bisoprolol 1,25 → 10 mg · carvedilol 3,125 → 25 mg 2×/dia · succinato de metoprolol 12,5–25 → 200 mg', 'Doente euvolémico; titular a cada 1–2 semanas'],
  ['<b>ARM</b>', 'Espironolactona 25 → 50 mg · eplerenona 25 → 50 mg', 'Evitar se K⁺ &gt; 5,0 ou TFG &lt; 30'],
  ['<b>iSGLT2</b>', 'Dapagliflozina 10 mg · empagliflozina 10 mg', 'Sem titulação; infeções genitais, cetoacidose euglicémica (suspender antes de cirurgia)']]))}
${P(2, 'Terapêutica adicional (subgrupos)', T(['Fármaco', 'Quando'], [
  ['Diurético de ansa', 'Congestão (melhora sintomas, não o prognóstico)'],
  ['Ivabradina', 'Ritmo sinusal com FC ≥ 70 bpm apesar de β-bloqueante na dose máxima tolerada'],
  ['Vericiguat', 'Descompensação recente apesar da terapêutica fundacional'],
  ['Ferro EV (carboximaltose ou derisomaltose)', 'Ferritina &lt; 100 µg/L, ou 100–299 com saturação da transferrina &lt; 20%'],
  ['Digoxina/digitoxina', 'FA com FC alta ou sintomas persistentes (recomendação reforçada na ESC 2026)'],
  ['Hidralazina + dinitrato', 'Intolerância a IECA/ARA/ARNI; doentes de ascendência africana']]))}
${P(3, 'Terapêutica de intervenção', '<ul><li><b>CDI</b>: FEVE ≤ 35% após ≥ 3 meses de tratamento (isquémica, classe I).</li><li><b>TRC</b>: QRS ≥ 150 ms com BRE e FEVE ≤ 35%.</li><li><b>TEER mitral</b> na IM secundária grave selecionada; suporte mecânico e transplante na IC avançada.</li></ul>')}
${SRC('ESC 2026 – Insuficiência cardíaca (fundacional, adicional e de intervenção)')}`, true)}

${D('🫁 IC com FEVE preservada (≥ 50%)', T(['Fármaco', 'Nota'], [
  ['<b>iSGLT2</b>', 'Classe I: reduzem morte CV e hospitalizações'],
  ['<b>ARM</b>', 'ESC 2026: classe I na IC crónica qualquer que seja a FEVE (a finerenona mostrou benefício no FINEARTS-HF)'],
  ['<b>Semaglutido ou tirzepatido</b>', 'Classe IIa com obesidade: melhoram sintomas, capacidade e peso'],
  ['Diuréticos', 'Para a congestão'],
  ['Comorbilidades', 'HTA, FA, apneia do sono, DRC, reabilitação']]) + SRC('ESC 2026 – Insuficiência cardíaca'))}

${D('🚨 IC descompensada', `
${P(1, 'Descongestionar', '<ul><li>Furosemida IV em dose 1–2,5 × a dose oral habitual.</li><li>Natriurese &lt; 50–70 mmol/L às 2 h ou débito &lt; 100–150 mL/h às 6 h → duplicar a dose; depois juntar acetazolamida ou tiazida.</li><li>Nitratos se PAS &gt; 110 mmHg; VNI no EAP.</li></ul>')}
${P(2, 'Hipoperfusão (frio e húmido)', '<ul><li>Noradrenalina + dobutamina ou levosimendan; suporte mecânico em centro especializado.</li></ul>', 'red')}
${P(3, 'Antes da alta', '<ul><li>Iniciar e titular rapidamente os 4 pilares (STRONG-HF: otimizar em ~2 semanas), consulta precoce em 1–2 semanas.</li></ul>')}
${SRC('ESC 2021 e atualização 2023 – IC · ESC 2026 – IC')}`)}

${D('🫀 Síndrome coronária aguda', `
${P(1, 'Fase aguda', T(['Classe', 'Escolha'], [
  ['Antiagregação', 'Aspirina + inibidor P2Y12: <b>prasugrel</b> (preferido nos que fazem ICP, ISAR-REACT 5) ou <b>ticagrelor</b>; <b>clopidogrel</b> se alto risco hemorrágico, fibrinólise ou anticoagulante oral'],
  ['Anticoagulação', 'HNF na ICP; enoxaparina como alternativa; fondaparinux na SCA sem supra com estratégia conservadora'],
  ['Lípidos', 'Estatina de alta intensidade logo à entrada (atorvastatina 40–80 mg ou rosuvastatina 20–40 mg)'],
  ['Reperfusão', 'STEMI: ICP primária se diagnóstico → fio ≤ 120 min; senão fibrinólise em ≤ 10 min e coronariografia em 2–24 h']]))}
${P(2, 'Prevenção secundária a longo prazo', T(['Classe', 'Regra'], [
  ['DAPT', '<b>12 meses</b> por defeito; alto risco hemorrágico: 1–3 meses e depois um só antiagregante'],
  ['FA + ICP', 'DOAC + clopidogrel; aspirina só até 1 semana (até 1 mês se alto risco trombótico); depois DOAC isolado aos 12 meses'],
  ['LDL', 'Alvo <b>&lt; 55 mg/dL e redução ≥ 50%</b>: estatina → + ezetimiba → + iPCSK9 (ou inclisiran)'],
  ['β-bloqueante', 'Recomendado com FEVE ≤ 40%. Com FEVE preservada o benefício é incerto (REDUCE-AMI e REBOOT neutros; BETAMI-DANBLOCK favorável na FEVE ≥ 40%)'],
  ['IECA/ARA', 'FEVE ≤ 40%, IC, diabetes, HTA ou DRC'],
  ['ARM', 'FEVE ≤ 40% com IC ou diabetes (eplerenona, EPHESUS)'],
  ['iSGLT2 / GLP-1', 'Diabetes, IC, DRC, obesidade'],
  ['Reabilitação', 'Programa estruturado para todos (ESC 2026, primeiras diretrizes dedicadas)']]))}
${SRC('ESC 2023 – SCA · 5.ª Definição Universal de EAM (2026) · ESC 2026 – Reabilitação cardíaca')}`)}

${D('🧱 Síndrome coronária crónica', T(['Objetivo', 'Combinação'], [
  ['Prevenir eventos', 'Aspirina 75–100 mg (ou clopidogrel 75 mg) · estatina ± ezetimiba · <b>colquicina 0,5 mg/dia</b> pode ser considerada (IIa) · iSGLT2/GLP-1 se diabetes'],
  ['Angina: 1.ª linha', '<b>β-bloqueante ou BCC</b> (ou ambos, com DHP)'],
  ['Angina: 2.ª linha', 'Nitrato de longa ação, ranolazina, ivabradina, trimetazidina, nicorandil'],
  ['Revascularização', 'Sintomas refratários ou anatomia de alto risco (tronco, multivaso com FEVE reduzida); decisão em Heart Team']]) + SRC('ESC 2024 – Síndromes coronárias crónicas'))}

${D('〰️ Fibrilhação auricular (AF-CARE)', `
${T(['Letra', 'Ação'], [
  ['<b>C</b> – comorbilidades', 'HTA, obesidade, apneia do sono, diabetes, álcool, atividade física'],
  ['<b>A</b> – evitar AVC', '<b>CHA₂DS₂-VA</b> ≥ 2: anticoagular (I); = 1: considerar (IIa). <b>DOAC</b> preferido; AVK só com prótese mecânica ou EM moderada-grave. A aspirina não substitui o anticoagulante'],
  ['<b>R</b> – reduzir sintomas', 'FC: β-bloqueante, diltiazem/verapamil (FEVE &gt; 40%), digoxina; alvo inicial &lt; 110 bpm. Ritmo: cardioversão, flecainida/propafenona (sem cardiopatia estrutural), amiodarona, dronedarona; <b>ablação</b> como 1.ª linha na FA paroxística sintomática selecionada'],
  ['<b>E</b> – avaliar e reavaliar', 'Eco, causas, reavaliação periódica do risco e dos sintomas']])}
<p class="small" style="margin:8px 0 4px"><b>Doses de DOAC na FA</b></p>
${T(['DOAC', 'Dose', 'Reduzir quando'], [
  ['Apixabano', '5 mg 2×/dia', '2,5 mg 2×/dia se 2 de: idade ≥ 80, peso ≤ 60 kg, creatinina ≥ 1,5 mg/dL'],
  ['Rivaroxabano', '20 mg/dia com refeição', '15 mg se ClCr 15–49 mL/min'],
  ['Edoxabano', '60 mg/dia', '30 mg se ClCr 15–50, peso ≤ 60 kg ou inibidores da gp-P'],
  ['Dabigatrano', '150 mg 2×/dia', '110 mg 2×/dia se ≥ 80 anos ou com verapamil']])}
${SRC('ESC 2024 – Fibrilhação auricular')}`)}

${D('🩺 Hipertensão arterial', `
${P(1, 'Alvo e início', '<ul><li>Alvo de PAS <b>120–129 mmHg</b> se tolerado; mais permissivo no idoso frágil.</li><li>Na maioria, começar com <b>associação dupla em comprimido único</b>: IECA ou ARA + BCC di-hidropiridínico ou diurético tiazídico/tiazide-like.</li></ul>')}
${P(2, 'Intensificar', '<ul><li>Tripla em comprimido único (A + C + D) em dose plena.</li></ul>')}
${P(3, 'HTA resistente', '<ul><li>Juntar <b>espironolactona</b> (ou eplerenona, amilorida, β-bloqueante, α-bloqueante). Desnervação renal em centros experientes.</li><li>Nunca associar IECA + ARA (nem com aliscireno).</li></ul>')}
${SRC('ESC 2024 – Hipertensão · AHA/ACC 2025 – Hipertensão (alvo &lt; 130/80, calculadora PREVENT)')}`)}

${D('🧪 Dislipidemia', `
${T(['Risco', 'Alvo LDL (ESC)', 'Alvo LDL (ACC/AHA 2026)'], [
  ['Muito alto (ASCVD)', '&lt; 55 mg/dL e redução ≥ 50%', '&lt; 55 mg/dL'],
  ['Alto', '&lt; 70 mg/dL e redução ≥ 50%', '&lt; 70 mg/dL (PREVENT ≥ 10%)'],
  ['Moderado', '&lt; 100 mg/dL', '&lt; 100 mg/dL (risco limítrofe ou intermédio)'],
  ['Baixo', '&lt; 116 mg/dL', '—']])}
${T(['Passo', 'Fármaco'], [
  ['1', 'Estatina de alta intensidade na dose máxima tolerada'],
  ['2', '+ <b>ezetimiba 10 mg</b> (a associação de início pode considerar-se quando o LDL está longe do alvo)'],
  ['3', '+ <b>iPCSK9</b> (evolocumab, alirocumab) ou inclisiran'],
  ['Intolerância a estatinas', '<b>Ácido bempedoico</b> (CLEAR Outcomes) ± ezetimiba'],
  ['Triglicéridos altos com risco alto', 'Icosapento de etilo 2 g 2×/dia'],
  ['Lp(a)', 'Medir pelo menos uma vez na vida adulta; valores altos intensificam o controlo dos outros fatores']])}
${SRC('ESC/EAS 2019 e atualização 2025 – Dislipidemias · ACC/AHA 2026 – Dislipidemia')}`)}

${D('🦵 TEV / TEP', T(['Situação', 'Regime'], [
  ['TEP de alto risco', 'HNF + <b>trombólise sistémica</b> (alteplase 100 mg em 2 h); se contraindicada: embolectomia cirúrgica ou por cateter'],
  ['TEV estável', '<b>Apixabano 10 mg 2×/dia 7 d → 5 mg 2×/dia</b> · rivaroxabano 15 mg 2×/dia 21 d → 20 mg/dia · edoxabano 60 mg ou dabigatrano 150 mg 2×/dia após ≥ 5 d de anticoagulante parentérico'],
  ['Duração', '3 meses se provocado por fator transitório major; prolongar se não provocado ou fator persistente (apixabano 2,5 mg 2×/dia ou rivaroxabano 10 mg/dia após 6 meses)'],
  ['Cancro ativo', 'HBPM ou apixabano, edoxabano, rivaroxabano (cautela nos tumores GI e urogenitais)'],
  ['Evitar DOAC', 'Síndrome antifosfolipídica triplo positiva, gravidez, prótese valvular mecânica']]) + SRC('ESC 2019 – TEP'))}

${D('🔥 Pericardite aguda e recorrente', T(['Fase', 'Esquema'], [
  ['1.ª linha', '<b>Aspirina 750–1000 mg 8/8 h</b> ou <b>ibuprofeno 600 mg 8/8 h</b> 1–2 semanas com redução progressiva + <b>colquicina 0,5 mg 2×/dia</b> (1×/dia se &lt; 70 kg) durante 3 meses · proteção gástrica'],
  ['Recorrência', 'AINE + colquicina durante 6 meses'],
  ['2.ª linha', 'Corticoide em dose baixa (aumenta recorrências se usado cedo)'],
  ['Corticodependente', 'Anti-IL-1: anacinra ou rilonacept'],
  ['Exercício', 'Suspender o exercício intenso até à remissão (sintomas, PCR, ECG e eco)']]) + SRC('ESC 2025 – Miocardite e pericardite'))}

${D('🧬 MCH obstrutiva', T(['Passo', 'Fármaco'], [
  ['1', 'β-bloqueante não vasodilatador'],
  ['2', 'Verapamil ou diltiazem (se β-bloqueante não tolerado ou ineficaz)'],
  ['3', 'Disopiramida ou <b>inibidor da miosina</b> (mavacamten, aficamten) com vigilância da FEVE'],
  ['4', 'Miectomia septal ou ablação septal com álcool'],
  ['Evitar', 'Vasodilatadores, nitratos, iPDE-5, digoxina, desidratação']]) + SRC('ESC 2023 – Miocardiopatias'))}

${D('🫁 Hipertensão arterial pulmonar', T(['Risco', 'Terapêutica'], [
  ['Respondedor ao teste de vasorreatividade', 'BCC em dose alta'],
  ['Risco baixo a intermédio', '<b>ARE + iPDE-5</b> de início (ex.: ambrisentano + tadalafil)'],
  ['Risco alto', 'Tripla com prostanoide EV/SC'],
  ['Resposta insuficiente', 'Juntar selexipag, trocar iPDE-5 por riociguat, ou acrescentar <b>sotatercept</b>']]) + SRC('ESC/ERS 2022 – Hipertensão pulmonar'))}

${D('⚙️ Próteses valvulares', T(['Situação', 'Anticoagulação'], [
  ['Prótese mecânica aórtica', 'AVK, INR alvo 2,5 (3,0 se fatores de risco)'],
  ['Prótese mecânica mitral', 'AVK, INR alvo 3,0'],
  ['Prótese biológica / TAVI', 'Aspirina ou nada; anticoagular só se houver outra indicação'],
  ['DOAC', '<b>Contraindicados</b> nas próteses mecânicas (RE-ALIGN, PROACT Xa)']]) + SRC('ESC/EACTS 2025 – Valvulopatias'))}`;

/* ---------------- 5. Situações especiais ---------------- */
const esp = `
${D('🏟️ PCR no desporto', '<ul><li>Presumir PCR em qualquer atleta que colapsa e não responde; o gasping e os movimentos tipo convulsão são frequentes.</li><li>DAE no recinto: 1.º choque em <b>&lt; 3–5 min</b>. Expor o tórax (cortar o equipamento) sem atrasar o choque; secar o tórax do nadador.</li><li>Commotio cordis: RCP e DAE imediatos.</li><li>Golpe de calor: <b>arrefecer primeiro, transportar depois</b> (imersão em água fria).</li><li>Hiponatremia de esforço grave: salino hipertónico.</li></ul>' + SRC('ERC 2025 · HRS 2024'), true)}
${D('❄️ Hipotermia', T(['Temperatura central', 'Conduta'], [
  ['&lt; 30 °C', 'Até 3 choques (depois adiar novos choques até &gt; 30 °C); <b>sem adrenalina</b> até ≥ 30 °C; reaquecer, idealmente com ECLS'],
  ['30–35 °C', 'Intervalos dos fármacos <b>duplicados</b> (adrenalina a cada 6–10 min)'],
  ['Geral', 'RCP prolongada: "ninguém está morto enquanto não estiver quente e morto"']]) + SRC('ERC 2025 – Situações especiais'))}
${D('🤰 Gravidez', '<ul><li>Desvio manual do útero para a esquerda; doses e energias habituais.</li><li>A partir das ~20 semanas, se não houver ROSC em <b>4 min</b>, <b>cesariana perimortem</b> com extração até aos 5 min.</li><li>Pensar em hemorragia, embolia de líquido amniótico, TEP, disseção, miocardiopatia periparto e toxicidade do magnésio.</li></ul>' + SRC('ERC 2025 – Situações especiais'))}
${D('🌊 Afogamento', '<ul><li>Começar com <b>5 ventilações</b> e depois 30:2; O₂ de alto débito.</li><li>Secar o tórax antes de aplicar as pás.</li></ul>' + SRC('ERC 2025 – Situações especiais'))}
${D('🩹 Trauma', '<ul><li>Tratar primeiro as causas reversíveis: hemorragia (compressão, torniquete, sangue), pneumotórax hipertensivo, tamponamento, hipoxia.</li><li>Toracotomia de reanimação no trauma penetrante selecionado.</li></ul>' + SRC('ERC 2025 – Situações especiais'))}
${D('🔪 Pós-cirurgia cardíaca e hemodinâmica', '<ul><li>FV presenciada: até 3 choques seguidos antes das compressões.</li><li>Pós-cirurgia: ressternotomia urgente se não houver ROSC (até 5 min); pacing pelos fios epicárdicos na assistolia ou bradicardia extrema.</li><li>Laboratório de hemodinâmica: compressão mecânica ou ECPR para manter a ICP.</li></ul>' + SRC('ERC 2025 – Situações especiais'))}`;

const TABS = [['pcr', '🫀 PCR', pcr], ['peri', '⚡ Peri-paragem', peri], ['drugs', '💉 Fármacos de urgência', drugs], ['combo', '💊 Combinações por doença', combo], ['esp', '⚠️ Situações especiais', esp]];
const LES = { pcr: ['sav_pcr', 'sav_rosc'], peri: ['sav_peri'] };
function view(app, sel, onBack, onTrain, onSeen) {
  sel = sel || 'pcr';
  const ls = (LES[sel] || []).map(id => LESSONS.list.find(l => l.id === id)).filter(Boolean);
  app.innerHTML = `<div class="row" style="margin-bottom:10px"><button class="ghost" id="bk">← Voltar</button><h2 style="margin:0">SAV e fármacos</h2></div>
  <p class="sub" style="margin:0 0 10px">Guia de consulta por fases, com as diretrizes ERC/AHA 2025 e ESC/ACC/AHA 2024–2026. Confirme sempre as doses no RCM e no protocolo local.</p>
  <div class="gtabs" role="tablist">${TABS.map(([id, l]) => `<button role="tab" aria-selected="${id === sel}" class="${id === sel ? 'on' : ''}" data-g="${id}">${l}</button>`).join('')}</div>
  ${ls.length ? `<div class="card" style="padding:10px 12px"><div class="small" style="font-weight:700;margin-bottom:6px">🎬 Lições animadas</div>${ls.map(l => `<button class="ghost" style="width:100%;margin:3px 0;text-align:left" data-ls="${l.id}">▶ ${l.title} · ${l.dur} s</button>`).join('')}<div id="glh"></div></div>` : ''}
  <div class="card guide">${TABS.find(t => t[0] === sel)[2]}</div>
  <button class="pri" id="trn" style="width:100%">🎯 Treinar: questões e casos de SAV e fármacos</button>`;
  app.querySelector('#bk').onclick = onBack;
  app.querySelector('#trn').onclick = onTrain;
  app.querySelectorAll('[data-ls]').forEach(b => b.onclick = () => { const l = LESSONS.list.find(x => x.id === b.dataset.ls); LESSONS.play(app.querySelector('#glh'), l, () => onSeen && onSeen(l.id)); });
  app.querySelectorAll('[data-g]').forEach(b => b.onclick = () => { view(app, b.dataset.g, onBack, onTrain, onSeen); window.scrollTo(0, 0); });
}
return { view };
})();
