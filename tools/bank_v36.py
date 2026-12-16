# -*- coding: utf-8 -*-
"""v3.6 – Tema 14: SAV e farmacologia cardiovascular.
ERC 2025, AHA 2025, ERC-ESICM 2025, ESC 2019–2026 e ACC/AHA 2025–2026.
IMPORTANTE: banco acrescentado no FIM da lista (build.py) para não mudar os ids anteriores.
"""
ERC = "ERC 2025 – Ressuscitação"
AHA = "AHA 2025 – SAV no adulto"
PRC = "ERC-ESICM 2025 – Cuidados pós-reanimação"
HF = "ESC 2026 – Insuficiência cardíaca"
HF21 = "ESC 2021/2023 – Insuficiência cardíaca"
ACS = "ESC 2023 – Síndromes coronárias agudas"
CCS = "ESC 2024 – Síndromes coronárias crónicas"
AF = "ESC 2024 – Fibrilhação auricular"
HTA = "ESC 2024 – Hipertensão"
LIP = "ESC/EAS 2019 (atualização 2025) e ACC/AHA 2026 – Dislipidemia"
PE = "ESC 2019 – TEP"
PERI = "ESC 2025 – Miocardite e pericardite"
PH = "ESC/ERS 2022 – Hipertensão pulmonar"
T = 14

CASES = []
def CASE(cid, t, title, steps):
    CASES.append((cid, t, title, steps))
def S(stem, q, ok, wr, e, ref, img=None, lvl=2):
    assert len(wr) == 3
    return dict(st=stem, q=q, o=[ok] + wr, e=e, ref=ref, img=img, lvl=lvl)

CASE('c20', T, 'PCR em FV no balneário', [
 S('Futebolista masters de 52 anos colapsa no balneário após o jogo. Não responde e tem respiração ofegante. Chega o desfibrilhador manual.',
   'O monitor mostra este ritmo. Qual é a sequência correta?', 'Choque imediato e retomar logo as compressões durante 2 min, sem pesquisar pulso',
   ['Pesquisar pulso durante 30 s antes de decidir', 'Adrenalina 1 mg antes do 1.º choque', 'Amiodarona 300 mg e depois choque'],
   'Na FV, cada minuto sem choque reduz a sobrevida. Após o choque retomam-se as compressões de imediato; o ritmo só se reavalia ao fim de 2 min.', ERC, 'ecg:vf', 1),
 S('Após o 3.º choque a FV persiste. Já há acesso venoso periférico.',
   'Segundo o ERC 2025, que fármacos se dão agora?', 'Adrenalina 1 mg e amiodarona 300 mg IV',
   ['Só adrenalina 1 mg', 'Amiodarona 150 mg e lidocaína 100 mg', 'Bicarbonato de sódio 50 mmol de rotina'],
   'No ERC, adrenalina e amiodarona 300 mg vêm após o 3.º choque; amiodarona 150 mg após o 5.º. Na AHA 2025, a 1.ª adrenalina pode vir após o 2.º choque.', ERC, None, 2),
 S('Após o 4.º choque há ROSC. O ECG de 12 derivações é o seguinte.',
   'Qual é a prioridade?', 'Coronariografia imediata (supra de ST após PCR)',
   ['Esperar 24 h e repetir o ECG', 'Fibrinólise de rotina pós-PCR', 'TC cerebral antes de qualquer outro exame em todos os casos'],
   'Com supra de ST pós-ROSC, a coronariografia é imediata. Sem supra, só se a probabilidade de oclusão coronária aguda for alta (ERC-ESICM 2025).', PRC, 'e12:stemi', 2),
 S('O doente continua em coma após a angioplastia da coronária direita.',
   'Que objetivos de temperatura e de pressão arterial recomenda o ERC-ESICM 2025?', 'Prevenir a febre (≤ 37,5 °C) durante 36–72 h e PAM > 60–65 mmHg',
   ['Hipotermia a 32 °C de rotina durante 24 h', 'Febre permitida até 39 °C', 'PAM 50 mmHg para proteger a angioplastia'],
   'Também: SpO₂ 94–98%, normocapnia, levetiracetam ou valproato se convulsões e prognóstico multimodal ≥ 72 h.', PRC, None, 2),
 S('Alta ao 10.º dia. FEVE de 45%, LDL de 128 mg/dL, sem hemorragias. Fez stent na coronária direita.',
   'Qual é a combinação de prevenção secundária mais adequada?', 'DAPT 12 meses com prasugrel ou ticagrelor, estatina de alta intensidade e reabilitação cardíaca',
   ['Aspirina isolada e regresso imediato à competição sem reabilitação', 'DOAC em dose plena associado a aspirina de forma indefinida', 'Clopidogrel durante 1 mês, sem estatina, e prova de esforço aos 6 meses'],
   'DAPT 12 meses é o padrão. Alvo de LDL < 55 mg/dL e redução ≥ 50%. O regresso ao desporto decide-se após reabilitação, sem isquemia nem arritmias.', ACS, None, 2),
])

