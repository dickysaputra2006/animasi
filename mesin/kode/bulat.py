"""Style 2: tokoh chibi berkepala bulat. Rangka, IK, duduk, dan pegangan sama dengan style 1 (Tokoh); hanya bentuk dan wajahnya yang diganti."""
import tokoh as _t
from tokoh import *
Lib.kepala = {}
_rb = rbox

def _mesh(key, P, F, dir_=None, uv=None, front=None):
    """Mesh bebas dengan normal halus."""
    if key in Lib.cache: return Lib.cache[key]
    n = np.cross(P[F[:, 1]]-P[F[:, 0]], P[F[:, 2]]-P[F[:, 0]]); F = F[np.linalg.norm(n, axis=1) > 1e-10]
    n = np.cross(P[F[:, 1]]-P[F[:, 0]], P[F[:, 2]]-P[F[:, 0]]); 
    if (n*P[F].mean(1)).sum() < 0: F = F[:, ::-1]; n = -n   # arah seluruh kulit, bukan per segitiga, supaya tepi tidak bergerigi
    N = np.zeros_like(P)
    for i in range(3): np.add.at(N, F[:, i], n)
    N /= np.linalg.norm(N, axis=1, keepdims=True)+1e-12
    uv = np.zeros((len(P), 2)) if uv is None else uv; fr = np.zeros(len(F), bool) if front is None else front(N[F].mean(1))
    Lib.cache[key] = Lib.add(P, N, uv, F, fr); return Lib.cache[key]

def _grid(nt, m):
    a = np.arange(nt); I = lambda i, j: j*nt+(i % nt); F = []
    for j in range(m): F += [np.stack([I(a, j), I(a+1, j), I(a+1, j+1)], 1), np.stack([I(a, j), I(a+1, j+1), I(a, j+1)], 1)]
    return np.concatenate(F)

def kepala_bulat(w, h, d, pipi=.05, nt=64, m=36):
    """Bola sedikit lebih lebar di pipi; wajah diproyeksikan datar dari depan."""
    th = np.arange(nt)*2*np.pi/nt; ph = np.linspace(0, np.pi, m+1); y = np.cos(ph); r = np.sin(ph)*(1+pipi*np.exp(-((y+.25)/.45)**2))
    P = np.stack([(r[:, None]*np.sin(th)).ravel()*w/2, np.repeat(y, nt)*h/2, (r[:, None]*np.cos(th)).ravel()*d/2], 1)
    uv = np.stack([P[:, 0]/w+.5, .5-P[:, 1]/h], 1); return _mesh(('kb', w, h, d, pipi), P, _grid(nt, m), uv=uv, front=lambda n: n[:, 2] > .12)

def selubung(nama, akhir, w, h, d, tebal=.06, sumbu='y', nt=240, m=30):
    """Kulit luar kepala (rambut, hijab): akhir = [(sudut keliling, sudut tepi), ...] derajat; tepinya menutup rapat ke kepala."""
    key = ('sel', nama, w, h, d, tebal)
    if key in Lib.cache: return Lib.cache[key]
    th = np.arange(nt)*2*np.pi/nt; q = np.array(sorted(akhir), float); e = np.radians(np.interp((np.degrees(th)+180) % 360-180, q[:, 0], q[:, 1], period=360))
    t = np.concatenate([np.linspace(0, .94, m-3), [.97, .99, 1., 1.]]); k = np.concatenate([np.full(m-3, 1+tebal), [1+tebal*.90, 1+tebal*.55, 1-tebal*.3, .86]]); ph = t[:, None]*e[None]
    s_, c_ = np.sin(ph), np.cos(ph)
    D = np.stack([s_*np.sin(th), c_, s_*np.cos(th)], -1) if sumbu == 'y' else np.stack([s_*np.sin(th), s_*np.cos(th), -c_], -1)
    D = D*np.stack([1+.05*np.exp(-((D[..., 1]+.25)/.45)**2), np.ones_like(D[..., 1]), 1+.05*np.exp(-((D[..., 1]+.25)/.45)**2)], -1)
    P = (D*k[:, None, None]*np.array([w, h, d])/2).reshape(-1, 3); return _mesh(key, P, _grid(nt, m))

