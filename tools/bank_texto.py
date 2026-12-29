# -*- coding: utf-8 -*-
"""Questões escritas – Cardiologia Desportiva (v3.0).
Formato: Q(tema, referência, pergunta, resposta_certa, [3 distratores], explicação, nível)
A resposta certa é sempre o 1.º campo; a app baralha as opções.
"""
B = []
def Q(t, ref, q, ok, wr, e, lvl=1, img=None):
    assert len(wr) == 3, q
    B.append(dict(t=t, ref=ref, q=q, o=[ok] + wr, e=e, lvl=lvl, img=img))

M = "Manual de Cardiologia Desportiva (COI)"
IC25 = "Critérios Internacionais de ECG 2025 (IC25)"
IC17 = "Critérios Internacionais de ECG 2017"
ESC20 = "ESC 2020 – Cardiologia Desportiva"
AHA25 = "AHA/ACC 2025 – Desporto competitivo"
ESC22 = "ESC 2022 – Arritmias ventriculares/MSC"
ESC23 = "ESC 2023 – Miocardiopatias"
ESC25 = "ESC 2025 – Miocardite e pericardite"
ZOR = "Zorzi et al. 2023 (SIC Sport) – EV em atletas"
MAS = "EAPC/ACC 2026 – Atletas Masters"

# ---------------------------------------------------------------- 1. Fisiologia e coração de atleta
T = 1
Q(T, M + " cap. 4", "Segundo o princípio de Fick, o consumo máximo de oxigénio (VO₂máx) é o produto de:",
  "Débito cardíaco máximo × diferença arteriovenosa de O₂", ["Frequência cardíaca máxima × pressão arterial média", "Volume sistólico × resistência vascular periférica", "Ventilação/minuto × saturação arterial de O₂"],
  "VO₂ = DC × (CaO₂ − CvO₂). No atleta de endurance o ganho de VO₂máx deve-se sobretudo ao aumento do débito cardíaco máximo.")
Q(T, M + " cap. 4", "Num atleta de endurance treinado, o principal responsável pelo débito cardíaco máximo superior ao de um sedentário é:",
  "O volume sistólico mais elevado", ["A frequência cardíaca máxima mais elevada", "A contratilidade auricular aumentada", "A redução da pós-carga por vasodilatação coronária"],
  "A FC máxima depende sobretudo da idade e quase não muda com o treino. O que aumenta é o volume sistólico, graças a cavidades maiores e melhor enchimento.")
Q(T, M + " cap. 5", "A bradicardia sinusal de repouso do atleta resulta de:",
  "Aumento do tónus vagal e remodelagem intrínseca do nó sinusal", ["Doença do nó sinusal subclínica", "Hipotiroidismo induzido pelo treino", "Bloqueio sinoauricular de 2.º grau fisiológico"],
  "Além do tónus vagal, estudos experimentais mostram remodelagem elétrica do próprio nó sinusal (ex.: redução dos canais HCN4). Por isso a bradicardia nem sempre desaparece com atropina.", 2)
Q(T, M + " cap. 5", "A hipótese clássica de Morganroth propõe que:",
  "O treino de endurance causa hipertrofia excêntrica e o treino de força hipertrofia concêntrica", ["Todo o treino causa hipertrofia concêntrica", "A hipertrofia do atleta é sempre assimétrica", "O treino de força dilata sobretudo o ventrículo direito"],
  "Hoje sabe-se que a maioria dos atletas tem remodelagem mista e que o padrão concêntrico puro é raro, mas a hipótese continua útil como modelo.")
Q(T, M + " cap. 40", "Num atleta caucasiano do sexo masculino, a espessura parietal do VE raramente ultrapassa:",
  "12 mm (13–16 mm é a 'zona cinzenta')", ["8 mm", "18 mm", "20 mm"],
  "Menos de 2% dos atletas caucasianos têm ≥13 mm. Entre 13 e 16 mm o diagnóstico diferencial com miocardiopatia hipertrófica exige avaliação multiparamétrica.")
Q(T, M + " cap. 5", "Em relação aos atletas caucasianos, os atletas de ascendência africana/afro-caribenha apresentam com mais frequência:",
  "Maior espessura parietal do VE, podendo chegar a ~15 mm sem doença", ["Menor espessura parietal e cavidades mais pequenas", "Dilatação isolada do VD", "Fração de ejeção reduzida em repouso"],
  "A hipertrofia fisiológica é mais marcada nestes atletas. Uma espessura >15 mm, ou ≥13 mm numa atleta do sexo feminino, deve levantar suspeita de patologia.", 2)
Q(T, M + " cap. 5", "Numa atleta do sexo feminino, qual espessura parietal do VE deve levar a investigar miocardiopatia hipertrófica?",
  "≥ 13 mm", ["≥ 9 mm", "≥ 11 mm se a cavidade for > 50 mm", "Só ≥ 18 mm"],
  "A remodelagem nas mulheres é menos pronunciada: raramente ultrapassam 11 mm. Um valor ≥13 mm é invulgar como adaptação fisiológica.", 2)
Q(T, M + " cap. 40", "Qual destes achados favorece 'coração de atleta' em vez de miocardiopatia hipertrófica num atleta com septo de 14 mm?",
  "Diâmetro telediastólico do VE > 54 mm com função diastólica normal", ["Ondas T negativas profundas em V5–V6", "Realce tardio de gadolínio na junção do VD", "Gradiente intraventricular dinâmico de 40 mmHg"],
  "Cavidade aumentada, e' normal, VO₂máx elevado e regressão com o destreino favorecem adaptação fisiológica. TWI lateral, LGE e obstrução sugerem doença.", 2)
Q(T, M + " cap. 40", "No diagnóstico diferencial da zona cinzenta, ao fim de quanto tempo de destreino se espera regressão da hipertrofia fisiológica?",
  "Cerca de 3 meses", ["1 semana", "12 a 18 meses", "A hipertrofia fisiológica não regride"],
  "A espessura parietal fisiológica diminui tipicamente 2–5 mm em cerca de 3 meses de destreino. Na MCH não regride. Na prática o destreino é difícil de impor em atletas de elite.", 2)
Q(T, M + " cap. 40", "Uma prova de esforço cardiorrespiratória com VO₂máx > 50 mL/kg/min (ou > 120% do previsto) num atleta da zona cinzenta sugere:",
  "Adaptação fisiológica", ["Miocardiopatia hipertrófica obstrutiva", "Miocardiopatia restritiva", "Sobrecarga de pressão por hipertensão"],
  "Na miocardiopatia hipertrófica a capacidade funcional costuma estar reduzida. Um VO₂máx muito alto pesa a favor de coração de atleta.", 2)
Q(T, M + " cap. 5", "Num atleta de endurance com VD dilatado, o achado que mais sugere cardiomiopatia arritmogénica em vez de adaptação é:",
  "Alteração regional da contractilidade do VD (acinesia/discinesia/aneurisma)", ["VD e VE dilatados de forma proporcional", "Aumento do diâmetro do trato de saída do VD", "Bradicardia sinusal de 45 bpm"],
  "A remodelagem fisiológica é global, simétrica e com contratilidade regional normal. Alterações segmentares do VD são critério major de CAVD.")
Q(T, M + " cap. 21", "Hipertrabeculação do VE num atleta assintomático, com fração de ejeção normal e sem antecedentes familiares, deve ser interpretada como:",
  "Provável achado fisiológico, sem necessidade de restrição", ["Miocárdio não compactado com indicação de CDI", "Contraindicação absoluta para desporto competitivo", "Indicação para anticoagulação"],
  "Até cerca de 1 em cada 5 atletas tem hipertrabeculação e quase 1 em 10 cumpre critérios ecográficos de não compactação. Isolada e com função normal, não traduz doença.", 2)
Q(T, M + " cap. 42", "Após uma maratona, a elevação transitória de troponina em atletas assintomáticos:",
  "É frequente e geralmente benigna", ["Indica sempre enfarte tipo 1", "Obriga a coronariografia urgente", "Só ocorre em atletas com doença coronária"],
  "A libertação de troponina após esforço prolongado é comum e normaliza em 24–72 h. Sintomas, alterações de ECG ou valores muito elevados exigem avaliação.")
Q(T, M + " cap. 4", "Durante o exercício dinâmico (ex.: corrida), a resposta tensional normal é:",
  "Subida da pressão sistólica com diastólica estável ou ligeiramente descida", ["Subida marcada da sistólica e da diastólica", "Descida da pressão sistólica", "Pressões inalteradas"],
  "No exercício dinâmico a vasodilatação muscular baixa a resistência periférica. No esforço estático/isométrico sobem ambas (sobrecarga de pressão).")
Q(T, ESC20, "As recomendações ESC 2020 classificam os desportos em quatro grupos. Quais?",
  "Habilidade, potência, misto e endurance", ["Contacto, não contacto, aquático e de inverno", "Estático baixo, médio e alto + dinâmico", "Amador, semi-profissional, profissional e masters"],
  "A ESC 2020 trocou a matriz estático/dinâmico de Mitchell por quatro grupos práticos: habilidade (skill), potência (power), misto e endurance.")
Q(T, M + " cap. 3", "Num sprint máximo de 8–10 segundos, o sistema energético predominante é:",
  "ATP-fosfocreatina", ["Fosforilação oxidativa de ácidos gordos", "Glicólise aeróbia exclusiva", "Cetogénese"],
  "As reservas de ATP-PCr sustentam esforços máximos de cerca de 10 s. A glicólise anaeróbia domina até ~2 min e a via oxidativa a partir daí.")
Q(T, M + " cap. 42", "Nos atletas de endurance veteranos, o aumento do risco de fibrilhação auricular associa-se sobretudo a:",
  "Dilatação auricular, tónus vagal elevado, fibrose e inflamação", ["Hipertiroidismo induzido pelo treino", "Hipocaliémia crónica", "Doença valvular reumática"],
  "A relação entre volume de treino de endurance e FA parece seguir uma curva em U. A remodelagem auricular e vagal é central.")
Q(T, MAS, "Em atletas masters de endurance, comparando com sedentários de risco semelhante, os estudos mostram:",
  "Mais calcificação coronária, mas com placas predominantemente calcificadas", ["Ausência total de aterosclerose", "Mais placas moles e mistas", "Menor prevalência de calcificação coronária em todos os casos"],
  "O treino de longa duração associa-se a scores de cálcio mais elevados, mas com placas mais calcificadas, consideradas mais estáveis. O significado prognóstico continua em estudo.", 3)
Q(T, MAS, "Segundo o consenso EAPC/ACC 2026, um 'atleta masters' é definido como:",
  "Indivíduo com ≥ 35 anos que pratica regularmente desporto competitivo ou exercício recreativo de alta intensidade", ["Qualquer atleta com mais de 60 anos", "Atleta federado com mais de 10 anos de carreira", "Indivíduo com ≥ 50 anos com doença coronária conhecida"],
  "Neste grupo, a doença coronária é a principal causa de paragem cardíaca súbita, e é preciso distinguir remodelagem fisiológica de doença oculta.")
