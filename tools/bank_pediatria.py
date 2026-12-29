# -*- coding: utf-8 -*-
"""v3.9 – Cardiologia pediátrica e congénita (tema 15).
Base: livro "Cardiología pediátrica práctica" (Ronderos Dumit et al., 2010), atualizado com as
diretrizes e documentos de consenso mais recentes: AHA 2024 (Kawasaki), AHA 2017 (Kawasaki, classificação
de aneurismas), AHA 2021 (profilaxia de endocardite), PALS 2020 (taquicardia), ESC 2020 (desporto com
cardiopatia congénita), ACC/AHA 2025 (cardiopatia congénita no adulto), ISHLT 2025 (IC pediátrica) e
ACC/AHA 2026 (prevenção primária, rastreio da tensão arterial e do IMC desde a infância).
Campos das questões de caso: c, s, cs, st (ver bank_casos.py).
"""
CASES = []
def CASE(cid, t, title, steps):
    CASES.append((cid, t, title, steps))
def S(stem, q, ok, wr, e, ref, img=None, lvl=2):
    assert len(wr) == 3, q
    return dict(st=stem, q=q, o=[ok] + wr, e=e, ref=ref, img=img, lvl=lvl)

T = 15
BK = "Ronderos Dumit et al. – Cardiologia pediátrica práctica (2010)"
KD24 = "AHA 2024 – Atualização da doença de Kawasaki"
KD17 = "AHA 2017 – Doença de Kawasaki"
IE21 = "AHA 2021 – Profilaxia da endocardite"
PALS = "AHA PALS 2020 – Taquicardia pediátrica"
ESC20C = "ESC 2020 – Desporto com cardiopatia congénita"
ACHD25 = "ACC/AHA 2025 – Cardiopatia congénita no adulto"
HF25 = "ISHLT 2025 – Insuficiência cardíaca pediátrica"
PREV26 = "ACC/AHA 2026 – Prevenção primária"
ESC17 = "ESC 2017 – Síncope"

B = []
def Q(t, ref, q, ok, wr, e, lvl=1):
    assert len(wr) == 3, q
    B.append(dict(t=t, ref=ref, q=q, o=[ok] + wr, e=e, lvl=lvl, img=None))

# ---------------------------------------------------------------- Embriologia, adaptação e exame
Q(T, BK + " cap. 4", "Qual é o principal mecanismo do encerramento funcional do canal arterial após o nascimento?",
  "Subida da PaO₂ com descida das prostaglandinas circulantes", ["Descida da pressão no ventrículo esquerdo", "Aumento da resistência vascular pulmonar", "Aumento da ventilação alveolar sem oxigénio"],
  "O oxigénio e a queda das prostaglandinas levam à constrição da parede do canal. A resistência pulmonar que desce ao nascer é o que permite o fluxo para os pulmões.", 1)
Q(T, BK + " cap. 4", "O que determina o encerramento funcional do foramen oval ao nascer?",
  "A pressão na aurícula esquerda passa a ser superior à da direita", ["A pressão na aurícula direita sobe acima da esquerda", "A resistência pulmonar aumenta", "O canal arterial fecha antes do foramen"],
  "Com a expansão pulmonar, o retorno venoso pulmonar aumenta e a pressão esquerda ultrapassa a direita, fechando a válvula do foramen.", 2)
Q(T, BK + " cap. 3", "O que significa situs solitus?",
  "Disposição normal das vísceras, com o coração e o estômago do lado habitual", ["Inversão total de todas as vísceras", "Ausência de vísceras abdominais", "Coração à direita com fígado do lado esquerdo"],
  "A determinação do situs é o primeiro passo na avaliação de qualquer cardiopatia congénita, porque orienta o raciocínio sobre as anomalias associadas.", 1)
Q(T, BK + " cap. 6", "Qual é a característica do sopro de Still (inocente)?",
  "Sistólico, musical ou vibratório, de baixa frequência, no bordo esternal inferior esquerdo", ["Diastólico decrescente após a 2.ª bulha, no foco aórtico", "Contínuo em 'máquina', no foco pulmonar", "Holossistólico de alta intensidade, no ápex, com irradiação para a axila"],
  "O sopro de Still é sistólico e musical, sem alterações da 2.ª bulha. Diminui quando a criança está de pé e é mais audível em decúbito.", 1)