# garis rambut: 0 = depan, 90 = kanan tokoh, 180 = belakang
PONI_P = [(-180, 122), (-120, 116), (-86, 104), (-72, 98), (-60, 66), (-48, 58), (-36, 72), (-26, 57), (-8, 71), (4, 55), (20, 70), (32, 56), (46, 69), (58, 62), (72, 98), (86, 104), (120, 116)]
PONI_L = [(-180, 130), (-100, 128), (-76, 118), (-64, 88), (-54, 66), (-14, 72), (-8, 74), (2, 56), (14, 60), (34, 71), (44, 57), (54, 68), (66, 92), (76, 118), (100, 128)]
HIJAB = [(-180, 138), (-90, 129), (-45, 126), (0, 124), (45, 126), (90, 129)]

PONI_BOB = [(-180, 130), (-72, 128), (-60, 104), (-52, 68), (-30, 63), (0, 65), (30, 63), (52, 68), (60, 104), (72, 128)]
PONI_CEPOL = [(-180, 124), (-110, 118), (-84, 104), (-72, 96), (-62, 78), (-40, 60), (-14, 47), (-6, 43), (4, 50), (26, 62), (48, 72), (62, 82), (72, 98), (84, 106), (110, 118)]
PONI_BELAH = [(-180, 118), (-110, 112), (-84, 98), (-70, 84), (-58, 58), (-36, 50), (-22, 43), (-8, 52), (20, 58), (46, 62), (60, 70), (72, 90), (86, 100), (110, 112)]
def _bob(s, sc, hd, hc, A):
    w, h, d = s.hw, s.hh, s.hd; A(selubung('bob', PONI_BOB, w, h, d, .078), hd, hc, spec=.35)
    A(ball(28), hd@T(0, -h*.20, -d*.13)@S(w*.535, h*.30, d*.40), hc, spec=.3)
def _cepol(s, sc, hd, hc, A):
    w, h, d = s.hw, s.hh, s.hd; A(selubung('cepol', PONI_CEPOL, w, h, d, .070), hd, hc, spec=.35); b = hd@T(0, h*.50, -d*.26)
    A(ball(28), b@T(0, .10, 0)@S(.185, .160, .175), hc, spec=.35); A(torus(.125, .030, 28, 8), b@T(0, .005, .005), '#e8788a'); A(torus(.13, .040, 28, 8), b@T(0, .09, 0)@RX(.35), hc*.86, spec=.3)
    for sd in (-1, 1): A(ball(14), hd@T(sd*w*.505, -h*.10, d*.17)@RZ(sd*.10)@S(.028, .150, .034), hc, spec=.3)   # helai di depan telinga
def _kerucut(r, h): return lathe([(0, 0), (r, 0), (r*.93, h*.22), (r*.66, h*.55), (r*.30, h*.86), (0, h)], 20)
def _mencuat(s, sc, hd, hc, A):
    w, h, d = s.hw, s.hh, s.hd; A(selubung('pendek', PONI_P, w, h, d, .075), hd, hc, spec=.35)
    for x, z, rz, rx, r, l in ((-.02, -.02, .06, -.15, .105, .26), (-.15, .02, .55, -.05, .095, .22), (.13, .0, -.48, -.05, .095, .23), (.02, -.17, -.10, -.75, .10, .24), (-.18, -.15, .75, -.6, .085, .19), (.19, -.14, -.75, -.6, .085, .20)):
        y = math.sqrt(max(.05, 1-(x/(w/2))**2-(z/(d/2))**2))*h/2; A(_kerucut(r, l), hd@T(x, y-.01, z)@RZ(rz)@RX(rx), hc, spec=.3)
def _belah(s, sc, hd, hc, A): A(selubung('belah', PONI_BELAH, s.hw, s.hh, s.hd, .072), hd, hc, spec=.30)
GAYA = dict(bob=_bob, cepol=_cepol, mencuat=_mencuat, belah=_belah)

def kacamata(sc, hd, s, c, r=None):
    """Bingkai bundar mengikuti lengkung wajah; kc_miring (radian) = letaknya miring."""
    w, h, d = s.hw, s.hh, s.hd; r = r or s.kc_r; R = hd@T(0, -.045*h, 0)@RZ(s.kc_miring); u = w/.93; A = lambda m, L, **q: sc.add(m, R@L, c, cast=False, spec=.5, **q)
    for sd in (-1, 1):
        x = sd*.170*w; z = d/2*.955+.038*u; A(torus(r*u, .0135*u, 36, 8), T(x, 0, z)@RY(sd*.27)@RX(math.pi/2)); a = np.array([x+sd*r*u*.97, .02, z-.040*u]); b = np.array([sd*w*.545, .03, .02]); M, L = bone(a, b, np.array([0, 1., 0])); A(cyl(.0115*u, 1, 8), M@S(1, L, 1))
    g = .170*w-r*u; A(torus(max(.02, g*1.02), .011*u, 20, 6), T(0, .008, d/2*.955+.058*u)@RX(math.pi/2)@S(1.05, 1, .55))
