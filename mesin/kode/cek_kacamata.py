"""KACAMATA: seberapa dalam bingkai kacamata masuk ke lengan/tangan/benda siapa pun. python cek_kacamata.py k n [nomor,..]; keluar 1 bila > .006 m."""
import sys, numpy as np, bulat, adegan as A
from tokoh import Lib
REK = []; _k = bulat.kacamata
def _catat(sc, hd, s, c, r=None): i = len(sc.mesh); _k(sc, hd, s, c, r); REK.append((s.id, np.concatenate([(np.array(sc.M[q])@np.c_[Lib.P[sc.mesh[q]], np.ones(len(Lib.P[sc.mesh[q]]))].T).T for q in range(i, len(sc.mesh))])))   # titik dunia disimpan langsung: hapus() menggeser nomor mesh
bulat.kacamata = _catat
k, n = int(sys.argv[1]), int(sys.argv[2]); PIL = set(map(int, sys.argv[3].split(','))) if len(sys.argv) > 3 else None; jml = 0
for u in A.urutan():
    if u['no'] % n != k or (PIL and u['no'] not in PIL): continue
    mx = {}
    for f in range(0, u['f1']-u['f0'], 3):
        REK.clear(); s = u['fn'](f/30, (u['f0']+f)/30); sc = s.sc
        for id_, P in REK:
            if id_ not in sc.owner: continue
            for j in range(len(sc.mesh)):
                if sc.part[j] not in ('lengan', 'benda') and not (sc.part[j] in ('kepala', 'rambut') and sc.owner[j] != id_): continue
                M = np.array(sc.M[j])
                if np.linalg.norm(M[:3, 3]-P[:, :3].mean(0)) > 1.8: continue
                lo, hi = map(np.array, Lib.ext[sc.mesh[j]]); q = (np.linalg.inv(M)@P.T).T[:, :3]; sk = np.linalg.norm(M[:3, :3], axis=0); H_ = (hi-lo)/2; d = float((1-np.linalg.norm((q-(lo+hi)/2)/H_, axis=1)).max()*(H_*sk).min()) if sc.part[j] in ('kepala', 'rambut') else (((hi-lo)/2-np.abs(q-(lo+hi)/2))*sk).min(1).max(); kk = f'{id_} oleh {sc.owner[j]}.{sc.part[j]}'
                if d > .006 and d > mx.get(kk, (0,))[0]: mx[kk] = (round(float(d), 3), round((u['f0']+f)/30, 2))
    if mx: jml += 1; print(u['no'], u['fn'].__name__, mx, flush=True)
print('JUMLAH', jml); sys.exit(jml > 0)
