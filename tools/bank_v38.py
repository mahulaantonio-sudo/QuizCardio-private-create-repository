# -*- coding: utf-8 -*-
"""v3.8 – Consenso EAPC 2025 sobre achados anormais do ECG em atletas (Finocchiaro et al.,
Eur Heart J 2026;47:152–169), consenso FIFA 2026 (rastreio e plano de emergência no futebol
profissional adulto), declaração ACC/AHA 2026 sobre o atleta tático (Dineen et al.),
5 casos clínicos por fases e novos ECG de 12 derivações (BCRE, Brugada, WPW, CAVD, QT longo)
e traçado de flutter.
IMPORTANTE: banco acrescentado no FIM da lista (build.py) para não mudar os ids anteriores.
"""
IC25 = "Critérios Internacionais de ECG 2025 (IC25)"
ECGA = "EAPC 2025 – Achados anormais do ECG em atletas (Finocchiaro et al., Eur Heart J 2026)"
FIFA = "Consenso FIFA 2026 – Rastreio cardíaco e plano de emergência no futebol profissional"
TAC = "ACC/AHA 2026 – Atleta tático (Dineen et al.)"
HRS = "HRS 2024 – Arritmias no atleta"
ERC = "ERC 2025 – Ressuscitação"
SCC = "ESC 2024 – Síndromes coronárias crónicas"
FA = "ESC 2024 – Fibrilhação auricular"
CMP = "ESC 2023 – Miocardiopatias"
ESC22 = "ESC 2022 – Arritmias ventriculares/MSC"
M = "Manual de Cardiologia Desportiva (COI)"
RACER = "Registos RACER I e II (PCR em corridas) – Boston Sports Cardiology Summit 2026"

CASES = []
def CASE(cid, t, title, steps):
    CASES.append((cid, t, title, steps))
def S(stem, q, ok, wr, e, ref, img=None, lvl=2):
    assert len(wr) == 3
    return dict(st=stem, q=q, o=[ok] + wr, e=e, ref=ref, img=img, lvl=lvl)

