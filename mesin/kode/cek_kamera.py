"""Laju latar akibat kamera per adegan (px per bingkai pada 1080p, di jarak titik bidik). python cek_kamera.py k n"""
import sys
from adegan import *
def pr(s, X):
    e = np.asarray(s.eye, float); f = np.asarray(s.tgt, float)-e; f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); q = X-e; z = q@f; F_ = 960/math.tan(math.radians(s.fov)/2); return np.stack([q@r/z*F_, q@u/z*F_], 1)
for x in urutan():
    if x["no"] % int(sys.argv[2]) != int(sys.argv[1]) or (len(sys.argv) > 3 and str(x["no"]) not in sys.argv[3].split(",")): continue
    n = x['f1']-x['f0']; S_ = [x['fn'](i/30, (x['f0']+i)/30) for i in range(0, n, 2)]; v = []
    for a, b in zip(S_, S_[1:]):
        e = np.asarray(a.eye, float); t = np.asarray(a.tgt, float); X = np.array([t, t+[.4, .3, 0], t-[.4, .3, 0]]); v.append(np.linalg.norm(pr(b, X)-pr(a, X), axis=1).max()/2)
    v = np.array(v); print(x['no'], x['fn'].__name__, round(v.max(), 1), round(v.mean(), 1), flush=True)