Q(T, BK + " cap. 6", "Um sopro sistólico ejetivo grau 2/6 no bordo superior esquerdo, sem irradiação, com 2.ª bulha normal, numa criança assintomática, sugere:",
  "Sopro de ejeção pulmonar inocente", ["Estenose pulmonar grave", "CIA secundum grande", "Miocardiopatia hipertrófica"],
  "Um sopro de ejeção pulmonar suave e sem outros achados é benigno. Mas qualquer sopro com alterações da 2.ª bulha ou sintomas deve ser avaliado por eco.", 2)
Q(T, BK + " cap. 6", "Qual é o sopro típico da persistência do canal arterial?",
  "Contínuo, em 'máquina', no bordo superior esquerdo, com componentes sistólico e diastólico", ["Holossistólico no bordo inferior esquerdo, sem componente diastólico", "Diastólico decrescente, no foco aórtico", "Sistólico tardio com clique no ápex"],
  "O sopro contínuo resulta do fluxo da aorta para a artéria pulmonar ao longo de todo o ciclo cardíaco.", 1)

# ---------------------------------------------------------------- ECG e síncope
Q(T, BK + " cap. 8", "Qual destes achados do ECG é normal num recém-nascido?",
  "Desvio do eixo do QRS para a direita e R dominante em V1", ["Bloqueio completo do ramo esquerdo", "Onda Q patológica em V5", "Eixo do QRS desviado para a esquerda, a −60°"],
  "O eixo direito e a dominância ventricular direita são fisiológicos na neonatologia e vão-se normalizando com a idade.", 1)
Q(T, BK + " cap. 8", "Em que derivações é normal encontrar onda T negativa numa criança até à adolescência?",
  "V1 e V2 (por vezes V3)", ["V4 a V6", "DI, aVL e V6", "II, III e aVF"],
  "A T negativa nas precordiais direitas é comum na infância. A T negativa em V4–V6 é anómala e deve ser investigada.", 2)
Q(T, ESC17 + " / BK cap. 7", "Qual é o diagnóstico mais frequente de síncope em crianças e adolescentes?",
  "Síncope vasovagal (reflexa)", ["Arritmia ventricular maligna", "Estenose aórtica grave", "Hipoglicemia"],
  "A síncope reflexa é a causa mais comum. Os sinais de alarme (esforço, decúbito, história familiar de morte súbita, ECG anómalo) exigem investigação adicional.", 1)
Q(T, ESC17 + " / BK cap. 7", "Qual destes é um sinal de alarme num adolescente com síncope?",
  "Síncope durante o esforço", ["Síncope após ortostatismo prolongado com palidez e náuseas", "Síncope após emoção intensa, com recuperação rápida", "Síncope após calor e desidratação"],
  "A síncope no esforço pode indicar canalopatia, miocardiopatia hipertrófica ou estenose aórtica, por isso exige avaliação cardiológica completa antes do desporto.", 2)

# ---------------------------------------------------------------- Taquicardia supraventricular
Q(T, PALS + " / BK cap. 9", "Numa criança com taquicardia supraventricular de QRS estreito, regular e estável, depois das manobras vagais, qual é o fármaco de primeira linha?",
  "Adenosina em bólus rápido, 0,1 mg/kg (máximo 6 mg)", ["Verapamil 0,3 mg/kg em bólus lento", "Amiodarona em perfusão contínua", "Cardioversão elétrica sincronizada de 0,5 J/kg"],
  "A adenosina é o fármaco de primeira linha. A segunda dose é de 0,2 mg/kg (máximo 12 mg). O verapamil é evitado em lactentes.", 2)