CASE('c21', T, 'Taquicardia de QRS largo com EAM antigo', [
 S('Homem de 64 anos com EAM anterior há 5 anos chega com palpitações. PA 118/76 mmHg, consciente, sem dor nem dispneia.',
   'Perante este traçado, qual é a hipótese de trabalho?', 'TV monomórfica até prova em contrário',
   ['TSV com aberrância, por estar estável', 'Taquicardia sinusal', 'Flutter auricular 2:1 com certeza'],
   'Taquicardia de QRS largo num doente com cicatriz de enfarte é TV em mais de 80% dos casos. A estabilidade hemodinâmica não a exclui.', ERC, 'ecg:vt', 1),
 S('O doente mantém-se estável.',
   'Qual é a abordagem farmacológica do ERC 2025?', 'Amiodarona 300 mg IV em 10–60 min',
   ['Verapamil 5 mg IV em 2 min', 'Adenosina 18 mg como 1.ª escolha', 'Digoxina 0,5 mg IV em bólus'],
   'A cardioversão sincronizada sob sedação é alternativa. O verapamil numa TV pode precipitar colapso. Na AHA, alternativas: amiodarona 150 mg em 10 min ou procainamida 20–50 mg/min.', ERC, None, 2),
 S('Durante a perfusão a PA desce para 78/40 mmHg e o doente fica confuso.',
   'O que fazer agora?', 'Cardioversão elétrica sincronizada imediata sob sedação',
   ['Choque não sincronizado de 360 J', 'Aguardar o fim da amiodarona', 'Adenosina em bólus rápido'],
   'Com sinais adversos, a cardioversão sincronizada é imediata (até 3 tentativas). A desfibrilhação não sincronizada reserva-se para a TV sem pulso e a TV polimórfica.', ERC, None, 2),
 S('Recupera ritmo sinusal. FEVE 30%, sem isquemia aguda.',
   'Qual é a estratégia a longo prazo?', 'CDI em prevenção secundária, terapêutica da IC otimizada e ablação a considerar',
   ['Amiodarona oral isolada, sem CDI, para sempre', 'Alta sem mais tratamento, porque a TV terminou', 'Flecainida oral para prevenir recorrências da TV'],
   'A flecainida está contraindicada na cardiopatia isquémica (CAST). O CDI reduz a mortalidade em prevenção secundária.', HF, None, 2),
])

CASE('c22', T, 'IC com FEVE reduzida: da descompensação à alta', [
 S('Mulher de 58 anos com dispneia em repouso, ortopneia e edemas. PA 132/80 mmHg, extremidades quentes, crepitações bibasais. FEVE 28%. Tomava furosemida 40 mg/dia.',
   'Qual é o tratamento inicial da congestão?', 'Furosemida IV em dose 1–2,5 × a dose oral habitual',
   ['Furosemida oral 20 mg e reavaliar em 1 semana', 'Dobutamina em perfusão como 1.ª medida', 'Suspender todos os diuréticos pela função renal'],
   'Perfil quente e húmido: 40–100 mg IV, avaliando a natriurese às 2 h. Se a natriurese for < 50–70 mmol/L às 2 h ou o débito < 100–150 mL/h, duplica-se a dose e depois junta-se acetazolamida ou tiazida.', HF21, None, 1),
 S('Ao 4.º dia está euvolémica, PA 112/70 mmHg, FC 84 bpm em ritmo sinusal, K⁺ 4,4 mmol/L, TFG 58 mL/min.',
   'Como iniciar a terapêutica de base antes da alta?', 'Iniciar os quatro pilares em dose baixa e titular rapidamente',
   ['Iniciar só IECA e esperar 6 meses pelos outros', 'Manter só o diurético até a FEVE melhorar', 'Iniciar um fármaco novo por mês, em dose alvo'],
   'ESC 2026: terapêutica fundacional iniciada cedo e quase em simultâneo. O STRONG-HF mostrou benefício da titulação rápida nas semanas após a alta.', HF, None, 2),
 S('Três meses depois: FC 76 bpm em ritmo sinusal com bisoprolol 10 mg, ferritina 80 µg/L, FEVE 30%, QRS 160 ms com BRE.',
   'Que medidas se acrescentam?', 'Ferro EV, ivabradina e TRC com desfibrilhador (TRC-D)',
   ['Digoxina e amiodarona profiláticas', 'Suspender o β-bloqueante', 'Só aumentar o diurético'],
   'Ferro EV se ferritina < 100 µg/L; ivabradina se RS com FC ≥ 70 apesar do β-bloqueante; TRC se QRS ≥ 150 ms com BRE e FEVE ≤ 35%.', HF, None, 3),
])

