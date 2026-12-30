"""Tempat cerita Roland: jalan kota menuju laut (panggung ulang tahun, rumah Roland, lubang), pesta pernikahan, kamar malam.
Arah: kamera di +z melihat ke -z, laut di -z, tokoh menghadap kamera pada yaw 0."""
from lokasi import *
LUBANG = (-.4, -13.0); LUB_R, LUB_D = .95, .34; RUMAH = (-6.1, -14.6, .62); PANTAI = -40.
def _bidang_lubang(R, sisi, seed=3, n=64):
    """Jalan persegi (setengah sisi = sisi) dengan lubang bertepi bergerigi."""
    key = ('lubang', R, sisi, seed)
    if key not in Lib.cache:
        a = np.arange(n)*2*PI/n; r = np.random.default_rng(seed); w = R*(1+.07*np.sin(a*3+1)+.05*np.sin(a*7+2)+r.uniform(-.03, .03, n)); q = sisi/np.maximum(np.abs(np.sin(a)), np.abs(np.cos(a)))
        d = lambda rr, y: np.stack([rr*np.sin(a), np.full(n, y), rr*np.cos(a)], 1); L = [d(q, 0.), d(w, 0.), d(w*.93, -.10), d(w*.72, -LUB_D*.92), d(w*.0+.001, -LUB_D)]; J = np.arange(n); K_ = (J+1) % n
        def pita(A_, B_):   # A luar/atas, B dalam/bawah
            P = np.concatenate([A_, B_]); F = np.concatenate([np.stack([J, K_, n+J], 1), np.stack([K_, n+K_, n+J], 1)]); v = P[F]; m = np.cross(v[:, 1]-v[:, 0], v[:, 2]-v[:, 0]); N = np.zeros_like(P)
            for i in range(3): np.add.at(N, F[:, i], m)
            if (N[:, 1].mean()) < 0: F = F[:, ::-1]; N = -N
            return P, N/np.maximum(np.linalg.norm(N, axis=1), 1e-9)[:, None], F
        P, N, F = pita(L[0], L[1]); a1 = Lib.add(P, N, np.zeros((len(P), 2)), F, np.ones(len(F), bool)); Ps, Ns, Fs, o = [], [], [], 0
        for i in (1, 2, 3): P, N, F = pita(L[i], L[i+1]); Ps.append(P); Ns.append(N); Fs.append(F+o); o += len(P)
        P, N, F = np.concatenate(Ps), np.concatenate(Ns), np.concatenate(Fs); Lib.cache[key] = (a1, Lib.add(P, N, np.zeros((len(P), 2)), F, np.ones(len(F), bool)))
    return Lib.cache[key]
def _air_tex():
    if 'laut' in Tex.byname: return Tex.byname['laut']
    n = 512; a = _noise(n, 6, 11)[..., None]; b = _noise(n, 14, 12)[..., None]; k = np.clip((np.abs(a-.5)*9), 0, 1); im = H('#2f9fd6')*(.90+.18*b)*k+H('#9fe0f2')*(1-k); return Tex.add(np.concatenate([np.clip(im, 0, 1), np.ones((n, n, 1))], 2), 'laut')
from lokasi import _noise
def jemuran(sc, g, M, isi=5, angin=.10):
    """Tali jemuran di bidang x lokal, panjang 2.6; baju bergoyang."""
    o = sc.own; sc.own = 'latar'; A = lambda m, L, c, **q: sc.add(m, M@L, c, **q)
    for a in (-1, 1): A(cyl(.04, 1.75, 10), T(a*1.3, .875, 0), '#8a5a34'); A(rbox(.34, .05, .05, .02), T(a*1.3, 1.62, 0), '#8a5a34')
    A(cyl(.010, 2.6, 6), T(0, 1.62, 0)@RZ(PI/2), '#f4efe2', cast=False); W = ['#ff8a1f', '#ffffff', '#46b17b', '#ff7fa8', '#4d8fe0']
    for i in range(isi):
        x = (i-(isi-1)/2)*.48; s_ = angin*(1+math.sin(g*2.3+i*.9)); L = T(x, 1.60, 0)@RX(-s_); c = W[i % 5]
        if i % 3 != 1: A(rbox(.32, .40, .035, .015), L@T(0, -.22, 0), c); [A(rbox(.13, .17, .035, .015), L@T(q*.21, -.11, 0)@RZ(q*.5), c) for q in (-1, 1)]
        else: A(rbox(.27, .13, .035, .015), L@T(0, -.08, 0), c); [A(rbox(.125, .34, .035, .015), L@T(q*.072, -.28, 0), c) for q in (-1, 1)]
        for q in (-1, 1): A(rbox(.022, .07, .03, .006), L@T(q*.11, .0, 0), '#ffd24a', cast=False)
    sc.own = o