Q(T, MAS, "Segundo o consenso EAPC/ACC 2026, a prova de esforço num atleta masters deve idealmente:",
  "Ser específica da modalidade e atingir a exaustão ou reproduzir os sintomas", ["Parar aos 85% da FC máxima teórica", "Ser substituída por prova farmacológica", "Usar sempre o protocolo de Bruce standard"],
  "Protocolos standard ou farmacológicos podem não reproduzir as exigências fisiológicas do atleta. O objetivo é esforço máximo ou reprodução dos sintomas.", 2)

# ---------------------------------------------------------------- 2. Morte súbita no desporto
T = 2
Q(T, M + " cap. 7", "A incidência estimada de morte súbita cardíaca em atletas jovens competitivos situa-se, na maioria das séries, em:",
  "Cerca de 1–2 por 100 000 atletas-ano (variável entre séries)", ["1 por 100 atletas-ano", "1 por 1000 atletas-ano", "1 por 10 milhões de atletas-ano"],
  "A incidência varia com o método de recolha, o sexo, a etnia e a modalidade. É superior em homens, atletas negros e em certas modalidades (ex.: basquetebol masculino na NCAA).")
Q(T, M + " cap. 7", "Que subgrupo apresenta maior risco de morte súbita nos dados da NCAA norte-americana?",
  "Basquetebolistas masculinos, sobretudo atletas negros", ["Nadadoras femininas", "Golfistas masculinos", "Atletas de tiro com arco"],
  "Nos dados da NCAA, a incidência no basquetebol masculino é várias vezes superior à média. Os atletas negros têm risco mais elevado.")
Q(T, M + " cap. 18", "Em séries recentes de autópsia (ex.: Reino Unido), o achado mais frequente na morte súbita de atletas jovens é:",
  "Coração estruturalmente normal (síndrome de morte súbita arrítmica)", ["Enfarte agudo do miocárdio", "Dissecção da aorta", "Estenose aórtica"],
  "Em séries como a de Finocchiaro (2016), cerca de 40% tinham coração normal na autópsia, sugerindo canalopatia ou arritmia primária. Daí a importância da autópsia molecular e do rastreio familiar.", 2)
Q(T, M + " cap. 7", "Em atletas com mais de 35 anos, a causa mais frequente de morte súbita durante o exercício é:",
  "Doença coronária aterosclerótica", ["Miocardiopatia hipertrófica", "Síndrome de Brugada", "Commotio cordis"],
  "A partir dos 35 anos predomina a doença coronária, daí a importância da avaliação do risco cardiovascular nos atletas masters.")
Q(T, M + " cap. 8", "No Véneto (Itália), a introdução do rastreio pré-participação com ECG associou-se a uma redução da morte súbita em atletas de aproximadamente:",
  "89%", ["10%", "35%", "Nenhuma redução"],
  "Corrado et al. (JAMA 2006): a incidência baixou de 3,6 para 0,4/100 000 pessoas-ano. A redução deveu-se sobretudo a menos mortes por miocardiopatias.", 2)
Q(T, M + " cap. 31", "Na commotio cordis, a fibrilhação ventricular é desencadeada por um impacto torácico:",
  "Durante a fase ascendente da onda T (janela vulnerável de ~10–30 ms)", ["Durante a onda P", "Durante o QRS", "Em qualquer fase do ciclo, desde que forte"],
  "O impacto sobre o coração na janela vulnerável da repolarização desencadeia FV. Velocidades de projétil ~65 km/h são as mais arritmogénicas.", 2)
Q(T, M + " cap. 31", "Qual é a medida com mais impacto na sobrevivência da commotio cordis?",
  "RCP e desfibrilhação imediatas com DAE", ["Administração de amiodarona IV", "Transporte imediato sem manobras", "Aplicação de gelo no tórax"],
  "A sobrevivência subiu muito nos registos recentes graças ao reconhecimento rápido, RCP precoce e DAE. Coletes protetores reduzem, mas não eliminam, o risco.")
Q(T, M + " cap. 18", "Qual é a definição clássica de morte súbita cardíaca?",
  "Morte natural inesperada por causa cardíaca, até 1 h após o início dos sintomas (ou nas 24 h após ser visto bem, se não presenciada)", ["Qualquer morte durante a prática desportiva", "Morte nas 72 h após um enfarte", "Morte por trauma torácico"],
  "A definição exige causa cardíaca presumida e evolução rápida. Nas mortes não presenciadas usa-se a janela de 24 h.")
Q(T, ZOR, "A cicatriz não isquémica do VE (NILVS) tem sido reconhecida como causa de morte súbita relacionada com o exercício. O seu achado típico é:",
  "Realce tardio subepicárdico/mesocárdico na parede lateral do VE na RMC", ["Hipertrofia septal assimétrica > 15 mm no eco", "Onda épsilon em V1", "Aneurisma apical do VD"],
  "O ecocardiograma e o ECG são frequentemente normais. A suspeita surge de EV com morfologia de BRD e eixo superior, sobretudo induzidas pelo esforço.", 2)
Q(T, M + " cap. 26", "No síndrome do QT longo tipo 1 (KCNQ1), o desencadeante típico de arritmia é:",
  "Exercício, sobretudo natação", ["Estímulos auditivos súbitos (despertador)", "Sono e repouso", "Febre"],
  "LQT1: exercício/natação. LQT2: estímulos auditivos e período pós-parto. LQT3: repouso e sono.")
Q(T, M + " cap. 27", "Na síndrome de Brugada, os eventos arrítmicos ocorrem tipicamente:",
  "Em repouso, durante o sono ou com febre", ["No pico do exercício intenso", "Após ingestão de bebidas frias", "Só durante a natação"],
  "O padrão tipo 1 acentua-se com tónus vagal e febre. Tratar a febre de forma agressiva é uma recomendação central.")
Q(T, M + " cap. 33", "Um atleta com traço falciforme colapsa durante treino intenso em altitude, consciente, com fraqueza muscular marcada. A hipótese mais provável é:",
  "Colapso por falciformação induzida pelo esforço (rabdomiólise)", ["Commotio cordis", "Síndrome de Brugada", "Tamponamento cardíaco"],
  "A falciformação induzida pelo esforço surge com esforço máximo, calor, desidratação e altitude. O atleta costuma estar inicialmente consciente, ao contrário da paragem cardíaca.", 2)
Q(T, M + " cap. 33", "Corredor de maratona colapsa após a meta com temperatura retal de 41 °C, confusão e pele quente. O tratamento prioritário é:",
  "Imersão em água fria no local ('arrefecer primeiro, transportar depois')", ["Transporte imediato sem arrefecimento", "Paracetamol IV e observação", "Soro hipotónico IV rápido"],
  "No golpe de calor de esforço, arrefecer rapidamente por imersão reduz drasticamente a mortalidade. Cada minuto acima de 40 °C aumenta o dano de órgão.", 2)
Q(T, M + " cap. 33", "Na hiponatrémia associada ao exercício (maratonas/ultras), o principal mecanismo é:",
  "Ingestão excessiva de líquidos hipotónicos com secreção inapropriada de ADH", ["Perda excessiva de sódio no suor sem ingestão de água", "Insuficiência suprarrenal aguda", "Rabdomiólise"],
  "Beber em excesso é o principal fator de risco. Nos casos graves (confusão, convulsões) usa-se soro salino hipertónico, nunca soro hipotónico.", 2)
Q(T, M + " cap. 25", "A anomalia coronária congénita associada a maior risco de morte súbita durante o exercício é:",
  "Coronária esquerda com origem no seio direito e trajeto interarterial", ["Coronária direita com origem alta no seio direito", "Artéria circunflexa com origem na coronária direita e trajeto retroaórtico", "Dupla descendente anterior"],
  "O trajeto entre a aorta e a artéria pulmonar, muitas vezes com segmento intramural e óstio em fenda, pode comprimir a artéria durante o esforço.")
Q(T, M + " cap. 7", "A maioria das mortes súbitas relacionadas com o desporto na população geral ocorre em:",
  "Praticantes recreativos de meia-idade, sobretudo homens", ["Atletas olímpicos jovens", "Mulheres atletas profissionais", "Crianças com menos de 10 anos"],
  "Em números absolutos, a maioria dos eventos acontece em praticantes recreativos de meia-idade, quase sempre por doença coronária.")
Q(T, M + " cap. 29", "Atleta de 15 anos com síncope durante uma discussão emocional e durante corrida. ECG de repouso normal. O diagnóstico a excluir primeiro é:",
  "Taquicardia ventricular polimórfica catecolaminérgica (TVPC)", ["Síncope vasovagal clássica", "Síndrome de Brugada", "Hipotensão ortostática"],
  "Na TVPC o ECG de repouso é normal e a arritmia surge com esforço ou emoção. A prova de esforço é o exame chave.")

# ---------------------------------------------------------------- 3. Rastreio pré-participação
T = 3
Q(T, ESC20, "O modelo europeu de rastreio pré-participação (ESC) inclui:",
  "História clínica, exame físico e ECG de 12 derivações", ["Só história clínica e exame físico", "Ecocardiograma obrigatório em todos", "RMC cardíaca de rotina"],
  "O ECG aumenta a sensibilidade para miocardiopatias, canalopatias e pré-excitação. O modelo americano clássico assenta em 14 elementos de história e exame físico.")
Q(T, M + " cap. 8", "Isoladamente, a história e o exame físico como métodos de rastreio têm:",
  "Sensibilidade baixa para doenças associadas a morte súbita", ["Sensibilidade superior à do ECG", "Especificidade de 100%", "Valor preditivo positivo muito alto"],
  "Muitas doenças (ex.: MCH não obstrutiva, LQTS, WPW) são silenciosas ao exame físico. O ECG interpretado com critérios modernos aumenta a deteção.")
Q(T, M + " cap. 8", "Qual destes sintomas tem MAIOR valor de alarme numa entrevista pré-participação?",
  "Síncope durante o esforço", ["Síncope ao ver sangue", "Tonturas ao levantar rápido de manhã", "Cansaço na semana após um jogo"],
  "A síncope no esforço sugere causa arrítmica ou obstrutiva e exige avaliação completa. A síncope pós-esforço imediata é mais frequentemente vasovagal.")
Q(T, M + " cap. 8", "No exame físico, um sopro sistólico que aumenta com a manobra de Valsalva ou ao passar de cócoras para de pé sugere:",
  "Miocardiopatia hipertrófica obstrutiva", ["Estenose aórtica valvular", "Sopro inocente de fluxo", "Comunicação interventricular"],
  "A redução da pré-carga (Valsalva, ortostatismo) aumenta a obstrução dinâmica e o sopro. Na estenose aórtica o sopro diminui.")
Q(T, M + " cap. 8", "Um atraso radiofemoral palpável num jovem atleta hipertenso sugere:",
  "Coartação da aorta", ["Síndrome de Marfan", "Estenose da artéria renal", "Feocromocitoma"],
  "Na coartação a pressão é maior nos membros superiores que nos inferiores e os pulsos femorais estão fracos ou atrasados.")
Q(T, M + " cap. 8", "No questionário pré-participação, o antecedente familiar relevante inclui morte súbita ou inesperada de familiar por causa cardíaca antes dos:",
  "50 anos", ["80 anos", "70 anos", "Antecedentes familiares não são relevantes"],
  "A AHA usa < 50 anos. O documento italiano de Zorzi 2023 define morte súbita prematura como < 40 anos nos homens e < 50 nas mulheres. Termos como 'ataque cardíaco' numa pessoa jovem podem ocultar uma morte súbita.")