# ---------- questões avulsas ----------
B = []
def Q(t, ref, q, ok, wr, e, lvl=2, img=None):
    assert len(wr) == 3; B.append(dict(t=t, ref=ref, q=q, o=[ok] + wr, e=e, lvl=lvl, img=img))

# SAV – paragem cardíaca
Q(T, ERC, "Num ritmo não desfibrilhável (AESP/assistolia), quando se dá a 1.ª adrenalina segundo o ERC 2025?",
  "Logo que haja acesso vascular", ["Após 3 ciclos de RCP", "Só depois de intubar", "Nunca na assistolia"],
  "Adrenalina 1 mg IV/IO o mais cedo possível e depois a cada 3–5 min (ciclos alternados).", 1)
Q(T, AHA, "Na FV/TV sem pulso, quando recomenda a AHA 2025 a 1.ª dose de adrenalina?",
  "Após o 2.º choque", ["Antes do 1.º choque", "Só após o 5.º choque", "Nunca nos ritmos desfibrilháveis"],
  "No ERC a 1.ª adrenalina vem após o 3.º choque. Em ambos, repete-se a cada 3–5 min.", 2)
Q(T, ERC, "Que dose de amiodarona se dá na FV refratária após o 3.º choque, e qual após o 5.º?",
  "300 mg e depois 150 mg", ["150 mg e depois 300 mg", "5 mg/kg e depois 900 mg", "600 mg em dose única"],
  "Alternativa: lidocaína 1–1,5 mg/kg (AHA) ou 100 mg (ERC), seguida de metade da dose.", 1)
Q(T, AHA, "Qual é a via de acesso vascular de 1.ª escolha na PCR do adulto (AHA e ERC 2025)?",
  "Intravenosa; intraóssea se a IV falhar", ["Intraóssea sempre como 1.ª tentativa", "Endotraqueal, com dose dupla", "Intracardíaca, se não houver veia"],
  "Ensaios recentes (PARAMEDIC-3, IVIO) não mostraram vantagem da via IO como primeira tentativa.", 1)
Q(T, ERC, "Qual é a energia mínima do 1.º choque bifásico na FV segundo o ERC 2025?",
  "≥ 150 J", ["50 J", "100 J", "360 J obrigatoriamente bifásico"],
  "A AHA remete para a energia do fabricante (120–200 J). Se não houver resposta, aumentar a energia quando o aparelho o permite.", 2)
Q(T, ERC, "FV presenciada e monitorizada na sala de hemodinâmica, com desfibrilhador já ligado. O que fazer?",
  "Até 3 choques seguidos antes de iniciar as compressões", ["Começar sempre por 2 min de RCP", "Adrenalina antes do 1.º choque", "Murro precordial e esperar"],
  "Os 3 choques seguidos contam como o 1.º choque para o calendário da adrenalina e da amiodarona.", 2)
Q(T, ERC, "Onde se coloca a pá lateral do desfibrilhador, segundo a ênfase do ERC 2025?",
  "Abaixo da axila, na linha axilar média", ["Sobre o mamilo esquerdo", "Na linha médio-clavicular esquerda", "No dorso, à direita da coluna"],
  "Uma pá demasiado anterior reduz a corrente que atravessa o miocárdio.", 1)
Q(T, ERC, "Durante a RCP com tubo traqueal, uma subida súbita e mantida do ETCO₂ sugere:",
  "Retorno da circulação espontânea", ["Intubação esofágica", "Hiperventilação", "Fim da eficácia da adrenalina"],
  "A capnografia confirma o tubo, monitoriza a qualidade das compressões e deteta o ROSC sem interromper a RCP.", 1)
