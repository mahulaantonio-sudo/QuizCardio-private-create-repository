# -*- coding: utf-8 -*-
"""Questões com imagem geradas a partir das bibliotecas de ECG, painéis de EV e ilustrações.
Cada padrão gera uma questão de classificação IC25 e uma de identificação.
"""
import random
IC25 = "Critérios Internacionais de ECG 2025 (IC25)"
ZOR = "Zorzi et al. 2023 (SIC Sport) – EV em atletas"
M = "Manual de Cardiologia Desportiva (COI)"
MAS = "EAPC/ACC 2026 – Atletas Masters"
V, A, R, X = ("Verde – sem avaliação adicional", "Amarelo – pode requerer avaliação",
              "Vermelho – avaliação adicional", "Desqualificação imediata sem mais exames")
CAT = {'v': V, 'a': A, 'r': R}

# chave, categoria IC25 (None = só identificação), nome, contexto clínico, explicação, família
ECG = [
 ('brady', 'v', 'Bradicardia sinusal (~40 bpm)', 'Ciclista de 24 anos, assintomático.', 'Bradicardia sinusal ≥ 30 bpm é adaptação vagal ao treino de endurance.', 'r'),
 ('sarr', 'v', 'Arritmia sinusal respiratória', 'Remador de 19 anos, assintomático.', 'A variação cíclica do RR com P sinusais é fisiológica e acentuada pelo tónus vagal.', 'r'),
 ('av1', 'v', 'BAV de 1.º grau (PR ≈ 270 ms)', 'Corredor de 28 anos, assintomático.', 'PR entre 200 e 399 ms é verde. A partir de 400 ms é vermelho.', 'r'),
 ('mob1', 'v', 'BAV 2.º grau Mobitz I (Wenckebach)', 'Triatleta de 30 anos, registo em repouso.', 'O PR alonga até uma P não conduzir. É de origem vagal e desaparece com o esforço.', 'r'),
 ('mob2', 'r', 'BAV 2.º grau Mobitz II', 'Futebolista de 22 anos com tonturas ocasionais.', 'O PR é constante e de repente uma P não conduz. É infranodal e nunca é adaptativo.', 'r'),
 ('chb', 'r', 'BAV completo com escape ventricular', 'Atleta de 26 anos com síncope em treino.', 'Há dissociação AV com escape de QRS largo. Exige investigação e, em geral, pacemaker.', 'r'),
 ('erp', 'v', 'Repolarização precoce (elevação do ponto J com ST côncavo)', 'Velocista de 21 anos, assintomático.', 'Muito frequente no atleta, sobretudo nas derivações inferolaterais. Sem síncope ou história familiar, é benigna.', 'p'),
 ('aerp', 'v', 'Repolarização precoce anterior (J/ST convexo + T negativa)', 'Basquetebolista masculino de 23 anos. Padrão presente em V1–V4.', 'No IC25 é verde em homens, qualquer que seja a etnia, e foi renomeado por isso. A T negativa é precedida de elevação de J/ST. Em mulheres, a TWI que se estende a V4 deve ser investigada.', 'p'),
 ('juv', 'v', 'Padrão juvenil (T negativa anterior)', 'Nadadora de 14 anos. T negativas em V1–V3.', 'Com menos de 16 anos, a TWI em V1–V3 é verde.', 'p'),
 ('twifem', 'a', 'T negativa anterior (V1–V3) em atleta feminina adulta', 'Futebolista de 22 anos (sexo feminino). T negativas em V1–V3, sem elevação de J/ST.', 'Esta é uma novidade do IC25: em atletas femininas com ≥ 16 anos, a TWI em V1–V3 é amarela.', 'p'),
 ('lvh', 'v', 'Critério de voltagem isolado de HVE', 'Remador de 25 anos, sem outras alterações.', 'As voltagens altas isoladas são esperadas no atleta e não exigem eco por si só.', 'q'),
 ('crbbb', 'v', 'Bloqueio completo de ramo direito (QRS ≈ 130 ms)', 'Ciclista de 29 anos, assintomático.', 'No IC25, o BCRD com QRS < 140 ms é verde.', 'q'),
 ('crbbbw', 'r', 'Bloqueio completo de ramo direito com QRS ≥ 140 ms', 'Atleta de 35 anos, assintomático.', 'No IC25, um QRS ≥ 140 ms com padrão de BRD é vermelho.', 'q'),
 ('lbbb', 'r', 'Bloqueio completo de ramo esquerdo', 'Maratonista de 41 anos.', 'O BCRE é sempre anormal no atleta e exige eco, RMC e avaliação de doença coronária conforme a idade.', 'q'),
 ('twilat', 'r', 'Inversão de T lateral', 'Futebolista de 20 anos. T negativas em DI, aVL, V5 e V6.', 'A TWI lateral associa-se a miocardiopatias. Exige eco e RMC, mesmo com eco normal.', 'p'),
 ('twiinf', 'a', 'Inversão de T inferior', 'Andebolista de 24 anos. T negativa em DII, DIII e aVF.', 'No IC25 a TWI inferior isolada é amarela. Com outro achado amarelo ou história preocupante, avança-se para avaliação.', 'p'),
 ('stdep', 'r', 'Depressão do segmento ST', 'Halterofilista de 33 anos. Depressão de ST em V4–V6.', 'A depressão de ST ≥ 0,5 mm em ≥ 2 derivações contíguas nunca é adaptação ao treino.', 'p'),
 ('qwave', 'r', 'Ondas Q patológicas', 'Atleta de 27 anos. Ondas Q em DII, DIII e aVF.', 'Q/R ≥ 0,25 ou ≥ 40 ms em ≥ 2 derivações contíguas, excluindo aVR, III e V1. Investigar miocardiopatia e enfarte prévio.', 'q'),
 ('lowv', 'a', 'Baixa voltagem do QRS nos membros', 'Ciclista de 28 anos. QRS < 0,5 mV em todas as derivações dos membros.', 'No IC25 é amarelo. Zorzi 2023 considera-o sinal de alerta em atletas com EV (CAVD com envolvimento do VE, NILVS).', 'q'),
 ('wpw', 'r', 'Pré-excitação ventricular (padrão WPW)', 'Nadador de 17 anos, assintomático.', 'PR curto, onda delta e QRS largo. Exige estratificação da via acessória.', 'q'),
 ('lqt', 'r', 'QT longo', 'Nadadora de 16 anos com síncope na piscina. FC 60 bpm.', 'O QTc está muito prolongado (> 500 ms). Síncope durante a natação sugere LQT1.', 'p'),
 ('sqt', None, 'QT curto', 'Atleta de 19 anos com palpitações. FC 60 bpm.', 'O QT é muito curto, com T altas e pontiagudas. É uma canalopatia rara associada a FA e FV.', 'p'),
 ('brug1', 'r', 'Padrão de Brugada tipo 1', 'Judoca de 25 anos, registo durante episódio febril.', 'Elevação do ST ≥ 2 mm em coved com T negativa em V1–V2. Tratar a febre de forma agressiva.', 'p'),
 ('epsilon', None, 'Onda épsilon com T negativa', 'Atleta de 20 anos com EV de BCRE.', 'No IC25 (2026) a onda épsilon deixou de ser critério: tem grande variabilidade entre observadores. Traduz ativação tardia do VD e surge em fases avançadas de CAVD.', 'p'),
 ('af', 'r', 'Fibrilhação auricular', 'Ciclista veterano de 52 anos com palpitações.', 'Ritmo irregularmente irregular sem P. Avaliar estrutura, CHA₂DS₂-VA e opções de controlo do ritmo (ablação).', 'r'),
 ('pvc1i', 'a', 'Extrassístole ventricular isolada com eixo inferior', 'Futebolista de 21 anos. EV positiva nas derivações inferiores.', 'No IC25, uma única EV com eixo inferior é amarela. A origem provável é o trato de saída.', 'e'),
 ('pvc2', 'r', '≥ 2 extrassístoles ventriculares no traçado', 'Ciclista de 30 anos, assintomático.', 'Duas ou mais EV de qualquer morfologia são vermelho. A avaliação inicial inclui eco, prova de esforço e Holter com treino.', 'e'),
 ('pvcsc', 'r', 'EV de acoplamento curto (R sobre T)', 'Atleta de 18 anos com síncope.', 'Uma EV com acoplamento ≤ 350 ms é vermelha. Pode desencadear FV idiopática.', 'e'),
 ('bidir', None, 'Taquicardia ventricular bidirecional', 'Atleta de 15 anos durante a prova de esforço.', 'O eixo alterna 180° batimento a batimento. É típica da TVPC e indica teste genético (RYR2).', 'e'),
 ('wpwloss', None, 'Perda abrupta da pré-excitação no esforço', 'Nadador de 17 anos com WPW, prova de esforço.', 'A onda delta desaparece de repente com o aumento da FC. Já não é um preditor fiável de baixo risco: o IC25 e o HRS 2024 recomendam estudo eletrofisiológico.', 'r'),
]
NEXT = {  # próxima atitude para alguns padrões vermelhos/amarelos
 'twilat': ('Ecocardiograma e RMC com gadolínio; se normais, seguimento seriado', ['Alta sem seguimento', 'Coronariografia invasiva imediata', 'Ablação']),
 'wpw': ('Estratificação da via acessória (prova de esforço/estudo eletrofisiológico) e ablação se alto risco', ['Desqualificação definitiva', 'Verapamil e participação livre', 'Ignorar se assintomático']),
 'lqt': ('Confirmar QTc, prova de esforço, teste genético, beta-bloqueante (nadolol) e decisão partilhada', ['Sotalol', 'Alta – é adaptação ao treino', 'Ablação do nó AV']),
 'pvc2': ('Exames de 1.ª linha: análises, prova de esforço máxima, Holter de 12 derivações com treino e eco', ['Ablação imediata', 'Amiodarona empírica', 'Desqualificação definitiva']),
 'brug1': ('Antipirético, repetir ECG sem febre e referenciar a centro de arritmias', ['Flecainida', 'Prova de esforço máxima urgente', 'Alta, porque é repolarização precoce']),
 'mob2': ('Avaliação da condução (Holter, prova de esforço, eco/RMC) e eventual pacemaker', ['Atropina e regresso ao jogo', 'Alta – é vagal', 'Digoxina']),
 'epsilon': ('Eco, RMC e Holter para cardiomiopatia arritmogénica; evitar desporto de alta intensidade até esclarecer', ['Alta – é variante normal', 'Ablação imediata sem imagem', 'Beta-bloqueante e competição']),
 'crbbbw': ('Ecocardiograma (± RMC) para excluir doença estrutural', ['Alta sem exames', 'Pacemaker profilático', 'Coronariografia invasiva']),
}