Q(T, M + " cap. 10", "A principal razão para usar critérios específicos de interpretação do ECG em atletas é:",
  "Reduzir falsos positivos ligados à remodelagem fisiológica sem perder doença", ["Aumentar o número de ecocardiogramas", "Dispensar o exame físico", "Detetar doença coronária em jovens"],
  "Os critérios ESC de 2010 tinham até ~17% de falsos positivos. Os Critérios Internacionais baixaram esse valor para cerca de 3% ou menos, mantendo a sensibilidade.")
Q(T, AHA25, "A declaração AHA/ACC 2025 sobre desporto competitivo em atletas com doença cardiovascular enfatiza:",
  "Decisão partilhada informada entre atleta e clínico experiente", ["Desqualificação automática perante qualquer doença cardíaca", "Decisão exclusiva do clube ou federação", "Decisão baseada só em testes genéticos"],
  "A declaração substituiu a de 2014/2015 e reconhece que muitos atletas com doença podem participar em segurança após avaliação especializada e decisão partilhada.")
Q(T, AHA25, "A declaração AHA/ACC 2025 é composta por quantas secções temáticas?",
  "11", ["3", "25", "6"],
  "Inclui classificação dos desportos, avaliação pré-participação, ética, miocardiopatias, miocardite/pericardite, valvulopatias, cardiopatias congénitas, aortopatias, arritmias/dispositivos, canalopatias e outras situações (atletas masters, hipertensão, fármacos, gravidez).", 3)
Q(T, ESC20, "Em praticantes masters assintomáticos com risco cardiovascular elevado que querem iniciar exercício vigoroso, a ESC 2020 recomenda considerar:",
  "Prova de esforço (ou imagem funcional) após avaliação do risco", ["Coronariografia invasiva de rotina", "Nenhuma avaliação", "Holter de 7 dias em todos"],
  "A estratificação do risco (ex.: SCORE2) orienta quem deve fazer prova de esforço antes do exercício de alta intensidade.")
Q(T, M + " cap. 45", "Toda a instalação desportiva deve ter um plano de ação de emergência que:",
  "Seja escrito, ensaiado regularmente e inclua acesso rápido a um DAE", ["Exista só em competições internacionais", "Dependa só da chegada da ambulância", "Seja da responsabilidade exclusiva do atleta"],
  "O plano define papéis, comunicação, localização do DAE e acesso dos meios de emergência. Deve ser treinado pelo menos uma vez por ano.")
Q(T, M + " cap. 8", "Qual é um achado do exame físico sugestivo de síndrome de Marfan num basquetebolista alto?",
  "Envergadura dos braços > altura, aracnodactilia e luxação do cristalino", ["Baixa estatura e pescoço alado", "Xantelasmas", "Hipertrofia gengival"],
  "Ao rastrear atletas altos (basquetebol, voleibol), procurar estigmas de Marfan: palato ogival, pectus, sinal do polegar e do punho, miopia e ectopia lentis.")
Q(T, M + " cap. 9", "Uma limitação prática do rastreio com ECG é:",
  "Necessidade de médicos treinados na interpretação do ECG do atleta", ["Não detetar pré-excitação", "Exigir RMC em todos os atletas", "Ser impossível em atletas jovens"],
  "A precisão depende da experiência do intérprete. A formação e a padronização (critérios internacionais) reduzem a variabilidade entre observadores.")
Q(T, M + " cap. 8", "Durante a avaliação pré-participação, a pressão arterial deve ser medida:",
  "No braço, com braçadeira adequada à circunferência, repetindo se elevada", ["Só no membro inferior", "Imediatamente após o treino", "Só se houver sintomas"],
  "Uma braçadeira pequena em atletas com braços musculados sobrestima a pressão. Valores elevados devem ser confirmados (ex.: MAPA).")

# ---------------------------------------------------------------- 4. ECG do atleta (texto)
T = 4
Q(T, IC25, "Os Critérios Internacionais 2025 (IC25) organizam os achados do ECG do atleta em:",
  "Três níveis: verde (sem avaliação), amarelo (pode requerer avaliação) e vermelho (avaliação adicional)", ["Normal e anormal apenas", "Cinco classes de risco numéricas", "Achados major e minor como na CAVD"],
  "O IC25 substitui a categoria 'borderline' de 2017 por um nível intermédio amarelo. A presença de ≥ 2 achados amarelos, ou de história pessoal ou familiar preocupante, leva a avaliação.")
Q(T, IC25, "Segundo o IC25, a inversão da onda T em V1–V3 numa atleta do sexo feminino com ≥ 16 anos é classificada como:",
  "Amarelo – pode requerer avaliação", ["Verde – variante normal", "Vermelho – desqualificação", "Achado sem significado em qualquer idade"],
  "Esta é uma das novidades do IC25. Em atletas com menos de 16 anos, a TWI V1–V3 (padrão juvenil) continua a ser verde.", 2)
Q(T, IC25, "O padrão de repolarização precoce anterior (TWI em V1–V4 precedida de elevação do ponto J/ST convexa) é, no IC25:",
  "Verde, e foi renomeado para deixar de ser um critério baseado na raça", ["Vermelho em todos os atletas", "Amarelo apenas em atletas brancos", "Diagnóstico de CAVD"],
  "Em 2017 chamava-se 'padrão de repolarização do atleta negro'. Dados de 6177 atletas norte-americanos (seguimento de 6,4 anos) mostraram que surge em várias etnias, sem miocardiopatia nem eventos adversos.", 2)
Q(T, IC25, "Uma única extrassístole ventricular com eixo inferior num ECG de repouso é classificada no IC25 como:",
  "Amarelo", ["Verde", "Vermelho", "Irrelevante se o atleta for de endurance"],
  "Eixo inferior sugere origem no trato de saída (geralmente benigna). Eixo não-inferior, acoplamento curto (≤ 350 ms) ou ≥ 2 EV de qualquer morfologia são vermelho.", 2)
Q(T, IC25, "Segundo o IC25, uma EV é considerada de 'acoplamento curto' (vermelho) quando o intervalo desde o início do QRS anterior é:",
  "≤ 350 ms", ["≤ 600 ms", "≤ 1000 ms", "≥ 500 ms"],
  "As EV de acoplamento curto começam perto do pico da onda T anterior (R sobre T) e podem desencadear FV idiopática.", 3)
Q(T, IC25, "No IC25, o bloqueio completo de ramo direito com QRS < 140 ms é:",
  "Verde – sem avaliação adicional", ["Vermelho", "Amarelo obrigatório", "Critério de Brugada"],
  "O BCRD com QRS ≥ 140 ms passa a vermelho, e o BCRD de 120–139 ms com TWI até V4 também é anormal. Em 2017 o BCRD era 'borderline'.", 2)
Q(T, IC25, "Qual destes achados é 'vermelho' (avaliação adicional) segundo o IC25?",
  "Inversão de T em DI, aVL e V5–V6", ["Repolarização precoce inferolateral", "BAV de 1.º grau com PR de 240 ms", "Critério de voltagem isolado para HVE"],
  "A TWI lateral associa-se a miocardiopatias. Exige eco e RMC com gadolínio, mesmo com eco normal, e seguimento seriado.")
Q(T, IC17 + " / " + IC25, "Num atleta com inversão de T lateral e ecocardiograma normal, o passo seguinte recomendado é:",
  "RMC com realce tardio de gadolínio", ["Alta sem seguimento", "Repetir ECG só daqui a 5 anos", "Iniciar beta-bloqueante"],
  "A TWI lateral pode preceder em anos o fenótipo de miocardiopatia. A RMC deteta hipertrofia apical, fibrose ou cicatriz que o eco pode falhar. Se for normal, manter seguimento.", 2)
Q(T, IC25, "Definição de onda Q patológica no ECG do atleta segundo o IC25:",
  "Q/R ≥ 0,25 ou duração ≥ 40 ms em ≥ 2 derivações contíguas (excluindo aVR, III e V1)", ["Qualquer onda Q em DIII", "Onda Q ≥ 1 mm em aVR", "Q/R ≥ 0,05 numa derivação"],
  "Ondas Q isoladas em DIII e aVR são normais, e no IC25 a V1 saiu da definição: as Q pseudo-septais em V1–V2 não são patológicas. Q patológicas sugerem miocardiopatia ou enfarte prévio. Atenção à pré-excitação, que pode simular Q.", 2)
Q(T, IC17, "Qual é o limiar de QTc (Bazett) considerado anormal num atleta do sexo masculino?",
  "≥ 470 ms", ["≥ 400 ms", "≥ 440 ms", "≥ 520 ms"],
  "≥ 470 ms em homens e ≥ 480 ms em mulheres. Um QTc ≥ 500 ms é fortemente sugestivo de SQTL. Medir com FC entre 60 e 90 bpm, porque a fórmula de Bazett erra nos extremos.", 2)
Q(T, IC17, "Em atletas com bradicardia marcada (ex.: 42 bpm), a medição do QTc deve:",
  "Ser repetida após exercício ligeiro, com FC entre 60 e 90 bpm", ["Usar a fórmula de Bazett sem correção", "Ser ignorada", "Fazer-se só em DIII"],
  "A fórmula de Bazett subcorrige o QT na bradicardia e sobrecorrige na taquicardia. Medir em DII ou V5, pelo método da tangente.", 3)
Q(T, IC17, "Depressão do segmento ST de que grau, em ≥ 2 derivações contíguas, é considerada anormal no atleta?",
  "≥ 0,5 mm", ["≥ 5 mm apenas", "Qualquer valor em aVR", "Só se acompanhada de dor"],
  "A depressão de ST não é uma adaptação ao treino e exige investigação (miocardiopatia, isquemia).")
Q(T, IC17, "Um intervalo PR ≥ 400 ms num atleta assintomático deve ser considerado:",
  "Anormal – requer avaliação", ["Variante normal do treino", "Sempre BAV de 2.º grau", "Indicação imediata para pacemaker"],
  "O BAV de 1.º grau é normal até 399 ms. A partir de 400 ms sugere doença do sistema de condução e justifica avaliação (ex.: Holter, prova de esforço).", 2)
Q(T, IC17, "Qual das seguintes alterações do ECG é uma adaptação fisiológica ao treino?",
  "BAV de 2.º grau Mobitz I (Wenckebach) em repouso", ["BAV de 2.º grau Mobitz II", "Bloqueio completo de ramo esquerdo", "Onda épsilon"],
  "O Mobitz I resulta do tónus vagal e desaparece com o esforço. O Mobitz II e o BAV completo nunca são adaptativos.")
Q(T, IC17, "Num atleta com Mobitz I em repouso, o que é esperado durante a prova de esforço?",
  "Normalização da condução AV com o aumento da FC", ["Progressão para BAV completo", "Aparecimento de BCRE", "Prolongamento do PR"],
  "O bloqueio vagal desaparece com a retirada vagal e a ativação simpática. A persistência ou agravamento com o esforço sugere doença infranodal.", 2)
Q(T, IC17, "O padrão de Brugada tipo 1 no ECG caracteriza-se por:",
  "Elevação do ST ≥ 2 mm em 'coved' (convexa) seguida de T negativa em V1–V2", ["Elevação do ST em sela com T positiva", "Depressão do ST difusa", "Onda delta com PR curto"],
  "O tipo 1 é diagnóstico. Registar V1–V2 no 2.º e 3.º espaços intercostais aumenta a deteção. O padrão em sela (tipo 2) não é diagnóstico.", 2)