Q(T, ERC, "Com via aérea avançada colocada, como se ventila durante a RCP?",
  "Compressões contínuas e 10 ventilações por minuto", ["30:2 mantém-se sempre", "20 ventilações por minuto", "Só oxigénio passivo, sem ventilar"],
  "A hiperventilação aumenta a pressão intratorácica e reduz o retorno venoso.", 1)
Q(T, AHA, "O que diz a AHA 2025 sobre a dupla desfibrilhação sequencial e a mudança de vetor na FV refratária?",
  "A utilidade não está estabelecida; não são recomendadas por rotina", ["São obrigatórias após o 2.º choque", "Substituem a amiodarona", "Estão contraindicadas em qualquer caso"],
  "O ILCOR 2025 sugere-as na FV refratária, com base num ensaio pequeno (DOSE-VF). A AHA foi mais conservadora.", 3)
Q(T, ERC, "PCR com suspeita forte de TEP maciço. Após administrar trombolítico, durante quanto tempo se deve manter a RCP?",
  "60–90 minutos antes de parar", ["5 minutos", "Parar logo se não houver ROSC ao 2.º ciclo", "Só até acabar a perfusão"],
  "O trombolítico precisa de tempo para atuar. Considerar trombectomia ou ECPR em centros.", 2)
Q(T, ERC, "PCR em FV num doente com temperatura central de 28 °C. Qual é a conduta?",
  "Até 3 choques, sem adrenalina até ≥ 30 °C, e reaquecer", ["Protocolo normal, com adrenalina a cada 3–5 min", "Parar a reanimação aos 20 min sem ROSC", "Adrenalina a cada minuto até aquecer"],
  "Entre 30 e 35 °C, os intervalos da adrenalina duplicam (6–10 min).", 2)
Q(T, ERC, "PCR numa grávida de 32 semanas. Além do SAV habitual com desvio manual do útero para a esquerda:",
  "Cesariana perimortem se não houver ROSC em 4 min, com extração até aos 5 min", ["Esperar 20 min antes de qualquer decisão obstétrica", "Reduzir as doses de adrenalina para metade", "Não desfibrilhar"],
  "Doses e energias são as habituais. A extração fetal melhora o retorno venoso e as hipóteses de ROSC.", 2)
Q(T, PRC, "Que objetivo de saturação de O₂ recomenda o ERC-ESICM 2025 após o ROSC?",
  "94–98%", ["100% sempre", "85–90%", "> 99% com FiO₂ 1,0 durante 24 h"],
  "A hiperóxia e a hipoxemia são ambas prejudiciais. Normocapnia: PaCO₂ 35–45 mmHg.", 1)
Q(T, PRC, "Após uma PCR, que fármacos de 1.ª linha recomenda o ERC-ESICM 2025 para tratar convulsões?",
  "Levetiracetam ou valproato de sódio", ["Fenitoína profilática em todos", "Nenhum: não se tratam", "Tiopental de rotina"],
  "Não se faz profilaxia anticonvulsivante.", 2)
Q(T, PRC, "Doente reanimado de PCR extra-hospitalar, sem supra de ST e sem suspeita clínica de oclusão. Coronariografia:",
  "Adiar, salvo alta probabilidade de oclusão aguda", ["Imediata em todos os reanimados", "Contraindicada em qualquer reanimado", "Só se fará ao fim de 30 dias"],
  "Com supra de ST, é imediata.", 2)

# Peri-paragem
Q(T, ERC, "Bradicardia sintomática com hipotensão. Qual é a dose de atropina no ERC 2025?",
  "500 µg IV, repetir até 3 mg", ["5 mg IV em bólus único", "0,1 mg IV a cada 10 min", "1 mg SC, repetir até 10 mg"],
  "A AHA usa 1 mg a cada 3–5 min, também até 3 mg. Se não houver resposta: isoprenalina, adrenalina ou pacing.", 1)
Q(T, ERC, "Bradicardia sintomática num doente com transplante cardíaco. Porque se evita a atropina?",
  "Pode causar bloqueio AV paradoxal no coração desnervado", ["Causa hipercaliemia grave no transplantado", "Interage com todos os imunossupressores", "Provoca rejeição aguda do enxerto"],
  "Usar aminofilina, isoprenalina ou pacing.", 3)