PV = [
 ('rvot', 'Trato de saída do ventrículo direito', 'BCRE (negativa em V1) com eixo inferior: origem típica infundibular direita, geralmente benigna.', 'baixa'),
 ('lvot', 'Trato de saída do VE / anel mitral anterior', 'Eixo inferior e QRS positivo em V1 (positivo em todas as precordiais): origem no TSVE ou anel mitral anterior, geralmente benigna.', 'baixa'),
 ('lpf', 'Fascículo posterior esquerdo (EV fascicular)', 'Padrão de BRD (rsR\' em V1), eixo superior e QRS relativamente estreito: EV fascicular, comum em jovens.', 'baixa'),
 ('lvlat', 'Parede lateral do ventrículo esquerdo', 'Positiva em V1 e aVR e negativa em aVF: é a morfologia mais preocupante, por ser o local típico de NILVS.', 'alta'),
 ('rvinf', 'Parede inferior/ápex do ventrículo direito', 'BCRE com eixo superior: origem no VD fora do trato de saída, compatível com CAVD.', 'alta'),
]
RISK = {'baixa': 'Baixa probabilidade de doença se os exames de 1.ª linha forem normais',
        'alta': 'Alta probabilidade de doença – RMC mesmo com eco normal'}

ILLQ = [
 ('ill:hcm', 1, M + " cap. 19", "Eco de atleta de 19 anos com sopro que aumenta com Valsalva. O diagnóstico mais provável é:",
  "Miocardiopatia hipertrófica obstrutiva (septal assimétrica com SAM)", ["Coração de atleta", "Estenose aórtica valvular", "Amiloidose cardíaca"],
  "Hipertrofia septal assimétrica de 22 mm, parede posterior normal e movimento sistólico anterior da mitral, que causa obstrução dinâmica."),
 ('ill:athlete', 1, M + " cap. 40", "Eco de remador de 25 anos. Que interpretação é a mais provável?",
  "Remodelagem fisiológica (coração de atleta)", ["Miocardiopatia hipertrófica", "Miocardiopatia dilatada", "Miocardiopatia restritiva"],
  "Cavidade grande (61 mm), hipertrofia ligeira e simétrica e função diastólica normal são típicas do atleta de endurance."),
 ('ill:nilvs', 2, ZOR, "RMC de futebolista de 22 anos com EV de BRD e eixo superior que aumentam no esforço. O que mostra a imagem?",
  "Realce tardio subepicárdico lateral: cicatriz não isquémica do VE", ["Enfarte subendocárdico da DA", "Hipertrofia apical", "RMC normal"],
  "O padrão subepicárdico ou mesocárdico lateral, sem distribuição coronária, é o da NILVS (miocardite prévia, NDLVC, causas genéticas). O eco é muitas vezes normal."),
 ('ill:hcmlge', 2, M + " cap. 19", "RMC de atleta com septo de 19 mm e TWI lateral. O padrão de realce tardio é típico de:",
  "Miocardiopatia hipertrófica (LGE em placas nos pontos de inserção do VD)", ["Miocardite aguda", "Enfarte da circunflexa", "Coração de atleta"],
  "O LGE mesocárdico em placas nas zonas hipertrofiadas e nas junções do VD é característico. Um LGE ≥ 15% é modificador de risco."),
 ('ill:milge', 2, MAS, "RMC de maratonista de 55 anos com dor torácica no esforço. O padrão de realce tardio sugere:",
  "Enfarte prévio (LGE subendocárdico com distribuição coronária)", ["Miocardite", "Miocardiopatia hipertrófica", "Artefacto sem significado"],
  "O LGE subendocárdico ou transmural num território coronário (aqui anterior/DA) é isquémico. Nos masters, a doença coronária é a principal causa de PCR."),
 ('ill:acaoc', 2, M + " cap. 25", "Angio-TC de jovem com síncope de esforço. Qual é a anomalia representada?",
  "Coronária esquerda com origem no seio direito e trajeto interarterial", ["Coronária direita com origem na artéria pulmonar", "Fístula coronária", "Ponte miocárdica superficial"],
  "É a anomalia de maior risco de morte súbita no esforço. A abordagem habitual é cirúrgica."),
 ('ill:mad', 3, M + " cap. 23", "Eco de atleta de 28 anos com EV complexas e TWI inferior. A imagem mostra prolapso mitral com:",
  "Disjunção do anel mitral (MAD): fenótipo de prolapso arrítmico", ["Estenose mitral reumática", "Cordas tendinosas normais", "Fenda mitral congénita"],
  "Prolapso, MAD, LGE inferolateral/papilar, TWI inferior e EV complexas definem o prolapso mitral arrítmico."),
 ('ill:aorta', 2, M + " cap. 22", "Basquetebolista de 1,98 m com raiz da aorta de 46 mm. Interpretação:",
  "Dilatação patológica – investigar aortopatia (ex.: Marfan)", ["Adaptação normal ao treino em atletas altos", "Valor normal para a altura", "Achado sem necessidade de seguimento"],
  "Nos atletas, a raiz raramente ultrapassa 40 mm nos homens. 46 mm exige avaliação genética, sistémica e seriada, e limita desportos de contacto e isométricos."),
 ('ill:arvc', 2, M + " cap. 20", "Atleta de endurance com EV de BCRE e eixo superior. A RMC cine mostra o achado representado. Diagnóstico mais provável:",
  "Cardiomiopatia arritmogénica do VD", ["Coração de atleta com VD dilatado", "Comunicação interauricular", "Hipertensão pulmonar"],
  "Uma discinesia ou aneurisma regional do VD é critério major. A remodelagem fisiológica é global e sem alterações segmentares."),
 ('ill:aed', 1, M + " cap. 45", "Na imagem, as pás do DAE estão colocadas em posição:",
  "Anterolateral (infraclavicular direita e ápex)", ["Anteroposterior", "Incorreta – ambas sobre o esterno", "Biaxilar"],
  "É a posição standard. A anteroposterior é alternativa. O essencial é não atrasar o choque."),
]

