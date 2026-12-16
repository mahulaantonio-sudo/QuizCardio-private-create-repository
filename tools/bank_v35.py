# -*- coding: utf-8 -*-
"""v3.5 – Consenso EAPC/AEPC 2026 (atletas pediátricos), ERC 2025 (ressuscitação),
7 casos clínicos por fases e ECG de 12 derivações (e12:*).
IMPORTANTE: este banco é acrescentado no FIM da lista (build.py) para não mudar os ids
das questões anteriores, que são a chave do progresso guardado (localStorage cardiosport-v3).
"""
M = "Manual de Cardiologia Desportiva (COI)"
IC25 = "Critérios Internacionais de ECG 2025 (IC25)"
HRS = "HRS 2024 – Arritmias no atleta"
ESC20 = "ESC 2020 – Cardiologia Desportiva"
ESC22 = "ESC 2022 – Arritmias ventriculares/MSC"
ESC25 = "ESC 2025 – Miocardite e pericardite"
MAS = "EAPC/ACC 2026 – Atletas Masters"
VAL = "ESC/EACTS 2025 – Valvulopatias"
PED = "EAPC/AEPC 2026 – Atletas pediátricos (Pieles, Cavarretta et al.)"
ERC = "ERC 2025 – Ressuscitação"

CASES = []
def CASE(cid, t, title, steps):
    CASES.append((cid, t, title, steps))
def S(stem, q, ok, wr, e, ref, img=None, lvl=2):
    assert len(wr) == 3
    return dict(st=stem, q=q, o=[ok] + wr, e=e, ref=ref, img=img, lvl=lvl)