Q(T, PALS + " / BK cap. 9", "Numa criança com taquicardia supraventricular e instabilidade hemodinâmica, a conduta é:",
  "Cardioversão elétrica sincronizada", ["Adenosina em bólus", "Bloqueador β endovenoso", "Amiodarona em bólus"],
  "Na instabilidade, a prioridade é a cardioversão sincronizada, sem atrasar o tratamento com fármacos.", 1)
Q(T, PALS + " / BK cap. 9", "Qual é a manobra vagal recomendada em lactentes?",
  "Aplicar gelo na face (mergulho facial), durante cerca de 3 segundos", ["Massagem do seio carotídeo bilateral", "Manobra de Valsalva forçada com pressão abdominal", "Compressão dos globos oculares"],
  "A compressão dos globos oculares é contraindicada em crianças. O mergulho facial é a manobra recomendada em lactentes.", 1)

# ---------------------------------------------------------------- Kawasaki
Q(T, KD17 + " / " + KD24, "Qual é a dose de imunoglobulina endovenosa (IgIV) na doença de Kawasaki?",
  "2 g/kg, numa única infusão", ["1 g/kg por dia durante 5 dias", "400 mg/kg por dia durante 5 dias", "0,5 g/kg em bólus repetidos a cada 8 horas"],
  "A dose única de 2 g/kg, administrada idealmente no 10.º dia de febre ou antes, reduz o risco de aneurismas coronários.", 1)
Q(T, KD17 + " / " + KD24, "Qual é a dose de aspirina na fase aguda da doença de Kawasaki?",
  "80 a 100 mg/kg por dia, até a criança estar sem febre há 48–72 horas", ["10 mg/kg em dose única", "500 mg/kg por dia em três tomas", "3–5 mg/kg por dia durante toda a fase aguda"],
  "A dose anti-inflamatória alta é usada na fase aguda. A dose antiagregante baixa (3–5 mg/kg/dia) segue-se depois.", 2)
Q(T, KD24, "Segundo a AHA 2024, qual é o critério de risco elevado de aneurisma coronário na doença de Kawasaki?",
  "Idade ≤ 6 meses ou z-score ≥ 2,5 na artéria descendente anterior ou na coronária direita", ["Idade ≥ 5 anos ou febre ≥ 10 dias", "Ausência de conjuntivite ou de exantema", "PCR elevada isolada, sem alterações no eco"],
  "Estes critérios de risco elevado obrigam a uma vigilância mais apertada e a intensificar o tratamento inicial.", 2)
Q(T, KD24, "Na doença de Kawasaki com ecocardiograma inicial normal, a AHA 2024 recomenda:",
  "Repetir o ecocardiograma 2 a 3 dias depois", ["Dar alta sem novo eco se houver melhoria clínica", "Repetir o eco só ao fim de 6 semanas", "Fazer coronariografia invasiva de rotina"],
  "Os aneurismas podem desenvolver-se depois de um eco inicial normal. Por isso, a repetição precoce é recomendada.", 2)
Q(T, KD24, "Na doença de Kawasaki refratária à IgIV, quais são as opções de segunda linha?",
  "Segunda dose de IgIV, corticosteroides ou infliximab", ["Varfarina em monoterapia", "Digoxina", "Antibiótico de largo espetro sem anti-inflamatório"],
  "Corticosteroides e infliximab são opções validadas, sobretudo em doentes com risco elevado de resistência à IgIV.", 2)
Q(T, KD17, "Como se classificam os aneurismas coronários segundo o z-score (AHA 2017)?",
  "Pequeno: z 2,5 a <5; médio: z 5 a <10; grande: z ≥ 10", ["Pequeno: z 2 a <2,5; grande: z ≥ 5", "Grande apenas se z ≥ 3", "Sem classificação, só pelo diâmetro absoluto de 3 mm"],
  "A dilatação sem aneurisma corresponde a z ≥ 2 e < 2,5. A classificação por z-score permite decidir a terapêutica antitrombótica e o seguimento.", 3)
