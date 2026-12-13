# -*- coding: utf-8 -*-
"""v3.1 – Questões dos artigos da Heart Rhythm (vol. 21, 2024) enviados pelo utilizador.
Tema 13 (novo): Eletrofisiologia, dispositivos e ablação.
"""
B = []
def Q(t, ref, q, ok, wr, e, lvl=2, img=None):
    assert len(wr) == 3, q
    B.append(dict(t=t, ref=ref, q=q, o=[ok] + wr, e=e, lvl=lvl, img=img))

H = "HRS 2024 – Arritmias no atleta (Lampert et al.)"

# ---------- Princípios gerais, decisão partilhada, plano de emergência ----------
Q(3, H, "Segundo o consenso HRS 2024, a prova de esforço num atleta com sintomas de arritmia deve basear-se em:",
  "Esforço máximo e/ou reprodução dos sintomas, e não numa FC alvo ou na conclusão do protocolo", ["Atingir 85% da FC máxima teórica", "Completar o protocolo de Bruce", "Esforço submáximo para segurança"],
  "Recomendação classe 1. A prova deve também imitar a modalidade e a situação em que os sintomas surgem.", 1)
Q(3, H, "No consenso HRS 2024, antes de um atleta com condição arritmogénica regressar ao desporto, recomenda-se:",
  "Prova de esforço antes do regresso", ["RMC repetida obrigatória", "Estudo eletrofisiológico em todos", "Teste genético em todos"],
  "Classe 1, nível C-LD. A prova documenta o comportamento da arritmia e o efeito do tratamento no esforço.")
Q(3, H, "Na avaliação de um atleta com sintomas de arritmia, o HRS 2024 recomenda incluir sempre:",
  "História de exercício e de uso de substâncias para melhorar o desempenho", ["Apenas ECG de repouso", "Biópsia endomiocárdica", "Holter de 30 dias em todos"],
  "Também se deve considerar causas específicas da modalidade e ser avaliado por clínicos que conheçam a remodelagem do atleta e os fenótipos de zona cinzenta.", 1)
Q(3, H, "Como define o HRS 2024 o modelo de cuidados para atletas com condições arritmogénicas?",
  "Decisão partilhada, que dá prioridade às preferências, valores e objetivos do atleta", ["Decisão exclusiva do médico", "Decisão da federação desportiva", "Decisão baseada só no genótipo"],
  "Os fundamentos são: conhecimento, humildade, respeito e confiança, trabalho de equipa e comunicação transparente.", 1)
Q(3, H, "Para atletas que não regressam ao desporto competitivo, o HRS 2024 recomenda:",
  "Discutir planos para outros níveis de exercício", ["Proibir qualquer atividade física", "Não dar orientações", "Repouso absoluto durante 1 ano"],
  "A restrição desnecessária causa dano físico e psicológico. O objetivo do documento é facilitar o regresso e evitar o dano da restrição.", 1)
Q(12, H, "Segundo o HRS 2024, perante um atleta que colapsou e não responde:",
  "Presume-se paragem cardíaca e atua-se até prova em contrário", ["Presume-se convulsão e espera-se", "Presume-se hipoglicémia e dá-se açúcar", "Aguarda-se a chegada do médico da equipa"],
  "Os movimentos tónico-clónicos são frequentes na PCR e levam a confundi-la com epilepsia. Isso atrasa a RCP e a desfibrilhação.", 1)
Q(12, H, "Para um atleta com doença cardíaca predisponente a PCR, o HRS 2024 sugere (classe 2b) considerar:",
  "Ter e transportar um DAE pessoal com o equipamento desportivo, por decisão partilhada", ["Implantar CDI só para poder jogar", "Proibir viagens com a equipa", "Desfibrilhador manual operado pelo atleta"],
  "Além disso, deve existir um plano de emergência individualizado antes do regresso ao desporto (classe 1).", 2)
Q(12, H, "Num atleta reanimado de PCR com 'pancada no peito', antes de diagnosticar commotio cordis deve-se:",
  "Excluir doença cardíaca subjacente", ["Assumir commotio e dar alta", "Implantar CDI de imediato", "Fazer só ECG"],
  "A commotio é um diagnóstico de exclusão num coração estruturalmente normal.", 2)
Q(12, H, "Para reduzir o risco de commotio cordis em crianças com menos de 13 anos, o HRS 2024 considera razoável:",
  "Usar bolas de basebol de segurança adequadas à idade", ["Proibir o basebol", "Usar beta-bloqueante", "Fazer ECG antes de cada jogo"],
  "Classe 2a. Os protetores torácicos devem cumprir as normas da modalidade e da posição em campo (classe 1).", 2)
Q(2, H, "Segundo o registo de Commotio Cordis citado no HRS 2024 (1970–2012), a mortalidade dos 167 casos em atletas foi de cerca de:",
  "68%", ["5%", "25%", "99%"],
  "Cerca de 4 casos por ano. A sobrevivência tem melhorado com RCP e DAE precoces.", 3)