Q(T, ERC, "Taquicardia regular de QRS estreito, estável, a 190 bpm. Qual é o 1.º passo?",
  "Manobra de Valsalva modificada", ["Amiodarona 300 mg IV em 20 min", "Cardioversão elétrica sem sedação", "Digoxina 0,5 mg IV em bólus"],
  "Soprar 15 s em pé ou semissentado e depois deitar com as pernas elevadas. A Valsalva modificada converte mais do dobro das TSV do que a clássica (REVERT: 43% vs 17%). Se falhar: adenosina 6 mg → 12 mg (→ 18 mg no ERC).", 1)
Q(T, ERC, "Em que doentes se começa a adenosina por 3 mg em vez de 6 mg?",
  "Acesso central, transplante cardíaco, dipiridamol ou carbamazepina", ["Todos os doentes com mais de 65 anos", "Asma ligeira controlada com inaladores", "Doentes medicados com β-bloqueante oral"],
  "O efeito da adenosina é potenciado nestas situações. É contraindicada na asma grave e na FA pré-excitada.", 3)
Q(T, AHA, "Segundo a AHA 2025, que energia inicial é preferível na cardioversão sincronizada da FA e do flutter?",
  "≥ 200 J", ["10 J", "50 J em todos os aparelhos", "A energia não importa"],
  "Energias iniciais mais altas aumentam o sucesso ao 1.º choque e reduzem o número de choques.", 2)
Q(T, ERC, "Taquicardia de QRS largo e irregular, a 240 bpm, num jovem com WPW, estável. Que fármacos se evitam?",
  "Bloqueadores do nó AV (adenosina, digoxina, verapamil)", ["Procainamida IV em perfusão", "Cardioversão elétrica sincronizada", "Ibutilida IV em centro especializado"],
  "Evitar também diltiazem e β-bloqueante. Na FA pré-excitada, bloquear o nó AV favorece a condução pela via acessória e pode causar FV.", 2)
Q(T, AHA, "TV polimórfica sustentada com pulso. Segundo a AHA 2025, como se trata?",
  "Desfibrilhação imediata, como se fosse instável", ["Adenosina 6 mg em bólus rápido", "Amiodarona oral e reavaliar", "Cardioversão sincronizada de 50 J"],
  "Choque não sincronizado: a sincronização falha porque o QRS varia. Se houver QT longo (torsades), juntar magnésio 2 g IV.", 2)
Q(T, ERC, "Hipercaliemia de 7,2 mmol/L com QRS largo e T apiculadas. Qual é o 1.º fármaco?",
  "Cálcio IV", ["Furosemida oral em dose alta", "Resina de troca oral isolada", "Espironolactona em dose baixa"],
  "Cloreto de cálcio 10% 10 mL ou gluconato de cálcio 10% 30 mL: estabiliza a membrana em minutos. Depois: insulina + glicose, salbutamol e remoção do K⁺ (quelantes, diálise).", 1)
Q(T, ERC, "Anafilaxia com broncospasmo e hipotensão num adulto. Qual é o tratamento imediato?",
  "Adrenalina 0,5 mg IM, repetir aos 5 min se necessário", ["Anti-histamínico oral isolado", "Hidrocortisona IV isolada", "Adrenalina 1 mg IV em bólus num doente com pulso"],
  "A adrenalina IV em bólus reserva-se para a PCR. Fluidos e oxigénio são complementares.", 1)
Q(T, ERC, "PCR por toxicidade de anestésico local após um bloqueio regional. Que antídoto se usa?",
  "Emulsão lipídica a 20%", ["Naloxona em doses crescentes", "Flumazenil IV em bólus", "Protamina na dose da heparina"],
  "1,5 mL/kg em bólus e depois perfusão. Manter a RCP prolongada; pode ser necessário ECLS.", 2)
Q(T, ERC, "Intoxicação grave por β-bloqueante com bradicardia e choque. Que medidas específicas se usam?",
  "Glucagon, insulina em dose alta com glicose e cálcio", ["Atropina isolada em doses repetidas", "Fluidos isolados em grande volume", "Verapamil IV para controlar a FC"],
  "A insulina em dose alta melhora a contractilidade no choque por β-bloqueantes e BCC.", 3)

# IC
Q(T, HF, "Pela ESC 2026, a terapêutica fundacional da IC com FEVE reduzida deve iniciar-se:",
  "Cedo e quase em simultâneo, em doses baixas, titulando depois", ["Um fármaco de cada vez, a cada 3 meses", "Só após a FEVE recuperar", "Só depois de implantar um CDI"],
  "Os quatro pilares têm benefício precoce (semanas). Esperar por 'doses alvo' de um antes de iniciar o seguinte atrasa o benefício.", 2)