Q(T, KD24, "Qual é o diagnóstico diferencial importante da doença de Kawasaki em crianças após infeção por SARS-CoV-2?",
  "MIS-C (síndrome inflamatória multissistémica pediátrica)", ["Doença de Lyme", "Escarlatina sem complicações", "Paracoqueluche"],
  "A MIS-C partilha febre, exantema e envolvimento cardíaco com a Kawasaki, por isso o diagnóstico diferencial é essencial.", 2)

# ---------------------------------------------------------------- Endocardite, prevenção e outros
Q(T, IE21, "Segundo a AHA 2021, qual destes doentes tem indicação de profilaxia de endocardite antes de procedimentos dentários com risco de bacteremia?",
  "Cardiopatia cianótica não reparada", ["CIA secundum isolada", "PCA tratado por dispositivo há 3 anos", "CIV perimembranosa reparada há 10 anos, sem resíduo"],
  "A profilaxia é restrita a grupos de risco mais alto, como próteses valvulares, endocardite prévia e cardiopatias cianóticas não reparadas.", 2)
Q(T, PREV26, "Segundo a ACC/AHA 2026, a partir de que idade se recomenda o rastreio anual da tensão arterial?",
  "3 anos", ["Ao nascimento", "10 anos", "12 anos"],
  "O rastreio anual da tensão arterial começa aos 3 anos, em consultas de cuidados primários.", 1)
Q(T, PREV26, "A partir de que idade se recomenda o rastreio anual do índice de massa corporal (IMC) em crianças?",
  "2 anos", ["Ao nascimento", "6 anos", "12 anos"],
  "O rastreio do IMC começa aos 2 anos, como parte da avaliação da saúde cardiovascular desde a infância.", 1)
Q(T, PREV26, "Qual destas condições pediátricas é considerada de risco elevado para aterosclerose na prevenção primária de 2026?",
  "Doença de Kawasaki", ["Asma intermitente leve", "Enurese noturna", "Otite média de repetição"],
  "A doença de Kawasaki, a doença renal crónica e a hipercolesterolemia familiar são exemplos de condições que justificam vigilância cardiovascular intensificada.", 2)
Q(T, HF25, "Qual é uma novidade das diretrizes ISHLT 2025 de insuficiência cardíaca pediátrica?",
  "Recomendações para ARNI e uso cauteloso de iSGLT2 em populações pediátricas selecionadas", ["Proibição dos IECA em todas as idades", "Substituição obrigatória dos diuréticos por digoxina", "Transplante como primeira opção em todas as crianças"],
  "É a primeira revisão desde 2014. Introduz terapêuticas mais recentes, sempre sob supervisão institucional.", 2)

# ---------------------------------------------------------------- Defeitos congénitos
Q(T, BK + " cap. 10", "Qual é a comunicação interauricular mais frequente?",
  "Ostium secundum", ["Seio venoso", "Ostium primum", "Tipo muscular"],
  "O ostium secundum localiza-se na fossa oval. O ostium primum está associado a anomalias do canal AV e à trissomia 21.", 1)
Q(T, BK + " cap. 10", "Qual é o achado típico do ECG numa CIA secundum?",
  "Bloqueio incompleto do ramo direito, com eixo do QRS desviado para a direita", ["Bloqueio completo do ramo esquerdo, com eixo a −60°", "Ondas épsilon em V1", "PR curto com onda delta"],
  "A sobrecarga do VD e o bloqueio incompleto do ramo direito são os achados mais frequentes. Podem existir ondas P apiculadas.", 2)
Q(T, ACHD25 + " / " + BK + " cap. 10", "A indicação de encerramento de uma CIA secundum baseia-se sobretudo em:",
  "Sobrecarga de volume do VD e ausência de hipertensão pulmonar irreversível", ["Idade exata de 2 anos, sem exceções", "Sopro sistólico no foco pulmonar", "Arritmias ventriculares isoladas"],
  "O encerramento decide-se pela repercussão hemodinâmica e não só pela idade. A cateterização é útil para avaliar a resistência pulmonar.", 2)
Q(T, BK + " cap. 11", "Qual é o tipo mais frequente de comunicação interventricular (CIV)?",
  "Perimembranosa", ["Muscular apical", "Infundibular (subpulmonar)", "Tipo malalinhada"],
  "Cerca de 90% das CIV estão na região perimembranosa. Os defeitos infundibulares não fecham espontaneamente.", 1)