Q(2, H, "Num estudo de 10,9 milhões de corredores de longa distância (2012), a incidência de PCR foi de:",
  "0,54 por 100 000 participantes, com 29% de sobrevivência", ["5 por 100 participantes", "1 por 1000 participantes", "Nenhum caso"],
  "Nos atletas masters, a maioria dos dados vem de provas de longa distância.", 3)
Q(2, H, "Segundo o HRS 2024, que grupos têm risco potencialmente muito maior de morte súbita no desporto?",
  "Homens, atletas negros e jogadores de basquetebol masculino, futebol masculino e futebol americano", ["Mulheres nadadoras", "Golfistas", "Atletas de tiro"],
  "As taxas de morte súbita relacionada com o desporto rondam 1 por 200 000 pessoas-ano, mas variam muito entre subgrupos.", 2)

# ---------- PCR, CDI ----------
Q(11, H, "Após implante de um CDI novo num atleta que vai regressar ao desporto, o período de espera razoável é:",
  "4–6 semanas (2 semanas após troca de gerador)", ["24 horas", "6 meses", "1 ano"],
  "Classe 2a, C-EO. No pacemaker leadless, o HRS também sugere cerca de 2 semanas.", 2)
Q(11, H, "Num atleta com CDI, a programação da deteção deve:",
  "Usar duração longa e frequência de corte alta para evitar choques desnecessários", ["Usar frequência de corte baixa (~150 bpm)", "Desligar as terapias durante o desporto", "Usar só pacing antitaquicardia"],
  "Classe 1. A taquicardia sinusal de esforço pode ultrapassar zonas de deteção baixas e causar choques inapropriados.")
Q(11, H, "Antes de um atleta com CDI regressar ao exercício vigoroso, a prova de esforço máxima serve para:",
  "Medir a FC atingida, procurar arritmias e confirmar a deteção adequada pelo CDI", ["Testar a desfibrilhação", "Medir o VO₂máx para a federação", "Substituir o seguimento remoto"],
  "O seguimento eletrofisiológico regular, com monitorização remota do CDI, também é recomendado (classe 1, nível A).")
Q(11, H, "Num atleta com CDI que recebe um choque, antes de regressar ao desporto deve-se:",
  "Avaliar a causa, tratar a etiologia e confirmar o bom funcionamento do dispositivo", ["Desligar o CDI", "Regressar no dia seguinte sem avaliação", "Explantar o dispositivo"],
  "Recomendação classe 1 do HRS 2024.", 1)
Q(7, H, "Num atleta com síndrome arrítmica hereditária, implantar um CDI apenas para permitir o regresso ao desporto é:",
  "Potencialmente prejudicial e não deve ser feito (classe 3: dano)", ["Recomendado em todos", "Razoável se o atleta for profissional", "Obrigatório nas competições internacionais"],
  "Os CDI em jovens têm taxas relevantes de choques inapropriados e complicações. Se o CDI tiver indicação clínica, a participação desportiva é razoável (classe 2a).")
Q(7, H, "Num atleta com SQTL ou TVPC em que o beta-bloqueante reduz o desempenho ou a qualidade de vida, o HRS 2024 considera eficaz:",
  "Simpatectomia cardíaca esquerda (LCSD)", ["Substituir por sotalol", "Suspender toda a terapêutica", "Ablação do nó AV"],
  "Classe 2a. A LCSD reduz o tónus simpático cardíaco e é uma alternativa ou complemento aos beta-bloqueantes.")

# ---------- Síncope e palpitações ----------
Q(3, H, "Em TODOS os atletas com síncope durante o esforço, o HRS 2024 recomenda:",
  "ECG, prova de esforço e ecocardiograma transtorácico", ["Só tranquilização", "Teste de inclinação (tilt)", "Coronariografia invasiva"],
  "Classe 1. Com características de alto risco e avaliação inicial negativa, segue-se imagem avançada (RMC, ± angio-TC).")
Q(3, H, "No atleta com síncope, o teste de inclinação (tilt test):",
  "Não é recomendado: tem muitos falsos positivos, que levam a intervenções inadequadas", ["É o exame de 1.ª linha", "É obrigatório antes de competir", "Substitui a prova de esforço"],
  "Classe 3: dano. Os atletas têm frequentemente respostas vasovagais exuberantes no tilt, sem significado clínico.", 2)
Q(3, H, "Qual destas é uma característica de ALTO risco de síncope cardíaca no atleta (HRS 2024)?",
  "Queda abrupta de face ('face plant') durante o esforço, sem pródromos", ["Síncope após cruzar a meta da maratona", "Pródromo de calor e náusea em pé", "Síncope ao ver sangue"],
  "Outras: palpitações abruptas, dispneia que limita o exercício, dor torácica, síncope prévia e história familiar de morte súbita. Exigem suspensão do desporto até completar a avaliação.")