Q(T, IC25, "Segundo o IC25 (2026), a onda épsilon:",
  "Deixou de ser critério de classificação por ter grande variabilidade entre observadores", ["É critério maior de CAVD no IC25", "Continua a ser vermelha em qualquer atleta", "Foi substituída pela fragmentação do QRS como critério"],
  "Traduz ativação tardia do VD e surge em fases avançadas de CAVD. No IC25 não é usada como critério isolado.", 2)
Q(T, IC17, "A baixa voltagem do QRS nas derivações dos membros (< 0,5 mV em todas) num atleta deve sugerir:",
  "Possível miocardiopatia (ex.: CAVD com envolvimento do VE ou NILVS)", ["Hipertrofia fisiológica", "Bradicardia vagal", "Pré-excitação"],
  "O atleta tem tipicamente voltagens altas. O IC25 coloca a baixa voltagem no nível amarelo e Zorzi 2023 considera-a sinal de alerta em atletas com EV.", 2)
Q(T, IC17, "Critério de pré-excitação ventricular (padrão WPW) no ECG:",
  "PR < 120 ms com onda delta e QRS ≥ 120 ms", ["PR > 200 ms com QRS estreito", "Ondas P invertidas em DII", "Elevação de ST em V1"],
  "Num atleta, a pré-excitação exige estratificação do risco da via acessória.")
Q(T, IC17, "A repolarização precoce inferolateral (elevação do ponto J com entalhe/empastamento) num atleta assintomático é:",
  "Variante normal comum, relacionada com o treino", ["Sempre síndrome de onda J maligna", "Indicação para CDI", "Equivalente de Brugada"],
  "Está presente em até cerca de 1/3 a 2/3 dos atletas. Só tem relevância se houver síncope arrítmica ou PCR, ou história familiar de FV idiopática.")
Q(T, IC17, "Critério de voltagem isolado de HVE (Sokolow-Lyon) num atleta, sem outras alterações, deve ser:",
  "Considerado normal e não investigado", ["Investigado sempre com eco e RMC", "Tratado com IECA", "Interpretado como MCH"],
  "As voltagens altas isoladas são um achado frequente no atleta. A MCH raramente causa só voltagem aumentada: costuma ter TWI, depressão de ST ou ondas Q.")
Q(T, IC17, "Inversão da onda T em V1–V3 numa atleta de 14 anos, com o resto do ECG normal:",
  "Padrão juvenil normal (< 16 anos)", ["Diagnóstico de CAVD", "Indicação para RMC obrigatória", "Brugada tipo 2"],
  "O padrão juvenil persiste até ao fim da puberdade. Depois dos 16 anos, a TWI em V1–V3 passa a ser avaliada pelos critérios de adulto: amarela nas atletas femininas.")
Q(T, IC25, "Segundo o IC25, quando há dois ou mais achados amarelos no mesmo ECG, a conduta é:",
  "Avaliação adicional", ["Ignorar, porque cada um isolado é benigno", "Desqualificação imediata", "Repetir o ECG só daqui a 2 anos"],
  "Achados amarelos combinados aumentam a probabilidade de doença, tal como acontecia com dois achados borderline nos critérios de 2017.", 2)
Q(T, IC25, "Segundo os autores do IC25, quantas EV de qualquer morfologia num ECG de repouso justificam avaliação adicional (vermelho)?",
  "2 ou mais", ["10 ou mais", "Só ≥ 30/hora no Holter", "Nunca justificam"],
  "Em 2017 o limite era ≥ 2 EV no traçado. O IC25 acrescenta que até uma única EV é vermelha se tiver eixo não-inferior ou acoplamento curto.", 2)

# ---------------------------------------------------------------- 5. Extrassístoles e arritmias ventriculares (Zorzi 2023)
T = 5
Q(T, ZOR, "Em que percentagem de atletas são registadas EV no rastreio que inclui ECG de repouso e de esforço?",
  "5–10%", ["< 0,1%", "40–50%", "> 80%"],
  "As EV são frequentes e a prevalência aumenta com a idade. Por isso a estratificação do risco tem de ser custo-efetiva.")
Q(T, ZOR, "Qual é o mecanismo mais frequente das EV em corações estruturalmente normais (ex.: trato de saída)?",
  "Automatismo aumentado / atividade desencadeada", ["Reentrada em cicatriz", "Reentrada de fase 2", "Pré-excitação"],
  "As EV do trato de saída resultam tipicamente de atividade desencadeada mediada por cálcio. A reentrada é mais típica de cicatriz.", 2)
Q(T, ZOR, "EV com morfologia de BCRE, eixo inferior e transição precordial depois de V3 têm origem provável em:",
  "Trato de saída do ventrículo direito", ["Parede lateral do VE", "Fascículo posterior esquerdo", "Ápex do VD"],
  "Origem infundibular direita: geralmente idiopática e com baixa probabilidade de doença, se os exames de 1.ª linha forem normais.")
Q(T, ZOR, "EV com morfologia de BRD incompleto e eixo superior, QRS relativamente estreito, têm provável origem:",
  "No fascículo posterior do ramo esquerdo (EV fascicular)", ["No trato de saída do VD", "Na parede livre do VD", "No seio coronário"],
  "As EV fasciculares são comuns em crianças e tendem a desaparecer com a puberdade. Com origem no fascículo anterior, o eixo é inferior.", 2)
Q(T, ZOR, "Segundo Zorzi 2023, a morfologia de EV mais preocupante é:",
  "QRS positivo em V1 e aVR e negativo em aVF (parede lateral do VE)", ["BCRE com eixo inferior", "BRD incompleto com eixo superior e QRS estreito", "Positiva em todas as precordiais com eixo inferior"],
  "Esta morfologia aponta para a parede lateral do VE, localização típica da cicatriz não isquémica (NILVS).", 2)
Q(T, ZOR, "Que exames de 1.ª linha devem ser feitos a todos os atletas com EV recém-diagnosticadas, mesmo com baixa carga?",
  "História, exame físico, análises, ECG, prova de esforço máxima, Holter 24 h e ecocardiograma", ["Apenas ECG de repouso", "RMC e teste genético em todos", "Estudo eletrofisiológico invasivo"],
  "As análises incluem hemograma, eletrólitos, marcadores inflamatórios e função tiroideia. Os exames de 2.ª linha ficam para atletas com características de alto risco ou exames de 1.ª linha anormais.")
Q(T, ZOR, "Segundo Zorzi 2023, a prova de esforço num atleta com EV deve ser:",
  "Máxima, até à exaustão do atleta", ["Interrompida aos 85% da FC máxima teórica", "Submáxima por segurança", "Substituída por dobutamina"],
  "A prova deve ser máxima, não limitada a uma FC alvo. Não há evidência que favoreça um protocolo específico.", 2)
Q(T, ZOR, "O Holter de 24 h num atleta com EV deve, idealmente:",
  "Incluir uma sessão de treino de alta intensidade na sua modalidade e usar 12 derivações", ["Ser feito em repouso absoluto", "Ter apenas 1 derivação", "Excluir o período noturno"],
  "O registo de 12 derivações permite avaliar a morfologia das EV. O relatório deve descrever número, distribuição circadiana, relação com o exercício, complexidade e número de morfologias.", 2)
Q(T, ZOR, "Qual destas características das EV é de BAIXO risco?",
  "Monomórficas, que diminuem ou desaparecem com o esforço", ["Polimórficas", "Pares com intervalo RR curto", "Que aumentam com o esforço e são reprodutíveis"],
  "Nenhuma característica isolada tem alta precisão. Na CAVD as EV também podem ser suprimidas pelo esforço.")
Q(T, ZOR, "Num atleta com EV de alto risco e ecocardiograma normal, Zorzi 2023 recomenda:",
  "RMC mesmo com eco normal", ["Alta clínica, porque o eco é normal", "Ablação imediata", "Teste genético antes de qualquer imagem"],
  "O eco não caracteriza o tecido e pode falhar substratos como miocardite ou NILVS. A RMC deve ser feita em centros com experiência em atletas.")
Q(T, ZOR, "Que discrepância típica deve fazer o cardiologista desportivo duvidar de um achado ligeiro na RMC?",
  "Pequena cicatriz inferolateral do VE num atleta com EV monomórficas isoladas do trato de saída do VD", ["LGE subepicárdico lateral num atleta com EV de BRD e eixo superior", "Dilatação do VD com acinesia regional num atleta com EV de BCRE e eixo superior", "LGE septal numa MCH com TWI lateral"],
  "Os achados da RMC devem ser coerentes com a morfologia das EV. Uma cicatriz que não explica a origem das EV pode ser incidental ou um falso positivo.", 3)
Q(T, ZOR, "Na TVPC, as EV começam tipicamente a partir de uma FC de cerca de:",
  "120 bpm, aumentando em número e complexidade com a FC", ["40 bpm em repouso", "200 bpm apenas", "Só na recuperação"],
  "A taquicardia ventricular bidirecional (rotação de 180° do eixo batimento a batimento) é típica. O Holter durante o treino ajuda nos atletas que não atingem a FC máxima na prova.")
Q(T, ZOR, "Quando há suspeita clínica de TVPC, o teste genético:",
  "Está indicado, com rendimento diagnóstico > 70%", ["Nunca está indicado", "Só se faz após um evento", "Substitui a prova de esforço"],
  "O gene mais frequente é o do recetor de rianodina 2 (RYR2). Menos vezes, a calsequestrina (CASQ2) e a triadina.", 2)
Q(T, ZOR, "Num atleta com EV mas sem outras características clínicas de doença, o teste genético molecular:",
  "Não é recomendado", ["É obrigatório", "Deve preceder o ECG", "Deve ser repetido anualmente"],
  "Só depois de fenotipagem completa, quando a probabilidade de doença hereditária é razoável. Variantes de significado incerto podem gerar ansiedade e decisões erradas.", 2)
Q(T, ZOR, "Na fibrilhação ventricular idiopática desencadeada por EV de acoplamento curto, a origem mais frequente dessas EV é:",
  "Sistema de Purkinje (até 93% dos casos)", ["Trato de saída do VE", "Aurícula esquerda", "Nó AV"],
  "Menos vezes vêm do miocárdio ventricular (TSVD, músculos papilares). O gene DPP6 é o mais implicado nas formas familiares.", 3)
Q(T, ZOR, "Que carga de EV pode causar cardiomiopatia induzida por EV?",
  "Muito elevada (> 10–20% dos batimentos)", ["Qualquer EV isolada", "< 0,1%", "Só EV durante o sono"],
  "Atletas com EV idiopáticas muito frequentes devem manter vigilância ecocardiográfica para detetar disfunção progressiva do VE.")
Q(T, ZOR, "Sobre o tratamento das EV em atletas, qual afirmação está correta?",
  "Antiarrítmicos e ablação não melhoram a sobrevida; tratam-se sobretudo sintomas ou disfunção induzida por EV", ["A ablação é obrigatória em todos os atletas com EV", "Os antiarrítmicos de classe IC são seguros na cardiopatia estrutural", "Os beta-bloqueantes melhoram o desempenho em endurance"],
  "Quando há indicação, a ablação é geralmente preferível aos fármacos, sobretudo nas EV monomórficas. Na doença estrutural, o tratamento dirige-se à doença de base, incluindo CDI quando indicado.", 2)
