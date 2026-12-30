"""Pemeriksaan data adegan tanpa render:
LOMPAT  tokoh muncul/hilang/pindah mendadak (15x per detik)
TEMBUS  kotak berputar saling masuk (5x per detik); ANTAR = antara dua tokoh berbeda
TERBANG gerak naik turun tokoh yang memang melayang (c.terbang) boleh cepat, tetapi gerak mendatarnya tetap dibatasi seperti biasa;
        telapak semua tokoh tidak boleh masuk > .02 m ke lantai (c.lantai), dan tokoh yang tidak bertanda terbang tidak boleh mengambang > .03 m
DUDUK   kaki atau badan masuk ke kursi > .02 m, paha tidak menekuk saat duduk (LURUS), pantat melayang > .03 m di atas dudukan
BENDA   benda yang dipegang masuk ke kepala atau badan > .02 m (kecuali bertanda 'makan'), atau tangan tidak sampai ke benda > .04 m
Pakai: python periksa.py k n   (bagian k dari n)   |   KODE=folder python periksa.py k n   (periksa versi kode lain)
Kode keluar 1 bila ada DUDUK, BENDA atau LANTAI."""
import sys, os
os.environ['PERIKSA'] = '1'
if os.environ.get('KODE'): sys.path.insert(0, os.environ['KODE'])
import importlib
A_ = importlib.import_module(os.environ.get('ADEGAN', 'adegan')); globals().update({k: v for k, v in vars(A_).items() if not k.startswith('__')})
AMB2, AMB_T, AMB_M = .02, .04, .03
def _tandai(nama, own, prt=''):
    f = getattr(A_, nama, None)
    if f is None: return
    def g(sc, *a, **k):
        o = sc.own, sc.prt
        if not (own == 'pegangan' and o[1] in ('benda', 'makan')): sc.own, sc.prt = own, prt
        r = f(sc, *a, **k); sc.own, sc.prt = o; return r
    setattr(A_, nama, g)
for n_ in ('kursi', 'bangku', 'bangku_panjang', 'kursi_p', 'kursi_k'): _tandai(n_, 'kursi')
_tandai('mangkuk', 'pegangan', 'benda')
CATAT = []
_Kls = globals().get('Bulat', Tokoh); _bangun, _kotak = _Kls.build, Tokoh.build      # Bulat menghapus kaki di balik gamis sesudah Tokoh.build, jadi yang dicatat harus hasil akhirnya
def _build(s, sc, *a, **k):
    i0 = len(sc.mesh); r = _bangun(s, sc, *a, **k); CATAT.append((s, i0, len(sc.mesh), s.duduk is not None and s.kduduk > .9, s.duduk is not None, (s.tR, s.tL), dict(s.tangan))); return r
_Kls.build = _build
if _Kls is not Tokoh:      # cerita yang memuat kedua jenis tokoh: tokoh kotak ikut dicatat, tokoh bulat tidak dicatat dua kali
    def _build_kotak(s, sc, *a, **k):
        if isinstance(s, _Kls): return _kotak(s, sc, *a, **k)
        i0 = len(sc.mesh); r = _kotak(s, sc, *a, **k); CATAT.append((s, i0, len(sc.mesh), s.duduk is not None and s.kduduk > .9, s.duduk is not None, (s.tR, s.tL), dict(s.tangan))); return r
    Tokoh.build = _build_kotak