Q(T, HF21, "Ao trocar um IECA por sacubitril/valsartan, que intervalo é obrigatório?",
  "36 horas", ["Nenhum: troca no mesmo dia", "7 dias", "2 horas"],
  "A neprilisina e a ECA degradam a bradicinina; a inibição simultânea aumenta o angioedema.", 2)
Q(T, HF21, "Na IC com FEVE reduzida, quando está indicado ferro EV?",
  "Ferritina < 100, ou 100–299 µg/L com TSAT < 20%", ["Só quando a hemoglobina é < 8 g/dL", "Em todos os doentes, sem análises", "Nunca: o ferro oral é o preferido"],
  "Carboximaltose ou derisomaltose férrica melhoram sintomas e reduzem hospitalizações. O ferro oral é pouco eficaz na IC.", 2)
Q(T, HF21, "Doente com IC-FEr em ritmo sinusal, FC 78 bpm com bisoprolol 10 mg. Que fármaco pode juntar-se?",
  "Ivabradina", ["Verapamil", "Diltiazem", "Flecainida"],
  "A ivabradina exige ritmo sinusal e FC ≥ 70 bpm apesar do β-bloqueante na dose máxima tolerada (SHIFT).", 1)
Q(T, HF, "Pela ESC 2026, qual destes fármacos é recomendado (classe I) na IC crónica qualquer que seja a FEVE?",
  "Antagonista mineralocorticoide", ["Ivabradina em ritmo sinusal", "Digoxina em dose baixa", "Vericiguat após descompensação"],
  "A ESC 2026 estendeu a recomendação dos ARM à FEVE preservada; os iSGLT2 também são classe I em toda a gama de FEVE.", 2)
Q(T, HF21, "IC descompensada sob furosemida IV: natriurese de 35 mmol/L às 2 h. O que fazer?",
  "Duplicar a dose de diurético de ansa", ["Suspender o diurético por ineficácia", "Iniciar dopamina em 'dose renal'", "Esperar 48 h sem alterar a dose"],
  "Uma natriurese < 50–70 mmol/L às 2 h indica resposta insuficiente. O ADVOR mostrou melhor descongestão com acetazolamida.", 3)
Q(T, HF21, "No choque cardiogénico, qual é o vasopressor de 1.ª linha?",
  "Noradrenalina", ["Dopamina", "Fenilefrina isolada", "Vasopressina isolada"],
  "A dopamina associou-se a mais arritmias e mortalidade no choque cardiogénico (SOAP II). A dobutamina ou o levosimendan juntam-se para o baixo débito.", 2)

# SCA e SCC
Q(T, ACS, "Na SCA sem supra de ST em que se prevê ICP, que inibidor P2Y12 a ESC 2023 prefere?",
  "Prasugrel", ["Clopidogrel de rotina", "Ticlopidina", "Nenhum até à alta, por segurança"],
  "Classe IIa, baseada no ISAR-REACT 5. O prasugrel está contraindicado com AVC/AIT prévio e usa-se em dose de 5 mg se ≥ 75 anos ou < 60 kg.", 2)
Q(T, ACS, "Após SCA com stent, num doente de alto risco hemorrágico (HBR), a ESC 2023 admite:",
  "DAPT 1–3 meses e depois um só antiagregante", ["DAPT obrigatória durante 24 meses", "Nenhum antiagregante após o stent", "Tripla terapêutica durante 12 meses"],
  "O padrão é 12 meses de DAPT. Estratégias mais curtas ou de desescalada reduzem hemorragias.", 2)
Q(T, ACS, "Doente com FA e SCA tratado com stent, sem alto risco trombótico. Qual é o esquema antitrombótico?",
  "DOAC + clopidogrel; aspirina só até 1 semana; DOAC isolado aos 12 meses", ["AVK + aspirina + ticagrelor durante 12 meses", "Só aspirina", "DOAC + prasugrel + aspirina 6 meses"],
  "Prasugrel e ticagrelor não se recomendam em tripla terapêutica pelo risco hemorrágico.", 3)
Q(T, ACS, "Qual é o alvo de LDL-C após SCA (risco muito alto) segundo a ESC?",
  "< 55 mg/dL e redução ≥ 50% do valor basal", ["< 130 mg/dL", "< 100 mg/dL", "Não há alvo, só dose de estatina"],
  "Se houver novo evento em 2 anos, pode considerar-se < 40 mg/dL. A ACC/AHA 2026 também voltou a usar alvos (< 55 mg/dL no risco muito alto).", 1)