CASE('c23', 2, 'Futebolista profissional: rastreio FIFA e plano de emergência', [
 S('Futebolista de 18 anos assina o primeiro contrato profissional. Vem da formação do clube e não tem sintomas.',
   'Que avaliação de base recomenda o consenso FIFA 2026?', 'História pessoal e familiar, exame cardiovascular dirigido e ECG de 12 derivações; eco opcional',
   ['RMC e prova de esforço obrigatórias', 'Só um questionário, sem ECG', 'Teste genético de rotina'],
   'A avaliação de base faz-se aos 18 anos (ou à entrada no futebol profissional, se for mais tarde). O eco é uma opção, não uma obrigação.', FIFA, None, 1),
 S('O ECG de 12 derivações está abaixo.',
   'Como se interpreta?', 'Normal: bradicardia sinusal, repolarização precoce e voltagens altas são adaptações ao treino',
   ['Vermelho: HVE patológica, eco urgente', 'Amarelo: BAV de 2.º grau', 'Pericardite aguda'],
   'São achados verdes, que não precisam de mais exames num atleta assintomático.', IC25, 'e12:normal', 1),
 S('Dois anos depois continua assintomático e sem novidades na história familiar.',
   'Que seguimento propõe o consenso FIFA?', 'História e exame anuais e um novo ECG (o ECG repete-se de 2 em 2 anos)',
   ['Eco anual obrigatório', 'Holter de 24 h todos os anos', 'Nenhum seguimento até aos 35 anos'],
   'O eco pode repetir-se de 5 em 5 anos se feito por pessoal qualificado. RMC, TC, genética, prova de esforço e Holter não são de rotina nos assintomáticos.', FIFA, None, 2),
 S('Num treino, um colega cai sem resposta e com respiração ofegante.',
   'Qual é a exigência do consenso FIFA que permite agir já?', 'Acesso imediato a RCP pelos presentes e a um DAE em todos os treinos e jogos',
   ['DAE só nos estádios em dias de jogo', 'Esperar pelo médico da equipa antes de iniciar RCP', 'Transportar o atleta para o balneário'],
   'O painel foi unânime: DAE e RCP imediatos em todos os locais de treino e competição. A respiração ofegante não exclui PCR (ERC 2025).', FIFA, None, 1),
])
CASE('c24', 1, 'Maratonista com PR cada vez mais longo', [
 S('Maratonista de 34 anos, assintomático, corre 70 km por semana. ECG de rastreio abaixo (PR ≈ 270 ms).',
   'Como se classifica?', 'Normal no atleta: BAV de 1.º grau com PR < 400 ms',
   ['Vermelho: exige pacemaker', 'BAV de 2.º grau Mobitz II', 'Pré-excitação'],
   'O BAV de 1.º grau é frequente no atleta de endurance e traduz tónus vagal elevado.', IC25, 'ecg:av1', 1),
 S('Um ano depois, após aumentar o volume de treino, o PR mede 420 ms.',
   'Segundo o consenso EAPC 2025, como se interpreta?', 'Prolongamento marcado do PR (≥ 400 ms no adulto), que justifica avaliação',
   ['Continua a ser sempre adaptação vagal benigna', 'Só tem importância acima de 600 ms', 'É diagnóstico de BAV completo'],
   'O consenso define como marcado um PR ≥ 400 ms no adulto e ≥ 300 ms na criança.', ECGA, None, 2),
 S('Continua sem sintomas e sem história familiar de doença de condução.',
   'Que avaliação é adequada?', 'Holter com uma sessão de treino, eco e prova de esforço; pode considerar-se a pesquisa de anticorpos anti-Ro/SSA',
   ['Pacemaker imediato', 'Teste genético como primeiro exame', 'Coronariografia invasiva'],
   'O estudo eletrofisiológico fica reservado a casos específicos.', ECGA, None, 3),
 S('Na prova de esforço o PR encurta e a condução AV normaliza. O Holter não mostra BAV de grau avançado e o eco é normal.',
   'Qual é a conduta?', 'Manter o desporto, com seguimento clínico e ECG periódicos',
   ['Desqualificação definitiva', 'Pacemaker profilático', 'Proibir o treino de endurance'],
   'A normalização com o esforço sugere origem vagal (nodal). Sintomas novos, BAV de grau avançado ou QRS largo mudariam a conduta.', HRS, None, 2),
])
CASE('c25', 9, 'Bombeiro de 48 anos com dor torácica no esforço', [
 S('Bombeiro de 48 anos, faz CrossFit 5 vezes por semana. Sente opressão torácica ao subir escadas com o equipamento completo.',
   'Como encara este doente a declaração ACC/AHA 2026?', 'Atleta tático: avalia-se o risco para ele e as consequências de um evento para colegas, missão e público',
   ['Atleta recreativo, sem diferenças na avaliação', 'Não é atleta: o exercício profissional não conta', 'Atleta de elite de endurance'],
   'Inclui militares, bombeiros e forças de segurança. A declaração propõe a Gestão Clínica Tática (TCM), que integra cuidados médicos, risco operacional e impacto na missão.', TAC, None, 2),
 S('É fumador, tem LDL de 170 mg/dL e o pai teve um enfarte aos 50 anos. ECG de repouso normal.',
   'Qual é o exame de 1.ª linha mais adequado?', 'Angio-TC coronária',
   ['Ecocardiograma isolado', 'Nenhum: a boa capacidade física exclui doença coronária', 'Teste genético'],
   'Uma capacidade física elevada não exclui doença coronária. Com probabilidade clínica baixa a moderada, a angio-TC é a 1.ª linha.', SCC, None, 2),
 S('A angio-TC mostra estenose grave da DA proximal e a RMC de perfusão confirma isquemia anterior extensa.',
   'Qual é a conduta?', 'Terapêutica médica otimizada (antiagregação, estatina de alta intensidade, deixar de fumar) e revascularização da lesão sintomática',
   ['Só aumentar o treino aeróbio', 'Só aspirina, sem estatina', 'Proibir qualquer exercício para sempre'],
   'Os sintomas e a isquemia extensa justificam a revascularização. A prevenção secundária é obrigatória em qualquer caso.', SCC, None, 2),
 S('Após a angioplastia está assintomático, com FEVE normal e sem isquemia na prova de esforço.',
   'Como se decide o regresso ao serviço operacional?', 'De forma individualizada: prova de esforço com as exigências da função, decisão partilhada e controlo dos fatores de risco',
   ['Regresso no dia seguinte, sem avaliação', 'Reforma obrigatória', 'Só após 5 anos sem eventos'],
   'No atleta tático a decisão pesa também o risco para terceiros e as exigências físicas específicas (calor, equipamento pesado, esforço súbito).', TAC, None, 3),
])
CASE('c26', 6, 'Ciclista com bloqueio de ramo esquerdo no rastreio', [
 S('Ciclista de 38 anos, assintomático. ECG de 12 derivações abaixo (QRS ≈ 160 ms).',
   'Como se interpreta?', 'Bloqueio completo de ramo esquerdo: achado anormal que exige investigação',
   ['Normal no atleta de endurance', 'BCRD incompleto', 'Pré-excitação ventricular'],
   'O BCRE nunca é adaptação ao treino.', IC25, 'e12:lbbb', 1),
 S('Não tem sintomas nem história familiar de morte súbita.',
   'Qual é o exame de 1.ª linha segundo o consenso EAPC 2025?', 'Ecocardiograma',
   ['Teste genético', 'Biópsia endomiocárdica', 'Nenhum: basta repetir o ECG daqui a 5 anos'],
   'Juntam-se a prova de esforço e o ECG ambulatório para excluir doença de condução AV.', ECGA, None, 1),
 S('Eco: VE no limite superior do normal e FEVE de 52%, sem outras alterações.',
   'Qual é o passo seguinte?', 'RMC com gadolínio, recomendada como 2.ª linha mesmo com eco normal',
   ['Alta, porque o eco é quase normal', 'Coronariografia invasiva de imediato', 'Ablação do ramo esquerdo'],
   'A angio-TC coronária é uma 2.ª linha conforme o risco cardiovascular.', ECGA, None, 2),
 S('A RMC mostra realce tardio mesoparietal no septo, sem padrão isquémico.',
   'Está indicado o teste genético?', 'Sim: o BCRE associa-se a uma alteração estrutural (suspeita de miocardiopatia não isquémica)',
   ['Não, o teste genético nunca está indicado no BCRE', 'Só se aparecer FA', 'Só aos familiares, nunca ao atleta'],
   'O consenso reserva a genética para o BCRE com alteração estrutural, BAV ou FA. Doença de condução com LGE septal faz pensar em LMNA, que tem risco arrítmico elevado.', ECGA, None, 3),
])
CASE('c27', 13, 'Triatleta com flutter auricular', [
 S('Triatleta de 45 anos com palpitações e cansaço há 2 dias. FC de 150 bpm, regular.',
   'Qual é o diagnóstico?', 'Flutter auricular típico com condução 2:1',
   ['Taquicardia sinusal', 'Fibrilhação auricular', 'Taquicardia ventricular'],
   'Ondas F em dente de serra nas inferiores e FC de cerca de 150 bpm (auricular ≈ 300/min com condução 2:1).', M, 'ecg:flutter', 1),
 S('Está estável. Quer fazer cardioversão já.',
   'Com mais de 24 h de evolução, o que é preciso antes da cardioversão?', 'Anticoagulação durante pelo menos 3 semanas ou ETE a excluir trombo, e anticoagular durante 4 semanas depois',
   ['Nada: o flutter não forma trombos', 'Só aspirina na véspera', 'Só heparina durante a cardioversão'],
   'O flutter tem um risco tromboembólico semelhante ao da FA e segue as mesmas regras.', FA, None, 2),
 S('Faz cardioversão eficaz, mas o flutter volta 2 meses depois. Quer continuar a competir.',
   'Qual é o tratamento mais adequado para o atleta?', 'Ablação do istmo cavotricúspide',
   ['Flecainida isolada', 'Digoxina crónica', 'Amiodarona a longo prazo'],
   'A ablação tem sucesso elevado e evita fármacos que limitam o desempenho ou provocam flutter 1:1.', HRS, None, 1),
 S('A ablação termina com bloqueio bidirecional do istmo. Um ano depois tem episódios de FA.',
   'Como se explica?', 'O flutter e a FA partilham substrato: a FA surge com frequência após a ablação do flutter',
   ['É uma perfuração causada pela ablação', 'É sempre flutter recorrente', 'É um efeito do anticoagulante'],
   'Por isso mantém-se o seguimento do ritmo e a decisão de anticoagulação faz-se pelo CHA₂DS₂-VA.', FA, None, 2),
])

