"""Cuaca cerita Ayin: awan kecil di atas kepala, hujan yang memantul di kepala/bahu/payung, genangan, petir, payung.
Semua gerak hanya bergantung pada waktu global g, jadi bingkai mana pun bisa dirender sendiri-sendiri."""
from tokoh import *
from lokasi import tile_tex
import random
PI = math.pi
AIR, AIR2 = '#a9dcff', '#86aabd'

def awan(sc, p, s=1., gelap=.5, g=0., mekar=1., muka=None):
    """Awan gemuk; p = tengah alas awan. gelap 0 putih .. 1 badai; mekar 0..1 = tumbuh dari titik. Lebar kira-kira 1.15*s."""
    if mekar <= .02: return
    o = sc.own; sc.own = 'latar'; a, b = H('#ffffff'), H('#6d7890'); atas = a*(1-gelap)+b*gelap; bawah = atas*(.90-.10*gelap); q = s*mekar
    for i, (x, y, z, r) in enumerate(((0, .20, 0, .30), (-.27, .15, .02, .22), (.27, .16, .0, .23), (-.13, .29, -.05, .23), (.14, .31, -.04, .22), (-.44, .10, 0, .13), (.45, .11, 0, .13), (-.10, .10, .15, .18), (.14, .10, .14, .18))):
        w = 1+.035*math.sin(g*2.2+i*1.9)
        sc.add(ball(20), T(p[0]+x*q, p[1]+y*q+.012*math.sin(g*1.7+i)*q, p[2]+z*q)@S(r*q*w, r*.88*q*w, r*q*w), atas if y > .12 else bawah, cast=False, spec=0)
    sc.own = o

# ---------------------------------------------------------------- hujan
def _tinggi(x, z, tokoh, payung):
    """Tinggi permukaan pertama yang ditimpa tetes di (x, z)."""
    y = 0.
    for P_ in payung:
        d = math.hypot(x-P_[0], z-P_[2])
        if d < P_[3]: y = max(y, P_[1]+.42*P_[3]*(1-(d/P_[3])**2))
    if y: return y, True
    for t, kot in tokoh:
        for M, h in kot:
            v = M[:3, :3].T@(np.array([x, M[1, 3], z])-M[:3, 3])/(np.linalg.norm(M[:3, 0])**2)
            if abs(v[0]) < h[0]*1.04 and abs(v[2]) < h[2]*1.04: y = max(y, M[1, 3]+h[1]*np.linalg.norm(M[:3, 1]))
    return y, y > 0

def percik(sc, p, u, k=1., n=3, seed=0):
    """Mahkota kecil saat tetes pecah; u = umur 0..1."""
    if not 0 <= u < 1: return
    for i in range(n):
        a = seed*2.4+i*6.283/n; d = .11*k*u; sc.sprite((p[0]+d*math.cos(a), p[1]+.012+k*(.30*u-.34*u*u), p[2]+d*math.sin(a)), .016*k*(1-.5*u), '#e9f7ff', .9*(1-u), 0.)

def hujan(sc, g, a, b, p, r=.36, deras=1., tokoh=(), payung=(), lantai=0., v=5.5, seed=0):
    """Kolom hujan dari awan p (tengah alas) antara detik a dan b. Tetes pertama berangkat di a, yang terakhir di b, lalu tetap jatuh sampai pecah.
    tokoh = daftar Tokoh yang posenya sudah diatur; payung = keluaran payung(). Tetes berhenti di kepala, bahu atau payung, tidak menembus."""
    if g < a: return
    o = sc.own; sc.own = 'latar'; rn = random.Random(seed); kot = [(t, t._kotak()) for t in tokoh]; n = int(46*deras); per = .26; tb = .0055*(1+.35*min(deras, 3)); pj = .15+.05*min(deras, 3)
    for i in range(n):
        R_, th, ph = r*math.sqrt(rn.random()), rn.random()*6.283, rn.random()*per; x, z = p[0]+R_*math.cos(th), p[2]+R_*math.sin(th)*.75; h, kena = _tinggi(x, z, kot, payung); h = max(h, lantai); jt = (p[1]-h)/v
        k0 = max(0, math.ceil((g-a-ph-jt-.22)/per)); k1 = math.floor((min(g, b)-a-ph)/per)
        for k in range(k0, k1+1):
            u = g-(a+ph+k*per)
            if u < jt:
                y = p[1]-v*u; y2 = min(p[1], y+pj*min(1, u*v/pj)); 
                if y2-y > .01: sc.add(cyl(tb, 1, 5), T(x, (y+y2)/2, z)@S(1, y2-y, 1), AIR, emit=True, cast=False)
            else: percik(sc, (x, h, z), (u-jt)/.22, 1.25 if kena else 1., 3, i+k*7)
    sc.own = o

