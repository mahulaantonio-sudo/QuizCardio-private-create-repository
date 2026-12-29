# -*- coding: utf-8 -*-
"""Gera app/src/main/assets/index.html a partir de src/ + banco de questões.
Uso: python3 tools/build.py"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
ns = {}; exec(open(os.path.join(ROOT, 'tools/bank_texto.py'), encoding='utf-8').read(), ns)
import bank_imagens, bank_hrs2024, bank_casos, bank_v35, bank_v36, bank_v38, bank_pediatria, bank_ic26
VERSION = open(os.path.join(ROOT, 'VERSION')).read().strip()
THEMES = {1: "Fisiologia do exercício e coração de atleta", 2: "Morte súbita no desporto", 3: "Rastreio pré-participação",
  4: "ECG do atleta (IC25)", 5: "Extrassístoles e arritmias ventriculares", 6: "Miocardiopatias",
  7: "Canalopatias e pré-excitação", 8: "Miocardite, pericardite e regresso ao desporto", 9: "Doença coronária e anomalias coronárias",
  10: "Valvulopatias, aortopatias e congénitas", 11: "FA, hipertensão, CDI e doping", 12: "Emergência cardíaca no desporto", 13: "Eletrofisiologia, dispositivos e ablação",
  14: "SAV e farmacologia cardiovascular", 15: "Cardiologia pediátrica e congénita"}
qs = ns["B"] + bank_imagens.build() + bank_hrs2024.B + bank_casos.build() + bank_v35.build() + bank_v36.build() + bank_v38.build() + bank_pediatria.build() + bank_ic26.build()  # novos bancos SEMPRE no fim (ids estáveis)
seen = set(); out = []
for i, q in enumerate(qs):
    assert len(q['o']) == 4 and len(set(q['o'])) == 4, q['q']
    assert q['t'] in THEMES
    key = (q['q'], q.get('img'), q.get('c'))
    assert key not in seen, q['q']; seen.add(key)
    d = dict(id=i, t=q['t'], ref=q['ref'], q=q['q'], o=q['o'], e=q['e'], l=q.get('lvl', 1))
    if q.get('img'): d['img'] = q['img']
    if q.get('c'): d.update(c=q['c'], s=q['s'], cs=q['cs'], st=q['st'])
    out.append(d)
# ---- Atlas de ECG (v3.8): biblioteca de todos os traçados, com nome, semáforo IC25 e explicação ----
ATLAS = [dict(k='ecg:' + k, n=n, c=c or '', e=e, g='ev' if f == 'e' else 'r1') for k, c, n, ctx, e, f in bank_imagens.ECG]
ATLAS += [dict(k='ecg:' + k, n=n, c=c, e=e, g='r1') for k, c, n, e in [
  ('flutter', 'r', 'Flutter auricular típico 2:1', 'Ondas F em dente de serra nas inferiores, auricular ≈ 300/min e ventricular ≈ 150 bpm. Tratamento de eleição no atleta: ablação do istmo cavotricúspide.'),
  ('vt', 'r', 'Taquicardia ventricular monomórfica', 'QRS largo, regular, ≈ 180 bpm. Instável: cardioversão sincronizada. Procurar cicatriz (RMC) e doença estrutural.'),
  ('vf', 'r', 'Fibrilhação ventricular', 'Atividade caótica sem QRS identificáveis. Ritmo desfibrilhável: choque precoce e RCP de alta qualidade.'),
  ('peri', 'r', 'Pericardite aguda (DII)', 'Elevação difusa e côncava do ST com depressão do PR. Ver também o ECG de 12 derivações.'),
  ('stemi', 'r', 'Enfarte inferior com elevação do ST (DIII)', 'Elevação convexa do ST com onda Q. Ativar a via verde coronária.')]]
ATLAS += [dict(k='pvc:' + k, n='EV – ' + n, c='', e=e + ' ' + bank_imagens.RISK[r] + '.', g='ev') for k, n, e, r in bank_imagens.PV]
ATLAS += [dict(k='e12:' + k, n=n, c=c, e=e, g='12') for k, c, n, e in [
  ('normal', 'v', 'ECG normal de atleta de endurance', 'Bradicardia sinusal, repolarização precoce e voltagens altas: adaptações ao treino, sem mais exames.'),
  ('juv', 'v', 'Padrão juvenil (< 16 anos)', 'TWI em V1–V3 abaixo dos 16 anos (V1–V4 abaixo dos 12) é normal (EAPC/AEPC 2026).'),
  ('twilat', 'r', 'Inversão de T lateral', 'TWI em DI, aVL, V4–V6. Eco, prova de esforço, Holter e RMC mesmo com eco normal (EAPC 2025).'),
  ('lbbb', 'r', 'Bloqueio completo de ramo esquerdo', 'Eco de 1.ª linha, RMC de 2.ª linha mesmo com eco normal, prova de esforço e Holter; genética só com alteração estrutural, BAV ou FA (EAPC 2025).'),
  ('wpw', 'r', 'Pré-excitação ventricular (WPW)', 'PR curto, onda delta e QRS largo. Estratificação da via acessória (HRS 2024).'),
  ('brug', 'r', 'Brugada tipo 1 em derivações altas', 'Elevação do ST em coved com T negativa em V1–V2 no 2.º espaço intercostal: diagnóstico de síndrome de Brugada.'),
  ('arvc', 'r', 'Cardiomiopatia arritmogénica do VD', 'TWI V1–V4 e onda épsilon em V1. Eco, RMC e Holter.'),
  ('lqt', 'r', 'QT longo', 'QTc ≈ 560 ms. Confirmar, rever fármacos e eletrólitos, prova de esforço, Holter, eco e teste genético.'),
  ('peri', 'r', 'Pericardite aguda', 'Elevação difusa do ST com depressão do PR; aVR com o padrão inverso.'),
  ('stemi', 'r', 'Enfarte inferior (STEMI)', 'Elevação do ST em DII, DIII e aVF com imagem em espelho em DI e aVL.')]]
bank = dict(version=VERSION, themes=THEMES, questions=out, atlas=ATLAS)
tpl = open(os.path.join(ROOT, 'src/index.tpl.html'), encoding='utf-8').read()
for name in ('style.css', 'engine.js', 'lessons.js', 'sav.js', 'farmacos.js', 'doencas.js', 'siglas.js', 'app.js'):
    tpl = tpl.replace('/*@' + name + '@*/', open(os.path.join(ROOT, 'src', name), encoding='utf-8').read())
tpl = tpl.replace('@BANK@', json.dumps(bank, ensure_ascii=False).replace('</', '<\\/')).replace('@VERSION@', VERSION)
open(os.path.join(ROOT, 'app/src/main/assets/index.html'), 'w', encoding='utf-8').write(tpl)
from collections import Counter
c = Counter(q['t'] for q in out); im = sum(1 for q in out if 'img' in q)
print(f"v{VERSION}: {len(out)} questões ({im} com imagem)"); print(dict(sorted(c.items())))

# ---- atlas 3D do coração (página própria, tudo embutido para funcionar offline) ----
AT = os.path.join(ROOT, 'src/atlas')
atl = open(os.path.join(AT, 'atlas.tpl.html'), encoding='utf-8').read()
atl = atl.replace('/*@style.css@*/', open(os.path.join(ROOT, 'src/style.css'), encoding='utf-8').read())
for name in ('three.min.js', 'coracao_modelo.js', 'atlas.js'):
    atl = atl.replace('/*@' + name + '@*/', open(os.path.join(AT, name), encoding='utf-8').read().replace('</script', '<\\/script'))
atl = atl.replace('@KEY@', json.dumps(re.search(r"const KEY = '([^']+)'", open(os.path.join(ROOT, 'src/app.js'), encoding='utf-8').read()).group(1)))
open(os.path.join(ROOT, 'app/src/main/assets/atlas.html'), 'w', encoding='utf-8').write(atl)
print('atlas.html:', len(atl) // 1024, 'kB')

# ---- versão web/iPhone (PWA) em build/web ----
import shutil
W = os.path.join(ROOT, 'build/web'); shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
A = os.path.join(ROOT, 'app/src/main/assets')
for f in ('index.html', 'harrison.html', 'atlas.html'): shutil.copy(os.path.join(A, f), W)
for f in os.listdir(os.path.join(ROOT, 'pwa')):
    src = open(os.path.join(ROOT, 'pwa', f), 'rb').read()
    if f == 'sw.js': src = src.replace(b'@VERSION@', VERSION.encode())
    open(os.path.join(W, f), 'wb').write(src)
print('web:', sorted(os.listdir(W)))
