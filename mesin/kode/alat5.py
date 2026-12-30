"""Alat adegan A05: Shot, daftar adegan, kamera, dan isi kios. Waktu adegan dari indeks kata (python video.py kata)."""
import json, os, functools
import soundfile as sf
from pose5 import *
from benda5 import _A
from dunia5 import _dinding
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KATA = json.load(open(f'{R}/audio/kata.json')); AKHIR = json.load(open(f'{R}/cerita.json'))['akhir']
_v, _sr = sf.read(f'{R}/audio/narasi.wav'); _hop = int(_sr/100)
_env = np.sqrt(np.add.reduceat(_v**2, np.arange(0, len(_v), _hop))/_hop); _env = np.convolve(_env, np.ones(5)/5, 'same'); _env = np.clip(_env/np.quantile(_env[_env > .01], .85), 0, 1)
def K(i): return KATA[i][1]
def E(i): return KATA[i][2]
def suara(g): i = g*100; a = int(i); return float(_env[a]*(1-(i-a))+_env[a+1]*(i-a)) if 0 <= a < len(_env)-1 else 0.
class Shot:
    def __init__(s, dasar=None, *a, **k):
        s.sc = Scene(); s.sc.static_from(dasar(*a, **k)) if dasar else None; s.fov = 40; s.roll = 0.; s.over = []; s.fade = 1.; s.kilat = 0.
    def cam(s, e, q, fov=40, e2=None, q2=None, fov2=None, k=0., g=0., goyang=1., seed=0.):
        """Kamera bergerak dari (e, q, fov) ke (e2, q2, fov2) sejalan k 0..1, ditambah goyang halus."""
        e, q = np.array(e, float), np.array(q, float); k_ = k*k*(3-2*k)*.5+k*.5; e = e if e2 is None else e*(1-k_)+np.array(e2, float)*k_; q = q if q2 is None else q*(1-k_)+np.array(q2, float)*k_; fov = fov if fov2 is None else fov*(1-k_)+fov2*k_
        d = np.linalg.norm(q-e)*.0040*goyang; s.eye = e+np.array([math.sin(g*1.1+seed), math.sin(g*1.43+seed*2+1), 0])*d*.6; s.tgt = q+np.array([math.sin(g*.9+seed+2), math.sin(g*1.27+seed), 0])*d; s.fov = fov; return s
    def fokus(s, p, rentang=2.6, mx=9): s.sc.dof = (float(np.linalg.norm(np.asarray(p, float)-s.eye))+.55, rentang, mx*1.); return s
_c = {}
def tk(f, *a, res=512, **k):
    q = (f.__name__, a, tuple(sorted(k.items()))); _c.setdefault(q, f(*a, **k)); c = _c[q]; c.reset(); c.res = res; c.tali_sisi = 1; return c
def ptk(): c = tk(pengetik); c.pos = V3(DUDUK_K[0], 0, DUDUK_K[1]); return c
def di(c, x, z, yaw=0., y=0.): c.pos = V3(x, y, z); c.yaw = yaw; return c
def ngomong(c, g, i, j):
    if K(i)-.03 <= g <= E(j)+.05: c.face(mouth='bicara', mo=clamp(suara(g)*1.05-.05))
    return c
def mix(p, q, k): return np.asarray(p, float)*(1-k)+np.asarray(q, float)*k
def key(sc, x, y, z): sc.sun_dir = np.array([x, y, z], float)
DAFTAR = []
def ad(i, dt=-.10, akhir=False):
    """Adegan mulai dt detik dari awal kata ke-i (akhir=True: dari akhir kata itu). fn(t, g, d): waktu lokal, waktu global, lama adegan."""
    def f(fn): DAFTAR.append(((E(i) if akhir else K(i))+dt, fn)); return fn
    return f