Q(T, ZOR, "Porque é que os beta-bloqueantes exigem cuidado num atleta de tiro com arco?",
  "São considerados doping nessa modalidade e têm de ser declarados", ["Causam taquicardia", "Aumentam o desempenho de endurance", "São proibidos em todas as modalidades"],
  "Os beta-bloqueantes são proibidos em certos desportos de precisão (ex.: tiro, tiro com arco). Em endurance reduzem a FC máxima e o desempenho.", 2)
Q(T, ZOR, "Num atleta júnior com EV idiopáticas frequentes, a atitude geralmente razoável é:",
  "Vigilância ('observar e esperar'), porque podem diminuir com a puberdade", ["Ablação imediata", "Proibição definitiva do desporto", "Amiodarona profilática"],
  "Em muitos atletas juniores, as EV diminuem com o desenvolvimento pubertário.")
Q(T, ZOR, "Segundo Zorzi 2023, a angio-TC coronária num atleta com EV está indicada sobretudo:",
  "Em atletas masters (> 40 anos H, > 50 anos M) com suspeita de doença coronária e em jovens com suspeita de anomalia coronária", ["Em todos os atletas com uma EV", "Para medir a espessura septal", "Para substituir o ECG"],
  "Nos jovens, a primeira triagem de anomalias coronárias faz-se por eco. A angio-TC confirma ou é usada logo se a probabilidade clínica for alta.", 2)
Q(T, ZOR, "Que tipo de ponte miocárdica é considerado 'clinicamente maligno'?",
  "Ponte da DA longa (> 1 cm) e profunda (≥ 3 mm)", ["Qualquer ponte superficial curta", "Ponte na coronária direita distal", "Ponte detetada só na autópsia"],
  "As pontes são muito frequentes e geralmente benignas. As longas e profundas da DA podem causar isquemia de esforço.", 3)
Q(T, ZOR, "No subgrupo de atletas com AV sem diagnóstico após investigação não invasiva completa, a biópsia guiada por mapeamento de voltagem permitiu reclassificar o diagnóstico em cerca de:",
  "87% dos casos", ["5%", "25%", "100%"],
  "O mapeamento de voltagem endocárdica identifica regiões doentes para biópsia dirigida, com alto rendimento em doenças focais (miocardite, miocardiopatias arritmogénicas). Faz-se só em centros experientes.", 3)
Q(T, ZOR, "Segundo Zorzi 2023, em relação à elegibilidade de atletas com EV:",
  "O desporto competitivo não está contraindicado se a doença for excluída; arritmias complexas exigem decisão caso a caso", ["Qualquer EV contraindica o desporto", "Atletas com EV nunca precisam de seguimento", "A elegibilidade depende só do número de EV no Holter"],
  "Os atletas devem manter vigilância clínica, sobretudo se forem jovens (a doença pode manifestar-se mais tarde) ou se a carga for alta.")
Q(T, ZOR, "Sobre a relação entre treino e EV, os estudos de Zorzi com Holter de 24 h mostraram que:",
  "A prevalência e a carga de EV em atletas saudáveis não diferem das de sedentários", ["Os atletas têm 10 vezes mais EV", "O destreino elimina sempre as EV", "A carga de EV é proporcional à massa do VE"],
  "Não há evidência sólida de que o 'coração de atleta' aumente a carga de EV. Por isso as EV num atleta devem ser investigadas como na população geral.", 3)

# ---------------------------------------------------------------- 6. Miocardiopatias
T = 6
Q(T, ESC23, "Num adulto, a MCH define-se pela espessura parietal do VE de:",
  "≥ 15 mm, ou ≥ 13 mm se houver familiar de 1.º grau afetado, não explicada só por condições de carga", ["≥ 11 mm em qualquer caso", "≥ 20 mm obrigatoriamente", "Qualquer valor com obstrução"],
  "Na zona cinzenta do atleta (13–16 mm), a avaliação multiparamétrica (ECG, eco, RMC, PECR, genética, destreino) é decisiva.")
Q(T, ESC23, "Os genes sarcoméricos mais frequentemente implicados na MCH são:",
  "MYH7 e MYBPC3", ["SCN5A e KCNQ1", "PKP2 e DSP", "FBN1 e TGFBR2"],
  "Cerca de metade dos doentes com MCH têm uma variante sarcomérica identificável, sobretudo nestes dois genes.")
Q(T, ESC23, "Qual destes fatores entra no cálculo do HCM Risk-SCD (ESC)?",
  "Síncope inexplicada", ["Fração de ejeção > 70%", "Presença de BCRD", "VO₂máx"],
  "Variáveis: idade, espessura máxima, diâmetro da AE, gradiente máximo do TSVE, história familiar de MSC, TVNS e síncope inexplicada. LGE extenso (> 15%), FEVE < 50% e aneurisma apical são modificadores.", 2)
Q(T, ESC23, "A obstrução do TSVE na MCH é considerada presente com gradiente:",
  "≥ 30 mmHg (≥ 50 mmHg hemodinamicamente significativo)", ["≥ 5 mmHg", "≥ 100 mmHg apenas", "Qualquer gradiente com Valsalva"],
  "Pesquisar gradiente em repouso, com Valsalva e no esforço (eco de esforço em ortostatismo). Associa-se a movimento sistólico anterior (SAM) da válvula mitral.")
Q(T, ESC20 + " / " + AHA25, "Num atleta com MCH de baixo risco, sem sintomas nem obstrução significativa, a abordagem atual sobre desporto competitivo é:",
  "Pode ser considerado após avaliação especializada e decisão partilhada", ["Desqualificação automática de todos os desportos", "Liberdade total sem seguimento", "Só desportos de habilidade com beta-bloqueante obrigatório"],
  "As recomendações mais recentes afastaram-se da desqualificação automática. Evitar desportos onde uma síncope possa causar dano grave, e reavaliar anualmente.", 2)
Q(T, ESC20, "Um atleta portador de variante patogénica de MCH, mas sem fenótipo (genótipo +/fenótipo −), pode:",
  "Participar em todos os desportos, com seguimento regular", ["Nunca praticar desporto", "Fazer só desportos de habilidade", "Ter CDI profilático antes de competir"],
  "Sem expressão fenotípica, o risco é muito baixo. Recomenda-se avaliação periódica (ECG, eco ± RMC).", 2)
Q(T, ESC23, "Que fármaco inibe a miosina cardíaca e está aprovado para MCH obstrutiva sintomática?",
  "Mavacamten", ["Sotalol", "Flecainida", "Ivabradina"],
  "Os inibidores da miosina (mavacamten e, desde 2025, aficamten) reduzem o gradiente e os sintomas. Exigem vigilância da FEVE. Desidratação e vasodilatadores agravam a obstrução.", 2)
Q(T, ESC23, "Os critérios de Pádua (2020) para cardiomiopatia arritmogénica acrescentam aos critérios de 2010:",
  "Caracterização tecidular por RMC e o reconhecimento do envolvimento do VE", ["A exigência de biópsia em todos", "A exclusão do ECG", "Só critérios genéticos"],
  "Surgiram assim as formas dominante direita, biventricular e dominante esquerda.", 3)
Q(T, ESC20, "Nos portadores de variante desmossómica de CAVD, mesmo sem fenótipo, o exercício de alta intensidade/competitivo:",
  "Não é recomendado, porque acelera o fenótipo e aumenta o risco de arritmias", ["É recomendado para atrasar o fenótipo", "Não tem impacto na doença", "Só é proibido na natação"],
  "Na CAVD, o exercício de endurance de alta intensidade associa-se a expressão mais precoce e a mais arritmias ventriculares. É uma exceção à tendência liberalizadora.", 2)
Q(T, M + " cap. 20", "EV com morfologia de BCRE e eixo SUPERIOR num atleta com TWI V1–V3 sugerem:",
  "Origem no VD não infundibular, compatível com CAVD", ["EV benigna do trato de saída do VD", "EV fascicular benigna", "Artefacto"],
  "A origem no TSVD tem eixo inferior. O eixo superior com BCRE aponta para a parede inferior ou o ápex do VD, áreas típicas de CAVD.", 2)
Q(T, M + " cap. 20", "O gene mais frequentemente implicado na CAVD clássica é:",
  "PKP2 (placofilina-2)", ["MYBPC3", "KCNH2", "LMNA"],
  "Os genes desmossómicos (PKP2, DSP, DSG2, DSC2, JUP) são os principais. As variantes de DSP associam-se mais a envolvimento do VE e episódios semelhantes a miocardite.")
Q(T, M + " cap. 21", "Num atleta de endurance com VE dilatado e FEVE de 50–52% em repouso, o achado que mais favorece adaptação fisiológica é:",
  "Aumento da FEVE ≥ 10% no eco de esforço e VO₂máx normal/elevado", ["LGE mesocárdico septal", "Antecedentes familiares de MCD", "Variante LMNA"],
  "A FEVE de repouso pode ser baixa-normal em atletas muito treinados. A reserva contrátil normal e a boa capacidade aeróbia favorecem coração de atleta.", 2)
Q(T, ESC20, "Num atleta com MCD associada a variante LMNA, a recomendação é:",
  "Evitar exercício de alta intensidade, incluindo desporto competitivo", ["Participação livre", "Só natação de competição", "Desporto livre se FEVE > 40%"],
  "As variantes LMNA associam-se a arritmias malignas e morte súbita, mesmo com disfunção ligeira.", 2)
Q(T, ESC23, "A categoria 'miocardiopatia não dilatada do VE' (NDLVC), introduzida pela ESC 2023, refere-se a:",
  "Cicatriz não isquémica ou substituição gorda do VE sem dilatação, com ou sem disfunção global", ["MCH sem obstrução", "MCD com VE muito dilatado", "Miocardite aguda"],
  "Permite classificar doentes com fenótipo de cicatriz (como a NILVS do atleta) que antes ficavam sem nome. Associa-se a genes como DSP, FLNC e LMNA.", 3)
Q(T, ZOR, "Na NILVS, porque é que o ecocardiograma é muitas vezes normal?",
  "Os miócitos subepicárdicos contribuem pouco para o espessamento parietal", ["A cicatriz é sempre no VD", "A cicatriz aparece só no esforço", "O eco é mais sensível que a RMC"],
  "A cicatriz subepicárdica pouco extensa não altera a contractilidade visível. Só a RMC com LGE a deteta.", 3)
Q(T, M + " cap. 19", "Na MCH, o padrão de LGE mais típico na RMC é:",
  "Mesocárdico em placas nas zonas de maior hipertrofia e nos pontos de inserção do VD", ["Subendocárdico com distribuição coronária", "Subepicárdico na parede lateral exclusivamente", "Circunferencial difuso subendocárdico"],
  "O LGE extenso (≥ 15% da massa do VE) é modificador do risco de morte súbita.", 2)
Q(T, M + " cap. 19", "Qual é a variante de MCH que se manifesta com ondas T gigantes negativas em V4–V6 e hipertrofia limitada ao ápex?",
  "MCH apical (Yamaguchi)", ["MCH septal obstrutiva", "Amiloidose", "Doença de Fabry"],
  "O eco transtorácico pode não detetar a hipertrofia apical. A RMC é muito útil, sobretudo num atleta com TWI lateral.", 2)