Q(3, H, "Um remador desmaia logo após terminar uma série máxima no ergómetro, com recuperação rápida. Segundo o HRS 2024:",
  "A síncope pós-esforço é geralmente ortostática e benigna (tratar hidratação, eletrólitos e arrefecimento lento)", ["É sempre arrítmica e exige CDI", "Indica TVPC", "Obriga a cateterismo"],
  "Também é comum ao cruzar a meta das corridas de fundo. A síncope DURANTE o esforço é que é preocupante.", 2)
Q(3, H, "Num atleta com suspeita de síncope arrítmica, eventos raros e avaliação inicial negativa, é útil (classe 2a):",
  "Registador de eventos implantável (loop recorder)", ["Tilt test", "Repouso e alta", "Cintigrafia"],
  "A monitorização ambulatória é benéfica (classe 1). O estudo eletrofisiológico pode ser considerado nos casos de alto risco (2b).", 2)
Q(3, H, "Para atletas em contexto de equipa com palpitações, o HRS 2024 considera útil:",
  "Dar aos fisioterapeutas/preparadores ECGs de smartphone para registo no local", ["Proibir o uso de relógios inteligentes", "Holter de 7 dias a todos os atletas", "Medir só a FC de pulso"],
  "Classe 2a. Um ECG pessoal (portátil ou wearable) também pode ser considerado como ferramenta diagnóstica (2b).", 2)

# ---------- Arritmias ventriculares ----------
Q(5, H, "Segundo o HRS 2024, que achado no ECG de 12 derivações exige Holter e imagem cardíaca?",
  "≥ 2 EV típicas assintomáticas, ou 1 EV atípica", ["1 EV típica do trato de saída", "Bradicardia sinusal de 45 bpm", "BAV de 1.º grau"],
  "Classe 1. Com uma única EV típica (trato de saída ou fascicular), a avaliação adicional pode ser considerada (2b). Mesmo assim, recomenda-se eco para excluir doença estrutural.")
Q(5, H, "Num atleta assintomático com EV benignas e carga > 10%, sem doença estrutural, o HRS 2024 recomenda:",
  "Vigilância ativa de cardiomiopatia induzida por EV, com imagem e Holter seriados", ["Ablação obrigatória", "Suspensão definitiva", "Amiodarona"],
  "No atleta assintomático com EV benignas e carga baixa, recomenda-se só observação.", 2)
Q(5, H, "Num atleta com EV benignas sintomáticas que deseja tratamento, o HRS 2024 considera a ablação por cateter:",
  "Útil como 1.ª linha, ou se os antiarrítmicos estiverem contraindicados ou forem mal tolerados (classe 1)", ["Contraindicada", "Só depois de 3 fármacos falharem", "Só em atletas masters"],
  "Beta-bloqueantes, antagonistas do cálcio ou classe IC são alternativas razoáveis (2a). Depois do tratamento, uma prova de esforço confirma a supressão.")
Q(5, H, "Num atleta com EV sintomáticas benignas, que medidas gerais recomenda o HRS 2024?",
  "Evitar estimulantes, cafeína, álcool e drogas, tratar a apneia do sono e a HTA e tranquilizar", ["Aumentar a cafeína antes do treino", "Suplementos de cálcio", "Treino em jejum"],
  "Recomendação classe 1. Muitas EV benignas diminuem com estas medidas.", 1)
Q(5, H, "Num atleta com FV desencadeada por EV monomórficas, o HRS 2024 recomenda:",
  "Ablação por cateter dos gatilhos", ["Só observação", "Desporto livre sem avaliação", "Verapamil"],
  "Classe 1. Nas AV monomórficas com doença estrutural, a ablação também é útil como 1.ª linha.", 2)
Q(5, H, "Num atleta com cardiomiopatia arritmogénica do VD sem genótipo/não familiar (presumivelmente induzida pelo exercício), continuar o desporto de endurance vigoroso é:",
  "Prejudicial (classe 3: dano)", ["Recomendado", "Indiferente", "Terapêutico"],
  "Nestes casos, a ablação e/ou o CDI são razoáveis após estratificação do risco (2a).", 2)
Q(5, H, "Antes do regresso ao desporto de um atleta com arritmias ventriculares complexas, o HRS 2024 recomenda documentar:",
  "Supressão das arritmias numa prova de esforço máxima", ["Apenas ECG de repouso normal", "Teste genético negativo", "Biópsia normal"],
  "Classe 1, C-EO.", 1)
Q(5, H, "Em atletas adultos com AV de alto risco mas sem diagnóstico após avaliação completa, o HRS 2024 sugere (2b):",
  "Estudo eletrofisiológico com mapeamento de voltagem para definir o substrato", ["Alta e desporto livre", "Tilt test", "Repetir o ECG anualmente"],
  "Concordante com Zorzi 2023: o mapeamento de voltagem e a biópsia dirigida reclassificam muitos casos.", 3)