CASE('c13', 3, 'Ginasta de 13 anos no rastreio', [
 S('Ginasta de 13 anos, assintomática, treina mais de 15 horas por semana. Sem antecedentes familiares conhecidos. Vem fazer o rastreio cardiovascular.',
   'Segundo o consenso EAPC/AEPC 2026, que rastreio está indicado?', 'História pessoal e familiar, exame objetivo e ECG de 12 derivações, repetidos de 2 em 2 anos até aos 16',
   ['Só questionário, sem ECG até aos 18 anos', 'Eco e prova de esforço anuais em todos os atletas', 'RMC de base aos 12 anos'],
   'O consenso recomenda começar o rastreio até aos 12 anos com história, exame e ECG de 12 derivações, repetindo de 2 em 2 anos até aos 16.', PED, None, 1),
 S('O ECG de 12 derivações está abaixo (T negativas em V1–V3).',
   'Como se interpreta?', 'Padrão juvenil normal em atleta com menos de 16 anos',
   ['Vermelho: excluir CAVD com RMC', 'Amarelo: repetir o ECG dentro de 1 mês', 'Brugada tipo 1'],
   'A TWI em V1–V3 é normal abaixo dos 16 anos e a TWI em V1–V4 é normal abaixo dos 12 anos.', PED, 'e12:juv', 1),
 S('No mesmo traçado aparece uma única extrassístole ventricular.',
   'O que recomenda o consenso pediátrico?', 'Investigar a causa (eco, prova de esforço e Holter de 24 h), mesmo sendo uma única EV',
   ['Ignorar: uma EV isolada nunca tem importância', 'Suspender o desporto até aos 16 anos', 'Iniciar amiodarona'],
   'Nas crianças, qualquer número de EV no ECG de repouso deve levar a investigação. Nos adultos, o IC25 classifica uma EV isolada com eixo inferior como amarela.', PED),
 S('Eco normal. As EV são monomórficas, com morfologia de BCRE, eixo inferior e QRS < 130 ms, e desaparecem no esforço.',
   'Qual é a conduta?', 'Padrão de baixo risco: manter o desporto com seguimento',
   ['CDI antes de voltar a competir', 'Ablação obrigatória', 'Proibição definitiva'],
   'Baixo risco: BCRE ou eixo inferior, QRS < 130 ms, supressão no esforço, isoladas e monomórficas. O contrário, a síncope de esforço e a história familiar indicam alto risco.', PED, None, 2),
])
CASE('c14', 12, 'Colapso no treino de futebol (ERC 2025)', [
 S('Futebolista de 17 anos cai no relvado sem traumatismo. Não responde. Respira de forma ofegante, quase normal.',
   'Qual é o primeiro passo?', 'Assumir PCR: ligar 112, pedir o DAE e iniciar compressões',
   ['Esperar 2 minutos para ver se recupera', 'Posição lateral de segurança, porque respira', 'Procurar o pulso radial durante 1 minuto'],
   'O ERC 2025 lembra que, no início da PCR, os atletas podem respirar de forma quase normal ou ofegante. Liga-se 112 para qualquer pessoa que não responde.', ERC, None, 1),
 S('O DAE chega e analisa o ritmo abaixo.',
   'O que se segue?', 'Choque recomendado (FV) e retomar logo as compressões',
   ['Ritmo não desfibrilhável: só compressões', 'Assistolia: parar a RCP', 'Procurar pulso durante 30 s antes do choque'],
   'Na FV, o choque precoce é o que mais aumenta a sobrevivência. Após o choque retomam-se as compressões sem pausa para avaliar o pulso.', ERC, 'ecg:vf', 1),
 S('A FV persiste após três choques. A equipa de suporte avançado chega e obtém acesso venoso.',
   'Quando se dá a primeira adrenalina num ritmo desfibrilhável?', 'Após o 3.º choque',
   ['Antes do 1.º choque', 'Só após 20 minutos de RCP', 'Nunca nos ritmos desfibrilháveis'],
   'O ERC 2025 mantém a adrenalina precoce nos ritmos não desfibrilháveis e após o 3.º choque nos desfibrilháveis.', ERC),
 S('Há recuperação da circulação espontânea, mas o atleta continua em coma na UCI.',
   'Que controlo de temperatura recomenda o ERC 2025?', 'Prevenir a febre (≤ 37,5 °C) durante 36–72 h',
   ['Hipotermia a 32 °C durante 7 dias', 'Nenhum controlo da temperatura', 'Aquecimento ativo até 39 °C'],
   'Também se recomenda PA sistólica > 100 mmHg ou PAM 60–65 mmHg e prognóstico neurológico multimodal a partir das 72 h.', ERC),
 S('Acorda sem défices. Coronárias normais e eco normal.',
   'Qual é o passo seguinte na investigação?', 'RMC, prova de esforço, testes de provocação conforme a suspeita, estudo genético orientado e avaliação dos familiares',
   ['Alta sem mais exames, porque o eco é normal', 'Só repetir o ECG daqui a 1 ano', 'Tilt test como único exame'],
   'Na PCR sem causa aparente procuram-se miocardiopatias ocultas e canalopatias. Os familiares de 1.º grau devem ser avaliados.', HRS, None, 3),
])
CASE('c15', 8, 'Triatleta com dor pleurítica', [
 S('Triatleta de 26 anos com dor torácica que agrava na inspiração e alivia sentado, uma semana após uma infeção respiratória. ECG abaixo.',
   'Qual é o diagnóstico mais provável?', 'Pericardite aguda',
   ['Enfarte inferior com elevação do ST', 'Repolarização precoce benigna', 'Síndrome de Brugada'],
   'Elevação do ST côncava e difusa, depressão do PR e elevação do PR com depressão do ST em aVR.', ESC25, 'e12:peri', 1),
 S('O eco mostra o derrame abaixo. A PA está normal e não há sinais de compromisso hemodinâmico.',
   'Que achado indicaria pericardiocentese urgente?', 'Tamponamento: colapso diastólico das cavidades direitas com compromisso hemodinâmico',
   ['Qualquer derrame visível no eco', 'Depressão do PR no ECG', 'Atrito pericárdico'],
   'O tamponamento é diagnóstico clínico apoiado no eco. Os derrames pequenos sem compromisso tratam-se de forma conservadora.', ESC25, 'ill:effusion'),
 S('Sem red flags (febre alta, derrame volumoso, troponina elevada). Tratamento em ambulatório.',
   'Qual é o tratamento mais adequado?', 'AINE ou aspirina com colchicina e suspensão do exercício intenso',
   ['Corticoide em dose alta como 1.ª linha', 'Antibiótico empírico', 'Anticoagulação'],
   'A colchicina reduz as recorrências. Os corticoides de 1.ª linha associam-se a mais recorrências.', ESC25, None, 1),
 S('Quatro semanas depois está assintomática, com PCR normal e ECG normalizado. O derrame desapareceu.',
   'Pode regressar ao treino?', 'Sim, de forma gradual, após resolução clínica, analítica, do ECG e do derrame',
   ['Não, nunca mais pode competir', 'Só após RMC anual durante 5 anos', 'Pode competir já em intensidade máxima, sem progressão'],
   'A decisão depende da resolução da doença ativa. Se houver envolvimento miocárdico (miopericardite), seguem-se os critérios da miocardite.', ESC25),
])
CASE('c16', 9, 'Ciclista masters com dor torácica', [
 S('Ciclista de 58 anos, hipertenso, com dor torácica opressiva há 40 minutos durante um passeio. ECG abaixo.',
   'Que território está afetado?', 'Inferior (DII, DIII, aVF), provavelmente a coronária direita, com imagem em espelho em DI e aVL',
   ['Anterior extenso (DA)', 'Pericardite difusa', 'Repolarização precoce inferior benigna'],
   'A elevação do ST maior em DIII do que em DII e a depressão em aVL sugerem a coronária direita.', M + ' cap. 34', 'e12:stemi', 1),
 S('Está a 30 minutos de um hospital com laboratório de hemodinâmica.',
   'Qual é a conduta imediata?', 'Ativar a via verde coronária para angioplastia primária',
   ['Prova de esforço no dia seguinte', 'Alta com AINE', 'Repetir o ECG daqui a 24 h'],
   'No enfarte com elevação do ST, a reperfusão primária por angioplastia é a estratégia preferida quando é possível em tempo útil.', M + ' cap. 34', None, 1),
 S('Faz angioplastia da coronária direita. FEVE de 55%. Quer voltar às provas de ciclismo.',
   'O que deve ser avaliado antes de voltar à competição?', 'Isquemia residual, função do VE e arritmias induzidas pelo esforço, após reabilitação',
   ['Nada: o stent resolveu o problema', 'Só o colesterol total', 'Apenas um ECG de repouso'],
   'Sem isquemia residual, com FEVE preservada e sem arritmias, a participação pode ser considerada de forma individualizada.', MAS),
])
CASE('c17', 10, 'Nadador com sopro sistólico', [
 S('Nadador de 15 anos com sopro sistólico de ejeção e clique protossistólico no rastreio. Eco abaixo.',
   'Qual é o diagnóstico?', 'Válvula aórtica bicúspide',
   ['Válvula aórtica tricúspide normal', 'Estenose pulmonar', 'Prolapso da válvula mitral'],
   'A abertura em "boca de peixe" com dois folhetos e uma rafe é típica. É a cardiopatia congénita mais frequente.', M + ' cap. 22', 'ill:bav', 1),
 S('A válvula tem função normal.',
   'Que lesões associadas devem ser procuradas?', 'Dilatação da aorta ascendente e coarctação da aorta',
   ['Comunicação interauricular isolada', 'Anomalia de Ebstein', 'Origem anómala da coronária'],
   'A válvula bicúspide associa-se a aortopatia e a coarctação.', VAL),
 S('No exame objetivo, a PA no braço direito é de 150/80 mmHg.',
   'Que gesto simples ajuda a excluir a coarctação?', 'Palpar os pulsos femorais e pediosos e comparar a PA dos membros superiores e inferiores',
   ['Medir a PA só no braço esquerdo', 'Auscultar apenas o foco mitral', 'Pedir ECG de esforço'],
   'O consenso pediátrico 2026 inclui a palpação dos pulsos pediosos. Pulsos fracos ou assimétricos levam a eco.', PED, None, 1),
 S('Os pulsos e a PA dos membros inferiores são normais. Aorta ascendente de 34 mm (z-score normal).',
   'Que seguimento é adequado?', 'Eco periódico das dimensões da aorta e da função valvular, mantendo o desporto',
   ['Proibir a natação competitiva', 'Cirurgia valvular profilática', 'Nenhum seguimento'],
   'Sem disfunção valvular significativa nem dilatação da aorta, não há restrição. A vigilância deteta a progressão.', VAL),
])
CASE('c18', 1, 'Remador de 15 anos com septo espesso', [
 S('Remador de 15 anos, assintomático, com septo interventricular de z-score 2,6 no eco (ajustado à superfície corporal).',
   'Como se interpreta este valor segundo o consenso EAPC/AEPC 2026?', 'Zona cinzenta entre adaptação ao treino e MCH (z-score 2,0–3,3)',
   ['Diagnóstico definitivo de MCH', 'Normal, sem necessidade de seguimento', 'Coração de atleta excluído'],
   'Nesta faixa sobrepõem-se atletas saudáveis e portadores do genótipo de MCH. O seguimento longitudinal é obrigatório.', PED, None, 3),
 S('O consenso pediátrico desaconselha usar valores de adulto em milímetros.',
   'Que referência deve ser usada?', 'z-scores ajustados à superfície corporal e à idade',
   ['O limite adulto de 15 mm', 'O peso isolado', 'A altura dos pais'],
   'Nas crianças, a espessura considera-se anormal acima de 2 desvios-padrão da média para a idade e a superfície corporal.', PED),
 S('O ECG de 12 derivações está abaixo.',
   'Como se classifica?', 'Normal: bradicardia sinusal, repolarização precoce e voltagens altas isoladas',
   ['Vermelho: T negativas laterais', 'Amarelo: desvio do eixo', 'Vermelho: Q patológicas'],
   'São adaptações ao treino (verde). Um ECG normal não exclui MCH, mas torna-a menos provável.', IC25, 'e12:normal', 1),
 S('O atleta e a família perguntam o que fazer a seguir.',
   'Qual é a melhor estratégia?', 'Seguimento com eco repetido; RMC e genética se houver outros sinais ou história familiar',
   ['Desqualificação imediata', 'Teste genético obrigatório antes de treinar', 'Alta definitiva'],
   'A evolução ao longo do crescimento e com o treino ajuda a distinguir adaptação de doença.', PED),
])
CASE('c19', 13, 'Ciclista com taquicardia de QRS largo', [
 S('Ciclista de 45 anos com palpitações e tonturas durante uma subida. Chega à urgência consciente, com PA de 110/70 mmHg. ECG abaixo.',
   'Qual é o ritmo?', 'Taquicardia ventricular monomórfica',
   ['Taquicardia sinusal', 'Fibrilhação auricular', 'Flutter auricular 2:1'],
   'QRS largo, regular e monomórfico a cerca de 180 bpm num adulto: assume-se TV até prova em contrário.', ESC22, 'ecg:vt', 1),
 S('Mantém-se estável sob monitorização.',
   'Qual é o tratamento agudo adequado?', 'Cardioversão elétrica sincronizada sob sedação (ou fármaco antiarrítmico) com monitorização',
   ['Adenosina repetida até terminar', 'Massagem do seio carotídeo isolada', 'Alta para Holter em ambulatório'],
   'Na TV estável, a cardioversão elétrica é eficaz e segura. Se houver instabilidade, a cardioversão é imediata.', ESC22),
 S('Após a cardioversão, o eco mostra FEVE de 50% sem alterações segmentares. As coronárias são normais.',
   'Que exame identifica melhor o substrato?', 'RMC com realce tardio',
   ['Tilt test', 'Prova de esforço isolada', 'Radiografia de tórax'],
   'A RMC deteta cicatriz não isquémica (por exemplo, inferolateral subepicárdica) e orienta o mapa de voltagem e a ablação.', HRS),
 S('A RMC mostra LGE subepicárdico inferolateral.',
   'Qual é a abordagem mais adequada?', 'Ablação por cateter guiada pela RMC e decisão sobre CDI segundo o risco, com suspensão do esforço intenso',
   ['Regresso imediato à competição', 'Só beta-bloqueante e competição livre', 'Nenhum tratamento, porque a FEVE é quase normal'],
   'A cicatriz é o substrato da reentrada. O desporto intenso pode precipitar arritmias. A decisão de regresso é individualizada e partilhada.', HRS, None, 3),
])

