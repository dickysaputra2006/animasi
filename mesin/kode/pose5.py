"""Pose dan aksi A05 yang dipakai berulang di adegan. Semua fungsi mengatur pose, membangun tokoh, lalu menggambar bendanya."""
from dunia5 import *
from pemain5 import *
from cuaca import pakai_payung, hujan_luas, tetes, genangan
V3 = lambda *a: np.array(a, float)
def campur(a, b, k): return np.asarray(a, float)*(1-k)+np.asarray(b, float)*k
def sumbu(p, x, y, z):
    M = np.eye(4); M[:3, 0] = x; M[:3, 1] = y; M[:3, 2] = z; M[:3, 3] = p; return M
def arah(c, a=0.): f = V3(math.sin(c.yaw+a), 0, math.cos(c.yaw+a)); return f, V3(f[2], 0, -f[0])     # (depan, kanan)... kanan = +x lokal

def mengetik(c, sc, g, aktif=1., kertas_=None, naik=.16, geser=None, laju=6.5, henti=None):
    """Juru ketik duduk di mejanya. aktif 0 = tangan diam sedikit di atas tombol (henti = tinggi melayang, meter)."""
    x, z = DUDUK_K; kursi_k(sc, x, z); c.pos = V3(x, 0, z); c.yaw = 0.; c.duduk_di(KT_T, KT_D); M = T(x, MEJA5_Y, -2.24)@RY(PI); tk = []; P_ = {}
    for sd in (1, -1):
        u = g*laju+(.5 if sd < 0 else 0); n = math.floor(u); q = u-n; r = random.Random(n*2+sd); kol = r.randint(0, 3) if sd > 0 else r.randint(6, 9); br = r.randint(0, 3); r0 = random.Random((n-1)*2+sd); kol0 = r0.randint(0, 3) if sd > 0 else r0.randint(6, 9); br0 = r0.randint(0, 3)
        if aktif <= 0: kol = kol0 = 2 if sd > 0 else 7; br = br0 = 1; q = 0
        k = ss(q, 0, .45); a, b = lerp(kol0, kol, k), lerp(br0, br, k); tl = ss(q, .45, .62)*(1-ss(q, .75, 1.)); y = .165+.021*(3-b)-.018*tl if henti is None else .165+.021*(3-b)+henti
        P_[sd] = (M@np.array([(a-4.5)*.048, y+.028, .205-.052*(3-b)+.05, 1]))[:3]
        if tl > .6 and aktif > 0: tk.append(br*10+kol)
    c.raih(kanan=P_[1], kiri=P_[-1], maks=1.7); c.build(sc)
    mesin_tik(sc, M, geser=((g*.22) % 2-1 if aktif > 0 else 0) if geser is None else geser, kertas_=kertas_, naik=naik, tekan=tk); return c
def duduk_tamu(c, sc, ayun=0., k=1., geser=0.):
    x, z = DUDUK_T; kursi_p(sc, x, z, PI, geser=geser); c.pos = V3(x, 0, z); c.yaw = PI; c.duduk_di(KP_T, KP_D, geser=geser); c.kduduk = k
    if ayun: c.fR = (0, .10+.09*math.sin(ayun*5), 0); c.fL = (0, .10-.09*math.sin(ayun*5), 0)
    return c
def pegang_kertas(c, sc, tx, w=.30, h=.41, maju=.50, tinggi=None, miring=.55, balik=None, kusut=0., getar=0., satu=False, x=0., gambar=None):
    """Kertas dipegang di depan dada, sisi bergambar menghadap wajahnya. miring = rebah ke belakang (radian). gambar(sc, M) menggantikan kertas biasa."""
    u = c.skala; f, e = arah(c); tor = c.frames()[2]; b = (tor@np.array([0, c.th-.105, 0, 1]))[:3]; y = b[1]-.16*u if tinggi is None else tinggi; m = b+f*maju*u+e*x; m[1] = y+getar
    zz = -f*math.cos(miring)+V3(0, 1, 0)*math.sin(miring); xx = -e; yy = np.cross(zz, xx); M = sumbu(m, xx, yy, zz); tg = lambda sd: (M@np.array([-sd*(w/2+.012), -h*.24, -.035*u, 1]))[:3]      # kanan tokoh = kiri gambar; tangan di belakang tepi kertas
    c.raih(kanan=tg(1), kiri=None if satu else tg(-1), maks=1.7); c.build(sc)
    with c.memegang(sc):
        if gambar: gambar(sc, M)
        else: kertas(sc, M, tx, w, h, lengkung=.012, kusut=kusut, balik=balik if balik is not None else t_polos())
    return M
def pakai_tongkat(c, sc, build=True, h=.74, dx=.40, dz=.16):
    """Tongkat di tangan kanan, ujungnya di lantai."""
    f, e = arah(c); u = c.skala; p = c.pos+(e*dx+f*dz)*u; p[1] = c.pos[1]+c.lantai; M = sumbu(p, -f, V3(0, 1, 0), e)@RY(PI/2); M = sumbu(p, e, V3(0, 1, 0), f); c.raih(kanan=p+V3(0, h*u+.045*u, 0)+f*.02*u, maks=1.6)
    if build: c.build(sc)
    with c.memegang(sc): tongkat(sc, M@S(u))