def genangan(sc, p, r, k=1., seed=0):
    """Genangan di lantai, k 0..1 = melebar."""
    if k <= 0: return
    o = sc.own; sc.own = 'latar'; rn = random.Random(seed)
    for i in range(6):
        a = i*1.05+rn.random(); d = 0 if i == 0 else r*.55; q = r*(.8 if i == 0 else rn.uniform(.32, .52))*k; sc.add(cyl(1, 1, 28), T(p[0]+d*k*math.cos(a), p[1]+.004+.0006*i, p[2]+d*k*math.sin(a)*.8)@S(q, .006, q*.8), AIR2, cast=False, spec=1.2)
    sc.own = o

def hujan_luas(sc, g, a, b, x=(-6, 6), z=(-6, 3.4), y=6., n=420, deras=1., tokoh=(), lantai=0., v=8., miring=.0, seed=0):
    """Hujan satu lapangan. Tetes makin rapat dengan deras; berhenti di kepala dan bahu tokoh."""
    if g < a: return
    o = sc.own; sc.own = 'latar'; rn = random.Random(seed+99); kot = [(t, t._kotak()) for t in tokoh]; per = .85
    for i in range(int(n*deras)):
        X, Z, ph = rn.uniform(*x), rn.uniform(*z), rn.random()*per; dekat = [q for q in kot if abs(q[0].pos[0]-X) < .8 and abs(q[0].pos[2]-Z) < .8]; h, kena = _tinggi(X, Z, dekat, ()); h = max(h, lantai); jt = (y-h)/v; k0 = max(0, math.ceil((g-a-ph-jt-.22)/per)); k1 = math.floor((min(g, b)-a-ph)/per)
        for k in range(k0, k1+1):
            u = g-(a+ph+k*per)
            if u < jt: sc.add(cyl(.0075, .34, 5), T(X+miring*(jt-u)*v, min(y, y-v*u+.17), Z)@RZ(-math.atan(miring)), AIR, emit=True, cast=False)
            else: percik(sc, (X, h, Z), (u-jt)/.22, 1.7, 3, i+k)
    sc.own = o

def tetes(sc, g, c, k=1., n=7, seed=0):
    """Air menetes dari ujung baju, tangan dan rambut tokoh yang basah. Panggil setelah c.build(sc)."""
    if k <= 0: return
    _, pel, _, _, hd = c.frames(); rn = random.Random(seed+5); u = c.skala; ttk = [(pel@np.array([rn.uniform(-.5, .5)*c.tw, .0, c.td*.52, 1]))[:3] for _ in range(n-4)]+[c.tangan[s_]-np.array([0, .09*u, 0]) for s_ in (-1, 1)]+[(hd@np.array([s_*c.hw*.50, -.10, c.hd*.42, 1]))[:3] for s_ in (-1, 1)]
    for i, p in enumerate(ttk):
        per = 1.0+.5*rn.random(); q = (g+rn.random()*per) % per; dasar = c.pos[1]+.01; jt = math.sqrt(2*max(.01, p[1]-dasar)/9.8)
        if q < .30: sc.sprite((p[0], p[1]-.02, p[2]+.01), .016*q/.30*u/.8, '#d6f0ff', .95*k, 0.)
        elif q-.30 < jt: sc.sprite((p[0], p[1]-.02-4.9*(q-.30)**2, p[2]+.01), .016*u/.8, '#d6f0ff', .95*k, 0.)
        else: percik(sc, (p[0], dasar, p[2]), (q-.30-jt)/.2, .8, 3, i)

# ---------------------------------------------------------------- langit
def mendung(s, k):
    """Langit seluruh adegan menggelap, k 0..1. s = Scene."""
    m = lambda a, b: np.asarray(a, float)*(1-k)+np.asarray(b, float)*k
    s.sky = (m(s.sky[0], H('#4d5a70')), m(s.sky[1], H('#93a1b2')), s.sky[2]*(1-k)+.45*k, 0.); s.exposure *= 1-.12*k; s.fog = m(s.fog, H('#93a1b2')); s.sun_col = s.sun_col*(1-.50*k); s.sky_amb = m(s.sky_amb, [.54, .59, .67])