B = []
def Q(t, ref, q, ok, wr, e, lvl=2, img=None):
    assert len(wr) == 3; B.append(dict(t=t, ref=ref, q=q, o=[ok] + wr, e=e, lvl=lvl, img=img))

# Consenso EAPC 2025 – achados anormais do ECG
Q(4, ECGA, "Como define o consenso EAPC 2025 a inversão da onda T (TWI) no atleta?",
  "T negativa com ≥ 1 mm de profundidade em 2 ou mais derivações contíguas", ["Qualquer T negativa, incluindo em aVR", "T negativa ≥ 0,5 mm numa só derivação", "T negativa ≥ 3 mm só em V1"],
  "A TWI isolada em aVR, DIII e V1 é normal.", 1)
Q(4, ECGA, "Num atleta adulto, a TWI limitada a V1–V2, sem outros achados, segundo o consenso EAPC 2025:",
  "Em geral não precisa de mais exames", ["Exige sempre RMC", "Exige estudo genético", "Obriga a suspender o desporto"],
  "A TWI que se estende para além de V2 e a TWI lateral ou inferior têm outra abordagem.", 2)
Q(4, ECGA, "Num futebolista de 19 anos com o ECG abaixo, que avaliação recomenda o consenso EAPC 2025?",
  "Avaliação completa: eco, prova de esforço, ECG ambulatório e RMC", ["Só eco; se normal, alta", "Repetir o ECG daqui a 1 ano", "Coronariografia invasiva como primeiro exame"],
  "A TWI lateral (V4–V6) associa-se a miocardiopatias. A RMC está indicada mesmo com eco normal.", 2, 'e12:twilat')