TERBANG = set()
def periksa_gerak(s, sc, g, D_, B_, L_):
    C, R_, h = obb(sc); own = np.array(sc.owner); part = np.array(sc.part); n = np.arange(len(own))
    kur = n[own == 'kursi']; ben = n[part == 'benda']; tub = n[(part == 'kepala') | (part == 'badan')]; e = np.einsum('nij,nj->ni', np.abs(R_), h)
    def pasang(X, Y, amb, cocok=lambda i, j: True):
        I, J = [], []
        for i in X:
            for j in Y[np.all(np.abs(C[Y]-C[i]) < e[Y]+e[i]-amb, axis=1)]:
                if i != j and cocok(i, j): I.append(i); J.append(j)
        if not I: return
        p = sat(C[I], R_[I], h[I], C[J], R_[J], h[J])
        I, J = np.array(I), np.array(J); rata = lambda q: np.abs(h[q, 0]-h[q, 2]) < .05*h[q, 0]     # benda bundar (mangkuk, bola, bangku): sumbu datarnya disejajarkan supaya kotaknya tidak lebih besar dari lingkarannya
        for P_, S_, di in ((I, J, 0), (J, I, 1)):
            bul = rata(P_)
            for ax in (0, 2, None):
                if not bul.any(): break
                y = R_[P_][:, :, 1]; v = C[S_]-C[P_] if ax is None else R_[S_][:, :, ax]; x = v-(v*y).sum(1)[:, None]*y; nx = np.linalg.norm(x, axis=1); ok = bul & (nx > 1e-6); x = x/np.maximum(nx, 1e-9)[:, None]
                Q = R_[P_].copy(); Q[ok] = np.stack([x, y, np.cross(x, y)], 2)[ok]; p = np.minimum(p, sat(C[I], Q if di == 0 else R_[I], h[I], C[J], Q if di else R_[J], h[J]))
        p = haluskan(sc, I, J, p, amb)
        for q in np.where(p > amb)[0]: yield I[q], J[q], float(p[q])
    def simpan(T_, k_, v):
        if v > T_.get(k_, (0,))[0]: T_[k_] = (round(v, 3), round(g, 2))
    for t, i0, i1, penuh, dud, tg, tn in CATAT:
        if not tampak([C[i0:i1].mean(0)], s)[0]: continue
        if t.terbang: TERBANG.add(t.id)
        X = np.arange(i0, i1); y0 = (C[X, 1]-e[X, 1]).min()-t.lantai
        if y0 < -AMB2: simpan(L_, f'{t.id} masuk LANTAI', -y0)
        if not t.terbang and t.duduk is None and y0 > AMB_M+.17*t.skala: simpan(L_, f'{t.id} MENGAMBANG', y0)
        if len(kur):
            X = np.array([i for i in range(i0, i1) if part[i] in ('kaki', 'badan')])
            for i, j, p in pasang(X, kur, AMB2): simpan(D_, f'{t.id}.{part[i]} masuk kursi', p)
        if penuh:
            kk = [i for i in range(i0, i1) if part[i] == 'kaki']
            for i in (() if t.rok else (kk[0], kk[3])):
                v = np.array(sc.M[i])[:3, 1]; c = abs(v[1])/np.linalg.norm(v)
                if c > math.cos(math.radians(45)): simpan(D_, f'{t.id} paha LURUS', math.degrees(math.acos(min(1, c)))+.01)
            bd = np.array([i for i in range(i0, i1) if part[i] == 'badan']); al = (C[bd, 1]-e[bd, 1]).min(); c0 = C[bd[0]]
            tp = [C[j, 1]+e[j, 1] for j in kur if abs(c0[0]-C[j, 0]) < e[j, 0] and abs(c0[2]-C[j, 2]) < e[j, 2]+.12 and C[j, 1]+e[j, 1] < c0[1]]
            if tp and al-max(tp) > AMB_M and not getattr(t, 'melompat', False): simpan(D_, f'{t.id} MELAYANG', al-max(tp))
        for sd, q in ((1, tg[0]), (-1, tg[1])):
            if q is not None and np.linalg.norm(np.asarray(q)-tn[sd]) > AMB_T: simpan(B_, f'{t.id} tangan TIDAK SAMPAI', float(np.linalg.norm(np.asarray(q)-tn[sd])))
    if len(ben):
        ben = ben[tampak(C[ben], s)]
        if len(ben):
            for i, j, p in pasang(ben, tub, AMB2): simpan(B_, f'benda {own[i]} masuk {own[j]}.{part[j]}', p)