def urutan():
    L = sorted(DAFTAR, key=lambda x: x[0]); f = [0]+[round(t*30) for t, _ in L[1:]]+[round(AKHIR*30)]; U = []
    for n, (_, fn) in enumerate(L):
        d = (f[n+1]-f[n])/30; w = (lambda fn, d: lambda t, g: fn(t, g, d))(fn, d); w.__name__ = fn.__name__; U.append(dict(no=n+1, fn=w, f0=f[n], f1=f[n+1]))
    return U

# ------------------------------------------------------------ kios
MA, MB, ML = V3(-.2, 1.24, -2.80), V3(-.2, .93, -1.32), V3(-.2, 1.18, -1.32)        # mata juru ketik, Bimo duduk, Laras duduk
TENGAH = V3(.36, MEJA5_Y, -1.98)
CAM = dict(sisi=((9.6, 1.35, -2.1), (0, .98, -2.1), 27), A=((1.05, 1.50, -.18), (-.17, 1.06, -2.9), 42), A2=((-1.45, 1.40, -.35), (-.22, 1.08, -2.9), 44), B=((1.20, 1.36, -3.95), (-.18, .86, -1.2), 35), B2=((-1.55, 1.20, -3.85), (-.2, .86, -1.2), 37), L=((1.20, 1.50, -3.95), (-.18, 1.05, -1.2), 42), L2=((-1.55, 1.42, -3.85), (-.2, 1.05, -1.2), 43),
           meja=((.40, 1.62, -2.72), (.36, .60, -1.96), 30), P=((.52, 1.68, -4.10), (1.26, 1.12, -1.3), 41), tiga=((1.55, 2.05, -4.05), (.25, .72, -1.35), 50))
def luar(s, g, naik=True):
    """Motor di luar jendela; Bapak menunggu di atasnya sejak awal hari Jumat."""
    if naik: c = duduk_motor(tk(bapak5, res=256), s.sc, -.9, 1.45, 0.).napas(g*.8, 3); c.raih(kanan=c.pos+V3(.16, .93, .24), kiri=c.pos+V3(-.16, .93, .24)); c.build(s.sc); tongkat(s.sc, T(-1.80, 0, .42)@RX(-.38))
    else: motor(s.sc, T(-.9, 0, 1.45))
def benda_meja(s, nama, g=0.):
    x, y, z = TENGAH; sc = s.sc; datar = lambda dx, dz, ry=0.: T(x+dx, y+.014, z+dz)@RY(PI+ry)@RX(-PI/2)
    for n in nama.split():
        if n == 'uang': uang(sc, T(x+.10, y, z+.16)@RY(.15))
        if n == 'daftar': kertas(sc, datar(-.12, -.08, .06), t_daftar(), .32, .43, kusut=.008)
        if n == 'form': kertas(sc, datar(.02, -.02, -.05), t_formulir(), .32, .43, kusut=.012)
        if n == 'surat': kertas(sc, datar(.05, 0, .05), t_surat(basah=.9), .30, .41)
        if n == 'surat0': kertas(sc, datar(.05, 0, .05), t_surat(10, False), .30, .41)
        if n == 'amplop': amplop(sc, T(x+.02, y+.012, z)@RY(PI+.1)@RX(-PI/2))
        if n == 'tisu': tisu(sc, T(x+.20, y, z+.10))
        if n == 'nasi': nasi_bungkus(sc, T(x+.0, y, z-.05)@RY(PI))
def kios(hari='jumat', tanpa='', jauh=True): s = Shot(dunia, hari, tanpa, jauh); s.sc.sh_cen = V3(.2, .8, -1.8); s.sc.sh_ext = 5.; return s
def juru(s, g, lihat=None, k=1., ng=None, ketik=0., kertas_=None, naik=.16, henti=.035, geser=0., laju=6.5, **muka):
    """Juru ketik di meja. ketik 1 = mengetik."""
    a = ptk().napas(g); a.face(mouth='datar'); a.face(**muka)
    if lihat is not None: a.hadap(lihat, k)
    if ng: ngomong(a, g, *ng)
    mengetik(a, s.sc, g, ketik, kertas_ if kertas_ is not None else t_surat(0, False), naik, None if ketik else geser, laju, None if ketik else henti); return a