Q(4, ECGA, "Na TWI inferior, quando acrescenta o consenso EAPC 2025 a RMC ao eco?",
  "Se as T forem profundas (≥ 0,2 mV) ou precedidas de depressão do ST", ["Sempre, mesmo com T pouco profundas", "Nunca: o eco basta", "Só se houver história familiar de Brugada"],
  "Sem esses achados, o eco é o exame de base.", 3)
Q(4, ECGA, "Num atleta com este ECG, que sequência de exames propõe o consenso EAPC 2025?",
  "Eco de 1.ª linha; RMC de 2.ª linha mesmo com eco normal; prova de esforço e Holter para a condução AV", ["Só eco: se for normal, alta", "Pacemaker profilático", "Estudo genético de rotina em todos"],
  "A angio-TC coronária é uma 2.ª linha conforme o risco.", 2, 'e12:lbbb')
Q(6, ECGA, "No atleta com BCRE, quando está indicado o teste genético segundo o consenso EAPC 2025?",
  "Só se houver alteração estrutural, BAV ou FA", ["Sempre, em todos os casos", "Nunca", "Só acima dos 60 anos"],
  "O BCRE isolado com coração normal não justifica genética.", 3)
Q(4, ECGA, "No BCRD completo com QRS ≥ 130 ms, o consenso EAPC 2025 aconselha:",
  "Considerar um eco pelo menos uma vez e registar V1–V2 em espaços intercostais altos para excluir Brugada tipo 1", ["Desqualificação imediata", "RMC anual obrigatória", "Nenhuma avaliação em nenhum caso"],
  "O BCRD isolado com QRS < 130 ms em geral não precisa de mais exames.", 3)
Q(4, ECGA, "Num atleta assintomático com PR curto (< 120 ms) isolado, sem onda delta:",
  "Não é necessária avaliação adicional", ["Estudo eletrofisiológico obrigatório", "Ablação profilática", "Desqualificação até aos 25 anos"],
  "Se houver palpitações sugestivas de TSV paroxística, considera-se o estudo eletrofisiológico.", 1)
Q(1, ECGA, "A partir de que valor considera o consenso EAPC 2025 que o PR está marcadamente prolongado?",
  "≥ 400 ms no adulto e ≥ 300 ms na criança", ["≥ 200 ms em qualquer idade", "≥ 600 ms no adulto", "Não há limiar: o PR longo é sempre vagal"],
  "Abaixo desses valores, o BAV de 1.º grau é um achado comum do treino.", 2)
