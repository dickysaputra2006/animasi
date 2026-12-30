"""TANGAN BERSILANG: tangan kanan dan kiri tertukar sisi, atau satu tangan melewati garis tengah badan.
python cek_silang.py k n [nomor,..]   keluar 1 bila ada. x = letak tangan dari garis tengah badan (satuan tokoh), + ke arah bahunya sendiri.
Hanya tokoh yang tampak di kamera yang dihitung; 7,5 kali per detik."""
import sys, os
os.environ['PERIKSA'] = '1'
from adegan import *
AMB = float(os.environ.get('AMB', .05)); CT = []; _K = globals().get('Bulat', Tokoh); _b = _K.build
def _build(s, sc, *a, **k):
    r = _b(s, sc, *a, **k); inv = np.linalg.inv(s.frames()[2]); q = {sd: (inv@np.array([*s.tangan[sd], 1.]))[:3] for sd in (1, -1)}; CT.append((s.id, q, dict(s.tangan), s.frames()[2][:3, 3], (s.tR is not None, s.tL is not None), getattr(s, 'ditukar', None))); return r
_K.build = _build
def tampak1(p, s): q = project(p, camera(s.eye, s.tgt, s.roll), s.fov, 1080, 1920); return bool(q) and -60 < q[0] < 1140 and -60 < q[1] < 1980
if __name__ == '__main__':
    k, n = int(sys.argv[1]), int(sys.argv[2]); PIL = set(map(int, sys.argv[3].split(','))) if len(sys.argv) > 3 else None; J = 0
    for u in urutan():
        if u['no'] % n != k or (PIL and u['no'] not in PIL): continue
        N = u['f1']-u['f0']; H = {}; lalu = {}
        for f in range(0, N, 4):
            CT.clear(); s = u['fn'](f/30, (u['f0']+f)/30)
            for id_, q, w, c, r, dt in CT:
                if dt is not None and lalu.setdefault(id_, dt) != dt: lalu[id_] = dt; print(u['no'], 'GANTI TANGAN', id_, 'detik', round(f/30, 2), flush=True); H.setdefault(id_, dict(n=0, a=9, b=9, tertukar=0, raih=r))
                if not any(tampak1(p, s) for p in (w[1], w[-1])): continue
                a, b = q[1][0], -q[-1][0]; tk = a+b < -.02
                if tk or a < -AMB or b < -AMB:
                    h = H.setdefault(id_, dict(n=0, a=9, b=9, tertukar=0, raih=r)); h['n'] += 1; h['a'] = round(float(min(h['a'], a)), 2); h['b'] = round(float(min(h['b'], b)), 2); h['tertukar'] += int(tk)
        if H: J += 1; print(u['no'], u['fn'].__name__, 'dari', len(range(0, N, 4)), H, flush=True)
    print('JUMLAH bidikan bersilang', J); sys.exit(1 if J else 0)