# ---------- questões avulsas ----------
B = []
def Q(t, ref, q, ok, wr, e, lvl=2, img=None):
    assert len(wr) == 3; B.append(dict(t=t, ref=ref, q=q, o=[ok] + wr, e=e, lvl=lvl, img=img))

# Consenso EAPC/AEPC 2026 – atletas pediátricos
Q(3, PED, "A que atletas se aplica o consenso EAPC/AEPC 2026 sobre avaliação cardíaca pediátrica?",
  "Atletas com menos de 16 anos, incluindo os com menos de 12", ["Só atletas entre os 18 e os 25 anos", "Atletas até aos 21 anos", "Apenas atletas de elite olímpicos"],
  "A partir dos 16 anos usam-se os documentos de adultos.", 1)
Q(3, PED, "Até que idade deve começar o rastreio cardiovascular com ECG nos atletas pediátricos, segundo o consenso de 2026?",
  "Até aos 12 anos", ["Aos 18 anos", "Aos 6 anos, com eco obrigatório", "Só após a puberdade completa"],
  "Repete-se de 2 em 2 anos até aos 16 anos.", 1)
Q(3, PED, "Qual é o papel do eco no rastreio dos atletas pediátricos (EAPC/AEPC 2026)?",
  "Não é obrigatório para todos; um eco pode ser apropriado se houver recursos e experiência pediátrica",
  ["É obrigatório todos os anos em todos", "Substitui o ECG", "Está contraindicado abaixo dos 16 anos"],
  "Está indicado se o ECG ou o exame forem anormais, se houver sintomas de esforço ou história familiar de miocardiopatia ou morte súbita antes dos 40 anos.", 2)