AMB = .06
_ttk = {}
def titik_mesh(m):
    """Titik-titik di permukaan mesh (tiap segitiga dibagi rapat)."""
    if m not in _ttk:
        P = Lib.P[m]; F = Lib.F[m]-Lib.V0[m]; L = [P]; A_3 = P[F]; pj = np.linalg.norm(A_3-np.roll(A_3, 1, 1), axis=2).max(1)
        for n_, pil in ((2, pj <= .06), (6, (pj > .06) & (pj <= .3)), (14, pj > .3)):
            Q = A_3[pil]
            if len(Q): b = np.array([(i/n_, j/n_, 1-(i+j)/n_) for i in range(n_+1) for j in range(n_+1-i)]); L.append(np.einsum('kj,njd->nkd', b, Q).reshape(-1, 3))
        _ttk[m] = np.concatenate(L)
    return _ttk[m]
def dalam_elips(sc, i, j):
    """Sedalam apa benda j masuk ke kepala bulat i (meter); pengganti kotak kepala, karena sudut kotaknya kosong."""
    e = Lib.kepala[sc.mesh[i]]; q = (np.linalg.inv(np.array(sc.M[i]))@np.c_[(np.array(sc.M[j])@np.c_[titik_mesh(sc.mesh[j]), np.ones(len(titik_mesh(sc.mesh[j])))].T).T[:, :3], np.ones(len(titik_mesh(sc.mesh[j])))].T).T[:, :3]
    return float((1-np.linalg.norm(q/np.array(e), axis=1)).max()*min(e)*np.linalg.norm(np.array(sc.M[i])[:3, 0]))
def haluskan(sc, I, J, p, amb):
    for q in np.where(p > amb)[0]:
        for a, b in ((I[q], J[q]), (J[q], I[q])):
            if sc.part[a] == 'kepala' and sc.mesh[a] in getattr(Lib, 'kepala', {}): p[q] = min(p[q], max(0., dalam_elips(sc, a, b)))
    return p
def obb(sc):
    E_ = np.array([(a, b) for a, b in Lib.ext]); m = np.array(sc.mesh); M = np.array(sc.M); lo, hi = E_[m, 0], E_[m, 1]; c = (lo+hi)/2; h = (hi-lo)/2
    C = np.einsum('nij,nj->ni', M[:, :3, :3], c)+M[:, :3, 3]; n = np.linalg.norm(M[:, :3, :3], axis=1); return C, M[:, :3, :3]/np.maximum(n[:, None, :], 1e-9), h*n
def sat(Ca, A, ha, Cb, B, hb):
    d = Cb-Ca; best = np.full(len(d), 1e9); ax = [A[:, :, i] for i in range(3)]+[B[:, :, i] for i in range(3)]+[np.cross(A[:, :, i], B[:, :, j]) for i in range(3) for j in range(3)]
    for a in ax:
        n = np.linalg.norm(a, axis=1); ok = n > 1e-3; a = a/np.maximum(n, 1e-9)[:, None]; p = (np.abs(np.einsum('ni,nij->nj', a, A))*ha).sum(1)+(np.abs(np.einsum('ni,nij->nj', a, B))*hb).sum(1)-np.abs((d*a).sum(1)); best = np.where(ok, np.minimum(best, p), best)
    return best
def tampak(P_, s):
    q = [project(p, camera(s.eye, s.tgt, s.roll), s.fov, 1080, 1920) for p in P_]; return np.array([bool(x) and -40 < x[0] < 1120 and -40 < x[1] < 1960 for x in q])