def tamu(s, g, f=bimo, arg=(), lihat=MA, k=1., ng=None, ayun=0., build=True, tangan=True, ph=1., **muka):
    c = duduk_tamu(tk(f, *arg), s.sc, g*ayun).napas(g, ph); c.face(mouth='datar'); c.face(**muka)
    if lihat is not None: c.hadap(lihat, k)
    if ng: ngomong(c, g, *ng)
    if tangan: y = MEJA5_Y+.075; c.raih(kanan=(DUDUK_T[0]-.16, y, -1.80), kiri=(DUDUK_T[0]+.16, y, -1.80), maks=1.9)
    if build: c.build(s.sc)
    return c
def bapak_duduk(s, g, lihat=None, ng=None, build=True, k=1., **muka):
    x, z = .92, -1.12; kursi_p(s.sc, x, z, PI-.12, '#4d8fe0'); c = di(tk(bapak5), x, z, PI-.12).napas(g, 2.); c.duduk_di(KP_T, KP_D); c.face(mouth='datar'); c.face(**muka)
    if lihat is not None: c.hadap(lihat, k)
    if ng: ngomong(c, g, *ng)
    if build: c.raih(kanan=(.62, .68, -1.84), kiri=(1.06, .50, -1.50), maks=1.8); c.build(s.sc)
    return c
def bidik(s, nama, k=0., g=0., z=(1., 1.), geser=(0, 0, 0), geser2=None, fokus=None):
    """Kamera siap pakai dengan zum pelan z = (awal, akhir)."""
    e, q, f = CAM[nama]; o = np.array(geser, float); o2 = o if geser2 is None else np.array(geser2, float); s.cam(np.array(e), np.array(q)+o, f/z[0], np.array(e), np.array(q)+o2, f/z[1], k, g)
    if fokus is not None: s.fokus(fokus)
    return s

# ------------------------------------------------------------ orang lain
def pelanggan(i): return Bulat('P', id=f'p{i}', **[dict(kulit='#f1cfa8', rambut='#5a3a2a', gaya='pendek', baju='#e8a23c', celana='#4a5568', sepatu='#3a3338', dada=('kerah', None), tinggi=1.04), dict(kulit='#fbe0c4', hijab='#7fb7c9', baju='#7f93d6', celana='#7f93d6', rok=True, lengan='panjang', bulu=True, sepatu='#6b5a7a', tinggi=1.04), dict(kulit='#e6bd92', rambut='#8d8890', gaya='belah', baju='#8a5a9a', celana='#4b4238', kumis='#8d8890', kacamata='#3a2a2a', kc_r=.108)][i])
def laras_sma(): return laras('lama', warna='#ffffff', celana='#8d95a5', rok=True, dada=('kerah', '#8d95a5'), kc_miring=0.)
def laras_basah(): return laras('rumah', gaya='panjang', kacamata=None)
def seragam(sc, M): A = _A(sc, M); A(rbox(.34, .05, .26, .02, 2), T(0, .025, 0), '#ffffff'); A(rbox(.34, .04, .24, .018, 2), T(0, .068, 0), '#c8413b'); A(rbox(.12, .012, .06, .005), T(0, .094, .03), '#ffd24a')
def ikon_ikuti(g): pass
@functools.lru_cache(None)
def rehab():
    S_ = Set(); s = S_.sc; S_.flo(0, 0, 0, 9, 9, 'ubinkantor', .4); _dinding(S_, 0, 2.4, -2.2, 9, 4.8, .2, '#dff0ea'); S_.box(0, .45, -2.08, 9, .9, .05, '#8fc7c0', .015, cast=False); jendela(S_, -1.5, 1.9, -2.07, 1.2, 1.2); S_.sign(1.4, 2.0, -2.07, 1.5, .5, 'REHABILITASI', '#4d9a90', px=512)
    for z in (-.55, .55): s.add(cyl(.03, 4.4, 12), T(0, .74, z)@RZ(PI/2), '#c9d3de', spec=.6); [s.add(cyl(.03, .74, 12), T(x, .37, z), '#8d9db0', spec=.5) for x in (-2.1, 0, 2.1)]
    s.fog_den = 0; s.sh_ext = 5; s.sun_dir = np.array([.4, .9, .6]); s.sky_amb = np.array([.58, .62, .66]); s.sun_col = np.array([1., .95, .88])*1.4; return s