def ke_mata(c, sc, k=1., dua=False, usap=0., s_meja=False):
    """Tangan ke mata: satu (mengusap) atau dua (menutup wajah). k 0..1."""
    tor = c.frames()[2]; A = {}
    for sd in (1, -1):
        if sd < 0 and not dua: continue
        diam = (tor@np.array([sd*(c.tw*.45+c.aw*.4+.06), c.th-.105-(.10 if s_meja else .36), .36 if s_meja else .18, 1]))[:3]; w = c.di_wajah(sd*((.165 if dua else .16)+.03*math.sin(usap*9)), -.045 if dua else -.05, .100 if dua else .075); lewat = campur(diam, w, .5)+arah(c)[0]*.22*c.skala; A[sd] = (1-k)**2*diam+2*k*(1-k)*lewat+k*k*w
    c.raih(kanan=A.get(1), kiri=A.get(-1), maks=1.95); return A
def duduk_motor(c, sc, x, z, ry):
    """Bapak duduk menyamping di jok motor; M motor = T(x,0,z)@RY(ry); ia menghadap sisi +z lokal motor."""
    M = T(x, 0, z)@RY(ry); motor(sc, M); o = sc.own; sc.own = 'kursi'; sc.add(rbox(.66, .10, .25, .045, 3), M@T(-.34, .645, 0), '#2b2b33', spec=.3); sc.own = o
    c.pos = (M@np.array([-.34, 0, 0, 1]))[:3]; c.yaw = ry; c.duduk_di(.695, .125); return c
def es_dua(c, sc, g, gA=0, gB=0, mulut=None, k=0., maju=.34, bA=None, bB=None):
    """Dua es batang: cokelat di tangan KANAN (gA gigitan), stroberi di kiri (gB). mulut = 'A'/'B' yang dibawa ke mulut, k 0..1."""
    u = c.skala; f, e = arah(c); tor = c.frames()[2]; b = (tor@np.array([0, c.th-.105, 0, 1]))[:3]; P_ = {}
    for nm, sd in (('A', -1), ('B', 1)):      # tangan kanan tokoh = sisi -x lokal (di kiri layar bila ia menghadap kamera)
        diam = b+(e*sd*.40+f*maju)*u-V3(0, .06, 0); ml = c.di_wajah(0, -.235, .0); dekat = ml+f*.045-V3(0, .27, 0)+e*sd*.0; q = k if mulut == nm else 0.; lewat = campur(diam, dekat, .5)+f*.20*u; P_[nm] = (1-q)**2*diam+2*q*(1-q)*lewat+q*q*dekat
    c.raih(kanan=P_['B'], kiri=P_['A'], maks=1.8); c.build(sc)
    for nm, r, n, bk in (('A', 'cokelat', gA, bA), ('B', 'stroberi', gB, bB)):
        q = k if mulut == nm else 0.; mir = (-.32 if nm == 'A' else .32)*(1-q)
        with c.memegang(sc, makan=q > .5): M_ = sumbu(P_[nm], e, V3(0, 1, 0), f)@RZ(-mir)@RX(.10+.10*q); es_krim(sc, M_, r, n) if bk is None or bk > 0 else None; bungkus_es(sc, M_@T(0, .02, 0), r, bk) if bk is not None and bk < 1 else None

def hujan5(sc, g, mata, x=(-6, 6), z=(.4, 7), y=5.5, n=260, kepala=(), pay=(), v=8., seed=0):
    """Hujan luas; tetes berhenti di payung (pay = keluaran payung) dan kepala tokoh, dan tidak digambar di dekat kamera."""
    o = sc.own; sc.own = 'tali'; r = random.Random(seed+7); per = y/v+.24
    for i in range(n):
        X, Z = r.uniform(*x), r.uniform(*z); u = (g+r.random()*per) % per
        if math.hypot(X-mata[0], Z-mata[2]) < 2.2: continue
        h = 0. if Z < 2.8 or Z > 8.4 else -.10
        for p in pay:
            d = math.hypot(X-p[0], Z-p[2])
            if d < p[3]: h = max(h, p[1]+.42*p[3]*(1-(d/p[3])**2))
        for c in kepala:
            q = c.frames()[4][:3, 3]; R_ = c.hw/2*c.skala*1.08; d = math.hypot(X-q[0], Z-q[2])
            if d < R_: h = max(h, q[1]+math.sqrt(R_*R_-d*d))
        jt = (y-h)/v
        if u < jt: yy = y-v*u; pj = min(.30, yy-h); sc.add(cyl(.006, 1, 5), T(X, yy-pj/2+.0, Z)@S(1, max(.02, pj), 1), '#c9dcea', emit=True, cast=False)
        elif u-jt < .22:
            q = (u-jt)/.22
            for k in range(3): a = k*2.1+i; sc.sprite((X+.10*q*math.cos(a), h+.02+.10*q-.12*q*q, Z+.10*q*math.sin(a)), .015*(1-.5*q), '#e9f7ff', .8*(1-q), 0.)
    sc.own = o
