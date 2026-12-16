# -*- coding: utf-8 -*-
"""v3.3 – Casos clínicos por fases (cada caso tem 3–4 passos encadeados)
e questões avulsas para os temas com menos questões (8, 9, 10, 12).
Campos extra das questões de caso: c (id do caso), s (passo), cs (título), st (texto do passo).
"""
M = "Manual de Cardiologia Desportiva (COI)"
IC25 = "Critérios Internacionais de ECG 2025 (IC25)"
HRS = "HRS 2024 – Arritmias no atleta"
ESC20 = "ESC 2020 – Cardiologia Desportiva"
AHA25 = "AHA/ACC 2025 – Desporto competitivo"
ESC23 = "ESC 2023 – Miocardiopatias"
ESC25 = "ESC 2025 – Miocardite e pericardite"
ZOR = "Zorzi et al. 2023 (SIC Sport)"
MAS = "EAPC/ACC 2026 – Atletas Masters"
ESC22 = "ESC 2022 – Arritmias ventriculares/MSC"

CASES = []
def CASE(cid, t, title, steps):
    CASES.append((cid, t, title, steps))
def S(stem, q, ok, wr, e, ref, img=None, lvl=2):
    assert len(wr) == 3
    return dict(st=stem, q=q, o=[ok] + wr, e=e, ref=ref, img=img, lvl=lvl)