Q(T, BK + " cap. 11", "Qual é a história natural característica da CIV?",
  "Muitas perimembranosas e musculares fecham espontaneamente; as infundibulares não", ["Todas fecham espontaneamente antes dos 2 anos", "Nenhuma fecha, por isso todas exigem cirurgia no primeiro ano", "Só fecham se houver insuficiência aórtica"],
  "O fecho espontâneo depende do tipo de defeito. A evolução deve ser vigiada com eco periódico.", 2)
Q(T, BK + " cap. 11", "A CIV subpulmonar associa-se a que complicação?",
  "Prolapso e insuficiência da valva aórtica", ["Estenose mitral", "Insuficiência tricúspide grave isolada", "Coartação da aorta"],
  "A falta de suporte anular da válvula aórtica faz com que as valvas prolapsem para o defeito, causando insuficiência aórtica.", 2)
Q(T, BK + " cap. 12", "Qual é o tratamento de eleição de um canal arterial pequeno ou moderado, sem hipertensão pulmonar?",
  "Fecho percutâneo com dispositivo", ["Ligadura cirúrgica obrigatória em todas as idades", "Varfarina até ao fecho espontâneo", "Digoxina até aos 12 meses"],
  "O fecho percutâneo é a abordagem preferida na maioria dos casos. A decisão deve ter em conta a idade e a repercussão hemodinâmica.", 2)
Q(T, BK + " cap. 12", "No prematuro com canal arterial hemodinamicamente significativo, qual é o tratamento farmacológico habitual?",
  "Ibuprofeno ou paracetamol", ["Digoxina", "Adenosina", "Amiodarona"],
  "Os inibidores da ciclo-oxigenase fecham o canal arterial em muitos prematuros. Quando falham, pondera-se o fecho cirúrgico ou percutâneo.", 2)
Q(T, BK + " cap. 16", "Qual é o achado clínico típico da coartação da aorta?",
  "Hipertensão nos membros superiores, com pulsos femorais fracos ou atrasados", ["Hipotensão nos membros superiores e pulsos femorais fortes", "Cianose das extremidades sem hipertensão", "Sopro diastólico com pulsos femorais normais"],
  "A obstrução a jusante da subclávia eleva a pressão nos braços e reduz a perfusão das pernas.", 1)
Q(T, BK + " cap. 16", "A coartação da aorta associa-se frequentemente a que outra anomalia?",
  "Válvula aórtica bicúspide", ["Válvula mitral em paraquedas isolada", "Tronco arterial comum", "Anomalia de Ebstein"],
  "A bicúspide e a coartação associam-se com frequência, por isso a aorta deve ser avaliada em toda a sua extensão.", 2)
Q(T, BK + " cap. 13", "O canal AV completo associa-se mais frequentemente a que síndrome?",
  "Síndrome de Down (trissomia 21)", ["Síndrome de Turner", "Síndrome de DiGeorge", "Síndrome de Marfan"],
  "A associação com a trissomia 21 é muito forte. Por isso, o canal AV deve sempre levar à pesquisa dessa síndrome.", 1)
Q(T, BK + " cap. 13", "Quais são os quatro componentes da tetralogia de Fallot?",
  "CIV, estenose da via de saída do VD, aorta cavalgante e hipertrofia do VD", ["CIA, estenose pulmonar, aorta cavalgante e hipertrofia do VE", "CIV, insuficiência pulmonar, aorta hipoplásica e hipertrofia do VE", "PCA, estenose aórtica, aorta cavalgante e hipertrofia do VD"],
  "Esta tetralogia explica a cianose por shunt direita-esquerda e por obstrução da via de saída do ventrículo direito.", 1)