Q(T, ACS, "Após EAM com FEVE de 60%, qual é a evidência atual sobre o β-bloqueante a longo prazo?",
  "Benefício incerto, com ensaios recentes contraditórios", ["Benefício de mortalidade inequívoco em todos", "Contraindicado em todos após o enfarte", "Útil apenas se houver hipertensão pulmonar"],
  "REDUCE-AMI e REBOOT foram neutros; o BETAMI-DANBLOCK foi favorável com FEVE ≥ 40%. Com FEVE ≤ 40% o β-bloqueante é recomendado. Com FEVE preservada decide-se caso a caso (angina, arritmias, HTA).", 3)
Q(T, ACS, "Qual é a dose de tenecteplase num doente de 78 anos com STEMI sem acesso a ICP em tempo útil?",
  "Metade da dose ajustada ao peso", ["Dose plena", "Dose dupla", "Tenecteplase contraindicada após os 75 anos"],
  "Ajuste adotado após o estudo STREAM, para reduzir a hemorragia intracraniana. Juntar aspirina e clopidogrel.", 3)
Q(T, CCS, "Na síndrome coronária crónica, que anti-anginosos são de 1.ª linha (ESC 2024)?",
  "β-bloqueante ou bloqueador dos canais de cálcio", ["Ranolazina isolada", "Nitratos de longa ação isolados", "Ivabradina isolada"],
  "Os de 2.ª linha (nitratos de longa ação, ranolazina, ivabradina, trimetazidina, nicorandil) juntam-se ou substituem consoante FC, PA e tolerância.", 1)
Q(T, CCS, "Na síndrome coronária crónica, a colquicina 0,5 mg/dia:",
  "Pode ser considerada para reduzir eventos (IIa)", ["Está contraindicada em todos os doentes", "Substitui a estatina se houver mialgias", "É classe I em todos, como a aspirina"],
  "Baseada no LoDoCo2. Evitar na DRC grave e com interações (inibidores fortes do CYP3A4/gp-P).", 2)
Q(T, ACS, "Doente que tomou sildenafil há 6 h chega com angina. Que fármaco é contraindicado?",
  "Nitratos", ["Aspirina", "Estatina", "Heparina"],
  "Risco de hipotensão grave: evitar nitratos 24 h após sildenafil/vardenafil e 48 h após tadalafil. Também se evitam no enfarte do VD e na EA grave.", 1)

# FA
Q(T, AF, "Doente com FA, 82 anos, 58 kg, creatinina 1,2 mg/dL. Qual é a dose de apixabano?",
  "2,5 mg 2×/dia", ["5 mg 2×/dia", "10 mg 2×/dia", "2,5 mg 1×/dia"],
  "Este doente tem idade ≥ 80 e peso ≤ 60 kg. Reduz-se com 2 de 3 critérios: idade ≥ 80 anos, peso ≤ 60 kg, creatinina ≥ 1,5 mg/dL.", 2)
Q(T, AF, "Em que doentes com FA se usa AVK em vez de DOAC?",
  "Prótese mecânica ou estenose mitral moderada a grave", ["Idade superior a 75 anos", "Insuficiência mitral ligeira a moderada", "FA paroxística com episódios curtos"],
  "Os DOAC aumentaram eventos nas próteses mecânicas (RE-ALIGN). Na bioprótese e na doença valvular não reumática os DOAC são adequados.", 1)
Q(T, AF, "No controlo da FC na FA com FEVE de 30%, que fármacos se evitam?",
  "Verapamil e diltiazem", ["β-bloqueantes", "Digoxina", "Amiodarona em situação aguda"],
  "Os BCC não di-hidropiridínicos são inotrópicos negativos; usam-se só com FEVE > 40%.", 1)
Q(T, AF, "Um doente com FA e CHA₂DS₂-VA de 3 não quer anticoagulante. Pela ESC 2024, a aspirina:",
  "Não é alternativa: não previne o AVC de forma eficaz e causa hemorragia", ["É equivalente ao DOAC", "É preferida acima dos 75 anos", "Substitui o DOAC se associada a clopidogrel em todos"],
  "Se houver contraindicação real à anticoagulação, considerar oclusão do apêndice auricular esquerdo.", 2)