Q(T, ESC23, "Num atleta com hipertrofia do VE, PR curto, proteinúria e acroparestesias, deve suspeitar-se de:",
  "Doença de Anderson-Fabry", ["Coração de atleta", "Síndrome de Marfan", "Amiloidose AL"],
  "Doença de sobrecarga lisossómica (α-galactosidase A). T1 nativo baixo na RMC é muito sugestivo.", 3)

# ---------------------------------------------------------------- 7. Canalopatias e pré-excitação
T = 7
Q(T, ESC22, "Segundo a ESC 2022, o diagnóstico de SQTL pode fazer-se com QTc de:",
  "≥ 480 ms em ECGs repetidos (ou score de Schwartz > 3)", ["≥ 420 ms numa medição", "≥ 600 ms apenas", "Qualquer QTc com síncope vasovagal"],
  "Também se diagnostica por variante patogénica, qualquer que seja o QTc. Com 460–480 ms e síncope arrítmica pode ser considerado.", 2)
Q(T, ESC22, "Na prova de esforço de um doente com suspeita de SQTL, que achado apoia o diagnóstico (score de Schwartz)?",
  "QTc ≥ 480 ms ao 4.º minuto da recuperação", ["Encurtamento normal do QT", "Bradicardia na recuperação", "Elevação do ST em V1"],
  "O QT não encurta adequadamente com a FC, sobretudo no LQT1.", 3)
Q(T, M + " cap. 26", "Nos doentes com SQTL, os beta-bloqueantes preferidos são:",
  "Nadolol ou propranolol", ["Metoprolol de libertação curta", "Atenolol em dose baixa", "Sotalol"],
  "Nadolol e propranolol são os mais eficazes. O sotalol prolonga o QT e está contraindicado. Evitar fármacos que prolongam o QT (lista CredibleMeds).", 2)
Q(T, ESC20, "Num atleta com SQTL tratado, assintomático e com QTc < 500 ms, a participação em desporto competitivo:",
  "Pode ser considerada após avaliação especializada e decisão partilhada", ["Está sempre proibida", "É livre sem tratamento", "Só é permitida sem beta-bloqueante"],
  "Num LQT1, a natação competitiva exige especial cuidado. Recomenda-se plano de emergência, DAE disponível e evitar fármacos que prolongam o QT e desequilíbrios eletrolíticos.", 2)
Q(T, ESC22, "Na síndrome de Brugada, a ESC 2022 considera diagnóstico:",
  "Padrão tipo 1 espontâneo (ou induzido por fármaco quando associado a outros critérios clínicos)", ["Qualquer padrão em sela tipo 2", "Elevação do ST em DII", "Bloqueio de ramo direito isolado"],
  "O tipo 1 induzido por bloqueadores de sódio (ajmalina, flecainida) só é diagnóstico com outros dados (síncope arrítmica, história familiar).", 3)
Q(T, ESC20, "Para atletas com síndrome de Brugada, uma recomendação prática importante é:",
  "Tratar a febre com antipiréticos de forma agressiva e evitar hipertermia e desequilíbrios eletrolíticos", ["Evitar exercício de baixa intensidade", "Iniciar flecainida antes das competições", "Treinar só a temperaturas elevadas"],
  "O exercício em si raramente desencadeia eventos. O aumento da temperatura corporal e o tónus vagal pós-esforço podem acentuar o padrão.")
Q(T, M + " cap. 29", "O tratamento de 1.ª linha da TVPC é:",
  "Beta-bloqueante não seletivo (nadolol), podendo associar-se flecainida", ["Verapamil isolado", "Amiodarona", "Sotalol"],
  "Se houver eventos apesar da terapêutica, considerar flecainida, simpatectomia cardíaca esquerda e/ou CDI. O CDI isolado pode desencadear tempestades arrítmicas por choques dolorosos.", 2)
Q(T, M + " cap. 28", "Num atleta com pré-excitação na prova de esforço, a perda abrupta e completa da onda delta com o aumento da FC sugere:",
  "Via acessória de baixo risco (período refratário longo)", ["Via de alto risco", "Indicação imediata de CDI", "Taquicardia antidrómica"],
  "A perda gradual não tem o mesmo valor. Atenção: o consenso HRS 2024 sublinha que estes marcadores não invasivos podem não estratificar bem todos os doentes, e o estudo eletrofisiológico continua central nos jovens.", 2)
Q(T, M + " cap. 28", "No estudo eletrofisiológico, que valor define via acessória de alto risco?",
  "Intervalo RR pré-excitado mais curto em FA (SPERRI) ≤ 250 ms", ["SPERRI ≥ 400 ms", "PR > 200 ms", "QRS < 100 ms"],
  "Uma condução AV rápida pela via acessória durante a FA pode degenerar em FV. Num atleta competitivo, a ablação é geralmente recomendada.", 2)
Q(T, ESC20, "Para atletas competitivos com pré-excitação assintomática, a ESC 2020 recomenda:",
  "Estudo eletrofisiológico para estratificar o risco e ablação se houver características de alto risco", ["Desqualificação definitiva", "Beta-bloqueante e participação livre", "Ignorar até surgirem sintomas"],
  "A ablação tem taxa de sucesso alta e permite regressar ao desporto em pouco tempo.", 2)
Q(T, M + " cap. 28", "Num atleta com FA pré-excitada (QRS largos, irregulares e de morfologia variável) e hemodinamicamente estável, deve EVITAR-se:",
  "Bloqueadores do nó AV (adenosina, verapamil, digoxina, beta-bloqueante)", ["Cardioversão elétrica", "Procainamida", "Ibutilida"],
  "Bloquear o nó AV favorece a condução pela via acessória e pode precipitar FV. Na instabilidade faz-se cardioversão elétrica.")
Q(T, ESC22, "A síndrome do QT curto é considerada com QTc:",
  "≤ 360 ms associado a outros critérios (QTc ≤ 320 ms é diagnóstico)", ["≤ 440 ms", "≥ 470 ms", "Qualquer QT com FC > 100 bpm"],
  "Canalopatia rara associada a FA e FV. Medir com cuidado, porque os atletas bradicárdicos têm QT absoluto longo e QTc curto artefactual.", 3)
Q(T, M + " cap. 26", "No LQT2 (KCNH2), um desencadeante típico de arritmia é:",
  "Estímulo auditivo súbito (despertador, telefone) e o período pós-parto", ["Natação", "Sono profundo sem estímulos", "Hiperventilação"],
  "Correlação genótipo-fenótipo: LQT1 – exercício/natação; LQT2 – estímulos auditivos/emoção; LQT3 – repouso/sono.")
Q(T, ESC22, "Na suspeita de canalopatia num familiar falecido com autópsia normal, deve:",
  "Fazer-se autópsia molecular e avaliação clínica dos familiares de 1.º grau", ["Encerrar o caso sem investigação", "Fazer só testes genéticos em crianças", "Proibir desporto a toda a família sem avaliação"],
  "Em cerca de 1/3 a metade das famílias com SADS consegue-se um diagnóstico (ECG, prova de esforço, Holter, teste com ajmalina, genética).", 2)
Q(T, M + " cap. 28", "No atleta, a pré-excitação intermitente no ECG (onda delta que aparece e desaparece) sugere:",
  "Via acessória com período refratário longo (baixo risco)", ["Via de alto risco", "Bloqueio de ramo", "Brugada intermitente"],
  "Como na perda abrupta no esforço, a intermitência sugere que a via não conduz bem a frequências altas. O HRS 2024 admite, ainda assim, estudo eletrofisiológico (2a em < 18 anos, 2b em adultos).", 2)

# ---------------------------------------------------------------- 8. Miocardite, pericardite e regresso ao desporto
T = 8
Q(T, ESC25, "As primeiras Diretrizes ESC sobre miocardite e pericardite (2025) usam o termo abrangente:",
  "Síndromes miopericárdicas inflamatórias (IMPS)", ["Miocardiopatia arritmogénica inflamatória do atleta", "Doença coronária não obstrutiva", "Cardiopatia de stress"],
  "O conceito de IMPS abrange o espectro desde a pericardite isolada até à miocardite isolada, passando pelas formas mistas.", 2)
Q(T, ESC25, "Nas Diretrizes ESC 2025, que exame ganhou papel central no diagnóstico de miocardite?",
  "RMC cardíaca (equiparada à biópsia para o diagnóstico de miocardite aguda em contexto adequado)", ["Radiografia de tórax", "Prova de esforço", "Cintigrafia de perfusão"],
  "A RMC (critérios de Lake Louise atualizados: T2/edema + T1/LGE) é central no diagnóstico e na decisão de regresso ao exercício.", 2)
Q(T, M + " cap. 32", "O padrão de LGE na RMC mais típico de miocardite é:",
  "Subepicárdico ou mesocárdico, frequentemente na parede inferolateral, sem distribuição coronária", ["Subendocárdico no território da DA", "Transmural na parede anterior", "Limitado ao VD"],
  "O LGE subendocárdico ou transmural com distribuição coronária sugere enfarte.")
Q(T, ESC20, "Após miocardite aguda num atleta, a ESC 2020 recomendava abster-se de desporto competitivo durante:",
  "3 a 6 meses", ["1 semana", "2 anos", "Toda a vida"],
  "Regresso depois de troponina normal, FEVE normal, ausência de arritmias no Holter de 24 h e na prova de esforço. As diretrizes de 2025 individualizam a decisão com base na RMC.", 2)
Q(T, ESC25, "Antes de autorizar o regresso ao desporto após miocardite, deve confirmar-se:",
  "Resolução dos sintomas, biomarcadores e função normais e ausência de arritmias significativas", ["Só ausência de febre", "Apenas ECG normal em repouso", "Só o desejo do atleta"],
  "A RMC repetida é útil se a inicial mostrou edema ou fibrose. LGE persistente exige decisão individualizada e partilhada.")
Q(T, M + " cap. 32", "Um atleta com febre e mialgias pergunta se pode treinar. A regra prática ('neck check') indica:",
  "Não treinar com sintomas sistémicos (febre, mialgias) – apenas com sintomas 'acima do pescoço'", ["Treinar normalmente para 'suar a febre'", "Treinar só em intensidade máxima", "Treinar se tomar paracetamol"],
  "O exercício intenso durante infeção viral sistémica pode favorecer miocardite e arritmias.")
Q(T, ESC25, "O diagnóstico de pericardite aguda exige pelo menos 2 de 4 critérios. Qual destes NÃO é um dos critérios?",
  "Troponina elevada", ["Dor torácica pleurítica", "Atrito pericárdico", "Elevação difusa do ST/depressão do PR ou derrame pericárdico novo"],
  "Os critérios são: dor típica, atrito, alterações de ECG e derrame. A troponina elevada indica envolvimento miocárdico (miopericardite).", 2)
Q(T, ESC25, "O tratamento de 1.ª linha da pericardite aguda idiopática inclui:",
  "AINE/aspirina associado a colchicina", ["Corticoide em dose alta isolado", "Antibiótico empírico", "Anticoagulação"],
  "A colchicina reduz as recorrências. Na pericardite recorrente dependente de corticoides, os anti-IL-1 (anacinra, rilonacept) são uma opção.")