CASE('c1', 6, 'Futebolista com T negativas laterais', [
 S('Futebolista de 19 anos, assintomático, faz o rastreio pré-época. Sem antecedentes familiares conhecidos. ECG abaixo (T negativas em DI, aVL, V5 e V6).',
   'Como se classifica este ECG pelo IC25?', 'Vermelho – avaliação adicional', ['Verde – adaptação ao treino', 'Amarelo – só repetir o ECG daqui a 1 ano', 'Ininterpretável'],
   'A TWI lateral é vermelha em qualquer idade ou etnia: associa-se a miocardiopatias.', IC25, 'ecg:twilat', 1),
 S('O ecocardiograma mostra septo de 12 mm, cavidade de 52 mm e função normal.',
   'Qual é o passo seguinte?', 'RMC com realce tardio, mesmo com eco normal', ['Alta e regresso sem seguimento', 'Teste genético antes de qualquer imagem', 'Coronariografia invasiva'],
   'O eco pode falhar a hipertrofia apical e a fibrose. A RMC é recomendada perante TWI lateral.', IC25),
 S('A RMC mostra hipertrofia apical de 16 mm com pequenas áreas de LGE no ápex.',
   'Qual é o diagnóstico mais provável?', 'Miocardiopatia hipertrófica apical', ['Coração de atleta', 'Miocardite aguda', 'Não compactação do VE fisiológica'],
   'A forma apical explica as T negativas laterais. O eco transtorácico falha-a com frequência.', ESC23),
 S('Sem síncope, sem TVNS no Holter, prova de esforço normal e HCM Risk-SCD baixo. O atleta quer continuar a jogar.',
   'Qual é a abordagem atual sobre o desporto competitivo?', 'Pode ser considerado por decisão partilhada, com plano de emergência e DAE acessível', ['Desqualificação automática e definitiva', 'Liberdade total sem seguimento', 'CDI profilático como condição para jogar'],
   'A ESC 2020, a AHA/ACC 2025 e o HRS 2024 admitem a participação na MCH de baixo risco após avaliação especializada. O seguimento deve ser anual.', HRS),
])
CASE('c2', 9, 'Maratonista veterano com desconforto torácico', [
 S('Homem de 54 anos, ex-fumador, com LDL de 170 mg/dL, quer correr a primeira maratona. Refere aperto torácico nas subidas.',
   'Qual é a primeira prioridade?', 'Avaliar sintomas e risco CV e fazer prova de esforço (ou imagem funcional/angio-TC) antes de mais treino intenso', ['Autorizar a maratona sem exames', 'Só ECG de repouso', 'Proibir definitivamente a corrida'],
   'Sintomas de esforço num atleta masters impõem excluir doença coronária. A estratégia depende da probabilidade pré-teste.', MAS),
 S('A prova de esforço máxima mostra depressão horizontal do ST de 2 mm a 160 bpm, reprodutível com os sintomas.',
   'Como se interpreta?', 'Prova positiva para isquemia: avaliar a anatomia coronária', ['Variante normal do atleta', 'Artefacto pelas voltagens altas', 'Pré-excitação'],
   'A depressão horizontal ou descendente ≥ 1 mm com sintomas é altamente sugestiva.', M + ' cap. 15'),
 S('A angio-TC mostra estenose grave da DA proximal. Faz ICP com stent.',
   'Qual é a melhor forma de regressar ao exercício?', 'Reabilitação cardíaca estruturada e reavaliação antes do esforço intenso', ['Correr a maratona na semana seguinte', 'Repouso absoluto durante 1 ano', 'Só exercício isométrico'],
   'Após revascularização completa, sem isquemia residual, com FEVE preservada e sem arritmias, pode-se regressar ao desporto de forma individualizada.', MAS),
 S('Recupera bem e regressa à corrida ligeira. LDL atual de 120 mg/dL.',
   'Que estratégia lipídica é adequada?', 'Estatina de alta intensidade com objetivo de LDL muito baixo', ['Suspender a estatina porque faz desporto', 'Apenas dieta', 'Estatina só se houver novo evento'],
   'O exercício não substitui a terapêutica hipolipemiante em prevenção secundária.', MAS, None, 1),
])
CASE('c3', 5, 'Ciclista com extrassístoles de BRD e eixo superior', [
 S('Ciclista de 28 anos com palpitações. ECG de 12 derivações com EV frequentes. Painel abaixo.',
   'Qual é a origem provável da EV?', 'Parede lateral do VE', ['Trato de saída do VD', 'Fascículo posterior', 'Trato de saída do VE'],
   'Positiva em V1 e aVR e negativa em aVF: é a morfologia mais preocupante segundo Zorzi 2023.', ZOR, 'pvc:lvlat', 3),
 S('Análises, eco e Holter: eco normal, 4000 EV/24 h com pares, que aumentam no esforço.',
   'Qual é o exame seguinte mais útil?', 'RMC com realce tardio', ['Tilt test', 'Teste genético isolado', 'Nenhum: o eco é normal'],
   'EV de alto risco com eco normal: a RMC deteta cicatriz não isquémica (NILVS) que o eco não vê.', ZOR),
 S('A RMC mostra o padrão abaixo.',
   'Qual é a interpretação?', 'Cicatriz não isquémica subepicárdica lateral (NILVS)', ['Enfarte subendocárdico', 'RMC normal', 'Hipertrofia septal'],
   'Pode corresponder a miocardite prévia ou a miocardiopatia não dilatada do VE (ESC 2023). A genética pode ser considerada (DSP, FLNC).', ESC23, 'ill:nilvs'),
 S('O atleta quer saber se pode continuar a competir.',
   'Qual é a atitude mais adequada?', 'Suspender o esforço intenso enquanto se estratifica o risco e decidir depois, de forma partilhada e individualizada', ['Competir sem restrições', 'CDI só para poder competir', 'Proibição definitiva de qualquer exercício'],
   'A NILVS associa-se a arritmias malignas. O regresso depende da extensão da cicatriz, das arritmias no esforço e da genética. O HRS 2024 considera dano implantar CDI apenas para permitir o desporto.', HRS, None, 3),
])
CASE('c4', 8, 'Futebolista após síndrome gripal', [
 S('Futebolista de 21 anos com febre e mialgias há 4 dias. Hoje tem dor torácica e palpitações. Troponina elevada.',
   'Qual é a hipótese principal?', 'Miocardite (síndrome miopericárdica inflamatória)', ['Coração de atleta', 'Commotio cordis', 'Síndrome de Brugada'],
   'Contexto viral, dor torácica e troponina elevada. A coronariografia ou angio-TC exclui SCA quando a probabilidade o justifica.', ESC25, None, 1),
 S('A RMC mostra edema e LGE subepicárdico inferolateral. FEVE de 52%.',
   'O que fazer em relação ao desporto?', 'Suspender o desporto competitivo e o exercício intenso', ['Continuar a jogar com AINE', 'Treinar só em altitude', 'Jogar no fim de semana se não tiver febre'],
   'O exercício intenso na fase aguda aumenta o risco de arritmias e de agravamento.', ESC25),
 S('Três meses depois: assintomático, troponina normal, FEVE de 60%, sem arritmias no Holter nem na prova de esforço. A RMC mostra resolução do edema com LGE residual pequeno.',
   'Qual é a decisão mais adequada?', 'Regresso gradual por decisão partilhada, com seguimento', ['Proibição definitiva por LGE residual', 'Regresso imediato a jogos sem progressão', 'Biópsia antes de decidir'],
   'A ESC 2020 indicava 3–6 meses. A ESC 2025 individualiza com base na RMC e nos testes funcionais. O LGE residual exige decisão partilhada e vigilância.', ESC25),
])
CASE('c5', 7, 'Nadadora com síncope na piscina', [
 S('Nadadora de 16 anos com síncope durante uma prova de 200 m. ECG em repouso abaixo (FC 60 bpm).',
   'Qual é o achado principal?', 'QT longo', ['QT curto', 'Repolarização precoce', 'Brugada tipo 1'],
   'O QTc está > 500 ms. Síncope durante a natação sugere LQT1 (KCNQ1).', IC25, 'ecg:lqt', 1),
 S('O teste genético identifica uma variante patogénica em KCNQ1.',
   'Qual é o tratamento de 1.ª linha?', 'Nadolol (ou propranolol)', ['Sotalol', 'Metoprolol tartarato', 'Flecainida'],
   'Os beta-bloqueantes não seletivos são os mais eficazes. Evitar fármacos que prolongam o QT e corrigir eletrólitos.', HRS, None, 1),
 S('Com nadolol, assintomática há 6 meses e QTc de 470 ms, pergunta se pode voltar a nadar.',
   'Segundo o HRS 2024, a natação é:', 'Razoável com precauções (plano de emergência, nadador-salvador/DAE, terapêutica cumprida)', ['Absolutamente proibida', 'Permitida só sem tratamento', 'Permitida só se tiver CDI'],
   'É uma mudança face às recomendações antigas. Se o beta-bloqueante limitar o desempenho, a simpatectomia esquerda (LCSD) é alternativa.', HRS),
])
CASE('c6', 10, 'Basquetebolista muito alto', [
 S('Basquetebolista de 18 anos, 2,02 m, envergadura de 2,10 m, miopia marcada. O eco mostra o achado abaixo.',
   'Como interpretar a raiz da aorta?', 'Dilatação patológica – investigar aortopatia', ['Normal para atletas altos', 'Adaptação ao treino de força', 'Artefacto de medição'],
   'Nos atletas, a raiz raramente ultrapassa 40 mm nos homens.', M + ' cap. 22', 'ill:aorta', 1),
 S('O oftalmologista encontra ectopia lentis.',
   'Que teste genético é mais relevante?', 'FBN1 (síndrome de Marfan)', ['MYH7', 'SCN5A', 'PKP2'],
   'Dilatação da raiz e ectopia lentis bastam para o diagnóstico de Marfan pelos critérios de Ghent.', M + ' cap. 22', None, 1),
 S('Diagnóstico de Marfan com raiz de 46 mm.',
   'Que conselho desportivo é mais adequado?', 'Evitar desportos de contacto/colisão e esforço isométrico intenso; manter exercício aeróbio moderado com vigilância', ['Continuar no basquetebol de alta competição sem restrições', 'Repouso absoluto', 'Apenas halterofilia'],
   'Fazer seguimento seriado da aorta, tratar (beta-bloqueante/ARA) e referenciar para cirurgia conforme os limiares.', AHA25),
])
CASE('c7', 12, 'Colapso em pleno jogo', [
 S('Aos 70 minutos, um médio de 24 anos cai sem trauma. Não responde e tem respiração ruidosa e irregular, com movimentos tónicos dos braços.',
   'Qual é a interpretação?', 'Paragem cardíaca até prova em contrário', ['Crise epilética: esperar que passe', 'Lipotimia: elevar as pernas', 'Concussão: imobilizar e aguardar'],
   'O gasping e os movimentos tipo convulsão são frequentes na PCR. O HRS 2024 pede que se presuma PCR.', HRS, None, 1),
 S('O médico da equipa inicia compressões. O DAE chega em 2 minutos.',
   'Onde se colocam as pás?', 'Infraclavicular direita e ápex (axilar média esquerda)', ['Ambas sobre o esterno', 'Ambas no abdómen', 'Pescoço e ombro'],
   'A posição anteroposterior é alternativa. Não atrasar o choque.', M + ' cap. 45', 'ill:aed', 1),
 S('Após 1 choque, recupera a circulação. No hospital, coronárias e eco normais.',
   'Qual é a investigação seguinte?', 'RMC, prova de esforço/teste com fármacos, genética e avaliação familiar', ['Alta sem mais exames', 'Regresso ao jogo na semana seguinte', 'Só Holter de 24 h'],
   'Procurar miocardiopatia, miocardite, canalopatia ou anomalia coronária. Sem causa reversível, há indicação de CDI em prevenção secundária.', HRS),
])
CASE('c8', 7, 'Adolescente com síncope no esforço e ECG normal', [
 S('Rapaz de 15 anos, futebolista, desmaiou duas vezes: uma a correr e outra numa discussão. ECG de repouso normal. Faz prova de esforço.',
   'Que achado mostra o traçado de esforço?', 'Taquicardia ventricular bidirecional', ['Taquicardia sinusal', 'Flutter auricular', 'Ritmo idioventricular lento'],
   'O eixo alterna 180° batimento a batimento: é a assinatura da TVPC.', ZOR, 'ecg:bidir', 2),
 S('Diagnóstico clínico de TVPC.',
   'Que exame tem alto rendimento?', 'Teste genético (RYR2; rendimento > 70%)', ['Tilt test', 'Ecocardiograma de esforço', 'Coronariografia'],
   'Seguir com rastreio em cascata nos familiares.', ZOR, None, 1),
 S('Variante RYR2 confirmada.',
   'Qual é o tratamento inicial?', 'Nadolol, associando flecainida se persistirem arritmias', ['Verapamil isolado', 'Amiodarona', 'CDI isolado sem fármacos'],
   'O CDI isolado pode desencadear tempestades por choques dolorosos. A LCSD é uma opção. O regresso exige prova de esforço normalizada com o tratamento (HRS 2024).', HRS),
])
CASE('c9', 7, 'Nadador com pré-excitação', [
 S('Nadador de 17 anos, assintomático, com o ECG abaixo no rastreio.',
   'Qual é o achado?', 'Pré-excitação ventricular (padrão WPW)', ['BCRE', 'QT longo', 'BAV de 1.º grau'],
   'PR curto, onda delta e QRS largo.', IC25, 'ecg:wpw', 1),
 S('Eco normal. O treinador pergunta se o atleta deve parar enquanto é avaliado.',
   'O que diz o HRS 2024?', 'Pode manter a prática desportiva durante a avaliação', ['Deve parar todo o desporto', 'Só pode treinar, sem competir', 'Deve tomar verapamil'],
   'Recomendação classe 1 para o WPW assintomático.', HRS),
 S('Por ter menos de 18 anos e padrão persistente, faz estudo eletrofisiológico: SPERRI de 220 ms, via anterosseptal.',
   'Qual é a conduta?', 'Ablação, de preferência com crioenergia', ['Vigilância só', 'Radiofrequência de alta potência sem precauções', 'Proibição do desporto'],
   'SPERRI ≤ 250 ms é marcador de alto risco. Nas vias septais, a crioablação reduz o risco de bloqueio AV. Seguimento de ≥ 1 ano: recorrência ~8%.', HRS, None, 3),
])
CASE('c10', 11, 'Ciclista veterano com palpitações', [
 S('Ciclista amador de 56 anos, 15 anos de treino intenso, com palpitações irregulares. ECG abaixo.',
   'Qual é o ritmo?', 'Fibrilhação auricular', ['Taquicardia sinusal', 'Flutter 2:1', 'Arritmia sinusal'],
   'Ritmo irregularmente irregular, sem ondas P.', IC25, 'ecg:af', 1),
 S('Tem HTA e 56 anos. Eco com AE dilatada e função normal.',
   'Qual é o CHA₂DS₂-VA?', '1 (hipertensão)', ['0', '2', '3'],
   'Na ESC 2024 o sexo saiu do score. A idade só pontua a partir dos 65 anos. Com 1 ponto, a anticoagulação deve ser considerada.', 'ESC 2024 – FA', None, 2),
 S('Sintomático, quer manter o ciclismo e não tolera beta-bloqueante.',
   'Qual é a estratégia de ritmo recomendada pelo HRS 2024?', 'Ablação por cateter (isolamento das veias pulmonares) como 1.ª linha', ['Digoxina', 'Amiodarona crónica', 'Parar o ciclismo para sempre'],
   'A ablação é classe 1 no atleta sintomático. Fazer ablação só para evitar a anticoagulação é classe 3.', HRS),
])
CASE('c11', 9, 'Síncope de esforço num jovem futebolista', [
 S('Futebolista de 17 anos com síncope no fim de um sprint. ECG e prova de esforço normais. O eco sugere uma origem anómala; segue-se a angio-TC abaixo.',
   'Qual é a anomalia?', 'Coronária esquerda do seio direito com trajeto interarterial', ['Ponte miocárdica', 'Fístula coronária', 'Coronária direita da artéria pulmonar'],
   'É a anomalia de maior risco, mesmo com prova de esforço normal.', M + ' cap. 25', 'ill:acaoc', 2),
 S('Confirma-se trajeto intramural com óstio em fenda.',
   'Qual é o tratamento?', 'Cirurgia (unroofing/reimplantação)', ['Beta-bloqueante e regresso', 'Stent profilático', 'Só vigilância'],
   'Na anomalia da coronária esquerda com trajeto interarterial, sobretudo sintomática, recomenda-se cirurgia.', AHA25),
 S('Três meses após cirurgia, sem sintomas e prova de esforço máxima sem isquemia.',
   'Pode regressar ao futebol?', 'Sim, regresso por decisão partilhada após cirurgia com sucesso', ['Nunca', 'Só após 5 anos', 'Só com CDI'],
   'Após correção cirúrgica sem isquemia, o regresso é possível, tipicamente a partir de 3 meses.', AHA25),
])
CASE('c12', 4, 'Remadora com T negativas anteriores', [
 S('Remadora de 24 anos, assintomática. O ECG mostra T negativas em V1–V3, sem elevação de J/ST. Restante ECG normal.',
   'Como se classifica pelo IC25?', 'Amarelo – pode requerer avaliação', ['Verde – padrão juvenil', 'Vermelho – desqualificação', 'Brugada tipo 2'],
   'Novidade do IC25: em atletas femininas com ≥ 16 anos, a TWI V1–V3 é amarela.', IC25, 'ecg:twifem', 2),
 S('O ECG mostra também baixa voltagem nas derivações dos membros.',
   'Qual é a conduta?', 'Avaliação adicional (eco ± RMC), porque há dois achados amarelos', ['Ignorar, porque cada achado isolado é benigno', 'Proibir o desporto', 'Repetir o ECG daqui a 5 anos'],
   'Dois ou mais achados amarelos levam a avaliação. TWI anterior com baixa voltagem pode sugerir cardiomiopatia arritmogénica.', IC25),
 S('Eco, RMC, Holter e prova de esforço normais.',
   'O que fazer?', 'Liberar para o desporto com seguimento clínico/ECG periódico', ['CDI profilático', 'Teste genético obrigatório', 'Proibição definitiva'],
   'Com avaliação normal, o seguimento permite detetar uma eventual evolução fenotípica.', IC25, None, 1),
])

