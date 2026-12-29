# -*- coding: utf-8 -*-
"""v3.10 – Regras do IC25 atualizado (Drezner et al., BJSM 2026;60:1690–1715).
Achados que mudaram ou que não estavam na app: aumento auricular verde, eixo amarelo, BCRD com TWI até V4,
fragmentação e épsilon fora dos critérios, V1 excluída das Q patológicas, TWI feminina até V4, peso ≥30,
faixa etária 12–35, restrição não universal, regra dos 50% dos batimentos, linha isoelétrica no PR.
"""
B = []
def Q(q, ok, wr, e, lvl=2):
    assert len(wr) == 3, q
    B.append(dict(t=4, ref=IC26, q=q, o=[ok] + wr, e=e, lvl=lvl, img=None))

IC26 = "Drezner et al. – Critérios Internacionais ECG IC25, BJSM 2026"

Q("No IC25 (2026), como se classifica o aumento auricular isolado (esquerdo ou direito)?",
  "Verde – sem avaliação adicional", ["Amarelo obrigatório", "Vermelho – avaliação adicional", "Critério de CAVD"],
  "Passou para o verde porque não se associa a condições de risco para morte súbita, mesmo combinado com outros critérios antigos de borderline.", 1)
Q("Um desvio do eixo isolado (por exemplo, −45°) num atleta assintomático, no IC25, é:",
  "Amarelo – só requer avaliação se houver outros achados amarelos, sintomas ou história familiar", ["Vermelho – avaliação adicional", "Verde, sem qualquer exceção", "Critério de bloqueio fascicular obrigatório"],
  "O desvio isolado é usualmente benigno. Dois ou mais achados amarelos, ou história relevante, justificam avaliação do eixo e da estrutura.", 2)
Q("Um bloqueio completo de ramo direito com QRS de 130 ms e TWI que se estende até V4, no IC25, é:",
  "Vermelho – avaliação adicional", ["Verde – o BCRD é sempre benigno", "Amarelo – basta repetir o ECG", "Verde, se o atleta for de endurance"],
  "O BCRD com QRS < 140 ms é verde, mas com TWI até V4 deixa de o ser. A TWI que atinge V4 pede investigação de CAVD e miocardiopatia.", 3)
Q("Segundo o IC25, o que acontece a uma fragmentação do QRS isolada, sobretudo em V1–V3 ou nas derivações inferiores?",
  "Não é critério de avaliação nem discrimina doença, porque é frequente em atletas saudáveis", ["É vermelha em todas as derivações", "É amarela nas precordiais", "Indica sempre miocardiopatia"],
  "A fragmentação só levanta suspeita quando surge nas derivações laterais e junto a achados vermelhos. Isoladamente, não é um bom discriminador.", 2)
Q("No IC25, uma onda Q pseudo-septal em V1–V2 (por colocação alta dos elétrodos) é:",
  "Não patológica, porque V1 foi excluída da definição de Q patológica", ["Vermelha, por ser sinal de enfarte prévio", "Amarela em todas as atletas", "Patológica se Q/R ≥ 0,05"],
  "A definição de Q patológica exclui aVR, III e V1. As Q em V1–V2 costumam resultar da posição alta dos elétrodos.", 2)
Q("Um atleta masculino com TWI nas derivações inferiores (II e aVF) e variante anterior de repolarização (V1–V4) deve:",
  "Ser avaliado, porque há TWI na maioria das derivações", ["Ser considerado verde, porque cada padrão é benigno isoladamente", "Ser desqualificado de imediato", "Repetir o ECG só daqui a cinco anos"],
  "A TWI inferior isolada é amarela. Quando coexiste com a variante anterior, a TWI passa a estar presente na maioria das derivações e justifica avaliação.", 3)
Q("Numa atleta feminina de 20 anos, a TWI que se estende de V1–V3 até V4, sem outros achados, deve:",
  "Ser investigada para CAVD, porque a TWI além de V3 não é benigna nas mulheres", ["Ser considerada verde se a atleta for assintomática", "Ser considerada amarela sem mais medidas", "Ser ignorada, porque é uma variante de sexo"],
  "Nas mulheres, a TWI em V1–V3 é amarela. Quando se estende a V4, a ECG aproxima-se do padrão de CAVD e deve ser investigada com eco e RMC.", 3)
Q("Num atleta com baixa voltagem do QRS nos membros e IMC ≥ 30 kg/m², o IC25 recomenda:",
  "Interpretar com cautela, porque a especificidade é menor com IMC elevado", ["Ignorar o IMC, porque não influencia o ECG", "Considerar sempre CAVD", "Fazer RMC em todos os casos"],
  "A baixa voltagem pode resultar de tecido adiposo ou pericárdio, não só de doença miocárdica. Isso reduz a especificidade quando o IMC é alto.", 2)
Q("A que faixa etária se aplicam os critérios do IC25?",
  "Atletas competitivos dos 12 aos 35 anos, incluindo para-atletas e atletas táticos", ["Dos 16 aos 40 anos", "Todas as idades, sem exceções", "Apenas adultos com mais de 35 anos"],
  "Fora desta faixa, os critérios podem ser usados, mas exigem julgamento de um cardiologista pediátrico ou de desporto.", 1)
Q("Segundo o IC25, a suspensão temporária do desporto durante a avaliação de um ECG anormal:",
  "Não é universal: deve ser considerada sobretudo perante sintomas, história familiar ou TWI anormal, BCRE completo, QTc ≥ 500 ms ou arritmias ventriculares", ["É obrigatória em todos os achados vermelhos", "Nunca deve ser considerada", "É obrigatória em qualquer achado amarelo"],
  "A decisão deve ser partilhada com o atleta e documentada, porque o risco durante a avaliação não é nulo.", 3)
Q("Num traçado em que a alteração aparece em 1 de 3 batimentos analisáveis, o IC25 classifica o achado como:",
  "Normal, porque só conta se pelo menos 50% dos batimentos analisáveis forem anormais", ["Anormal, porque basta um batimento", "Amarelo obrigatório", "Não interpretável"],
  "A regra dos 50% aplica-se a cada derivação. Com 2 em 3 batimentos ou 1 em 2, o achado já é considerado anormal.", 2)
Q("Qual é a linha isoelétrica de referência usada pelo IC25 para medir o ST e a T?",
  "O segmento PR", ["O segmento TP", "A linha de 0 mV do traçado", "O segmento ST"],
  "O segmento TP encurta com a frequência e pode ser difícil de definir. O PR é mais reprodutível entre frequências.", 2)
Q("Segundo o IC25, num atleta com WPW, qual é a abordagem de 1.ª linha quando tem menos de 18 anos?",
  "Consulta com eletrofisiologia e estudo eletrofisiológico, com ablação quando indicada", ["Apenas repetir o ECG", "Betabloqueante e seguimento anual", "Digoxina e participação livre"],
  "Mesmo em atletas assintomáticos, o estudo eletrofisiológico é recomendado nos mais novos, em caso de síncope ou palpitações, ou com intervalo RR pré-excitado curto (< 250 ms).", 2)
Q("Segundo o IC25, uma EV com eixo não-inferior (sinal de polegar para baixo) num ECG de repouso é:",
  "Vermelho – avaliação adicional, mesmo se for a única", ["Verde se for a única", "Amarelo se for a única", "Irrelevante, porque é sempre benigna"],
  "Um PVC com eixo superior sugere origem fora do trato de saída. Justifica eco, prova de esforço e Holter, e RMC se houver suspeita.", 2)

def build():
    return list(B)

if __name__ == '__main__':
    print(len(B))