Q(4, ECGA, "Num atleta com baixa voltagem do QRS nos membros (< 0,5 mV), o consenso EAPC 2025 propõe:",
  "Eco, prova de esforço e Holter com sessão de treino; RMC se forem anormais ou a suspeita persistir", ["Alta sem exames", "RMC como único exame", "Biópsia endomiocárdica"],
  "A baixa voltagem pode traduzir substituição do miocárdio por fibrose ou gordura (ex.: miocardiopatia arritmogénica).", 2)
Q(5, ECGA, "Que exame recomenda o consenso EAPC 2025 perante qualquer EV no ECG de repouso de um atleta adulto?",
  "Holter de 24–48 h que inclua uma sessão de exercício", ["Nenhum, se for uma única EV", "RMC imediata em todos", "Estudo eletrofisiológico"],
  "O Holter quantifica a carga e mostra o comportamento das EV durante o treino.", 2)
Q(5, ECGA, "Num atleta com carga de EV > 10% ou com características de alto risco, o consenso EAPC 2025 recomenda:",
  "Eco, prova de esforço e RMC", ["Só repetir o Holter dentro de 1 ano", "Amiodarona empírica", "Alta, porque os atletas têm sempre muitas EV"],
  "Com carga de 1–10% sem características de alto risco, basta o eco.", 2)
Q(5, ECGA, "Carga de EV de 4%, monomórficas, de baixo risco. Segundo o consenso EAPC 2025, que exame está indicado?",
  "Ecocardiograma", ["RMC e estudo genético", "Estudo eletrofisiológico com ablação", "Nenhum"],
  "A RMC fica para a carga > 10% ou para as características de alto risco.", 3)
Q(7, ECGA, "Se as EV de um atleta forem polimórficas e induzidas pelo esforço, o consenso EAPC 2025 indica considerar:",
  "Teste genético para TVPC", ["Teste genético para MCH apenas", "Pacemaker", "Nenhuma avaliação adicional"],
  "A TVPC manifesta-se por EV polimórficas ou bidirecionais que aumentam com o esforço.", 2)
Q(7, ECGA, "Num atleta com o ECG abaixo, confirmado em registos repetidos, que avaliação recomenda o consenso EAPC 2025?",
  "Fármacos e história familiar, eletrólitos, prova de esforço, Holter, eco e teste genético", ["Alta: é adaptação ao treino", "Só repetir o ECG daqui a 5 anos", "Ablação do nó AV"],
  "O limiar é QTc > 470 ms no homem e > 480 ms na mulher.", 2, 'e12:lqt')
Q(7, ECGA, "Num atleta assintomático com padrão de Brugada tipo 2 ou 3 e sem história familiar, o consenso EAPC 2025 propõe:",
  "Repetir o ECG com V1–V2 no 2.º e/ou 3.º espaço intercostal; se não houver tipo 1, não são precisos mais exames", ["Teste da ajmalina em todos", "CDI profilático", "Desqualificação"],
  "Os padrões tipo 2 e 3 não são diagnósticos por si.", 2)
Q(7, ESC22, "O ECG do judoca foi registado com V1–V2 no 2.º espaço intercostal. Como se interpreta?",
  "Padrão de Brugada tipo 1 espontâneo: diagnóstico de síndrome de Brugada", ["Repolarização precoce benigna", "BCRD completo normal no atleta", "Artefacto: as derivações altas não têm valor"],
  "O tipo 1 em V1–V2 no 2.º, 3.º ou 4.º espaço intercostal é diagnóstico. Segue-se estratificação do risco e medidas como tratar a febre e evitar fármacos que agravam o padrão.", 2, 'e12:brug')

# Consenso FIFA 2026
Q(3, FIFA, "Quais são os três componentes de base do rastreio cardíaco no consenso FIFA 2026 para o futebol profissional adulto?",
  "História pessoal e familiar, exame cardiovascular dirigido e ECG de 12 derivações", ["Eco, RMC e prova de esforço", "Só questionário e PA", "Holter, teste genético e angio-TC"],
  "É o mesmo trio usado na maioria dos programas de rastreio. O eco é opcional.", 1)