Q(T, BK + " cap. 19", "Qual é a primeira medida numa crise hipóxica (espell) da tetralogia de Fallot?",
  "Colocar a criança em posição genupeitoral e dar oxigénio", ["Dar vasodilatador endovenoso em bólus", "Dar diurético de ansa em bólus", "Fazer cardioversão elétrica imediata"],
  "A posição genupeitoral aumenta a resistência vascular sistémica e reduz o shunt direita-esquerda. O oxigénio ajuda, mas não substitui essa medida.", 1)
Q(T, BK + " cap. 19", "Qual fármaco pode ser usado numa crise hipóxica refratária da tetralogia de Fallot?",
  "Propranolol (β-bloqueador)", ["Nitroglicerina sublingual", "Milrinona em bólus", "Hidralazina endovenosa"],
  "Os β-bloqueadores aliviam o espasmo infundibular. Os vasodilatadores agravam o shunt direita-esquerda e devem ser evitados.", 2)
Q(T, BK + " cap. 17", "Na transposição das grandes artérias, o que mantém a sobrevida neonatal até à cirurgia?",
  "Mistura de sangue por um canal arterial ou comunicação auricular, mantida com prostaglandina E₁", ["Ligadura precoce do canal arterial", "Cirurgia de Fontan no primeiro mês", "Oxigenoterapia hiperbárica como único tratamento"],
  "Na TGA, a mistura de sangue é indispensável à sobrevida. O canal arterial é mantido aberto com prostaglandina E₁.", 2)
Q(T, BK + " cap. 17", "Qual é a correção cirúrgica de eleição da transposição das grandes artérias sem comunicação interventricular?",
  "Switch arterial (operação de Jatene)", ["Operação de Fontan", "Banding pulmonar isolado", "Transplante cardíaco"],
  "O switch arterial é a correção de eleição. As cirurgias de atrio (Mustard, Senning) são hoje históricas.", 2)
Q(T, BK + " cap. 18", "Na atresia tricúspide, que comunicação deve estar presente para permitir a circulação?",
  "Comunicação interauricular que permita mistura de sangue, com CIV ou canal arterial", ["Aorta com dupla via de saída", "Ausência de cianose com válvula pulmonar normal", "Ventrículo direito dominante com válvula pulmonar normal"],
  "A atresia tricúspide exige mistura de sangue obrigatória para a sobrevida. A anomalia é cianótica e o ECG mostra desvio do eixo para a esquerda.", 3)
Q(T, ACHD25 + " / " + BK + " cap. 16", "Num adolescente com coartação reparada na infância, que elemento é essencial no seguimento antes da prática desportiva?",
  "Vigiar a tensão arterial, investigar hipertensão residual ou recoartação e avaliar a aorta", ["Proibir o exercício para sempre", "Avaliar só o peso", "Fazer apenas uma radiografia anual"],
  "A hipertensão residual e a recoartação são frequentes mesmo após reparação. O seguimento deve ser individualizado.", 2)

# ---------------------------------------------------------------- Desporto com cardiopatia congénita
Q(T, ESC20C, "Segundo as recomendações ESC 2020 para o desporto competitivo com cardiopatia congénita, a partir de que idade se aplicam?",
  "16 anos", ["10 anos", "12 anos", "40 anos"],
  "A avaliação personalizada aplica-se a adolescentes com 16 ou mais anos. Os mais novos seguem as orientações pediátricas.", 2)
Q(T, ESC20C, "Na avaliação de um atleta com cardiopatia congénita, as recomendações ESC 2020 preconizam:",
  "Estratificação individual do risco, incluindo teste de esforço cardiopulmonar", ["Classificação única por diagnóstico, sem exames", "Proibição de todos os desportos de competição", "Avaliação apenas com ECG de repouso"],
  "A decisão combina a anatomia, a função, a arritmia e a resposta ao esforço, ou seja, uma abordagem individualizada.", 2)