@functools.lru_cache(None)
def proyek():
    S_ = Set(); s = S_.sc; S_.flo(0, 0, 0, 40, 40, 'tanah', .3); S_.wall(0, 1.6, -3.0, 9, 3.2, .3, '#ffffff', 'bata', .5)
    for x in (-1.6, 1.6): [s.add(cyl(.035, 3.6, 10), T(x, 1.8, z), '#8d9db0') for z in (-2.4, -1.4)]
    for y in (1.3, 2.6): S_.box(0, y, -1.9, 3.5, .06, 1.1, '#b9814f', .02)
    for i in range(5): S_.box(2.6+.02*i, .06+.12*i, -1.3, .8, .11, .5, '#c98f5a', .02)
    s.sun_dir = np.array([-.6, .6, .6]); s.sun_col = np.array([1., .82, .60])*1.5; s.sky = (H('#8fa9c4'), H('#f6d9b0'), .4, 0); s.fog = H('#f6d9b0'); s.sh_ext = 5; return s
def helm(sc, M): A = _A(sc, M); A(lathe([(.21, 0), (.205, .07), (.16, .15), (.08, .19), (0, .20)], 28), np.eye(4), '#ffc531', spec=.5); A(lathe([(.25, 0), (.25, .012), (.20, .02)], 28), np.eye(4), '#ffc531', spec=.5); A(rbox(.05, .02, .36, .01), T(0, .195, 0), '#ffe08a')
def keranjang(sc, x, z): sc.add(lathe([(0, 0), (.13, 0), (.17, .32), (.155, .32), (.12, .02), (0, .02)], 28), T(x, 0, z), '#7fb8a4')
def bola_kertas(sc, p, s=1.): sc.add(lembar(.17, .17, 0, .06, 5), T(*p)@S(s), '#fffdf6'); sc.add(ball(9), T(*p)@S(.075*s, .068*s, .072*s), '#fffdf6', spec=0)

def pov(s, g, ketik=0., baris=0, naik=.2, laju=7., tangan=None, mesin=(-.2, -2.24), kertas_=None):
    """Sudut pandang juru ketik: hanya kedua lengannya yang terlihat. tangan = (kanan, kiri) titik dunia bila tidak mengetik."""
    a = ptk().napas(g); i0 = len(s.sc.mesh)
    if tangan is None: mengetik(a, s.sc, g, ketik, t_surat(baris, False) if kertas_ is None else kertas_, naik, .15*math.sin(g*.6) if ketik else 0., laju, None if ketik else .03+.02*math.sin(g*4))
    else:
        a.duduk_di(KT_T, KT_D); a.lean += .10; a.raih(kanan=tangan[0], kiri=tangan[1], maks=2.2); a.build(s.sc)
        if mesin: mesin_tik(s.sc, T(mesin[0], MEJA5_Y, mesin[1])@RY(PI), kertas_=t_surat(0, False))
    hapus(s, 'pengetik', i0)
def hapus(s, siapa, i0=0, bag=('kepala', 'rambut', 'badan', 'kaki')):
    if os.environ.get('PERIKSA'): return
    b = [i for i in range(i0, len(s.sc.mesh)) if s.sc.owner[i] == siapa and s.sc.part[i] in bag]
    for k in ('mesh', 'M', 'col', 'tex', 'tmode', 'tscale', 'flag', 'spec', 'owner', 'part'):
        v = getattr(s.sc, k)
        for i in reversed(b): del v[i]