JEND = (1.25, 1.42, .62, .56)     # tengah jendela Ibu (lokal rumah) dan setengah ukurannya
def rumah_roland(S_, M):
    """Rumah menghadap +z lokal, dinding depan di z=0. Jendela benar-benar berlubang; Ibu berdiri di dalam pada z lokal -.55."""
    sc = S_.sc; A = lambda m, L, c, **q: sc.add(m, M@L, c, **q); w, h, d = 5.0, 2.75, 3.0; jx, jy, jw, jh = JEND; W = '#ffe2a6'
    def dinding(x0, x1, y0, y1): A(rbox(x1-x0, y1-y0, .16, .01), T((x0+x1)/2, (y0+y1)/2, -.08), W, spec=0)
    dinding(-w/2, jx-jw, 0, h); dinding(jx+jw, w/2, 0, h); dinding(jx-jw, jx+jw, 0, jy-jh); dinding(jx-jw, jx+jw, jy+jh, h)
    A(rbox(w, h, .12, .02), T(0, h/2, -d), '#ffcf8f', spec=0); [A(rbox(.12, h, d, .02), T(a*(w/2-.06), h/2, -d/2), W, spec=0) for a in (-1, 1)]; A(rbox(w, .06, d, .02), T(0, .02, -d/2), '#b9814f')
    A(rbox(jw*2+1.3, h-.1, .06, .02), T(jx, h/2, -1.5), '#f7a58c', spec=0)          # sekat berwarna di belakang Ibu
    for x, y, a, b in ((jx, jy+jh+.04, jw*2+.24, .10), (jx, jy-jh-.05, jw*2+.34, .12)): A(rbox(a, b, .30, .03), T(x, y, .02), '#ffffff')
    for q in (-1, 1): A(rbox(.10, jh*2, .22, .03), T(jx+q*(jw+.04), jy, .0), '#ffffff'); A(rbox(.52, jh*2+.06, .06, .02), T(jx+q*(jw+.36), jy, .03), '#2f9e8f'); [A(rbox(.42, .05, .03, .01), T(jx+q*(jw+.36), jy-.40+i*.20, .07), '#267f73', cast=False) for i in range(5)]
    A(rbox(1.0, 2.0, .10, .03), T(-1.15, 1.0, .02), '#ffffff'); A(rbox(.84, 1.88, .10, .03), T(-1.15, .97, .06), '#d8483c'); A(ball(12), T(-.84, .95, .13)@S(.045), '#ffd24a', spec=.6)
    A(rbox(1.5, .34, .08, .03), T(-1.15, 2.32, .05), '#ffffff', tex=text_tex('RUMAH ROLAND', 512, 116, '#ffffff', '#c8413b', border='#c8413b', radius=16)); A(rbox(1.5, .12, .7, .03), T(-1.15, .06, .35), '#cfc3ad')
    for q in (-1, 1): A(rbox(w+.7, .14, 2.15, .04), T(0, h+.52, -d/2+q*.88)@RX(q*.56), '#d8604a', spec=.05)
    for a in (-1, 1): A(_segitiga(d, 1.02), T(a*(w/2-.06), h, -d/2), W, spec=0)
    for a in (-2.15, .15): p_ = M@np.array([a, 0, .45, 1]); pot(S_, p_[0], p_[2], .9)
def _segitiga(d, h):
    key = ('seg', d, h)
    if key not in Lib.cache:
        P = np.array([(x, 0, z) if i < 2 else (x, h, 0) for x in (-.06, .06) for i, z in enumerate((-d/2, d/2, 0))], float); Q = np.concatenate([P[[0, 1, 2]], P[[3, 5, 4]]]); N = np.repeat([[-1., 0, 0], [1., 0, 0]], 3, 0); Lib.cache[key] = Lib.add(Q, N, np.zeros((6, 2)), np.arange(6).reshape(2, 3), np.zeros(2, bool))
    return Lib.cache[key]