# ---------- Canalopatias ----------
Q(7, H, "Num atleta com SQTL assintomático e QTc normal (variante positiva, SQTL 'oculto'), antes do regresso recomenda-se:",
  "Iniciar medidas preventivas para o QT (evitar fármacos que prolongam o QT, corrigir eletrólitos)", ["Proibição definitiva", "CDI profilático", "Nenhuma medida"],
  "Classe 1. Com QTc < 470 ms e sem sintomas, o beta-bloqueante pode ser útil (2a).", 2)
Q(7, H, "Num atleta com SQTL (incluindo LQT1), o HRS 2024 considera a natação/mergulho:",
  "Razoável, com as precauções adequadas (classe 2a)", ["Absolutamente proibida", "Permitida só sem tratamento", "Permitida só em competição"],
  "Isto representa uma mudança face a recomendações antigas, que excluíam a natação no LQT1.", 2)
Q(7, H, "Num atleta com SQTL tratado com beta-bloqueante, o HRS 2024 recomenda preferencialmente:",
  "Nadolol ou propranolol (não seletivos)", ["Atenolol", "Metoprolol tartarato", "Bisoprolol em baixa dose"],
  "Classe 1, com dose ajustada ao risco e à resposta. Na bradicardia grave são razoáveis outras configurações (LCSD, dispositivo).", 1)
Q(7, H, "Num atleta com TVPC assintomático e prova de esforço negativa (genótipo +/fenótipo −), o HRS 2024 recomenda:",
  "Regresso ao desporto, discutindo terapêutica profilática dirigida à TVPC", ["Proibição definitiva", "CDI antes de competir", "Ablação"],
  "Classe 1. Se a prova for positiva, o tratamento deve normalizá-la antes de considerar o regresso.", 2)
Q(7, H, "Num atleta com TVPC previamente sintomática em quem se considera o regresso, o HRS 2024 recomenda:",
  "Beta-bloqueante + flecainida (e considerar terapia tripla com LCSD), com o objetivo de normalizar a prova de esforço", ["Só verapamil", "Sem terapêutica se assintomático há 1 mês", "Amiodarona isolada"],
  "Se os sintomas persistirem apesar de terapia dupla ou tripla, o regresso é potencialmente prejudicial (classe 3).", 3)
Q(7, H, "Num atleta com síndrome de Brugada, que desencadeantes devem ser evitados (classe 1)?",
  "Fármacos bloqueadores de sódio, álcool, refeições pesadas e febre/hipertermia", ["Exercício de baixa intensidade", "Água fria", "Altitude"],
  "Inclui precauções contra o sobreaquecimento, sobretudo em provas de endurance longas em clima quente.", 1)
Q(7, H, "Num atleta com síndrome do QT curto sintomática e/ou QTc < 320 ms, pode ser benéfico (2a):",
  "Quinidina", ["Sotalol", "Flecainida", "Digoxina"],
  "Recomenda-se também educação sobre o equilíbrio hidroeletrolítico durante o exercício de endurance (classe 1).", 3)
Q(7, H, "Segundo o HRS 2024, um atleta com variante genética arritmogénica mas sem fenótipo:",
  "Não deve ser excluído pelas entidades desportivas apenas com base no resultado genético (classe 3: dano)", ["Deve ser sempre excluído", "Pode competir sem qualquer avaliação", "Deve ter CDI"],
  "O aconselhamento deve ser específico da doença e da variante. O teste em cascata nos familiares é recomendado.", 2)
Q(6, H, "Num atleta com suspeita de doença cardíaca genética, a história familiar recomendada pelo HRS 2024 deve incluir:",
  "3 gerações, de ambos os lados da família", ["Apenas os pais", "Apenas familiares falecidos", "Só familiares atletas"],
  "Classe 1. Se não houver teste genético ou se for negativo, os familiares de 1.º grau fazem no mínimo ECG e eco.", 1)

# ---------- Miocardiopatias ----------
Q(6, H, "Num atleta com MCH fenótipo-positiva, o HRS 2024 considera a participação em desporto competitivo:",
  "Razoável (2a), com terapêutica adequada e plano de emergência com acesso a DAE", ["Sempre contraindicada", "Livre sem seguimento", "Permitida só com CDI"],
  "Na MCH obstrutiva sintomática, devem tomar-se medidas para atenuar a obstrução antes do regresso. Nos jovens, o seguimento deve ser próximo pela evolução do fenótipo.", 2)
Q(6, H, "Na cardiomiopatia arritmogénica fenótipo-positiva com genótipo de ALTO risco, o desporto de endurance vigoroso é:",
  "Potencialmente prejudicial (classe 3)", ["Recomendado", "Razoável sem restrições", "Indiferente"],
  "Com genótipo de menor risco pode ser considerado (2b). Os estudos implicam sobretudo as formas mediadas por PKP2 e as induzidas pelo exercício.", 2)
Q(6, H, "Num atleta com MCD assintomático, FEVE > 45% e sem características de alto risco, o HRS 2024 considera:",
  "Razoável o regresso após avaliação especializada e início de terapêutica médica (2a)", ["Proibição absoluta", "Regresso sem tratamento", "CDI obrigatório"],
  "Com FEVE < 45%, o regresso pode ser considerado (2b) após estratificação e tratamento do risco. LMNA tem mais risco do que TTN.", 2)