# ---------- questões avulsas para reforçar temas com menos questões ----------
B = []
def Q(t, ref, q, ok, wr, e, lvl=2):
    assert len(wr) == 3; B.append(dict(t=t, ref=ref, q=q, o=[ok] + wr, e=e, lvl=lvl))
Q(8, ESC25, "No ECG da pericardite aguda, que achado é típico na fase inicial?",
  "Elevação do ST côncava e difusa com depressão do PR", ["Elevação do ST convexa num território coronário com imagem em espelho", "Ondas Q patológicas", "Onda épsilon"],
  "A depressão do PR (e a elevação do PR em aVR) ajuda a distinguir a pericardite do enfarte com elevação do ST.", 1)
Q(8, ESC25, "Num atleta com pericardite recorrente dependente de corticoides, que classe de fármacos é uma opção?",
  "Anti-IL-1 (anacinra, rilonacept)", ["Anticoagulantes", "Beta-bloqueantes", "Estatinas"],
  "O bloqueio da IL-1 reduz as recorrências na pericardite autoinflamatória.", 2)
Q(8, ESC25, "Qual é o papel da colchicina na pericardite aguda?",
  "Reduz a taxa de recorrências quando associada ao AINE/aspirina", ["É inútil", "Substitui o AINE em monoterapia na fase aguda", "Só se usa na miocardite"],
  "Usa-se habitualmente durante cerca de 3 meses no primeiro episódio.", 1)