def MR(): return T(RUMAH[0], 0, RUMAH[1])@RY(RUMAH[2])
def di_jendela(c, maju=0.):
    """Taruh Ibu di balik jendela rumah Roland, menghadap keluar."""
    p = MR()@np.array([JEND[0], 0, -.62+maju, 1]); c.pos = p[:3]; c.yaw = RUMAH[2]; return c
@functools.lru_cache(None)
def kota_laut(pesta=True):
    """Jalan lebar menuju laut. pesta=True: panggung ulang tahun kota dan umbul-umbul terpasang."""
    S_ = Set(); s = S_.sc; jendela(S_, 0, -30, 60, .6, .8); lx, lz = LUBANG; q = 1.6; X0, X1, Z0, Z1 = -4.2, 4.2, -36., 26.
    S_.flo(-24.5, -.03, 0, 41, 76, 'rumput', .22); S_.flo(24.5, -.03, 0, 41, 76, 'rumput', .22)
    for x0, x1, z0, z1 in ((X0, X1, Z0, lz-q), (X0, X1, lz+q, Z1), (X0, lx-q, lz-q, lz+q), (lx+q, X1, lz-q, lz+q)): S_.flo((x0+x1)/2, 0, (z0+z1)/2, x1-x0, z1-z0, 'aspal', .35)
    a, b = _bidang_lubang(LUB_R, q); s.add(a, T(lx, 0, lz), '#ffffff', tex=tile_tex('aspal'), tmode=2, tscale=.35, cast=False, spec=0); s.add(b, T(lx, 0, lz), '#8a6a4c', cast=False, spec=0)
    r = random.Random(5)
    for i in range(16): t = i*.393+r.random()*.3; w = LUB_R*r.uniform(1.10, 1.32); z_ = r.uniform(.05, .12); s.add(rbox(z_, z_*.7, z_, .015), T(lx+w*math.sin(t), z_*.3, lz+w*math.cos(t))@RY(t*3), '#6f737c')
    for sd in (-1, 1): S_.flo(sd*5.7, .10, (Z0+Z1)/2, 3.0, Z1-Z0, 'paving', .42); s.add(rbox(.18, .13, Z1-Z0, .03), T(sd*4.22, .05, (Z0+Z1)/2), '#f1efe8', cast=False)
    for i in range(6):                         # garis jalan putus-putus di luar lubang
        z = 20-i*5.4
        if abs(z-lz) > 2.4: s.add(plane(.20, 1.8), T(0, .006, z), '#ffffff', cast=False, spec=0)
    W = ['#ffd98a', '#f7a58c', '#a8dcc0', '#b9c8f5', '#f5c3da', '#ffe7bd', '#bfe3ee']; B = ['#d8483c', '#2f7fd0', '#8a55c4', '#1f9e78', '#e08a1f', '#c23f7a', '#3b5fc0']; n = 0
    for i in range(13):
        for sd in (-1, 1):
            z = 22-i*4.25
            if sd < 0 and -19.6 < z < -8.2: continue
            n += 1; ruko(S_, sd*7.4, z, 3.95, [5.6, 4.6, 6.2, 5.0][(i*3+(sd > 0)) % 4], W[(i*3+(sd > 0)*2) % 7], NAMA_TOKO[n % 14], B[(n*2) % 7], ry=-sd*PI/2, seed=n, tenda='tenda' if n % 3 else 'tenda2')
            if i % 2 == (sd > 0): pohon(S_, sd*5.9, z+2.1, .72, n)
            else: lampu(S_, sd*4.6, z+2.1)
    M = MR(); rumah_roland(S_, M); S_.sign(lx+1.75, .62, lz+.75, .95, .46, 'AWAS LUBANG', '#ffd24a', '#1c1a22', ry=-.25, border='#1c1a22'); s.add(cyl(.03, .5, 8), T(lx+1.75, .25, lz+.72), '#6c7788')
    pohon(S_, -8.6, -10.2, 1.2, 3); pohon(S_, -9.4, -19.4, 1.3, 9)
    # pantai dan laut
    S_.flo(0, -.05, PANTAI+1.5, 160, 9, 'tanah', .20, '#ffffff'); s.add(plane(320, 260), T(0, -.12, PANTAI-132), '#ffffff', tex=_air_tex(), tmode=2, tscale=.055, cast=False, spec=.5); s.add(plane(160, 7), T(0, -.10, PANTAI-4), '#8fdcec', cast=False, spec=.5)
    for x, z, e in ((-26, PANTAI-3.6, 5.), (-10, PANTAI-3.1, 7.), (9, PANTAI-3.5, 8.), (27, PANTAI-3.0, 6.)): s.add(rbox(2*e, .06, .5, .02), T(x, -.09, z), '#ffffff', cast=False)
    for x, z, e in ((-46, -190, 26), (52, -205, 34), (-12, -225, 20)): s.add(ball(20), T(x, -2, z)@S(e, e*.32, 8), '#7fbf8f', cast=False, spec=0)
    for x, z, c in ((-9, -66, '#e8604f'), (12, -84, '#ffd24a')): perahu(s, x, z, c)
    if pesta: panggung_kota(s)
    s.fog = H('#d4ecfb'); s.fog_den = .0035; s.sun_dir = np.array([.34, .92, .46]); s.sh_ext = 11; s.sh_cen = np.array([0, 1., -2.]); return s