# ---------- FA ----------
Q(11, H, "Num atleta sintomático com FA, o HRS 2024 recomenda como 1.ª linha:",
  "Ablação por cateter (classe 1, B-R)", ["Digoxina", "Amiodarona crónica", "Só controlo da frequência"],
  "A manutenção do ritmo sinusal melhora a qualidade de vida (nível A) e o desempenho. Na FA paroxística sem gatilho documentado, recomenda-se só isolamento das veias pulmonares.", 2)
Q(11, H, "Num atleta com FA, fazer ablação apenas para eliminar a necessidade de anticoagulação a longo prazo:",
  "Não deve ser feito (classe 3: dano)", ["É recomendado", "É razoável em todos", "É obrigatório nos desportos de contacto"],
  "A decisão sobre anticoagulação segue o risco tromboembólico, não o ritmo.", 3)
Q(11, H, "Num atleta com FA paroxística infrequente e sintomática que prefere fármacos, o 'pill-in-the-pocket' razoável (2a) é:",
  "Flecainida ou propafenona associada a beta-bloqueante ou antagonista do cálcio não dihidropiridínico", ["Flecainida isolada", "Amiodarona oral em dose de carga", "Digoxina isolada"],
  "O bloqueador do nó AV previne o flutter com condução 1:1 induzido pela classe IC.", 2)
Q(11, H, "Num atleta com FA submetido a ablação e com flutter típico documentado, o HRS 2024 recomenda:",
  "Associar ablação do istmo cavotricúspide (classe 1, nível A)", ["Não tratar o flutter", "Implantar pacemaker", "Iniciar digoxina"],
  "Nos jovens com FA, o estudo eletrofisiológico pode identificar via acessória, flutter ou TSV para ablação (2a).", 2)
Q(11, H, "Num atleta jovem com FA, o HRS 2024 recomenda até completar a avaliação:",
  "Suspender a participação desportiva enquanto se excluem causas malignas", ["Competir normalmente", "Iniciar anticoagulação de imediato", "Fazer ablação sem avaliação"],
  "Nos jovens a FA pode revelar canalopatia, miocardiopatia ou via acessória. A RMC é razoável e o teste genético pode ser considerado.", 2)
Q(11, H, "Como deve o clínico aconselhar um atleta com FA relacionada com o desporto (HRS 2024)?",
  "Explicar que não é potencialmente fatal e que a participação é guiada pelos sintomas", ["Dizer que deve parar o desporto para sempre", "Dizer que aumenta o risco de morte súbita", "Dizer que não precisa de seguimento"],
  "Classe 2a. Deve ser seguido num centro com experiência em FA e em atletas (classe 1).", 1)
Q(11, H, "Num atleta de endurance de longa data com FA, o destreino para níveis baixos a moderados de exercício:",
  "Pode ser considerado (2b), mas os dados são limitados e é difícil de manter", ["É sempre obrigatório", "Agrava a FA", "Substitui a anticoagulação"],
  "As medidas de risco (peso, apneia do sono, álcool, HTA) são recomendação classe 1.", 2)
Q(11, H, "Num atleta com FA anticoagulado que quer participar temporariamente num desporto de alto risco hemorrágico, o HRS 2024:",
  "Admite considerar suspender temporariamente a anticoagulação, por decisão partilhada (2b)", ["Proíbe qualquer interrupção", "Exige oclusão do apêndice em todos", "Recomenda duplicar a dose"],
  "A oclusão do apêndice auricular esquerdo pode ser considerada (2b) consoante a indicação de anticoagulação, o risco hemorrágico e a preferência do atleta.", 3)

# ---------- WPW ----------
Q(7, H, "Num atleta com padrão WPW assintomático, durante a avaliação e enquanto aguarda tratamento, o HRS 2024 recomenda:",
  "Manter a prática desportiva (classe 1)", ["Suspender todo o desporto", "Iniciar verapamil", "Proibir só os treinos"],
  "Nas séries de eventos ameaçadores de vida, estes ocorreram sobretudo em repouso ou em atividade não competitiva.", 2)
Q(7, H, "Que marcadores de alto risco da via acessória o HRS 2024 lista no estudo eletrofisiológico?",
  "TSV espontânea/induzível, ERP da via ≤ 250 ms, SPERRI ≤ 250 ms ou vias múltiplas", ["PR > 200 ms", "QRS < 100 ms", "Via concealed"],
  "Com ≥ 1 marcador de alto risco, a ablação é recomendada (classe 1). Sem eles, a ablação continua a ser razoável (2a).", 2)