# ---------------------------------------------------------------- Casos clínicos por fases
CASE('p1', T, 'Lactente prematuro com sopro contínuo', [
 S('Lactente de 2 meses, nascido às 31 semanas. Taquipneia, pulsos amplos e sopro contínuo infraclavicular esquerdo.',
   'Qual é o diagnóstico mais provável?', 'Persistência do canal arterial', ['CIA ostium secundum', 'Estenose pulmonar valvular', 'CIV perimembranosa com shunt baixo'],
   'O sopro contínuo com pulsos amplos e taquipneia é o quadro clássico do canal arterial. Em prematuros, é a causa mais frequente.', 'Ronderos Dumit et al. (2010), cap. 12', None, 1),
 S('Eco: canal de 3 mm, shunt esquerda-direita e sobrecarga de volume do VE. Peso 1,4 kg.',
   'Qual é a abordagem inicial mais adequada?', 'Ibuprofeno ou paracetamol, com reavaliação do canal', ['Alta com vigilância, sem tratamento', 'Cirurgia de Fontan imediata', 'Digoxina e diurético como único tratamento'],
   'O fármaco é a primeira linha no prematuro. A dose depende do peso e da função renal e hepática.', 'Ronderos Dumit et al. (2010), cap. 12', None, 1),
 S('Seis meses depois, o canal persiste com 4 mm, sem hipertensão pulmonar.',
   'Qual é a decisão?', 'Fecho percutâneo com dispositivo, por shunt com repercussão', ['Desporto livre sem controlo', 'Anticoagulação oral indefinida', 'Manter sem tratamento até aos 18 anos'],
   'Um canal com repercussão hemodinâmica deve ser fechado. O fecho percutâneo é a opção de eleição quando a anatomia o permite.', 'Ronderos Dumit et al. (2010), cap. 12', None, 2),
])
CASE('p2', T, 'Criança com febre prolongada e lábios vermelhos', [
 S('Menino de 4 anos com febre há 5 dias, conjuntivite bilateral não exsudativa, lábios vermelhos e fissurados, exantema polimorfo e adenopatia cervical unilateral.',
   'Qual é o diagnóstico mais provável?', 'Doença de Kawasaki', ['Escarlatina', 'Doença de Lyme', 'Faringoamigdalite estreptocócica'],
   'A febre prolongada com conjuntivite, alterações labiais, exantema e adenopatia cervical unilateral é o quadro típico. O diagnóstico é clínico.', KD24, None, 1),
 S('Eco no 5.º dia: artéria coronária esquerda com z-score 2,7, sem aneurisma. Idade: 4 anos.',
   'Como se classifica o risco segundo a AHA 2024?', 'Alto risco, por z-score ≥ 2,5 na coronária esquerda', ['Baixo risco, porque a idade é superior a 2 anos', 'Risco intermédio sem indicação de tratamento adicional', 'Não se aplica, porque não há aneurisma'],
   'Um z-score ≥ 2,5 na coronária esquerda define risco elevado, mesmo sem aneurisma. Isso exige intensificar o tratamento inicial.', KD24, None, 2),
 S('Recebe IgIV 2 g/kg e aspirina em dose anti-inflamatória. Ao 3.º dia após a IgIV ainda tem febre e a PCR mantém-se elevada.',
   'Qual é a opção terapêutica adicional?', 'Segunda dose de IgIV, corticosteroides ou infliximab', ['Varfarina', 'Antibiótico de largo espetro, sozinho', 'Paracetamol isolado'],
   'A resistência à IgIV é definida pela persistência de febre após a primeira dose. As opções de segunda linha estão validadas.', KD24, None, 2),
 S('Recebe alta. O eco de controlo deve ser feito no intervalo recomendado para doentes de risco elevado.',
   'Qual é o intervalo de seguimento ecocardiográfico recomendado?', 'Cerca de 1 semana', ['6 meses', 'Só aos 18 anos', 'Não é necessário eco se a criança estiver assintomática'],
   'A AHA 2024 recomenda seguimento mais precoce nos doentes de risco elevado, porque os aneurismas podem surgir ou crescer rapidamente.', KD24, None, 2),
])
CASE('p3', T, 'Crise hipóxica numa criança com Fallot', [
 S('Menina de 2 anos com tetralogia de Fallot não reparada. Chora, fica cianótica e hipotónica, com respiração rápida: crise hipóxica.',
   'Qual é a primeira medida?', 'Colocar em posição genupeitoral e dar oxigénio', ['Dar diurético de ansa em bólus', 'Dar vasodilatador endovenoso em bólus', 'Iniciar nitroglicerina'],
   'A posição genupeitoral aumenta a resistência vascular sistémica e reduz o shunt direita-esquerda. É a manobra que vem primeiro.', BK + ', cap. 19', None, 1),
 S('Sem resposta após oxigénio e posição, a crise prolonga-se.',
   'Qual fármaco deve ser considerado?', 'Propranolol (β-bloqueador)', ['Nitroprussiato', 'Milrinona', 'Hidralazina'],
   'Os β-bloqueadores aliviam o espasmo infundibular. Os vasodilatadores agravam o shunt e devem ser evitados.', BK + ', cap. 19', None, 2),
 S('Após estabilização, o eco mostra estenose infundibular e shunt direita-esquerda. Planeia-se a correção.',
   'Qual é a correção cirúrgica definitiva?', 'Correção total, com fecho da CIV e alargamento da via de saída do VD', ['Fontan imediato', 'Banding pulmonar isolado', 'Transplante cardíaco'],
   'A correção total é o tratamento definitivo na tetralogia de Fallot. Os paliativos são usados quando a anatomia não permite a correção.', BK + ', cap. 19', None, 2),
 S('Corrigida aos 4 anos. Aos 20 anos tem insuficiência pulmonar grave e dilatação do VD, e quer praticar desporto de competição.',
   'Qual é a abordagem mais adequada?', 'Reavaliar com RMC e teste de esforço, decidindo sobre substituição da valva pulmonar e risco arrítmico', ['Autorização imediata, sem avaliação', 'Proibição vitalícia de qualquer exercício', 'Só ECG anual, sem imagem'],
   'Na tetralogia reparada, a insuficiência pulmonar e a dilatação do VD são marcadores de risco. A decisão é individualizada e deve envolver um centro de cardiopatias congénitas no adulto.', ACHD25, None, 3),
])
CASE('p4', T, 'Atleta adolescente com coartação reparada', [
 S('Atleta de voleibol de 17 anos. Coartação reparada aos 4 anos. Consulta pré-participação: tensão arterial de 152/88 mmHg no braço, pulsos femorais atrasados.',
   'Qual é a interpretação mais provável?', 'Hipertensão residual ou recoartação, a investigar', ['Achado normal em atleta', 'Bradicardia de atleta sem significado', 'Insuficiência aórtica isolada sem significado'],
   'A hipertensão no braço com pulsos femorais atrasados sugere hipertensão residual ou recoartação. Não deve ser atribuída ao treino.', ESC20C, None, 1),
 S('Eco: gradiente de 25 mmHg na coartação residual e válvula aórtica bicúspide sem estenose significativa.',
   'Qual é o passo seguinte para decidir a participação?', 'Avaliação individualizada com teste de esforço cardiopulmonar e estratificação do risco', ['Autorização imediata para todas as modalidades', 'Proibição definitiva sem avaliação', 'Apenas radiografia torácica'],
   'As recomendações ESC 2020 exigem uma avaliação personalizada, que combina anatomia, função e resposta ao esforço.', ESC20C, None, 2),
 S('O teste de esforço mostra hipertensão de esforço exagerada.',
   'Qual é a conduta mais adequada?', 'Tratar a hipertensão e reavaliar antes de autorizar desporto de alta intensidade', ['Autorizar sem restrições', 'Proibir a prática para sempre', 'Iniciar anticoagulação'],
   'A hipertensão de esforço exagerada é um fator de risco. O tratamento e a reavaliação permitem decidir com segurança.', ESC20C, None, 2),
])

def build():
    out = []
    for cid, t, title, steps in CASES:
        for i, s in enumerate(steps):
            out.append(dict(t=t, ref=s['ref'], q=s['q'], o=s['o'], e=s['e'], lvl=s['lvl'], img=s['img'], c=cid, s=i, cs=title, st=s['st']))
    return out + B

if __name__ == '__main__':
    print(len(CASES), len(build()))