# HTA e lípidos
Q(T, HTA, "Como deve iniciar-se o tratamento farmacológico na maioria dos hipertensos (ESC 2024)?",
  "Associação dupla em dose baixa, num só comprimido", ["Monoterapia com β-bloqueante em dose alta", "Três fármacos em comprimidos separados", "Associação de IECA com ARA"],
  "O comprimido único melhora a adesão. A associação IECA + ARA está contraindicada (hipercaliemia, lesão renal).", 1)
Q(T, HTA, "Que alvo de PAS propõe a ESC 2024 para a maioria dos adultos tratados, se bem tolerado?",
  "120–129 mmHg", ["< 160 mmHg", "140–149 mmHg", "< 110 mmHg em todos"],
  "No idoso frágil ou com hipotensão ortostática, o alvo é o mais baixo que for razoavelmente tolerado.", 1)
Q(T, HTA, "HTA resistente confirmada por MAPA, com boa adesão a IECA + amlodipina + indapamida. Qual é o 4.º fármaco?",
  "Espironolactona", ["Segundo IECA", "Nifedipina de ação curta", "Clonidina de 1.ª escolha"],
  "PATHWAY-2. Vigiar K⁺ e função renal. Alternativas: eplerenona, amilorida, β-bloqueante, α-bloqueante; desnervação renal em centros.", 2)
Q(T, LIP, "Doente de prevenção secundária com mialgias a todas as estatinas testadas. Que fármaco reduz eventos?",
  "Ácido bempedoico (CLEAR Outcomes)", ["Niacina", "Fibrato isolado", "Ómega-3 de venda livre"],
  "Pode associar-se a ezetimiba. Se o LDL continuar alto: iPCSK9 ou inclisiran.", 2)
Q(T, LIP, "Segundo a ACC/AHA 2026 (e a ESC), quantas vezes se deve medir a Lp(a) num adulto?",
  "Pelo menos uma vez na vida", ["Todos os meses", "Nunca: não tem valor", "Só após enfarte"],
  "A Lp(a) é sobretudo genética e estável. Valores altos justificam controlo mais intensivo dos outros fatores.", 1)
Q(T, LIP, "Doente com SCA, LDL de 90 mg/dL sob atorvastatina 80 mg + ezetimiba 10 mg. Qual é o passo seguinte?",
  "Juntar um inibidor da PCSK9 (ou inclisiran)", ["Trocar para sinvastatina 20 mg", "Suspender a ezetimiba", "Aguardar 2 anos"],
  "Alvo < 55 mg/dL. Os anticorpos anti-PCSK9 reduzem o LDL cerca de 60% e os eventos (FOURIER, ODYSSEY OUTCOMES).", 2)

# TEV, pericárdio, HP
Q(T, PE, "TEP de risco intermédio-baixo, sem cancro nem insuficiência renal. Qual é o regime de apixabano?",
  "10 mg 2×/dia durante 7 dias e depois 5 mg 2×/dia", ["5 mg 1×/dia desde o início", "2,5 mg 2×/dia desde o início", "Só após 5 dias de HBPM"],
  "O rivaroxabano usa 15 mg 2×/dia 21 dias e depois 20 mg/dia. O edoxabano e o dabigatrano exigem ≥ 5 dias de anticoagulante parentérico antes.", 2)
Q(T, PERI, "Na pericardite aguda, durante quanto tempo se mantém a colquicina no 1.º episódio?",
  "3 meses (6 meses na recorrência)", ["3 dias", "Para sempre", "Só enquanto houver febre"],
  "0,5 mg 2×/dia (1×/dia se < 70 kg), com aspirina ou ibuprofeno em dose anti-inflamatória e redução progressiva.", 1)
Q(T, PH, "Na HAP de risco baixo ou intermédio, qual é a terapêutica inicial recomendada?",
  "Antagonista da endotelina + inibidor da PDE-5", ["BCC em dose alta em todos os doentes", "Monoterapia com sildenafil e reavaliar", "Anticoagulação oral isolada"],
  "Os BCC só servem nos respondedores ao teste de vasorreatividade. O sotatercept junta-se se a resposta for insuficiente.", 2)


def build():
    out = []
    for cid, t, title, steps in CASES:
        for i, s in enumerate(steps):
            out.append(dict(t=t, ref=s['ref'], q=s['q'], o=s['o'], e=s['e'], lvl=s['lvl'], img=s['img'], c=cid, s=i, cs=title, st=s['st']))
    return out + B
if __name__ == '__main__':
    print(len(CASES), len(build()))