Q(7, H, "Num atleta com < 18 anos e padrão WPW persistente, o HRS 2024 recomenda:",
  "Estudo eletrofisiológico para identificar propriedades de alto risco (classe 1)", ["Só prova de esforço", "Só vigilância", "CDI"],
  "Com ≥ 18 anos e padrão persistente, o estudo é razoável (2a). Com padrão intermitente: 2a nos jovens e 2b nos adultos.", 3)
Q(7, H, "O HRS 2024 alerta que a perda de pré-excitação na prova de esforço ou o padrão intermitente:",
  "Podem não estratificar corretamente todos os doentes; a estratificação é imperfeita", ["Excluem sempre o risco", "São indicação de CDI", "Indicam sempre via de alto risco"],
  "O risco de eventos com WPW é baixo ao longo da vida, mas concentra-se nas primeiras décadas. A morte súbita pode ser o primeiro evento numa criança.", 3)
Q(7, H, "Num atleta com padrão WPW anterosseptal direito, antes de ablacionar deve-se:",
  "Excluir uma via fasciculoventricular (adenosina IV e/ou estudo eletrofisiológico)", ["Ablacionar de imediato com radiofrequência", "Iniciar amiodarona", "Fazer RMC"],
  "As vias fasciculoventriculares não participam no circuito de TRAV nem conduzem rápido. Ablacioná-las pode lesar o sistema de condução (classe 3: dano).", 3)
Q(7, H, "Para vias acessórias anterosseptais/mediosseptais num atleta, o HRS 2024 considera razoável:",
  "Crioablação, para reduzir o risco de lesão permanente da condução", ["Ablação cirúrgica", "Radiofrequência de alta potência", "Não tratar"],
  "Classe 2a, C-LD.", 3)
Q(7, H, "Que doenças podem associar-se ao padrão WPW e justificam ecocardiograma em todos os atletas com pré-excitação?",
  "Anomalia de Ebstein, transposição corrigida, miocardiopatia (ex.: PRKAG2) e cardiomiopatia por dissincronia", ["Coartação da aorta", "Prolapso mitral apenas", "Síndrome de Marfan"],
  "Uma pré-excitação com disfunção do VE por dissincronia é indicação de ablação, sejam quais forem as propriedades da via (classe 1).", 2)
Q(7, "Burke et al., Heart Rhythm 2024 (research letter)", "Num estudo de 179 jovens com WPW ablacionados com sucesso (Cleveland Clinic), a recorrência da via foi de:",
  "8,4%, a maioria assintomática e no 1.º ano (a mais tardia aos 12,3 anos)", ["0%", "50%", "Só em sintomáticos"],
  "Vias múltiplas e vias laterais direitas recorreram mais. Daí o seguimento de pelo menos 1 ano após a ablação, como recomenda o HRS 2024.", 3)

# ---------- Bradicardia e pacemaker ----------
Q(4, H, "Num atleta assintomático com bradicardia sinusal, BAV de 1.º grau ou Mobitz I em repouso, o HRS 2024:",
  "Não recomenda mais avaliação: são adaptações esperadas (classe 3: sem benefício)", ["Recomenda Holter e estudo eletrofisiológico", "Recomenda pacemaker", "Proíbe o desporto"],
  "Pelo contrário, BCRE, bloqueio bifascicular ou BAV completo exigem avaliação antes do regresso (classe 1).", 1)
Q(11, H, "Num atleta com pacemaker por disfunção sinusal, a programação deve:",
  "Evitar o pacing ventricular direito", ["Maximizar o pacing do VD", "Desligar a resposta em frequência", "Usar modo VOO"],
  "Classe 1. A prova de esforço adaptada à modalidade ajuda a programar a resposta em frequência.", 2)
Q(11, H, "Num atleta com pacemaker por BAV, para evitar Wenckebach do pacemaker ou bloqueio 2:1 a frequências sinusais altas, deve-se programar:",
  "Atraso AV adaptativo à frequência e encurtamento do PVARP", ["Limite superior de seguimento baixo (100 bpm)", "Modo VVI", "Histerese máxima"],
  "Classe 1. Nos jovens, confirmar que o dispositivo permite frequências adequadas à idade.", 3)
Q(11, H, "Após implante de um pacemaker leadless num atleta, o período de espera razoável antes do regresso é de cerca de:",
  "2 semanas", ["6 meses", "24 horas", "1 ano"],
  "Para um sistema transvenoso novo são 4–6 semanas.", 2)
Q(11, H, "Num atleta totalmente dependente do pacemaker, os desportos de colisão:",
  "Podem ser considerados após decisão partilhada, dada a falta de dados (2b)", ["Estão recomendados", "Estão sempre proibidos por lei", "São indiferentes"],
  "Sem condição limitante subjacente, o regresso ao desporto com pacemaker é recomendado (classe 1).", 2)

# ---------- Tema 13: Eletrofisiologia, dispositivos e ablação ----------
T = 13
Q(T, "Garweg et al., Heart Rhythm 2024 – Micra AV PAR", "No registo pós-aprovação do Micra AV (801 doentes), a taxa de complicações major aos 12 meses foi:",
  "3,7%, contra 8,8% num pacemaker transvenoso bicameral histórico", ["Igual à dos transvenosos", "15%", "0%"],
  "HR 0,42. As revisões do sistema também foram menos frequentes (1,5% vs 5,5%), sobretudo por não haver deslocamento de elétrodos.", 2)