def petir(sc, t, p, h=9., seed=0, tebal=.10):
    """Kilat t detik sejak menyambar (0..0.45) dari langit ke p; layar ikut terang dua kali."""
    if not 0 <= t < .45: return
    f = max(0., 1-t/.10) if t < .13 else .75*max(0., 1-(t-.13)/.30); sc.exposure *= 1+1.1*f
    if t > .32: return
    rn = random.Random(seed); o = sc.own; sc.own = 'latar'
    def cabang(a, b, n, w, d):
        P_ = [a+(b-a)*i/n+np.array([rn.uniform(-d, d), 0, 0])*(0 < i < n) for i in range(n+1)]
        for q0, q1 in zip(P_, P_[1:]): M, L = bone(q0, q1, np.array([0, 0, 1.])); sc.add(rbox(w, 1, w*.6, .01), M@S(1, L*1.06, 1), '#fff7b8', emit=True, cast=False, extra=F_NOFOG)
        return P_
    p = np.asarray(p, float); U = cabang(p+np.array([1.2, h, 0]), p, 7, tebal, .55)
    for i in (2, 4): cabang(U[i], U[i]+np.array([rn.choice((-1, 1))*rn.uniform(.9, 1.6), -1.7, 0]), 3, tebal*.55, .25)
    sc.own = o

# ---------------------------------------------------------------- payung
def _panel(n=8, m=6):
    key = ('payung', n, m)
    if key not in Lib.cache:
        P_, N_, UV = [], [], []; w = 2*PI/n
        for j in range(m+1):
            f = j/m; R_ = math.sin(f*PI/2*.98); y = .42*(1-R_**2)
            for i in range(5):
                a = (i/4-.5)*w; cek = 1-.055*f*math.sin(PI*i/4)          # kain melengkung ke dalam di antara jari-jari
                P_.append((R_*cek*math.sin(a), y+.05*f*f*math.sin(PI*i/4), R_*cek*math.cos(a))); v = np.array([.84*R_*math.sin(a), 1, .84*R_*math.cos(a)]); N_.append(v/np.linalg.norm(v)); UV.append((i/4, f))
        I = np.arange((m+1)*5).reshape(m+1, 5); q = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); F_ = np.concatenate([q[:, [0, 1, 2]], q[:, [0, 2, 3]]])
        Lib.cache[key] = Lib.add(np.array(P_), np.array(N_), np.array(UV), F_, np.ones(len(F_), bool))
    return Lib.cache[key]
def payung(sc, M, r=.80, buka=1., c=('#e84d3d', '#fff6e6'), gagang=1.0):
    """Payung; M = titik genggaman, +y ke pucuk. buka 0 kuncup .. 1 terbuka. Kembalikan (x, y pinggir, z, r) untuk hujan()."""
    k = max(.13, buka); L = gagang; tg = 1+(1-buka)*.9; M = np.asarray(M, float)
    sc.add(cyl(.016, L+.12, 8), M@T(0, (L-.12)/2, 0), '#6b4a35'); sc.add(torus(.045, .016, 14, 6), M@T(.045, -.14, 0)@RX(PI/2), '#6b4a35')
    top = M@T(0, L-.42*r*tg, 0)
    for i in range(8): sc.add(_panel(), top@RY(i*PI/4)@S(r*k, r*tg, r*k), c[i % 2], spec=.15, cast=False)   # tidak melempar bayangan supaya wajah di bawahnya tetap terang
    sc.add(cyl(.012, .10, 8), M@T(0, L+.04, 0), '#6b4a35'); return (top[0, 3], top[1, 3], top[2, 3], r*k)
def pakai_payung(c, sc, buka=1., r=.82, x=.46, z=.34, **k):
    """Tokoh memegang payung di tangan kanan, tudungnya di atas kepala. Panggil setelah pose diatur; build di dalamnya."""
    u = c.skala; f = np.array([math.sin(c.yaw), 0, math.cos(c.yaw)]); e = np.array([f[2], 0, -f[0]]); atas = c.titik('atas')[1]; m = c.pos+(e*x*c.lebar+f*z*max(1, c.tebal))*u; m[1] = c.frames()[2][1, 3]+(c.th-.20)*u
    m = c.jaga(m, .05, .2); c.raih(kanan=m); c.build(sc); g_ = atas+.17+.42*r-m[1]; ax = np.array([c.pos[0], 0, c.pos[2]])-np.array([m[0], 0, m[2]]); mr = lerp(-.62, min(.20, np.linalg.norm(ax)*.45/g_), ss(buka, .05, .75))   # kuncup: condong keluar menjauhi kepala, lalu tegak sambil mengembang
    g_ += .26*r*(1-ss(buka, .35, .95));  n = ax/(np.linalg.norm(ax)+1e-9)
    y = np.array([n[0]*mr, 1, n[2]*mr]); y /= np.linalg.norm(y); xx = np.cross(y, f); xx /= np.linalg.norm(xx); M = np.eye(4); M[:3, 0] = xx; M[:3, 1] = y; M[:3, 2] = np.cross(xx, y); M[:3, 3] = m
    with c.memegang(sc): return payung(sc, M, r, buka, gagang=g_, **k)