def kacamata_lepas(sc, M, c, r=.105):
    """Kacamata yang dilepas; M = titik jembatan, +z arah depan lensa."""
    A = lambda m, L: sc.add(m, M@L, c, spec=.5)
    for sd in (-1, 1): A(torus(r, .012, 30, 8), T(sd*(r+.018), 0, 0)@RX(math.pi/2)); A(cyl(.010, .30, 8), T(sd*(2*r+.02), .02, -.15)@RX(math.pi/2))
    A(cyl(.010, .05, 8), T(0, .02, 0)@RZ(math.pi/2))

def _bungkus(m):
    """Salinan mesh dengan uv mengelilingi badan, supaya corak kain tampak juga dari samping."""
    key = ('bks', m)
    if key not in Lib.cache:
        P = Lib.P[m]; N = Lib.N[m]; F = Lib.F[m]-Lib.V0[m]; lo, hi = P.min(0), P.max(0); th = np.arctan2(P[:, 0]/(hi[0]-lo[0]), P[:, 2]/(hi[2]-lo[2])); k = (hi[0]-lo[0]+hi[2]-lo[2])
        nx = (np.abs(P[:, 0])/(hi[0]-lo[0]) > np.abs(P[:, 2])/(hi[2]-lo[2])) & (np.abs(N[:, 1]) < .75); u = np.where(nx, P[:, 2]*np.sign(-P[:, 0]), P[:, 0]); Lib.cache[key] = Lib.add(P, N, np.stack([.5+u*1.0, .5-P[:, 1]*1.0], 1), F, np.ones(len(F), bool))
    return Lib.cache[key]
def corak(nama, dasar):
    def fn(g, w, h):
        c = lambda x, a: tuple(int(v*255) for v in H(x))+(a,); n = 8; g.rectangle([0, 0, w, h], fill=c(dasar, 255)); from PIL import Image, ImageDraw
        o = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        for warna, off, lb, al in ((nama[1], 0, .46, 120), (nama[2], .70, .09, 170)):
            for ax in (0, 1):
                l = Image.new('RGBA', (w, h), (0, 0, 0, 0)); e = ImageDraw.Draw(l)
                for i in range(-1, n+1):
                    a = (i+off)*w/n; b = a+lb*w/n; e.rectangle([a, 0, b, h] if ax == 0 else [0, a, w, b], fill=c(warna, al))
                o = Image.alpha_composite(o, l)
        g._image.paste(Image.alpha_composite(g._image.copy(), o))
    return paint(('corak',)+tuple(nama)+(dasar,), 512, 512, fn)
PI2_ = math.pi/2

