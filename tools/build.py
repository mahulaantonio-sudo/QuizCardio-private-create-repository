# -*- coding: utf-8 -*-
"""Gera app/src/main/assets/index.html a partir de src/ + banco de questões.
Uso: python3 tools/build.py"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
ns = {}; exec(open(os.path.join(ROOT, 'tools/bank_texto.py'), encoding='utf-8').read(), ns)
import bank_imagens, bank_hrs2024, bank_casos, bank_v35, bank_v36
VERSION = open(os.path.join(ROOT, 'VERSION')).read().strip()
THEMES = {1: "Fisiologia do exercício e coração de atleta", 2: "Morte súbita no desporto", 3: "Rastreio pré-participação",
  4: "ECG do atleta (IC25)", 5: "Extrassístoles e arritmias ventriculares", 6: "Miocardiopatias",
  7: "Canalopatias e pré-excitação", 8: "Miocardite, pericardite e regresso ao desporto", 9: "Doença coronária e anomalias coronárias",
  10: "Valvulopatias, aortopatias e congénitas", 11: "FA, hipertensão, CDI e doping", 12: "Emergência cardíaca no desporto", 13: "Eletrofisiologia, dispositivos e ablação",
  14: "SAV e farmacologia cardiovascular"}
qs = ns["B"] + bank_imagens.build() + bank_hrs2024.B + bank_casos.build() + bank_v35.build() + bank_v36.build()  # novos bancos SEMPRE no fim (ids estáveis)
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
bank = dict(version=VERSION, themes=THEMES, questions=out)
tpl = open(os.path.join(ROOT, 'src/index.tpl.html'), encoding='utf-8').read()
for name in ('style.css', 'engine.js', 'lessons.js', 'sav.js', 'farmacos.js', 'doencas.js', 'app.js'):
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