Q(3, PED, "Segundo o consenso pediátrico 2026, qual é a sensibilidade aproximada da história e do exame objetivo isolados no rastreio?",
  "Cerca de 20%", ["Cerca de 95%", "Cerca de 70%", "100%, por isso o ECG é dispensável"],
  "Por isso o consenso inclui o ECG de 12 derivações no rastreio.", 3)
Q(3, PED, "O consenso EAPC/AEPC 2026 recomenda avaliar o estadio pubertário de rotina para interpretar o ECG?",
  "Não, a avaliação pubertária de rotina não é aconselhada", ["Sim, é obrigatória em todos", "Só nos rapazes", "Só se a TWI chegar a V6"],
  "A interpretação usa limites de idade (< 12 e < 16 anos).", 2)
Q(3, PED, "Segundo o consenso de 2026, cerca de quantas crianças em desporto competitivo têm uma doença cardíaca com risco?",
  "Cerca de 1 em 300", ["Cerca de 1 em 10", "Cerca de 1 em 100 000", "Nenhuma: o risco só existe acima dos 35 anos"],
  "A morte súbita é rara, mas as doenças subjacentes não o são tanto.", 3)
Q(4, PED, "Num atleta de 10 anos, assintomático, com T negativas em V1–V4, a interpretação é:",
  "Normal: padrão juvenil até V4 abaixo dos 12 anos", ["Vermelho: miocardiopatia até prova em contrário", "Amarelo: repetir em 1 mês", "Brugada"],
  "Entre os 12 e os 14 anos, a TWI em V1–V4 é limítrofe. Abaixo dos 16 anos, a TWI em V1–V3 é normal.", 2)
