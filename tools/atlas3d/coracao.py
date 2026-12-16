"""Coração (BodyParts3D, CC BY-SA 2.1 JP) -> dados compactos para o atlas 3D do CardioSport."""
import numpy as np, trimesh, json, sys, os
from build_models import STL, ESC, simplify, pack
import coracao_split as CS
C = np.array([20.0, -118.0, 1235.0])
def to_app(v): return np.stack([(v[:, 0] - C[0]), (v[:, 2] - C[2]), -(v[:, 1] - C[1])], 1) / ESC
def recortar(m, R=78):  # mantém faces dentro de uma esfera em torno do coração (corta pulmões/pescoço)
    d = np.linalg.norm(m.triangles_center - C, axis=1); keep = d < R
    m = trimesh.Trimesh(m.vertices, m.faces[keep], process=False); m.remove_unreferenced_vertices(); return m
partes = []
w = trimesh.load(STL + 'FMA7274.stl'); lab = CS.classificar(w.triangles_center)
for k in ['ad', 'vd', 'ae', 've']:
    m = trimesh.Trimesh(w.vertices, w.faces[lab == k], process=False); m.remove_unreferenced_vertices(); partes.append((k, simplify(m, 7000)))
cfg = [('tricuspide', ['FMA7234'], 2500), ('mitral', ['FMA7235'], 2000), ('valv_pulmonar', ['FMA7246'], 1500),
  ('aorta', ['FMA3736', 'FMA3768', 'FMA3784'], 2500), ('supraaorticos', ['FMA3932nsn', 'FMA4058', 'FMA4694'], 1200),
  ('tronco_pulmonar', ['FMA66326'], 4000), ('veias_pulm', ['FMA66643'], 3000), ('vcs', ['FMA4720'], 800), ('vci', ['FMA10951'], 800),
  ('tce', ['FMA4685'], 250), ('da', ['FMA3862nsn'], 2500), ('cx', ['FMA3895'], 2000), ('cd', ['FMA3802', 'FMA3818', 'FMA76994'], 2500), ('dp', ['FMA3840nsn'], 1200),
  ('seio_coronario', ['FMA4706', 'FMA4707'], 1500), ('papilares', ['FMA7266', 'FMA9352nsn', 'FMA7260', 'FMA7261', 'FMA7262'], 1000)]
for pid, fmas, alvo in cfg:
    for f in fmas:
        m = recortar(trimesh.load(STL + f + '.stl'))
        if len(m.faces): partes.append((pid, simplify(m, alvo)))
todos = [(pid, to_app(np.asarray(m.vertices)), np.asarray(m.faces)) for pid, m in partes]
allv = np.concatenate([v for _, v, _ in todos]); lo, hi = allv.min(0) - 0.01, allv.max(0) + 0.01
saida = {}; tri = 0
for pid, v, f in todos:
    used = np.unique(f); rm = -np.ones(len(v), int); rm[used] = np.arange(len(used))
    saida.setdefault(pid, []).append(pack(v[used], rm[f], lo, hi)); tri += len(f)
js = "/* Modelo 3D do coração. Geometria derivada de BodyParts3D, (c) 2008 Life Science Integrated Database Center, CC BY-SA 2.1 Japão. Parede dividida em câmaras por regiões aproximadas, recortada e simplificada. */\n"
js += "(window.A3D_DADOS = window.A3D_DADOS || {}).coracao = " + json.dumps({'lo': lo.round(4).tolist(), 'hi': hi.round(4).tolist(), 'partes': saida}, separators=(',', ':')) + ';\n'
out = sys.argv[1] if len(sys.argv) > 1 else 'coracao_modelo.js'
open(out, 'w').write(js); print('coração', tri, 'triângulos', len(js) // 1024, 'kB', lo.round(2), hi.round(2))
# pontos de referência úteis (app)
print('raiz aórtica', to_app(CS.aor[None])[0].round(2), 'tricúspide', to_app(CS.tri[None])[0].round(2), 'mitral', to_app(CS.mit[None])[0].round(2), 'pulmonar', to_app(CS.pv[None])[0].round(2))