def perahu(sc, x, z, c, s=1.6):
    M = T(x, 0, z)@S(s); sc.add(rbox(2.6, .5, .9, .12), M@T(0, .15, 0), '#a8713f', cast=False); sc.add(rbox(2.7, .10, 1.0, .04), M@T(0, .40, 0), '#ffffff', cast=False); sc.add(cyl(.05, 2.6, 8), M@T(0, 1.6, 0), '#8a5a34', cast=False); sc.add(_layar(), M@T(.08, .62, 0), c, cast=False)
def _layar():
    if 'layar' not in Lib.cache: Lib.cache['layar'] = Lib.add(np.array([[0, 0, 0], [1.3, 0, 0], [0, 2.1, 0]], float), np.tile([0, 0, 1.], (3, 1)), np.zeros((3, 2)), np.array([[0, 1, 2]]), np.ones(1, bool))
    return Lib.cache['layar']
PGZ, PGH = -4.6, .45               # panggung ulang tahun kota: tengah z, tinggi lantai
def panggung_kota(sc):
    o = sc.own; sc.own = 'latar'; sc.add(rbox(5.2, PGH, 2.4, .03), T(0, PGH/2, PGZ), '#ffffff', tex=tile_tex('papan'), tmode=2, tscale=.5); sc.add(rbox(5.26, .16, .05, .02), T(0, PGH-.10, PGZ+1.21), '#d8483c')
    for a in (-1, 1): sc.add(cyl(.06, 3.0, 10), T(a*2.5, 1.5, PGZ-1.05), '#ffffff')
    sc.add(rbox(4.9, .86, .06, .02), T(0, 2.60, PGZ-1.0), '#1f8a5b', tex=text_tex('ULANG TAHUN KOTA', 1024, 180, '#1f8a5b', '#ffffff', border='#ffd24a', radius=22)); cl = ['#ffd24a', '#ff6fb5', '#4d8fe0', '#ffffff', '#46b17b']
    for a in (-1, 1): [sc.add(ball(14), T(a*(2.42+.15*math.sin(i*2.1)), 2.95+.17*i-.10*(i % 2), PGZ-.92+.1*math.cos(i*2))@S(.17, .20, .17), cl[(i+(a > 0)) % 5], spec=.4) for i in range(4)]
    sc.own = o
def umbul(sc, g, z0=4., n=4):
    """Bendera segitiga melintang jalan, bergoyang."""
    o = sc.own; sc.own = 'latar'; cl = ['#ffd24a', '#ff6fb5', '#4d8fe0', '#ffffff', '#46b17b', '#e8604f']
    for j in range(n):
        z = z0-j*4.6
        for i in range(15): x = -4.9+i*.7; y = 4.3-.55*(1-(x/4.9)**2); sc.add(_bendera(), T(x, y, z)@RX(.25*math.sin(g*3+i*.7+j)), cl[(i+j) % 6], cast=False, spec=0)
    sc.own = o
def _bendera():
    if 'bendera' not in Lib.cache: Lib.cache['bendera'] = Lib.add(np.array([[-.2, 0, 0], [.2, 0, 0], [0, -.42, 0]], float), np.tile([0, 0, 1.], (3, 1)), np.zeros((3, 2)), np.array([[0, 2, 1]]), np.ones(1, bool))
    return Lib.cache['bendera']