class Bulat(Tokoh):
    def __init__(s, nama='WARGA', kulit='#fff0de', rambut='#3a2b3a', gaya='pendek', kepala=1.0, lebar=1.0, tebal=1.0, jepit=None, kc_miring=0., kc_r=.128, kain=None, tali=None, ransel=None, nomor=None, **k):
        super().__init__(nama, kulit=kulit, rambut=rambut, gaya=gaya, kepala=kepala, lebar=.80*lebar, tebal=.92*tebal, **k)
        s.kc_miring = kc_miring; s.kc_r = kc_r; s.kain = kain; s.tali = tali; s.ransel = ransel; s.nomor = nomor; s.ikat = 1.
        s.jepit = jepit; s.hw = .93*kepala; s.hh = .92*kepala; s.hd = .88*kepala; s.th = .44*(1+(s.tinggi-1)*.7); s.aw = .125; s.al = .235*(1+(s.tinggi-1)*.6)
    def _gamis(s, sc):
        """Gamis A: satu kain dari dada ke atas mata kaki; bawahnya melebar mengikuti langkah, jadi tidak menggembung di pinggul."""
        root, pel, tor, _, _ = s.frames(); w, d = s.tw*.50, s.td*.52; H0 = s.th-.05; n = 48; th = np.arange(n)*2*np.pi/n
        lk = max(abs(s.fL[2]), abs(s.fR[2]))+.5*max(s.fL[1], s.fR[1], 0); q = lambda v: round(v*40)/40; lk = q(lk)
        pj = s.hip-.13; prof = [(H0*.42, .99, 1.0, 0), (H0*.20, .985, 1.0, 0), (.0, 1.03, 1.05, 0), (-pj*.30, 1.10, 1.13, .35), (-pj*.62, 1.22, 1.34, .75), (-pj*.95, 1.36, 1.58, 1.), (-pj, 1.36, 1.58, 1.), (-pj, 1.24, 1.44, 1.), (-pj*.90, .9, .95, .9)]
        key = ('gamis', round(w, 3), round(d, 3), round(H0, 3), round(pj, 3), lk)
        P = np.concatenate([np.stack([w*a*np.sign(np.sin(th))*np.abs(np.sin(th))**.80, np.full(n, y), (d*b+lk*.80*c)*np.sign(np.cos(th))*np.abs(np.cos(th))**.80], 1) for y, a, b, c in prof])
        o = sc.prt; sc.prt = 'badan'; sc.add(_mesh(key, P, _grid(n, len(prof)-1)), pel, s.celana, spec=.05); sc.prt = o
    def _pangkuan(s, sc, i0):
        """Kain gamis saat duduk: menutup paha sampai lutut, lalu jatuh di depan betis."""
        kk = [i for i in range(i0, len(sc.mesh)) if sc.part[i] == 'kaki']; o = sc.own, sc.prt; sc.own, sc.prt = s.id, 'kaki'; u = s.skala*s.scale_all
        a = (np.array(sc.M[kk[0]])[:3, 3]+np.array(sc.M[kk[3]])[:3, 3])/2; b = (np.array(sc.M[kk[1]])[:3, 3]+np.array(sc.M[kk[4]])[:3, 3])/2; lw, l1 = s.ukur_kaki(); root = s.frames()[0]; R0 = root[:3, :3]/u
        w = s.tw*1.16; M = np.eye(4); M[:3, :3] = R0*u; M1 = M.copy(); M1[:3, 3] = a; M2 = M.copy(); M2[:3, 3] = b
        sc.add(_rb(w, lw*1.16, l1+.15, lw*.52, 4), M1@T(0, .012, -.005), s.celana, spec=.05); sc.add(_rb(w*1.14, l1+.09, lw*1.42, lw*.55, 4, .88), M2@T(0, .012, -.012), s.celana, spec=.05); sc.own, sc.prt = o
    def _tambahan(s, sc, i0):
        o = sc.own, sc.prt; sc.own = s.id; _, _, tor, _, _ = s.frames(); w, h, d = s.tw, s.th, s.td; n = len(sc.mesh)
        if s.kain:   # corak kain mengelilingi badan dan lengan
            c = H(s.baju); tx = corak(s.kain, s.baju)
            for i in range(i0, n):
                if sc.part[i] in ('badan', 'lengan') and np.allclose(sc.col[i], c): sc.mesh[i] = _bungkus(sc.mesh[i]); sc.tex[i] = tx; sc.tmode[i] = 1
        if s.tali:
            sc.prt = 'kaki'; lw = .185*(1+.3*(s.lebar-1)); u = s.skala*s.scale_all
            for sd in (-1, 1):
                M = s.F_kaki[sd]; k = s.ikat if sd == getattr(s, 'tali_sisi', 1) else 1.
                if np.linalg.norm(M[:3, 0]) < 1e-6: continue
                A = lambda m, L, **q: sc.add(m, M@L, s.tali, cast=False, **q)
                for j in range(3): A(_rb(lw*.66, .018, .022, .008, 1), T(0, .070-.004*j*j, .055+.036*j)@RZ(.16*(-1)**j))
                if k > .5:
                    for q in (-1, 1): A(torus(.036, .0085, 16, 6), T(q*.040, .088, .058)@RZ(q*.35)@S(1.15, 1, .72)); A(cyl(.008, .075, 6), T(q*.030, .076, .098)@RX(1.25)@RZ(q*.5))
                    A(ball(10), T(0, .088, .060)@S(.016))
                else:
                    for q in (-1, 1): A(cyl(.008, .10, 6), T(q*.078, .040, .075)@RZ(q*1.1)); A(cyl(.008, .13, 6), T(q*.150, -.062, .095)@RY(-q*.4)@RZ(PI2_))
        if s.ransel:
            sc.prt = 'ransel'; q = T(0, h*.46, -d/2-.115); sc.add(_rb(w*.86, h*.86, .22, .075, 3), tor@q, s.ransel[0]); sc.add(_rb(w*.62, h*.36, .09, .035, 2), tor@q@T(0, -h*.17, -.115), s.ransel[1])
            for sd in (-1, 1): sc.add(_rb(.055, h*.80, .035, .012, 1), tor@T(sd*w*.31, h*.47, d/2+.004), s.ransel[1])
        if s.nomor:
            sc.prt = 'badan'; sc.add(_rb(w*.66, h*.46, .014, .006, 1), tor@T(0, h*.47, d/2+.010), '#ffffff', tex=text_tex(s.nomor, 256, 176, '#ffffff', '#c8413b', border='#c8413b', radius=16), cast=False)
        sc.own, sc.prt = o
    def _baju(s):
        if s.dada and s.dada[0] == 'cardigan':
            b, dl = s.baju, s.dada[1]
            def fn(g, w, h):
                c = lambda x, k=1.: tuple(int(v*255*k) for v in H(x))+(255,)
                g.polygon([(w*.30, -2), (w*.70, -2), (w*.56, h*.50), (w*.56, h+2), (w*.44, h+2), (w*.44, h*.50)], fill=c(dl)); g.polygon([(w*.40, -2), (w*.60, -2), (w*.5, h*.13)], fill=c(dl, .86))
                for sd in (-1, 1): g.line([(w*(.5+sd*.20), -2), (w*(.5+sd*.06), h*.50), (w*(.5+sd*.06), h+2)], fill=c(b, .72), width=int(w*.030))
                for i in range(3): y = h*(.58+.15*i); g.ellipse([w*.565, y-w*.017, w*.599, y+w*.017], fill=c('#f2d9a0'))
            return paint(('cardigan', b, dl), 256, 256, fn)
        if s.dada and s.dada[0] == 'kerah':   # kemeja berkerah, saku dan dasi pilihan
            def fn(g, w, h):
                c = lambda x, k=1.: tuple(int(v*255*k) for v in H(x))+(255,)
                for sd in (-1, 1): g.polygon([(w*.5, h*.02), (w*(.5+sd*.23), -2), (w*(.5+sd*.17), h*.20)], fill=c(s.baju, .90))
                g.line([(w*.5, h*.1), (w*.5, h)], fill=c(s.baju, .84), width=int(w*.012))
                if len(s.dada) > 1 and s.dada[1]: g.polygon([(w*.465, h*.07), (w*.535, h*.07), (w*.555, h*.52), (w*.5, h*.62), (w*.445, h*.52)], fill=c(s.dada[1]))
                g.rounded_rectangle([w*.61, h*.36, w*.80, h*.58], int(w*.02), outline=c(s.baju, .82), width=int(w*.012))
            return paint(('kerah', s.baju, s.dada), 256, 256, fn)
        return super()._baju()
    def _kotak(s):
        K_ = super()._kotak(); M, hf = K_[0]; K_[0] = (M, hf*np.array([.86, .80, .90])); return K_   # bola di dalam kotak: sudutnya kosong
    def di_wajah(s, x, y, maju=.02):
        """Titik dunia di permukaan wajah; x, y dalam bagian lebar/tinggi kepala dari pusat (mata x=.17 y=-.045, mulut y=-.235); maju = jarak dari kulit (satuan tokoh)."""
        hd = s.frames()[4]; a, b = x*s.hw, y*s.hh; z = s.hd/2*math.sqrt(max(.02, 1-(x/.5)**2-(y/.5)**2))+maju; return (hd@np.array([a, b, z, 1]))[:3]
    def reset(s): super().reset(); s.f.update(eyes='titik', blush=True, mw=.052); s.ikat = 1.; return s
    def build(s, sc, lod=1):
        # semua kotak badan jadi kapsul empuk
        def lembut(w, h, d, b=.04, k=1, taper=1., taperz=None):
            q = min(w, h, d); return _rb(w, h, d, max(b, q*.44) if q > .07 else b, max(k, 3), taper, taperz)
        duduk = s.rok and s.kursi is not None and s.kduduk > .5; gamis = s.rok and not duduk; own = sc.own; _t.rbox = lembut
        if gamis: s.rok = False; sc.own = s.id; s._gamis(sc); sc.own = own
        if duduk: s.rok = False
        i0 = len(sc.mesh)
        try: super().build(sc, lod)
        finally:
            _t.rbox = _rb
            if gamis or duduk: s.rok = True
        i1 = len(sc.mesh)
        if duduk: s._pangkuan(sc, i0)
        s._tambahan(sc, i0)
        if gamis or duduk:   # kaki di balik kain tidak digambar, jadi lutut tidak mungkin menembus; sepatunya tetap terlihat
            c = H(s.celana); buang = [i for i in range(i0, i1) if sc.part[i] == 'kaki' and np.allclose(sc.col[i], c)]
            for k in ('mesh', 'M', 'col', 'tex', 'tmode', 'tscale', 'flag', 'spec', 'owner', 'part'):
                v = getattr(sc, k)
                for i in reversed(buang): del v[i]
        return s
    def _kepala(s, sc, hd, sk, k, A, nk):
        sc.prt = 'kepala'; w, h, d = s.hw, s.hh, s.hd; f = s.f; Q = lambda v, n: round(float(v)*n)/n; g = dict(f)
        g.update(gx=Q(f['gx'], 24), gy=Q(f['gy'], 24), open=Q(f['open'], 20), mo=Q(f['mo'], 16), ba=Q(f['ba'], 12), by=Q(f['by'], 12), mx=Q(f['mx'], 60), pupil=Q(f['pupil'], 12), keringat=Q(f['keringat'], 24),
                 skin=s.kulit, es=s.es, ex=.170, ey=.545, my=.735, stache=s.kumis, browc=s.browc or s.rambut, bth=s.bth, freck=s.freck, lash=s.bulu, mulus=0, bulat=1)
        tx = Tex.ring(tuple(sorted(g.items(), key=lambda q: q[0])), s.res, lambda: draw_face(s.res, g), 40 if s.res >= 512 else 110)
        kb = kepala_bulat(w, h, d); Lib.kepala = getattr(Lib, 'kepala', {}); Lib.kepala[kb] = (w/2, h/2, d/2); A(kb, hd, sk, tex=tx, spec=.05); hc = H(s.rambut)
        sc.prt = 'rambut'
        if s.hijab:
            c = H(s.hijab); A(selubung('hijab', HIJAB, w, h, d, .09, '-z'), hd, c, spec=.04); A(ball(28), nk@T(0, -.06, -.01)@S(max(.34, s.tw*.72), .24, .27), c, spec=.04)
        else:
            for sd in (-1, 1): A(ball(16), hd@T(sd*w*.520, -h*.08, .0)@S(.062, .092, .070), sk*.98)
            if s.gaya == 'panjang':
                A(selubung('panjang', PONI_L, w, h, d, .075), hd, hc, spec=.35); A(_rb(w*.98, h*.98, d*.50, d*.22, 5), hd@T(0, -h*.26, -d*.22), hc, spec=.35)
            elif s.gaya in GAYA: GAYA[s.gaya](s, sc, hd, hc, A)
            elif s.gaya != 'botak': A(selubung('pendek', PONI_P, w, h, d, .075), hd, hc, spec=.35)
            if s.jepit:
                for i in range(2): A(_rb(.15, .030, .030, .013, 2), hd@RY(-.88)@T(0, h*(.20-.07*i), d*.553)@RZ(-.35), s.jepit, cast=False)
        if s.topi == 'peci': A(cyl(w*.47, .27, 40, w*.44, .05), hd@T(0, h*.42, -.03)@RX(-.10)@S(1, 1, d/w), '#26242e', spec=.08); A(cyl(w*.474, .022, 40), hd@T(0, h*.42-.075, -.02)@RX(-.10)@S(1, 1, d/w), '#e0ab3c')
        if s.kacamata: kacamata(sc, hd, s, s.kacamata)

def kamera(sc, m, yaw, u=1.):
    M = T(*m)@RY(yaw)@S(u); A = lambda q, L, c, **k: sc.add(q, M@L, c, **k)
    A(_rb(.50, .30, .20, .06, 3), T(0, .15, 0), '#4b4660'); A(_rb(.22, .08, .14, .03, 2), T(0, .325, 0), '#2f3850'); A(cyl(.135, .10, 32, .135, .02), T(0, .15, .13)@RX(math.pi/2), '#26222e', spec=.4); A(cyl(.105, .02, 32), T(0, .15, .185)@RX(math.pi/2), '#8fa6a4'); A(ball(24), T(0, .15, .185)@S(.085, .085, .03), '#28466e', spec=1.); A(ball(12), T(-.03, .185, .212)@S(.020, .020, .008), '#dff6ff'); A(ball(12), T(.19, .25, .10)@S(.022, .022, .012), '#f0643c')