k, n = int(sys.argv[1]), int(sys.argv[2]); np.set_printoptions(legacy='1.25'); U = urutan(); PIL = set(map(int, sys.argv[3].split(','))) if len(sys.argv) > 3 else None; tl = tt = td = tb = ta = 0
for u in U:
    if u['no'] % n != k or (PIL and u['no'] not in PIL): continue
    D = (u['f1']-u['f0'])/30; prev = None; lompat = {}; tembus = {}; dud = {}; bnd = {}; lan = {}
    for fr in range(int(D*15)):
        t = fr/15; g = u['f0']/30+t; CATAT.clear(); TERBANG.clear(); s = u['fn'](t, g); sc = s.sc; periksa_gerak(s, sc, g, dud, bnd, lan); own = np.array(sc.owner); part = np.array(sc.part)
        hd = {}
        for i in np.where(part == 'kepala')[0]: hd.setdefault(own[i], np.array(sc.M[i])[:3, 3])
        if prev is not None:
            for o in set(hd) ^ set(prev):
                P_ = hd.get(o, prev.get(o))
                if tampak([P_], s)[0]: lompat[o] = ('muncul/hilang', round(g, 2))
            for o in set(hd) & set(prev):
                dv = hd[o]-prev[o]; d = np.linalg.norm(dv) if o not in TERBANG else max(math.hypot(dv[0], dv[2]), abs(dv[1])-.62)   # jatuh bebas dari 5 m: paling cepat .8 m per 1/15 dtk
                if d > .33 and tampak([hd[o]], s)[0]: lompat[o] = (f'pindah {d:.2f} m per 1/15 dtk', round(g, 2))
        prev = hd
        if fr % 3: continue
        C, R_, h = obb(sc); keep = (h.min(1) > .004) & (h.max(1) < 6); idx = np.where(keep)[0]; dyn = [i for i in idx if own[i] not in ('latar', 'tali', 'kursi') and part[i] not in ('rambut', 'ransel', 'makan')]; vis = tampak(C[dyn], s) if dyn else []; dyn = np.array(dyn, int)[np.asarray(vis, bool)]
        e = np.einsum('nij,nj->ni', np.abs(R_), h); I, J = [], []
        for i in dyn:
            nr = idx[np.all(np.abs(C[idx]-C[i]) < e[idx]+e[i]-AMB, axis=1)]
            for j in nr:
                if part[j] in ('rambut', 'ransel', 'makan') or own[j] in ('kursi', 'tali'): continue
                if own[i] == own[j]:
                    if not (part[i] == 'lengan' and part[j] == 'kepala'): continue
                elif own[j] not in ('latar', 'jeruji') and j < i: continue
                I.append(i); J.append(j)
        if not I: continue
        p = haluskan(sc, I, J, sat(C[I], R_[I], h[I], C[J], R_[J], h[J]), AMB)
        for q in np.where(p > AMB)[0]:
            i, j = I[q], J[q]; key_ = (f'{own[i]}.{part[i]}', f'{own[j]}.{part[j]}')
            if p[q] > tembus.get(key_, (0,))[0]: tembus[key_] = (round(float(p[q]), 2), round(g, 2))
    tl += len(lompat); tt += len(tembus); td += len(dud); tb += len(bnd); ta += len(lan); U_ = lambda T_: sorted(((a, *v) for a, v in T_.items()), key=lambda x: -x[1])[:4]; print(u['no'], 'LOMPAT', len(lompat), list(lompat.items())[:4], '| TEMBUS', len(tembus), sorted(tembus.items(), key=lambda x: -x[1][0])[:3], '| ANTAR', sorted([(a, b)+v for (a, b), v in tembus.items() if a.split('.')[0] != b.split('.')[0] and not {a.split('.')[0], b.split('.')[0]} & {'latar', 'jeruji', 'tali'}], key=lambda x: -x[2])[:12], '| DUDUK', len(dud), U_(dud), '| BENDA', len(bnd), U_(bnd), '| LANTAI', len(lan), U_(lan), flush=True)
print('JUMLAH lompat', tl, 'tembus', tt, 'DUDUK', td, 'BENDA', tb, 'LANTAI', ta); sys.exit(1 if td or tb or ta else 0)
