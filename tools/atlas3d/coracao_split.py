import trimesh, numpy as np
S=__import__('os').environ.get('BP3D_STL', '/tmp/bp3d/assets/BodyParts3D_data/stl/')
L=lambda f: trimesh.load(S+f+'.stl')
w=L('FMA7274'); v=w.vertices
tri=L('FMA7234').centroid; mit=L('FMA7235').centroid; pv=L('FMA7246').centroid
base=(tri+mit)/2
dirn=np.array([0.6,-0.5,-0.6]); dirn/=np.linalg.norm(dirn)
apex=v[((v-base)@dirn).argmax()]
ax=(apex-base)/np.linalg.norm(apex-base)
rvp=np.mean([L(f).centroid for f in ['FMA7260','FMA7261','FMA7262']],0); lvp=np.mean([L(f).centroid for f in ['FMA7266','FMA9352nsn']],0)
pvn=L('FMA66643').vertices; la=pvn[np.linalg.norm(pvn-base,axis=1)<60].mean(0)
svc=L('FMA4720').vertices; ivc=L('FMA10951').vertices; ra=np.vstack([svc[svc[:,2]<svc[:,2].min()+10], ivc[ivc[:,2]>ivc[:,2].max()-10]]).mean(0)
ao=L('FMA3736').vertices; aor=ao[ao[:,2]<ao[:,2].min()+8].mean(0)
LMK = {
  've': [(mit + apex) / 2, apex * 0.75 + mit * 0.25, (aor + apex) / 2],
  'vd': [(tri + rvp) / 2, (pv + rvp) / 2, pv],
  'ad': [ra, ra + (tri - ra) * 0.3],
  'ae': [la, la + (mit - la) * 0.3],
}
def classificar(c):
    names = list(LMK); D = np.stack([np.min([np.linalg.norm(c - p, axis=1) for p in LMK[k]], 0) for k in names], 1)
    lab = np.array(names, dtype=object)[D.argmin(1)]
    # plano AV: tudo o que está claramente do lado do ápex é ventricular
    s = (c - base) @ ax
    atr = (lab == 'ad') | (lab == 'ae'); v = atr & (s > 12)
    lab[v] = np.where(np.linalg.norm(c[v] - rvp, axis=1) < np.linalg.norm(c[v] - lvp, axis=1), 'vd', 've')
    return lab
if __name__=='__main__':
    print('apex',apex.round(0),'axis',ax.round(2),'rvp',rvp.round(0),'lvp',lvp.round(0),'la',la.round(0),'ra',ra.round(0),'aor',aor.round(0))
    lab=classificar(w.triangles_center)
    import collections; print(collections.Counter(lab))