Q(8, ESC25, "Num atleta com miocardite e FEVE reduzida ou arritmias ventriculares, o regresso ao desporto:",
  "Exige recuperação documentada e decisão especializada; muitas vezes é prolongado", ["É imediato após a alta", "Não depende dos exames", "É permitido se tomar beta-bloqueante"],
  "Disfunção do VE, arritmias e LGE extenso são marcadores de pior prognóstico.", 2)
Q(8, M + " cap. 32", "A miocardite de células gigantes caracteriza-se por:",
  "Evolução fulminante com arritmias ventriculares e BAV, exigindo biópsia e imunossupressão", ["Curso sempre benigno", "Ausência de arritmias", "Diagnóstico só pelo ECG"],
  "A suspeita deve levar a biópsia precoce, porque o tratamento imunossupressor muda o prognóstico.", 3)
Q(9, MAS, "O score de cálcio coronário zero num atleta masters de risco intermédio:",
  "Associa-se a muito baixo risco de eventos a curto/médio prazo", ["Exclui totalmente placas não calcificadas", "Indica obrigatoriamente coronariografia", "Não tem valor"],
  "Não exclui placa não calcificada, sobretudo em fumadores ou com sintomas.", 2)
Q(9, M + " cap. 34", "Que achado obriga a suspender o exercício e investigar num atleta masters?",
  "Dor torácica, dispneia desproporcionada ou síncope de esforço", ["Cansaço após treino longo", "FC máxima menor que aos 20 anos", "Bradicardia de repouso"],
  "Nos atletas masters, os sintomas de esforço devem fazer pensar em doença coronária até prova em contrário.", 1)