def build():
    rnd = random.Random(25)
    B = []
    names = {k: n for k, c, n, ctx, e, f in ECG}
    for k, c, n, ctx, e, fam in ECG:
        img = 'ecg:' + k
        if c:
            wr = [x for x in (V, A, R) if x != CAT[c]] + [X]
            B.append(dict(t=4, ref=IC25, img=img, lvl=2 if c != 'v' else 1,
                q=f"{ctx} Segundo o IC25, como se classifica este ECG?", o=[CAT[c]] + wr,
                e=f"{n}. {e}"))
        same = [names[x] for x, *_ , f2 in ECG if f2 == fam and x != k]
        other = [names[x] for x, *_ in ECG if x != k]
        rnd.shuffle(same); rnd.shuffle(other)
        pool = (same + [o for o in other if o not in same])[:3]
        B.append(dict(t=4 if fam != 'e' else 5, ref=IC25, img=img, lvl=2,
            q=f"{ctx} Qual é o achado principal?", o=[n] + pool, e=e))
        if k in NEXT:
            ok, wr = NEXT[k]
            B.append(dict(t=4 if fam != 'e' else 5, ref=IC25, img=img, lvl=3,
                q=f"{ctx} Qual é a atitude mais adequada?", o=[ok] + wr, e=f"{n}. {e}"))
    pnames = [p[1] for p in PV]
    for k, n, e, r in PV:
        img = 'pvc:' + k
        B.append(dict(t=5, ref=ZOR, img=img, lvl=3,
            q="Atleta com EV frequentes. Observe a EV (último complexo) nas 4 derivações. Qual é a origem mais provável?",
            o=[n] + [x for x in pnames if x != n][:3], e=e))
        B.append(dict(t=5, ref=ZOR, img=img, lvl=3,
            q="Com base apenas na morfologia desta EV, como se estratifica a probabilidade de doença subjacente?",
            o=[RISK[r], RISK['alta' if r == 'baixa' else 'baixa'], "A morfologia não tem qualquer valor", "Diagnóstico definitivo de canalopatia"],
            e=e + " Zorzi 2023 lembra que os algoritmos de localização são imprecisos. O comportamento no esforço, a complexidade e a reprodutibilidade também contam."))
    for img, lvl, ref, q, ok, wr, e in ILLQ:
        t = {'ill:aed': 12, 'ill:acaoc': 9, 'ill:milge': 9, 'ill:aorta': 10, 'ill:mad': 10, 'ill:nilvs': 6}.get(img, 6)
        if img == 'ill:athlete': t = 1
        B.append(dict(t=t, ref=ref, img=img, lvl=lvl, q=q, o=[ok] + wr, e=e))
    return B

if __name__ == '__main__':
    print(len(build()))