Q(T, M + " cap. 32", "Um atleta com BAV de alto grau inexplicado e TV monomórfica deve fazer pensar em:",
  "Sarcoidose cardíaca ou miocardite de células gigantes", ["Coração de atleta", "Síndrome de Brugada", "Vagotonia"],
  "Nos jovens, o BAV inexplicado com arritmias ventriculares deve levar a RMC e PET com FDG.", 3)
Q(T, M + " cap. 32", "A miocardite associada às vacinas de mRNA ocorre mais frequentemente em:",
  "Homens jovens, poucos dias após a 2.ª dose", ["Mulheres idosas após a 1.ª dose", "Crianças com menos de 5 anos", "Só atletas de força"],
  "Habitualmente é ligeira e tem boa evolução. O regresso ao desporto segue os princípios gerais da miocardite.", 2)
Q(T, M + " cap. 32", "Após infeção por COVID-19 ligeira e assintomática do ponto de vista cardiopulmonar, a avaliação cardíaca de rotina antes de regressar:",
  "Não é necessária; avalia-se se surgirem dor torácica, dispneia, palpitações ou síncope", ["É obrigatória com RMC em todos", "Exige coronariografia", "Exige biópsia"],
  "A RMC de rotina gerou muitos achados de significado incerto. A estratégia atual é guiada pelos sintomas.", 2)
Q(T, ESC25, "Nas Diretrizes ESC 2025, o teste genético deve ser considerado em:",
  "IMPS recorrentes", ["Todo o primeiro episódio de pericardite viral", "Apenas em crianças", "Nunca"],
  "As formas recorrentes ou com miocardite podem revelar miocardiopatia genética subjacente (ex.: DSP).", 3)
Q(T, ESC25, "Que achados são 'red flags' de mau prognóstico na pericardite aguda?",
  "Febre > 38 °C, início subagudo, derrame volumoso ou tamponamento e falta de resposta aos AINE", ["Dor pleurítica típica", "Atrito pericárdico", "Depressão do PR"],
  "Estes doentes devem ser internados e investigar-se a etiologia (tuberculose, neoplasia, doença autoimune).", 2)

# ---------------------------------------------------------------- 9. Coronárias
T = 9
Q(T, M + " cap. 25", "Nas anomalias coronárias de origem no seio oposto, o sintoma premonitório mais frequente, quando existe, é:",
  "Síncope ou dor torácica de esforço", ["Dispneia em repouso", "Palpitações noturnas", "Edema periférico"],
  "Muitos atletas são assintomáticos antes da morte súbita. O ECG e a prova de esforço são frequentemente normais.")
Q(T, M + " cap. 25", "No eco, em que incidência se rastreiam habitualmente as origens das coronárias?",
  "Paraesternal eixo curto ao nível da válvula aórtica", ["Apical 4 câmaras", "Subcostal da veia cava", "Supraesternal da aorta descendente"],
  "A confirmação faz-se por angio-TC coronária, que define o trajeto (interarterial, intramural, ângulo de saída, óstio em fenda).")
Q(T, AHA25, "Num atleta com origem anómala da coronária ESQUERDA no seio direito e trajeto interarterial, a abordagem habitual é:",
  "Correção cirúrgica (ex.: unroofing) antes de regressar ao desporto competitivo", ["Participação livre", "Beta-bloqueante e competição", "Stent profilático"],
  "Após cirurgia com sucesso e ausência de isquemia na prova de esforço, o regresso é possível (tipicamente ≥ 3 meses).", 2)
Q(T, AHA25, "Num atleta assintomático com origem anómala da coronária DIREITA no seio esquerdo, sem isquemia na prova de esforço, a abordagem atual é:",
  "Decisão partilhada; a participação pode ser considerada", ["Cirurgia obrigatória imediata", "Desqualificação definitiva", "Angioplastia"],
  "A anomalia da coronária direita tem menor risco que a da esquerda. Sintomas ou isquemia orientam para cirurgia.", 3)
Q(T, MAS, "Num atleta masters de 52 anos com score de cálcio coronário muito elevado e sem isquemia, a atitude mais adequada é:",
  "Controlo agressivo dos fatores de risco (estatina) e avaliação funcional; manter exercício com acompanhamento", ["Proibir todo o exercício", "Coronariografia e stent de rotina", "Ignorar o resultado"],
  "O cálcio elevado indica aterosclerose. A gestão foca a prevenção e a avaliação de isquemia, não a restrição automática.", 2)
Q(T, ESC20, "Num atleta com síndrome coronária crónica de baixo risco (sem isquemia induzível, FEVE preservada, sem arritmias complexas), a ESC 2020:",
  "Considera a participação em desporto competitivo de forma individualizada", ["Proíbe qualquer exercício", "Exige CDI", "Só permite desportos de habilidade"],
  "O risco de evento depende da extensão da doença, da isquemia, da função do VE e das arritmias.", 2)
Q(T, M + " cap. 34", "A dissecção espontânea das artérias coronárias (SCAD) deve ser suspeitada sobretudo em:",
  "Mulheres jovens/meia-idade com SCA sem fatores de risco clássicos", ["Homens idosos fumadores", "Crianças pré-púberes", "Atletas com MCH"],
  "Associa-se a displasia fibromuscular, gravidez/pós-parto e esforço físico ou emocional intenso. A AHA/ACC 2025 inclui orientações específicas.", 2)
Q(T, M + " cap. 34", "Após enfarte agudo do miocárdio, a melhor forma de regressar à atividade física é:",
  "Programa de reabilitação cardíaca estruturado", ["Repouso absoluto durante 1 ano", "Regresso imediato à competição", "Exercício só isométrico"],
  "A ESC publicou em 2026 as primeiras diretrizes dedicadas à reabilitação cardíaca, com prescrição individualizada do exercício.")
Q(T, M + " cap. 25", "Em atletas, que característica anatómica de uma anomalia coronária aumenta o risco?",
  "Segmento intramural, óstio em fenda e ângulo de saída agudo", ["Origem alta dentro do seio correto", "Coronária dominante direita", "Trajeto pré-pulmonar"],
  "Estas características favorecem compressão e isquemia durante o esforço, quando a aorta e a artéria pulmonar dilatam.", 3)
Q(T, M + " cap. 15", "Que achado na prova de esforço de um atleta masters é considerado anormal?",
  "Depressão do ST horizontal/descendente ≥ 1 mm", ["Subida da FC até 95% do previsto", "Ascensão rápida do ST na recuperação", "EV isoladas no repouso que desaparecem no esforço"],
  "A especificidade é menor em atletas (voltagens altas, alterações de repolarização), mas a depressão horizontal ou descendente justifica avaliação anatómica ou funcional.")

# ---------------------------------------------------------------- 10. Valvulopatias, aortopatias e congénitas
T = 10
Q(T, M + " cap. 22", "Em atletas saudáveis, o diâmetro da raiz da aorta raramente ultrapassa:",
  "40 mm nos homens e 34 mm nas mulheres", ["25 mm em ambos os sexos", "55 mm nos homens", "50 mm nas mulheres"],
  "O treino causa apenas um aumento ligeiro. Uma raiz acima destes valores sugere aortopatia, não adaptação.", 2)
Q(T, M + " cap. 22", "Num atleta com síndrome de Marfan, que tipo de desporto deve ser evitado?",
  "Desportos de contacto/colisão e de componente isométrica elevada", ["Todo o exercício aeróbio ligeiro", "Caminhada", "Natação recreativa"],
  "O exercício aeróbio moderado é encorajado. A decisão depende do diâmetro da raiz, da história familiar de dissecção e da progressão.", 2)
Q(T, M + " cap. 22", "O gene implicado na síndrome de Marfan é:",
  "FBN1 (fibrilina-1)", ["COL3A1", "MYH7", "SCN5A"],
  "COL3A1 associa-se ao Ehlers-Danlos vascular. TGFBR1/2 e SMAD3 associam-se à síndrome de Loeys-Dietz.")
Q(T, M + " cap. 23", "A anomalia valvular congénita mais frequente na população (e em atletas) é:",
  "Válvula aórtica bicúspide", ["Estenose pulmonar", "Anomalia de Ebstein", "Fenda mitral"],
  "Afeta 1–2% da população. Associa-se a aortopatia e a coartação, e exige vigilância da aorta ascendente.")
Q(T, M + " cap. 23", "Num atleta com estenose aórtica grave sintomática, a participação em desporto competitivo:",
  "Não é recomendada até tratamento da válvula", ["É livre", "É permitida com beta-bloqueante", "Só é proibida em desportos de habilidade"],
  "Na EA grave assintomática, a prova de esforço ajuda a revelar sintomas, quebra tensional ou arritmias.")
Q(T, M + " cap. 23", "Que características definem o prolapso mitral 'arrítmico'?",
  "Prolapso bivalvar, disjunção do anel mitral, LGE inferolateral/músculos papilares, TWI inferior e EV complexas", ["Prolapso ligeiro isolado de um folheto", "Sopro mesossistólico sem clique", "Folhetos finos com IM mínima"],
  "Este fenótipo associa-se a arritmias ventriculares e morte súbita, sobretudo em mulheres jovens.", 3)
Q(T, M + " cap. 24", "Nas cardiopatias congénitas operadas, a orientação atual sobre exercício é:",
  "Encorajar exercício regular, individualizado após avaliação (incluindo PECR)", ["Proibir todo o exercício", "Permitir só desporto de competição", "Evitar avaliação"],
  "O sedentarismo agrava o prognóstico. A prescrição depende da lesão residual, da função ventricular, das arritmias e da saturação.")
Q(T, M + " cap. 24", "Após correção de Tetralogia de Fallot, a principal preocupação arrítmica num atleta é:",
  "TV de reentrada (cicatriz/patch) e dilatação do VD por insuficiência pulmonar", ["Síndrome de Brugada", "TVPC", "Pré-excitação"],
  "Um QRS ≥ 180 ms, dilatação/disfunção do VD e TVNS são marcadores de risco.", 2)
Q(T, M + " cap. 24", "Num atleta com coartação da aorta corrigida, deve avaliar-se:",
  "Pressão arterial em repouso e no esforço e eventual recoartação/aneurisma", ["Só a função tiroideia", "Apenas o ECG", "Nenhum seguimento"],
  "A hipertensão de esforço e a recoartação são comuns. A RMC/angio-TC avalia o local da correção.")
Q(T, M + " cap. 24", "Num atleta com comunicação interauricular pequena (< 6 mm), sem hipertensão pulmonar nem shunt significativo:",
  "Não há restrição desportiva", ["Encerramento percutâneo obrigatório antes de competir", "Proibição de mergulho e todo o desporto", "Anticoagulação"],
  "As comunicações pequenas sem repercussão não limitam o exercício. No mergulho com garrafa, a avaliação de FOP/CIA tem particularidades.", 2)
Q(T, M + " cap. 23", "Na insuficiência aórtica crónica de um atleta, que parâmetro ajuda a distinguir dilatação fisiológica de sobrecarga de volume patológica?",
  "Volumes/diâmetros do VE para além dos limites do atleta, com regurgitação moderada-grave e queda da função no esforço", ["Presença de bradicardia", "Sopro ausente", "Pulso parvus et tardus"],
  "O atleta já tem VE grande. A integração da gravidade da regurgitação, da evolução seriada e do eco de esforço evita erros.", 3)