Q(9, AHA25, "Num atleta com ponte miocárdica sem sintomas nem isquemia:",
  "Não há restrição desportiva", ["Cirurgia obrigatória", "Desqualificação", "Stent"],
  "Só as pontes longas e profundas, sintomáticas ou com isquemia, exigem avaliação e eventual tratamento.", 2)
Q(9, M + " cap. 34", "A doença de Kawasaki com aneurismas coronários em atletas jovens exige:",
  "Avaliação da isquemia e da anatomia; decisão consoante o risco", ["Nenhuma avaliação", "Proibição de qualquer exercício", "Só ECG anual"],
  "Os aneurismas grandes podem ter trombose e estenose. A estratificação orienta a prescrição do exercício.", 3)
Q(10, "ESC/EACTS 2025 – Valvulopatias", "Num atleta com estenose aórtica grave assintomática, para que serve a prova de esforço?",
  "Revelar sintomas, queda da PA ou arritmias que indiquem intervenção", ["Treinar o VE", "Medir o gradiente com rigor", "Nenhuma: está contraindicada em todos"],
  "Uma prova positiva leva a intervenção. Mesmo com prova normal, a ESC/EACTS 2025 admite intervenção precoce (IIa) na EA grave de alto gradiente se o risco for baixo. Na EA grave sintomática a prova está contraindicada.", 2)