Q(T, "Garweg et al., Heart Rhythm 2024 – Micra AV PAR", "Como consegue o Micra AV (pacemaker leadless ventricular) fazer pacing sincronizado AV?",
  "Deteta a contração mecânica auricular com um acelerómetro", ["Tem um elétrodo auricular", "Recebe sinal por Bluetooth da aurícula", "Usa o QRS como referência"],
  "Nos doentes com pacing > 90%, o índice mediano de sincronia AV foi de 79,4%.", 2)
Q(T, "Hindricks et al., Heart Rhythm 2024 – Aveir DR", "O primeiro pacemaker leadless bicameral (Aveir DR) é composto por:",
  "Dois dispositivos separados, auricular e ventricular, fixados por hélice e que comunicam entre si", ["Um só dispositivo no ventrículo", "Um gerador subcutâneo com um elétrodo", "Um dispositivo epicárdico"],
  "Os dois dispositivos comunicam para manter pacing e sensing AV sincronizados.", 2)
Q(T, "Hindricks et al., Heart Rhythm 2024 – Aveir DR", "No estudo do Aveir DR (381 doentes), o limiar de captura auricular entre o implante e 1 mês:",
  "Melhorou (2,4 V para 0,8 V) e manteve-se estável até aos 6 meses", ["Subiu progressivamente", "Não foi medido", "Levou à extração na maioria"],
  "A onda P detetada também subiu (1,8 para 3,4 mV). Não houve diferenças entre locais de implante.", 3)
Q(T, "Crossley et al., Heart Rhythm 2024 – LEADR", "O ensaio LEADR avaliou o elétrodo de desfibrilhação OmniaSecure. Qual é a característica deste elétrodo?",
  "Pequeno diâmetro, sem lúmen e colocado por cateter de forma dirigida", ["É totalmente subcutâneo", "É epicárdico", "Não tem bobina de choque"],
  "Baseia-se na plataforma do elétrodo de pacing 3830. Sucesso da desfibrilhação de 97,5%, 97,1% livres de complicações major aos 12 meses e nenhuma fratura.", 3)
Q(T, "Heart Rhythm 2024 – Hands On: venoplastia (Groningen)", "Após implante de um dispositivo cardíaco, a obstrução venosa ocorre em cerca de:",
  "10–20% dos doentes (até 30% na venografia)", ["< 1%", "60–80%", "Nunca"],
  "Ocorre sobretudo nas veias axilar/subclávia. É um problema quando é preciso acrescentar elétrodos (falha ou upgrade para TRC).", 2)
Q(T, "Heart Rhythm 2024 – Hands On: venoplastia (Groningen)", "Perante obstrução venosa ipsilateral num upgrade de dispositivo, que opção tem o menor risco a curto e longo prazo?",
  "Venoplastia pré-procedimento", ["Extração de todos os elétrodos", "Implante contralateral com túnel", "Toracotomia"],
  "Começa-se com balões de ICP pequenos e depois balões de angioplastia periférica (6–8 mm) até à pressão nominal/RBP, com venograma final.", 3)
Q(T, "Sazgary et al., Heart Rhythm 2024", "Numa auditoria clínica de radiação num serviço de cardiologia (Zurique), após a auditoria:",
  "Baixaram o produto dose-área e a dose cumulativa nos pacemakers convencionais, sem alterar o sucesso nem as complicações", ["Subiu a dose de radiação", "Aumentou o tempo de fluoroscopia", "Duplicaram as complicações"],
  "O tempo de fluoroscopia não mudou. O ganho veio de menos aquisições cine, por otimização das práticas.", 2)
Q(T, "Choi et al., Heart Rhythm 2024", "Num ensaio de fase 3 com carvedilol uma vez por dia na FA persistente/permanente:",
  "Reduziu significativamente a FC média de 24 h face ao placebo, de forma dependente da dose", ["Não teve efeito na FC", "Converteu a maioria a ritmo sinusal", "Aumentou a FC"],
  "Mais doentes atingiram FC < 80 bpm (30,1% vs 14,3%) e houve melhoria do score EHRA. É o primeiro ensaio de fase 3 com carvedilol para controlo da FC na FA.", 2)
Q(T, "Janik et al., Heart Rhythm 2024", "Os novos tensiómetros Omron com algoritmo de machine learning para deteção de FA tiveram, face ao ECG de 12 derivações:",
  "Sensibilidade ~95% e especificidade ~98,6%", ["Sensibilidade ~50%", "Especificidade ~60%", "Valor só para flutter"],
  "Desempenho superior ao tensiómetro Microlife comparado (sensibilidade 78,5%). Apoia a deteção precoce de FA em casa.", 2)