# ---------------------------------------------------------------- pesta pernikahan
@functools.lru_cache(None)
def pesta():
    """Pesta di halaman terbuka; pelaminan di z=-1.6, langit di atasnya kosong supaya pengantin bisa naik."""
    S_ = Set(); s = S_.sc; S_.flo(0, -.02, -5, 70, 60, 'rumput', .22); s.add(rbox(5.4, .22, 2.3, .03), T(0, .11, -1.75), '#ffffff', tex=tile_tex('papan'), tmode=2, tscale=.5); s.add(plane(1.5, 7.6), T(0, .004, 3.2), '#d8483c', cast=False, spec=0)
    s.add(plane(1.5, 2.2), T(0, .226, -1.75), '#d8483c', cast=False, spec=0)
    # dinding bunga rendah + tulisan, lengkung bunga
    s.add(rbox(4.6, 1.75, .12, .04), T(0, 1.10, -2.75), '#fff6ea', spec=0); S_.sign(0, 1.62, -2.67, 3.3, .52, 'SELAMAT MENEMPUH HIDUP BARU', '#ffffff', '#c23f7a', px=1024, border='#f5b3c8'); r = random.Random(2); cl = ['#ffffff', '#ff9dbb', '#ffd98a', '#ff6f91']
    for i in range(46): a = PI*i/45; s.add(ball(10), T(2.5*math.cos(a)+r.uniform(-.06, .06), .25+(1.75 if .05 < i/45 < .95 else 1.0)*math.sin(a)**.35+r.uniform(-.05, .05), -2.62+r.uniform(-.05, .08))@S(r.uniform(.09, .16)), cl[i % 4], spec=.02)
    for a in (-1, 1):
        for z in (-.75, 1.2, 3.1): s.add(cyl(.05, .9, 10), T(a*1.05, .45, z), '#ffffff'); [s.add(ball(10), T(a*1.05+.11*math.sin(i*1.26), .98, z+.11*math.cos(i*1.26))@S(.10), cl[i % 4], spec=.02) for i in range(5)]; s.add(ball(10), T(a*1.05, 1.07, z)@S(.10), '#ffffff')
        for x, z in ((5.6, -4.), (7.2, 0.), (6.6, 4.)): pohon(S_, a*x, z, 1.25, int(x*3+z+a))
    for x, z, h, c in ((-13, -20, 7, '#f7a58c'), (-5, -22, 9, '#b9c8f5'), (4, -21, 6.5, '#ffd98a'), (12, -21, 8, '#a8dcc0')): S_.box(x, h/2, z, 6, h, 4, c, .08, spec=0)
    s.sun_dir = np.array([.38, .88, .55]); s.sh_ext = 9; s.sh_cen = np.array([0, 1., 0.]); return s
def katering(sc, x, z, ry=0.):
    """Meja makanan pesta; permukaan .66."""
    o = sc.own; sc.own = 'latar'; M = T(x, 0, z)@RY(ry); A = lambda m, L, c, **q: sc.add(m, M@L, c, **q); A(rbox(2.3, .66, .70, .03), T(0, .33, 0), '#ffffff', spec=0); A(rbox(2.36, .16, .76, .03), T(0, .60, 0), '#f5b3c8', spec=0); A(rbox(1.2, .26, .03, .01), T(0, .32, .37), '#ffffff', tex=text_tex('KATERING', 512, 111, '#c23f7a', '#ffffff', radius=20))
    for i, c in enumerate(('#f29b38', '#b5562c', '#7ccb45')): A(lathe([(0, 0), (.24, 0), (.30, .12), (.27, .12), (.0, .10)], 24), T(-.75+i*.62, .68, 0), '#c9d3de', spec=.6); [A(ball(10), T(-.75+i*.62+.14*math.sin(j*1.26), .80, .14*math.cos(j*1.26))@S(.085, .07, .085), c) for j in range(5)]; A(ball(10), T(-.75+i*.62, .86, 0)@S(.09), c)
    sc.own = o