Q(T, M + " cap. 22", "Para atletas com válvula aórtica bicúspide, a vigilância deve focar-se em:",
  "Função valvular e diâmetro da aorta ascendente em exames seriados", ["Apenas o ECG anual", "Teste genético obrigatório", "Holter de 7 dias anual"],
  "O ritmo de dilatação e a gravidade da valvulopatia orientam a elegibilidade. A RMC/angio-TC completam a avaliação da aorta.")

# ---------------------------------------------------------------- 11. FA, HTA, CDI, fármacos e doping
T = 11
Q(T, ESC20, "Num atleta com FA que usa flecainida em 'pill-in-the-pocket', a ESC 2020 recomenda:",
  "Abster-se de desporto enquanto a FA persistir e até passarem 1–2 semividas do fármaco", ["Continuar a competir de imediato", "Tomar flecainida sem bloqueador do nó AV", "Duplicar a dose antes de competir"],
  "A flecainida pode converter FA em flutter com condução 1:1 e FC muito alta. Deve associar-se um bloqueador do nó AV.", 2)
Q(T, ESC20, "Em atletas com FA que querem manter o nível competitivo, a ablação (isolamento das veias pulmonares):",
  "Pode ser considerada como primeira linha, evitando fármacos mal tolerados", ["Está contraindicada", "Só depois de 5 antiarrítmicos falharem", "Exige paragem definitiva do desporto"],
  "Os beta-bloqueantes e os fármacos de controlo da frequência são frequentemente mal tolerados em atletas.", 2)
Q(T, "ESC 2024 – Fibrilhação auricular", "Nas diretrizes ESC 2024 de FA, o score de risco tromboembólico passou a ser:",
  "CHA₂DS₂-VA (sem o critério sexo feminino)", ["CHADS₂", "HAS-BLED", "CHA₂DS₂-VASc com o sexo a valer 2 pontos"],
  "O sexo feminino deixou de contar como fator de risco isolado. A decisão de anticoagular segue o CHA₂DS₂-VA.", 2)
Q(T, AHA25, "Num atleta anticoagulado, que modalidades exigem especial ponderação do risco hemorrágico?",
  "Desportos de colisão/trauma (ex.: futebol americano, ciclismo competitivo, esqui)", ["Natação recreativa", "Caminhada", "Tiro com arco"],
  "A AHA/ACC 2025 destaca o risco de trauma e hemorragia nestas modalidades e recomenda decisão partilhada.")
Q(T, M + " cap. 37", "No flutter auricular típico de um atleta, o tratamento de eleição é:",
  "Ablação do istmo cavotricúspide", ["Digoxina crónica", "Flecainida isolada", "Pacemaker"],
  "A ablação tem sucesso elevado e evita fármacos, incluindo o risco de flutter 1:1 com classe IC.")
Q(T, "ESC 2024 – Hipertensão", "As diretrizes ESC 2024 de hipertensão definem 'pressão arterial elevada' (não hipertensão) como:",
  "120–139 / 70–89 mmHg", ["≥ 160/100 mmHg", "< 120/70 mmHg", "130–139/85–89 apenas em idosos"],
  "A hipertensão é ≥ 140/90 mmHg. A categoria 'elevada' implica medidas de estilo de vida e, nos doentes de alto risco, eventual tratamento.", 2)
Q(T, M + " cap. 39", "Num atleta hipertenso, que classes de anti-hipertensores são geralmente preferidas?",
  "IECA/ARA e antagonistas do cálcio dihidropiridínicos", ["Beta-bloqueantes e diuréticos", "Alfa-bloqueantes isolados", "Clonidina"],
  "Os beta-bloqueantes reduzem o desempenho. Os diuréticos são proibidos pela AMA/WADA como agentes mascarantes e favorecem desidratação e hipocaliémia.", 2)
Q(T, M + " cap. 39", "Os diuréticos estão na lista de proibições da Agência Mundial Antidopagem porque:",
  "São agentes mascarantes e permitem perder peso rapidamente", ["Aumentam a massa muscular", "Aumentam o VO₂máx", "Estimulam o SNC"],
  "Estão proibidos em competição e fora dela. Um atleta que precise deles por motivo clínico pode pedir uma Autorização de Utilização Terapêutica.")
Q(T, M + " cap. 43", "Efeito cardiovascular típico do abuso de esteroides anabolizantes:",
  "HVE, descida do HDL, hipertensão, trombose e cardiomiopatia", ["Subida do HDL e descida do LDL", "Bradicardia protetora", "Redução da massa do VE"],
  "Associam-se a disfunção do VE, aterosclerose acelerada, arritmias e morte súbita. Perguntar ativamente por estas substâncias em atletas de força e culturismo.")
Q(T, M + " cap. 43", "O abuso de eritropoietina (EPO) num ciclista associa-se sobretudo a:",
  "Hiperviscosidade e eventos trombóticos", ["Hipotensão e bradicardia", "Hipocaliémia grave", "Hipoglicémia"],
  "O hematócrito elevado, agravado pela desidratação, aumenta o risco de trombose, AVC e enfarte.")
Q(T, M + " cap. 38", "Segundo o registo internacional de CDI em desporto (Lampert), em atletas com CDI que competem:",
  "Houve choques, mas sem mortes nem falhas em terminar arritmias durante o desporto", ["A mortalidade foi superior a 10%/ano", "Os choques nunca ocorreram", "Os elétrodos falharam em mais de 50%"],
  "Isto contribuiu para a liberalização: com decisão partilhada, a participação pode ser considerada. Evitam-se desportos em que uma perda de consciência seja perigosa.", 2)
Q(T, M + " cap. 38", "Num atleta jovem sem indicação de pacing, que tipo de CDI pode reduzir problemas com elétrodos durante o desporto?",
  "CDI subcutâneo", ["Pacemaker bicameral", "CDI com 3 elétrodos transvenosos", "Ressincronizador"],
  "Não tem elétrodos intravasculares, mas não permite pacing antibradicárdico nem antitaquicárdico.", 2)
Q(T, M + " cap. 43", "Bebidas energéticas e estimulantes em atletas podem:",
  "Prolongar o QT, causar arritmias e subir a pressão arterial", ["Reduzir sempre o risco arrítmico", "Encurtar o QT de forma protetora", "Não ter efeito cardiovascular"],
  "Em atletas com canalopatias ou miocardiopatias, os estimulantes aumentam o risco. Perguntar ativamente por suplementos.")
Q(T, M + " cap. 39", "Durante o esforço isométrico intenso (ex.: halterofilia), a pressão arterial:",
  "Pode subir de forma extrema (> 300 mmHg sistólica, sobretudo com Valsalva)", ["Desce abaixo dos valores de repouso", "Fica inalterada", "Só sobe a diastólica"],
  "Por isso, na aortopatia e na hipertensão não controlada, os desportos de força pesada merecem cuidado.", 2)

# ---------------------------------------------------------------- 12. Emergência cardíaca no desporto
T = 12
Q(T, M + " cap. 45", "Um atleta colapsa em campo, não responde e tem respiração 'agónica' (gasping). A interpretação correta é:",
  "Paragem cardíaca – iniciar RCP e pedir o DAE", ["Respiração presente – posição lateral de segurança", "Convulsão epilética – esperar que passe", "Síncope vasovagal – elevar as pernas"],
  "A respiração agónica e movimentos tipo convulsão são comuns na PCR e atrasam o reconhecimento. Na dúvida, tratar como PCR.")
Q(T, M + " cap. 45", "Na PCR em contexto desportivo, o objetivo para o primeiro choque é:",
  "O mais cedo possível, idealmente < 3–5 minutos após o colapso", ["Após 20 minutos de RCP", "Só depois da chegada do hospital", "Após transporte para o balneário"],
  "Cada minuto sem desfibrilhação reduz substancialmente a sobrevida. Com choque precoce, a sobrevivência em recintos desportivos pode passar os 50%.")
Q(T, M + " cap. 45", "Compressões torácicas de alta qualidade no adulto:",
  "100–120/min, 5–6 cm de profundidade, retorno completo e mínimas interrupções", ["60/min, 2 cm de profundidade", "150/min com pausas de 30 s", "Só ventilações até chegar o DAE"],
  "As compressões contínuas e o DAE precoce são os pilares da sobrevivência.")
Q(T, M + " cap. 45", "Posição clássica das pás do DAE:",
  "Infraclavicular direita e axilar média esquerda (ápex)", ["Ambas sobre o esterno", "Ambas no abdómen", "Pescoço e ombro esquerdo"],
  "A posição anteroposterior é alternativa (ex.: crianças, dispositivos implantados).")
Q(T, M + " cap. 45", "Num nadador em PCR retirado da piscina, antes de aplicar as pás do DAE deve-se:",
  "Secar rapidamente o tórax", ["Esperar que o corpo seque naturalmente", "Não usar DAE em pessoas molhadas", "Aplicar as pás dentro de água"],
  "A água pode desviar a corrente. Afastar a vítima de superfícies com água, secar o tórax e desfibrilhar sem atraso.")
Q(T, M + " cap. 45", "Num jogador de hóquei/futebol americano com equipamento de proteção em PCR:",
  "Expor o tórax (cortar/retirar equipamento) para RCP e pás corretas, sem atrasar o choque", ["Nunca retirar o equipamento", "Fazer RCP por cima das proteções", "Retirar o capacete antes de tudo, mesmo com suspeita de lesão cervical"],
  "As equipas devem treinar a remoção rápida do equipamento como parte do plano de emergência.", 2)
Q(T, M + " cap. 45", "A RCP só com as mãos (sem ventilações) por leigos:",
  "É aceitável e muito melhor do que nenhuma RCP", ["É inútil", "Está contraindicada em atletas", "Só se faz em crianças"],
  "Nos primeiros minutos de uma PCR de causa cardíaca, o oxigénio arterial ainda é suficiente. O essencial é comprimir já.")
Q(T, M + " cap. 45", "Depois de uma PCR revertida num atleta, sem causa reversível identificada, é habitual:",
  "Investigação completa (eco, RMC, coronárias, genética) e, em geral, CDI de prevenção secundária", ["Alta no dia seguinte sem investigação", "Regresso imediato à competição", "Apenas beta-bloqueante"],
  "A decisão sobre regresso ao desporto é tomada depois, de forma partilhada, com base no diagnóstico.")
Q(T, M + " cap. 45", "Qual é um elemento essencial de um plano de ação de emergência num estádio?",
  "Rota definida para os meios de emergência e DAE acessível em poucos minutos", ["Presença de um cardiologista em todos os jogos", "Desfibrilhador guardado em gabinete fechado à chave", "Proibição de RCP por leigos"],
  "Comunicação, papéis definidos, DAE acessível, acesso dos meios de emergência e treino regular.")
Q(T, M + " cap. 33", "Na asma induzida pelo exercício com broncospasmo grave em competição, o tratamento imediato é:",
  "Agonista β₂ de curta ação inalado", ["Beta-bloqueante", "Adenosina", "Furosemida"],
  "A anafilaxia (por exemplo induzida pelo exercício associada a alimentos) trata-se com adrenalina IM.")