Q(3, FIFA, "Com que periodicidade recomenda o consenso FIFA 2026 a avaliação dos futebolistas assintomáticos?",
  "História e exame anuais; ECG de 2 em 2 anos", ["Tudo de 5 em 5 anos", "ECG mensal", "Só uma vez na carreira"],
  "A avaliação de base faz-se aos 18 anos ou à entrada no futebol profissional.", 2)
Q(3, FIFA, "Qual é o papel do ecocardiograma no consenso FIFA 2026?",
  "Opção, não obrigação, na avaliação de base; pode repetir-se de 5 em 5 anos se feito por pessoal qualificado", ["Obrigatório todos os anos", "Contraindicado", "Substitui o ECG"],
  "O eco pode detetar doença estrutural que o ECG não mostra, mas exige experiência na interpretação do coração de atleta.", 2)
Q(3, FIFA, "Qual destes exames NÃO é recomendado por rotina nos futebolistas assintomáticos pelo consenso FIFA 2026?",
  "RMC cardíaca", ["ECG de 12 derivações", "Exame cardiovascular dirigido", "História familiar"],
  "TC, teste genético, prova de esforço e monitorização ambulatória também não são de rotina.", 1)
Q(3, FIFA, "Sobre diferenças entre sexos e obrigatoriedade, o consenso FIFA 2026:",
  "Não tem recomendações diferentes por sexo e não impõe nenhum componente do rastreio, nem o ECG", ["Exige eco só nas mulheres", "Obriga ao ECG em todos os países", "Recomenda RMC só nos homens"],
  "É um consenso de boas práticas: cada federação ou clube adapta-o aos seus recursos.", 3)
Q(12, FIFA, "Que exigência de emergência teve acordo unânime no consenso FIFA 2026?",
  "Acesso imediato a RCP pelos presentes e a um DAE em todos os treinos e locais de competição", ["DAE só nos jogos internacionais", "Ambulância só nas finais", "Médico obrigatório apenas nos jogos"],
  "A RCP e o choque precoces são o que mais aumenta a sobrevivência na PCR do atleta.", 1)

# Outros documentos de 2026
Q(2, RACER, "Nos registos RACER de PCR associada a corridas, que fatores se associaram a maior sobrevivência?",
  "Tempo de reanimação mais curto e ritmo inicial de taquiarritmia ventricular (TV/FV)", ["Ritmo inicial de assistolia", "Distância maior da corrida", "Transporte antes de iniciar RCP"],
  "A sobrevivência tem melhorado ao longo do tempo, o que reforça o valor dos planos de emergência nas provas.", 2)
Q(9, TAC, "Quem são os 'atletas táticos' da declaração ACC/AHA 2026?",
  "Militares, bombeiros e forças de segurança", ["Jogadores de xadrez e de desportos de estratégia", "Treinadores de equipas profissionais", "Atletas de desportos de combate olímpicos"],
  "Fazem esforços intermitentes de alta intensidade, em ambientes extremos, com equipamento pesado e situações de risco de vida.", 1)
Q(9, TAC, "O que distingue a avaliação cardiovascular do atleta tático segundo a ACC/AHA 2026?",
  "Pesa também as consequências de um evento para colegas, missão e público", ["Ignora a decisão partilhada", "Usa apenas o VO₂máx", "Dispensa a avaliação dos fatores de risco"],
  "A declaração introduz a Gestão Clínica Tática (TCM).", 2)

# ECG de 12 derivações e eletrofisiologia
Q(1, IC25, "Este ECG de 12 derivações de um atleta de endurance de 22 anos mostra:",
  "Bradicardia sinusal, repolarização precoce e voltagens altas: adaptações normais ao treino", ["HVE patológica com padrão de sobrecarga", "Pericardite aguda", "Enfarte anterior"],
  "Não há TWI, depressão do ST nem ondas Q patológicas.", 1, 'e12:normal')
Q(13, HRS, "Num nadador de 16 anos assintomático com este ECG, segundo o HRS 2024, que exame permite estratificar o risco da via acessória?",
  "Estudo eletrofisiológico, com ablação se houver marcadores de alto risco", ["Tilt test", "RMC como único exame", "Nenhum: a pré-excitação assintomática nunca tem risco"],
  "PR curto, onda delta e QRS largo em várias derivações. A perda abrupta da pré-excitação no esforço sugere baixo risco, mas tem limitações.", 2, 'e12:wpw')