# ---------------------------------------------------------------- kamar malam
LANGIT = 2.72                        # tinggi langit-langit kamar
JK = [(-1.25, 1.62), (1.25, 1.62)]     # dua jendela di dinding belakang z=-2.3, setengah ukuran .50 x .52
@functools.lru_cache(None)
def kamar():
    S_ = Set(); s = S_.sc; S_.flo(0, 0, 1, 9, 9, 'papan', .45); w = '#8fb4d9'; z = -2.4; X = [-3.4, -1.75, -.75, .75, 1.75, 3.4]
    for a, b, y0, y1 in ((X[0], X[1], 0, 3), (X[2], X[3], 0, 3), (X[4], X[5], 0, 3), (X[1], X[2], 0, 1.10), (X[3], X[4], 0, 1.10), (X[1], X[2], 2.14, 3), (X[3], X[4], 2.14, 3)): S_.box((a+b)/2, (y0+y1)/2, z, b-a, y1-y0, .2, w, .005, spec=0)
    for sd in (-1, 1): S_.box(sd*3.35, 1.5, 1, .2, 3., 7., '#83a9d1', .01, spec=0)
    S_.box(0, .10, -2.27, 6.6, .20, .06, '#ffffff', .02); S_.box(0, LANGIT+.06, .4, 6.8, .12, 5.8, '#e6eefb', .01, spec=0, cast=False)
    for i in range(3): S_.box(0, LANGIT-.03, -1.6+i*1.5, 6.6, .06, .14, '#b9814f', .02, cast=False)
    for x, y in JK:
        for q in (-1, 1): S_.box(x+q*.53, y, -2.28, .08, 1.16, .10, '#ffffff', .02)
        for q in (-1, 1): S_.box(x, y+q*.55, -2.28, 1.16, .08, .12, '#ffffff', .02)
    s.add(plane(40, 40), T(0, -3, -26), '#1b2550', cast=False, emit=True); s.add(cyl(.42, .02, 28), T(2.55, 3.35, -9)@RX(PI/2), '#fff3c4', emit=True, cast=False)
    # ranjang di kanan, meja lampu, lemari kecil, poster
    S_.box(1.75, .22, -.95, 1.35, .30, 2.3, '#b9814f', .04); S_.box(1.75, .42, -.95, 1.25, .18, 2.2, '#ffffff', .07, k=2); S_.box(1.75, .50, -.55, 1.31, .10, 1.45, '#ff8a1f', .04); S_.box(1.75, .58, -1.72, .72, .16, .40, '#fff6e6', .07, k=2); S_.box(1.75, .55, -2.12, 1.4, .95, .10, '#a86f3f', .04)
    S_.box(.62, .27, -1.95, .55, .54, .48, '#d99c5f', .03); s.add(cyl(.03, .22, 10), T(.62, .65, -1.95), '#c9d3de'); s.add(cyl(.19, .22, 20, .12), T(.62, .86, -1.95), '#ffe2a0', emit=True, cast=False)
    S_.box(-2.75, .55, -1.95, .95, 1.1, .55, '#d99c5f', .03); [S_.box(-2.75, .30+i*.36, -1.66, .82, .28, .04, '#c4854a', .015) for i in range(3)]; pot(S_, -2.75, -1.95, .01); S_.sign(0, 1.75, -2.27, .72, .92, 'JUJUR\nITU\nBERAT', '#ff8a1f', px=256, border='#ffffff')
    s.points.append((.62, 1.05, -1.55, 1.5, .95, .45, 4.2)); s.points.append((0., 2.0, 1.6, .55, .50, .55, 5.0))
    s.fog_den = 0; s.sh_ext = 5; s.sh_cen = np.array([0, 1., 0]); s.sky = (H('#141c42'), H('#2c3873'), 0, .8); s.sun_dir = np.array([.25, .80, .75]); s.sun_col = np.array([.80, .84, 1.])*.85; s.sky_amb = np.array([.40, .43, .60]); s.gnd_amb = np.array([.34, .31, .38]); return s
def daun_jendela(sc, i, k):
    """Daun jendela kamar ke-i; k 0 terbuka (menempel ke dinding) .. 1 tertutup."""
    o = sc.own; sc.own = 'latar'; x, y = JK[i]
    for q in (-1, 1): M = T(x+q*.50, y, -2.20)@RY(q*(1-k)*2.75); sc.add(rbox(.49, 1.04, .05, .015), M@T(-q*.245, 0, 0), '#ffffff'); [sc.add(rbox(.36, .05, .02, .008), M@T(-q*.245, -.36+j*.18, .03), '#c9d9ea', cast=False) for j in range(5)]
    sc.own = o