Q(10, M + " cap. 24", "Nos doentes com circulação de Fontan, a recomendação atual sobre exercício é:",
  "Exercício regular de intensidade baixa a moderada, individualizado", ["Repouso absoluto", "Desporto de alta intensidade competitivo", "Só exercício isométrico"],
  "O exercício melhora a capacidade funcional e a qualidade de vida.", 2)
Q(10, M + " cap. 22", "Na síndrome de Ehlers-Danlos vascular (COL3A1), o conselho desportivo é:",
  "Evitar desportos de contacto e esforço intenso pelo risco de rotura arterial", ["Desporto livre", "Treino de força máximo", "Só mergulho"],
  "As artérias rompem mesmo sem dilatação prévia.", 2)
Q(10, M + " cap. 23", "Num atleta com insuficiência mitral primária ligeira e VE normal:",
  "Não há restrição desportiva", ["Cirurgia imediata", "Proibição de desporto", "Anticoagulação"],
  "Vigiar a evolução. Na IM grave a decisão depende das dimensões e da função do VE e da PA pulmonar.", 1)
Q(12, HRS, "Num atleta com DAE pessoal, que elemento o HRS 2024 considera essencial?",
  "Um plano de emergência individualizado antes do regresso", ["Que o DAE fique sempre no hotel", "Dispensar o plano da instalação", "Que só o médico o use"],
  "Os colegas e a equipa técnica devem saber onde está o DAE e como usá-lo.", 1)