Q(4, PED, "Num atleta de 13 anos, a TWI em V1–V4 é classificada pelo consenso pediátrico 2026 como:",
  "Limítrofe (borderline)", ["Normal", "Anormal, com desqualificação", "Diagnóstica de CAVD"],
  "Abaixo dos 12 anos é normal até V4. Dos 12 aos 14 anos, V1–V4 é limítrofe.", 3)
Q(4, PED, "Qual é o limiar de QTc considerado anormal nos atletas pediátricos (EAPC/AEPC 2026)?",
  "≥ 460 ms em ambos os sexos", ["≥ 500 ms só nas raparigas", "≥ 420 ms nos rapazes", "≥ 550 ms"],
  "Não há dados suficientes para limiares por sexo. O QT curto define-se por QTc < 320 ms.", 2)
Q(4, PED, "Nos atletas pediátricos, quando se recomenda usar a fórmula de Fridericia para o QTc?",
  "Quando a FC é < 60 ou > 80 bpm", ["Sempre, em qualquer FC", "Nunca: só Bazett", "Só na fibrilhação auricular"],
  "As fórmulas de Bazett e Fridericia não são intercambiáveis nos extremos de frequência.", 3)
Q(4, PED, "No ECG de um atleta pediátrico, que achado é classificado como limítrofe (borderline) e não como normal?",
  "Bloqueio completo de ramo direito", ["BRD incompleto com QRS < 120 ms", "Arritmia sinusal respiratória", "Repolarização precoce"],
  "A baixa voltagem do QRS também é limítrofe. O ritmo auricular ectópico ou juncional é normal sem sintomas.", 2)