Q(T, "Verheul et al., Heart Rhythm 2024 – FV idiopática", "No registo holandês de FV idiopática, os doentes com evento antes dos 19 anos, comparados com os adultos:",
  "Tiveram o evento mais vezes durante o exercício e mais terapias apropriadas do CDI", ["Nunca tiveram recorrências", "Tiveram mais mortes", "Tinham sempre canalopatia identificada"],
  "Terapias apropriadas do CDI: 44% vs 26%. Durante o seguimento, 15% dos adolescentes acabaram por ter um diagnóstico subjacente.", 2)
Q(T, "Verheul et al., Heart Rhythm 2024 – FV idiopática", "Qual era a idade do doente mais jovem com FV idiopática no registo holandês?",
  "13 anos", ["5 anos", "25 anos", "40 anos"],
  "A FV idiopática pode surgir na adolescência. A mediana de idade no evento era 17 anos e 72% eram rapazes.", 3)
Q(T, "Heart Rhythm 2024 – mapas de voltagem guiados por RMC", "Os limiares de voltagem bipolar convencionais para definir cicatriz/zona de fronteira no mapeamento de TV são:",
  "0,5–1,5 mV", ["5–10 mV", "0,01–0,05 mV", "2–3 V"],
  "Foram definidos com cateteres bipolares standard, não com cateteres de alta densidade.", 2)
Q(T, "Heart Rhythm 2024 – mapas de voltagem guiados por RMC", "Mapas de voltagem personalizados guiados por RMC, comparados com limiares fixos:",
  "Identificaram melhor os istmos de TV (74% vs 35%) e as zonas de desaceleração", ["Foram iguais", "Foram piores", "Dispensam o mapeamento"],
  "Os limiares ajustados variaram muito entre doentes (cerca de 0,14–1,68 a 0,7–3,21 mV). Justifica-se personalizar a análise do substrato.", 3)
Q(T, "Bhagirath et al., Heart Rhythm 2024", "Na predição de terapias do CDI após enfarte, a combinação de RMC-LGE com modelação computacional mostrou que se associavam a eventos:",
  "Maior interface miocárdio são/cicatriz e mais TV induzidas virtualmente, com tempos de 'round trip' mais longos", ["Só a FEVE", "A idade isolada", "A troponina inicial"],
  "Pode melhorar a estratificação para CDI além da FEVE, que é o marcador atual mais usado.", 3)
Q(T, "Chaldoupi et al., Heart Rhythm 2024", "As EV idiopáticas epicárdicas do 'summit' do VE foram tratadas com:",
  "Ablação focal monopolar por campo pulsado (PFA) a partir da grande veia cardíaca", ["Só antiarrítmicos", "Cirurgia aberta", "Crioablação endocárdica isolada"],
  "Em doentes com falha prévia da radiofrequência. O espasmo coronário transitório foi o principal efeito, evitado a > 5 mm da artéria e com nitroglicerina profilática.", 3)
Q(T, "Chaldoupi et al., Heart Rhythm 2024", "Qual é a principal preocupação de segurança ao aplicar energia de campo pulsado perto das artérias coronárias?",
  "Espasmo coronário (transitório)", ["Fístula esofágica", "Paralisia frénica permanente", "Hemólise maciça"],
  "Com aplicação diretamente sobre a artéria houve espasmo transitório sem alterações na OCT. A nitroglicerina profilática ajudou.", 3)
Q(T, "Tonko et al., Heart Rhythm 2024", "No mapeamento de contacto epicárdico, por que razão a gordura epicárdica é um fator de confusão?",
  "Causa 'falsa' baixa voltagem e isola a energia de radiofrequência", ["Aumenta a voltagem", "Simula ondas épsilon", "Conduz melhor a corrente"],
  "A métrica de 'peak frequency' ajuda a distinguir sinais near-field de alta frequência (substrato real) de sinais far-field de baixa frequência (gordura ou mau contacto).", 3)
Q(T, "Fisher, Heart Rhythm 2024 – Iconic Figure", "Quem publicou em 1959 o primeiro uso clínico do pacing ventricular transvenoso, em doentes com crises de Stokes-Adams?",
  "Seymour Furman e John Schwedel", ["Wilson Greatbatch", "Rune Elmqvist", "Werner Forssmann"],
  "O artigo foi inicialmente rejeitado pelo NEJM e aceite depois de o editor ver um doente com pacemaker. Antes disso o pacing exigia toracotomia ou elétrodos transcutâneos dolorosos.", 2)
Q(T, "Singh & Sanghvi, Heart Rhythm 2024 – Top Stories", "Que genes de canais de pacemaker estão enriquecidos nas células do nó sinusal?",
  "HCN1 e HCN4", ["KCNQ1 e KCNH2", "RYR2 e CASQ2", "MYH7 e MYBPC3"],
  "O artigo destaca também os canais de potássio intracelulares (BKCa, KATP) na fisiopatologia do nó sinusal e na FA. Variantes de BKCa associaram-se a FA permanente.", 3)