Q(12, M + " cap. 45", "Qual destas medidas é central no plano de emergência de um evento de massas (ex.: maratona)?",
  "DAE distribuídos ao longo do percurso e equipas móveis com tempo de resposta curto", ["Um único DAE na meta", "Ambulância só no início da prova", "Proibir participantes acima dos 50 anos"],
  "A sobrevivência depende do tempo até ao primeiro choque.", 2)
Q(12, M + " cap. 33", "Na anafilaxia induzida pelo exercício, o tratamento imediato é:",
  "Adrenalina intramuscular", ["Anti-histamínico oral isolado", "Corticoide inalado", "Beta-bloqueante"],
  "Pode depender de alimentos ingeridos antes do exercício. Os atletas devem ter autoinjetor.", 1)
Q(12, M + " cap. 45", "Durante a RCP num campo de futebol, quantas vezes se deve trocar a pessoa que faz compressões?",
  "Cerca de 2 em 2 minutos, para manter a qualidade", ["Nunca", "De 30 em 30 segundos", "Só quando chegar a ambulância"],
  "A fadiga reduz rapidamente a profundidade das compressões. As trocas devem ser rápidas, aproveitando a análise do DAE.", 1)

def build():
    out = []
    for cid, t, title, steps in CASES:
        for i, s in enumerate(steps):
            d = dict(t=t, ref=s['ref'], q=s['q'], o=s['o'], e=s['e'], lvl=s['lvl'], img=s['img'], c=cid, s=i, cs=title, st=s['st'])
            out.append(d)
    return out + B
if __name__ == '__main__':
    print(len(CASES), len(build()))