Q(4, PED, "Num atleta de 14 anos, que padrão de TWI é anormal?",
  "TWI em 2 ou mais derivações entre V4–V6, DI, DII, aVL e aVF", ["TWI isolada em V1", "TWI em V1–V3", "TWI isolada em DIII"],
  "A TWI isolada em V1, DIII e aVR e as ondas T bifásicas são normais.", 2)
Q(2, PED, "Qual é a incidência aproximada de morte súbita cardíaca em atletas dos 12 aos 15 anos referida no consenso pediátrico 2026?",
  "Cerca de 1,2 por 100 000 por ano", ["Cerca de 1 por 100 por ano", "Cerca de 50 por 100 000 por ano", "Zero"],
  "Dos 8 aos 15 anos, a taxa é de cerca de 0,7 por 100 000 por ano.", 3)
Q(2, PED, "Segundo o consenso pediátrico 2026, quais são as causas mais frequentes de morte súbita em jovens atletas?",
  "Morte súbita arrítmica com autópsia normal (SADS), doença do miocárdio e anomalias coronárias",
  ["Enfarte aterosclerótico", "Estenose mitral reumática", "Embolia pulmonar"],
  "A miocardite é considerada subnotificada.", 2)
Q(8, PED, "Num atleta pediátrico com miocardite ativa, o consenso de 2026 recomenda:",
  "Abster-se do desporto competitivo, com regresso estruturado possível após 3–6 meses", ["Continuar a competir com AINE", "Regresso após 1 semana sem febre", "Proibição definitiva em todos os casos"],
  "O regresso exige avaliação da resolução da inflamação e ausência de arritmias.", 2)
Q(10, PED, "Segundo o consenso pediátrico 2026, quanto maiores são as dimensões da aorta nos atletas jovens face aos não-atletas (meta-análise)?",
  "Cerca de 10% maiores", ["Cerca de 50% maiores", "Iguais", "Mais pequenas"],
  "O aumento é ligeiro. Uma dilatação marcada não deve ser atribuída ao treino.", 3)
Q(7, PED, "Na síndrome de Brugada em idade pediátrica, sem arritmias documentadas, o consenso de 2026 indica que:",
  "Em geral não há contraindicação ao desporto, com cuidado com o calor e a febre", ["É proibido todo o desporto", "É obrigatório CDI", "Só se permite natação"],
  "A febre e a hipertermia podem desmascarar o padrão tipo 1 e precipitar arritmias.", 2)