Q(6, CMP, "Futebolista de 22 anos com palpitações e este ECG (TWI V1–V4 e onda épsilon em V1). Qual é a hipótese principal?",
  "Cardiomiopatia arritmogénica do VD", ["Padrão juvenil normal", "Repolarização precoce anterior benigna", "Síndrome de Brugada tipo 1"],
  "A TWI para além de V3 num adulto e a onda épsilon são critérios de CAVD. Segue-se eco, RMC e Holter.", 2, 'e12:arvc')
Q(13, M, "Taquicardia regular de QRS estreito a cerca de 150 bpm deve fazer pensar sempre em:",
  "Flutter auricular com condução 2:1", ["Fibrilhação auricular", "Bradicardia sinusal", "Taquicardia ventricular bidirecional"],
  "A frequência auricular do flutter típico é de cerca de 300/min. Manobras vagais ou adenosina podem tornar as ondas F visíveis.", 1, 'ecg:flutter')
Q(13, M, "Na ablação do flutter típico, qual é o critério de sucesso do procedimento?",
  "Bloqueio bidirecional da condução no istmo cavotricúspide", ["Desaparecimento da FA", "FC < 60 bpm no fim", "Ausência de onda P em DII"],
  "Terminar a arritmia durante a aplicação não basta: é preciso demonstrar o bloqueio nos dois sentidos.", 2)

# Congénitas
Q(10, M, "Que sinal auscultatório é típico da comunicação interauricular (CIA)?",
  "Desdobramento fixo do 2.º som", ["Clique mesossistólico", "Sopro diastólico em ruflar com estalido de abertura", "4.º som apical"],
  "O sopro sistólico pulmonar é por hiperfluxo. O ECG mostra muitas vezes BRD incompleto com eixo direito.", 1)
Q(10, M, "Atleta com CIA ostium secundum e sobrecarga de volume do VD. Qual é o tratamento habitual?",
  "Encerramento percutâneo com dispositivo", ["Vigilância sem tratamento em todos os casos", "Cirurgia de Fontan", "Anticoagulação crónica isolada"],
  "Com anatomia favorável o encerramento é percutâneo. Depois da recuperação, o regresso ao desporto costuma ser possível.", 2)

# Miocardite e pericardite
Q(8, M, "Que sinal clínico sugere pericardite constritiva?",
  "Sinal de Kussmaul: a pressão venosa jugular sobe (ou não desce) na inspiração", ["Pulso célere de Corrigan", "Sopro holossistólico apical", "Desdobramento fixo do 2.º som"],
  "Também o 'knock' pericárdico protodiastólico e o colapso y rápido. A RMC ou a TC mostram pericárdio espessado e o cateterismo confirma a fisiologia constritiva.", 2)
Q(8, M, "Num atleta com miocardite associada a inibidores de checkpoint imunitário (tratamento oncológico), o que é característico?",
  "Surge sobretudo nas primeiras semanas a meses de tratamento e pode associar-se a miosite e miastenia", ["Nunca eleva a troponina", "Só ocorre após 10 anos de tratamento", "Trata-se com aumento da dose do fármaco"],
  "É rara mas potencialmente grave. Suspende-se o fármaco e iniciam-se corticoides em dose alta.", 3)
Q(8, M, "Que achado na RMC de um atleta após miocardite se associa a maior risco arrítmico a longo prazo?",
  "Realce tardio (LGE) persistente, sobretudo com padrão mesoparietal septal", ["Ausência completa de LGE", "Edema que desapareceu aos 3 meses", "Cavidades aumentadas com função normal"],
  "O LGE persistente pede seguimento com Holter e prova de esforço antes e depois do regresso ao desporto.", 2)


def build():
    out = []
    for cid, t, title, steps in CASES:
        for i, s in enumerate(steps):
            out.append(dict(t=t, ref=s['ref'], q=s['q'], o=s['o'], e=s['e'], lvl=s['lvl'], img=s['img'], c=cid, s=i, cs=title, st=s['st']))
    return out + B
if __name__ == '__main__':
    print(len(CASES), len(build()))