# ERC 2025 – ressuscitação
Q(12, ERC, "Qual é a novidade do ERC 2025 sobre quando ligar para o 112?",
  "Ligar para qualquer pessoa que não responde, antes de avaliar a respiração", ["Ligar só depois de 2 minutos de RCP", "Ligar só se não houver pulso", "Ligar só depois de aplicar o DAE"],
  "Ligar cedo ativa a ajuda pré-hospitalar e o operador pode orientar a RCP.", 1)
Q(12, ERC, "O ERC 2025 chama a atenção para que, no início da PCR, os atletas podem:",
  "Respirar de forma quase normal ou ofegante", ["Manter sempre pulso radial palpável", "Ficar sempre em apneia total", "Responder a perguntas simples"],
  "O exercício é um desencadeante comum de PCR. A respiração ofegante não exclui PCR.", 1)
Q(12, ERC, "Segundo o ERC 2025, o operador do 112 deve, por defeito:",
  "Assumir que quem liga não sabe fazer RCP e dar instruções de compressões contínuas", ["Esperar que chegue a ambulância", "Pedir só ventilações", "Desaconselhar o uso do DAE por leigos"],
  "Também deve perguntar se há DAE e orientar até ao mais próximo.", 2)
Q(12, ERC, "Sobre os DAE de acesso público, o ERC 2025 recomenda que:",
  "Os armários estejam desbloqueados e acessíveis 24 h por dia, e a sinalética diga que não é preciso formação", ["Fiquem fechados à chave", "Só possam ser usados por médicos", "Só estejam acessíveis em horário de expediente"],
  "Qualquer pessoa pode usar um DAE.", 1)
Q(12, ERC, "Em quanto aumentam a RCP pelos presentes e a desfibrilhação precoce a probabilidade de sobrevivência, segundo o ERC 2025?",
  "Duplicam a quadruplicam", ["Aumentam cerca de 5%", "Não têm efeito comprovado", "Aumentam só se feitas por profissionais"],
  "É o fundamento dos planos de emergência e dos DAE nos recintos desportivos.", 2)
Q(12, ERC, "Que sistema o ERC 2025 recomenda integrar nos centros de despacho de emergência?",
  "Redes de voluntários primeiros respondentes que vão ao local e trazem um DAE próximo", ["Envio de bombeiros só após 10 minutos", "Consulta por videochamada com cardiologista", "Transporte obrigatório para o hospital sem RCP"],
  "Os voluntários reduzem o tempo até às compressões e ao primeiro choque.", 2)
Q(12, ERC, "Após a recuperação da circulação espontânea, que objetivo de pressão arterial propõe o ERC 2025?",
  "PA sistólica > 100 mmHg ou PAM de 60–65 mmHg", ["PA sistólica < 80 mmHg", "PAM > 120 mmHg", "Não há objetivo de PA"],
  "Também se recomenda prevenir a febre e tratar as convulsões com levetiracetam ou valproato.", 3)
Q(12, ERC, "Quando deve ser feito o prognóstico neurológico no doente em coma após PCR (ERC 2025)?",
  "De forma multimodal, a partir das 72 h após a recuperação da circulação", ["Na primeira hora, só pelas pupilas", "Às 6 h, só pelo EEG", "Nunca antes de 30 dias"],
  "Recomenda-se também um seguimento estruturado nos 3 meses após a alta.", 3)
Q(12, ERC, "Num doente com PCR refratária à RCP convencional, o que pode ser considerado em centros especializados (ERC 2025)?",
  "RCP extracorporal (ECPR)", ["Suspender sempre aos 5 minutos", "Só ventilação com máscara", "Adrenalina intracardíaca"],
  "A seleção dos doentes e a logística são decisivas.", 3)

def build():
    out = []
    for cid, t, title, steps in CASES:
        for i, s in enumerate(steps):
            out.append(dict(t=t, ref=s['ref'], q=s['q'], o=s['o'], e=s['e'], lvl=s['lvl'], img=s['img'], c=cid, s=i, cs=title, st=s['st']))
    return out + B
if __name__ == '__main__':
    print(len(CASES), len(build()))
