"""Lokasi: jalan kota, kelas, warung bakso, balai kota, penjara. Semua tekstur dan papan digambar sendiri."""
from tokoh import *
import random, functools
PI = math.pi

# ---------------------------------------------------------------- tekstur berulang
def _noise(n, k, seed):
    r = np.random.default_rng(seed); out = np.zeros((n, n)); amp = 1
    for o in range(4):
        m = k*2**o; g = r.random((m, m)); g = np.pad(g, ((0, 1), (0, 1)), 'wrap'); x = np.arange(n)*m/n; i = x.astype(int); f = x-i; f = f*f*(3-2*f)
        a = g[i][:, i]*(1-f)[None]+g[i][:, i+1]*f[None]; b = g[i+1][:, i]*(1-f)[None]+g[i+1][:, i+1]*f[None]; out += amp*(a*(1-f)[:, None]+b*f[:, None]); amp *= .5
    return (out-out.min())/(out.max()-out.min())
def tile_tex(name):
    if name in Tex.byname: return Tex.byname[name]
    n = 512; r = np.random.default_rng(1); nz = _noise(n, 4, 2)[..., None]; fine = _noise(n, 32, 3)[..., None]; y, x = np.mgrid[0:n, 0:n]
    def base(c, a=.1, b=.06): return H(c)*(1-a/2+a*nz)*(1-b/2+b*fine)
    if name == 'rumput': im = base('#7cc04f', .25, .25)
    elif name == 'aspal': im = base('#80848e', .10, .14)
    elif name == 'tanah': im = base('#d8b98a', .18, .12)
    elif name in ('ubin', 'ubinkelas', 'ubinkantor', 'ubinsel'):
        c1, c2, gr, m = dict(ubin=('#e9d3b4', '#dfc39d', '#c4a67e', 4), ubinkelas=('#f3e6cf', '#ecdcbf', '#d6c19c', 4), ubinkantor=('#f0e7dc', '#c9715a', '#b89c84', 4), ubinsel=('#a9b0ba', '#a0a7b2', '#858d99', 4))[name]
        q = n//m; ch = ((x//q+y//q) % 2)[..., None]; im = np.where(ch, base(c1, .06), base(c2, .06)); e = np.minimum(np.minimum(x % q, q-1-x % q), np.minimum(y % q, q-1-y % q)); im = np.where((e < 3)[..., None], H(gr), im)
    elif name == 'paving':
        q = n//8; row = y//q; xx = (x+(row % 2)*q) % n; e = np.minimum(np.minimum(xx % (2*q), 2*q-1-xx % (2*q)), np.minimum(y % q, q-1-y % q)); v = r.uniform(.90, 1.05, (8, 4))[row, xx//(2*q)][..., None]
        im = np.where((e < 3)[..., None], H('#b0a08c'), base('#dccdb6', .08)*v)
    elif name == 'papan':
        q = n//8; row = y//q; v = r.uniform(.86, 1.06, 8)[row][..., None]; g = (.94+.06*np.sin(y*1.3+6*np.sin(x*2*PI/n*2+row*2)))[..., None]; e = np.minimum(y % q, q-1-y % q); im = np.where((e < 2)[..., None], H('#7d5232'), base('#b9814f', .10)*v*g)
    elif name == 'bata':
        q = n//10; q = 51; row = y//q; xx = (x+(row % 2)*q) % n; e = np.minimum(np.minimum(xx % (2*q), 2*q-1-xx % (2*q)), np.minimum(y % q, q-1-y % q)); v = r.uniform(.85, 1.08, (12, 7))[row, xx//(2*q)][..., None]; im = np.where((e < 3)[..., None], H('#e4d3c2'), base('#c9674a', .10)*v)
    elif name == 'tembok': im = base('#ffffff', .05, .04)
    elif name == 'semen': im = base('#b9c0ca', .14, .08)
    elif name == 'tenda': im = np.where(((x//(n//4)) % 2)[..., None], base('#ffffff', .03), base('#e84d3d', .03))
    elif name == 'tenda2': im = np.where(((x//(n//4)) % 2)[..., None], base('#ffffff', .03), base('#2f8fd8', .03))
    return Tex.add(np.concatenate([np.clip(im, 0, 1), np.ones((n, n, 1))], 2), name)

def tint(c): return H(c)

class Set:
    """Pembungkus untuk menaruh benda diam."""
    def __init__(s): s.sc = Scene(); s.sc.own = 'latar'
    def box(s, x, y, z, w, h, d, c, b=.03, tex=-1, ry=0., mode=1, ts=1., k=1, **q): s.sc.add(rbox(w, h, d, b, k), T(x, y, z)@RY(ry), c, tex=tex, tmode=mode, tscale=ts, **q)
    def flo(s, x, y, z, w, d, tex, ts=.5, c='#ffffff'): s.sc.add(plane(w, d), T(x, y, z), c, tex=tile_tex(tex), tmode=2, tscale=ts, cast=False, spec=0)
    def wall(s, x, y, z, w, h, d, c, tex='tembok', ts=.4):
        t = tile_tex(tex); s.sc.add(rbox(w, h, d, .02), T(x, y, z), c, spec=.0)
        if tex != 'tembok':
            s.sc.tex[-1] = t; s.sc.tmode[-1] = 2; s.sc.tscale[-1] = ts
    def sign(s, x, y, z, w, h, txt, bg, fg='#ffffff', ry=0., d=.06, border=None, px=512, **q):
        t = text_tex(txt, px, max(32, int(px*h/w)), bg, fg, border=border, radius=int(px*.03)); s.sc.add(rbox(w, h, d, .02), T(x, y, z)@RY(ry), bg, tex=t, **q)


def pohon(S_, x, z, s=1., seed=0):
    r = random.Random(seed); sc = S_.sc; sc.add(cyl(.16*s, 1.7*s, 12, .11*s), T(x, .85*s, z), '#9a6a42'); g = r.choice(['#5fb04a', '#6fbf55', '#4fa552', '#86c24d'])
    for dx, dy, dz, q in ((0, 2.3, 0, .95), (-.6, 2.0, .15, .62), (.6, 2.05, -.1, .66), (.1, 2.95, -.05, .62), (.1, 1.95, .55, .55)): sc.add(ball(18), T(x+dx*s, dy*s, z+dz*s)@S(q*s, q*.86*s, q*s), H(g)*r.uniform(.94, 1.06), spec=.02)
def lampu(S_, x, z):
    sc = S_.sc; sc.add(cyl(.05, 3.2, 10), T(x, 1.6, z), '#3d4756'); sc.add(rbox(.5, .06, .06, .02), T(x+.2, 3.2, z), '#3d4756'); sc.add(ball(12), T(x+.42, 3.08, z)@S(.13), '#fff3c4', emit=True)
def pot(S_, x, z, s=1.):
    sc = S_.sc; sc.add(cyl(.2*s, .34*s, 16, .26*s), T(x, .17*s, z), '#c96a48')
    for i in range(5): sc.add(ball(10), T(x+.14*s*math.sin(i*1.26), .52*s, z+.14*s*math.cos(i*1.26))@S(.17*s, .22*s, .17*s), '#5fae52', spec=.02)
    sc.add(ball(10), T(x, .68*s, z)@S(.18*s), '#6fbf5a', spec=.02)

def jendela(S_, x, y, z, w, h, ry=0., rangka='#ffffff', kaca='#9fd4f2'):
    def fn(g, W, Hh):
        c = [int(v*255) for v in H(kaca)]
        for i in range(Hh): k = i/Hh; g.line([(0, i), (W, i)], fill=tuple(int(lerp(a, 255, .35*(1-k))) for a in c)+(255,))
        g.polygon([(W*.1, Hh), (W*.45, 0), (W*.62, 0), (W*.27, Hh)], fill=(255, 255, 255, 90)); g.rectangle([W*.48, 0, W*.52, Hh], fill=tuple(int(v*255) for v in H(rangka))+(255,)); g.rectangle([0, Hh*.47, W, Hh*.52], fill=tuple(int(v*255) for v in H(rangka))+(255,))
    M = T(x, y, z)@RY(ry); S_.sc.add(rbox(w+.14, h+.14, .10, .03), M, rangka); S_.sc.add(card(w, h), M@T(0, 0, .055), kaca, tex=paint(('jdl', kaca, rangka), 128, 128, fn), spec=.4)

def ruko(S_, x, z, w, h, c, nama, bg, ry=0., seed=0, tenda='tenda', d=3.):
    """Rumah toko: M menghadap +z lokal."""
    sc = S_.sc; M = T(x, 0, z)@RY(ry); r = random.Random(seed); A = lambda m, L, c_, **q: sc.add(m, M@L, c_, **q)
    A(rbox(w, h, d, .05), T(0, h/2, -d/2), c, spec=0); A(rbox(w+.16, .22, d+.2, .05), T(0, h, -d/2), H(c)*.82, spec=0)
    A(rbox(w*.86, 1.75, .08, .03), T(0, .92, .02), H(c)*.62)
    A(card(w*.80, 1.55), T(0, .90, .075), '#7fb6d6', tex=paint(('toko', seed % 5), 256, 192, lambda g, W, Hh: _etalase(g, W, Hh, seed % 5)), spec=.4)
    A(rbox(w*.98, .07, .95, .03), T(0, 2.15, .42)@RX(.32), '#ffffff', tex=tile_tex(tenda), tmode=2, tscale=.55)
    t = text_tex(nama, 512, 128, bg, '#ffffff', radius=18, border='#ffffff'); A(rbox(w*.88, w*.22, .10, .03), T(0, 2.45+w*.11, .06), bg, tex=t)
    n = max(1, int(w/1.1)); y = 2.45+w*.22+.65
    while y+.5 < h:
        for i in range(n):
            q = (i-(n-1)/2)*w/n; A(rbox(.72, .92, .08, .03), T(q, y, .01), '#ffffff'); A(card(.6, .8), T(q, y, .055), '#9fd4f2', tex=paint(('jdl', '#9fd4f2', '#ffffff'), 128, 128, lambda g, W, Hh: None), spec=.4)
        y += 1.45

def _etalase(g, W, Hh, k):
    g.rectangle([0, 0, W, Hh], fill=(122, 178, 208, 255)); r = random.Random(k)
    for row in range(3):
        y = Hh*(.30+.3*row); g.rectangle([0, y, W, y+Hh*.03], fill=(250, 240, 220, 255)); x = W*.03
        while x < W*.92:
            w = W*r.uniform(.05, .10); h = Hh*r.uniform(.10, .22); c = tuple(int(v*255) for v in H(r.choice(['#f2c94c', '#e8604f', '#46b17b', '#ffffff', '#9a6bd6', '#f29b38', '#4d8fe0'])))+(255,); g.rounded_rectangle([x, y-h, x+w, y], int(w*.2), fill=c); x += w+W*.02
    g.polygon([(W*.08, Hh), (W*.36, 0), (W*.48, 0), (W*.20, Hh)], fill=(255, 255, 255, 60)); g.rectangle([W*.49, 0, W*.51, Hh], fill=(240, 240, 240, 255))


@functools.lru_cache(None)
def kelas(tulis='absen'):
    S_ = Set(); s = S_.sc; S_.flo(0, 0, 0, 12, 14, 'ubinkelas', .36)
    S_.wall(0, 1.9, -5.0, 12, 3.8, .2, '#ffeec2'); S_.box(0, .45, -4.88, 12, .9, .06, '#7cc7b8', .02)
    S_.wall(0, 3.0, 6.2, 12, 6.0, .2, '#ffeec2')
    for sd in (-1, 1):
        S_.wall(sd*4.6, 3.0, .5, .2, 6.0, 11.4, '#ffe6ad'); S_.box(sd*4.47, .45, .5, .06, .9, 11.4, '#7cc7b8', .02)
        for i in range(4): jendela(S_, sd*4.47, 2.05, -3.2+i*2.3, 1.4, 1.3, ry=-sd*PI/2)
    for x, y, w_, h_, tx, bg in ((-2.9, 2.2, 1.5, 1.0, 'JUJUR\nPANGKAL\nKERING', '#f29b38'), (0, 2.45, 2.6, .8, 'KELAS 3 B', '#d8483c'), (2.9, 2.2, 1.5, 1.0, 'PIKET:\nPEL\nLANTAI', '#4d8fe0')): S_.sign(x, y, 6.06, w_, h_, tx, bg, ry=PI, border='#ffffff')
    # papan tulis (dinding depan, z=-5)
    def fn(g, W, Hh):
        from PIL import ImageFont
        F = lambda z: ImageFont.truetype(HURUF+'Inter-Bold.otf', z); g.rectangle([0, 0, W, Hh], fill=(44, 104, 82, 255)); c = (240, 248, 240, 255)
        if tulis == 'absen':
            g.text((W*.5, Hh*.11), 'PR HARI INI', font=F(int(Hh*.11)), fill=(255, 226, 120, 255), anchor='mm')
            g.text((W*.5, Hh*.42), 'Halaman 1 sampai 20', font=F(int(Hh*.13)), fill=c, anchor='mm'); g.text((W*.5, Hh*.66), 'Dikumpulkan: KEMARIN', font=F(int(Hh*.13)), fill=(255, 150, 130, 255), anchor='mm')
        else:
            pass
    S_.box(0, 2.0, -4.86, 4.7, 1.95, .08, '#a8713f', .03); s.add(card(4.5, 1.75), T(0, 2.0, -4.81), '#2c6852', tex=paint(('papan', tulis), 1024, 400, fn), spec=.02); S_.box(0, 1.02, -4.76, 4.4, .06, .18, '#a8713f', .02)
    S_.sign(-3.4, 2.4, -4.87, 1.0, 1.3, 'JAS\nHUJAN\nDI\nSINI', '#f29b38', px=256); S_.sign(3.4, 2.4, -4.87, 1.0, 1.3, 'AWAS\nLANTAI\nLICIN', '#4d8fe0', px=256)
    S_.box(0, 3.35, -4.87, .7, .7, .07, '#ffffff', .33, k=2); s.add(rbox(.04, .24, .02, .01), T(0, 3.45, -4.82), '#1c1a22'); s.add(rbox(.18, .04, .02, .01), T(.07, 3.35, -4.82), '#1c1a22')
    S_.box(-3.2, .42, -3.9, 1.5, .08, .75, '#b9814f', .03); [S_.box(-3.2+a*.66, .20, -3.9+b*.3, .07, .4, .07, '#8a5a34', .02) for a in (-1, 1) for b in (-1, 1)]; S_.box(-3.5, .52, -3.9, .4, .12, .3, '#e8604f', .02); S_.box(-3.0, .50, -3.95, .4, .08, .3, '#4d8fe0', .02)
    s.sky = (H('#8cc8f0'), H('#e6f4fd'), 0, 0); s.fog_den = 0; s.sun_dir = np.array([.35, .9, .55]); s.sun_col = np.array([1., .93, .80])*1.55; s.sky_amb = np.array([.58, .61, .66]); s.gnd_amb = np.array([.46, .41, .35]); s.sh_ext = 8.5; s.sh_cen = np.array([0, .6, 0]); return s

def lepas_bayang(sc):
    """Dinding dan langit-langit tidak melempar bayangan (cahaya studio)."""
    return sc

def meja(sc, x, z, buku=None, geser=0.):
    """Meja kelas: permukaan .55, bagian bawah laci .42 supaya paha muat."""
    sc.own = 'latar'; sc.add(rbox(.78, .06, .46, .025), T(x, .52, z), '#d99c5f'); sc.add(rbox(.66, .07, .36, .02), T(x, .455, z), '#b9814f')
    for a in (-1, 1): sc.add(rbox(.05, .48, .34, .02), T(x+a*.34, .25, z), '#6c7788')
    if buku: sc.add(rbox(.22, .03, .17, .01), T(x-.12, .565, z+.02)@RY(.2), buku)
KURSI_T, KURSI_D = .25, .20        # tinggi dudukan dan jarak tengah ke tepi depan; untuk duduk_di
def kursi(sc, x, z, c='#e8604f'):
    """Kursi kelas menghadap z negatif (papan tulis), sandaran di belakang punggung."""
    o = sc.own; sc.own = 'kursi'; sc.add(rbox(.44, .05, .40, .022), T(x, KURSI_T-.025, z), c); sc.add(rbox(.44, .34, .05, .022), T(x, KURSI_T+.20, z+.20), c)
    for a in (-1, 1):
        for b in (-1, 1): sc.add(rbox(.04, KURSI_T-.03, .04, .012), T(x+a*.18, (KURSI_T-.03)/2, z+b*.16), '#6c7788')
    sc.own = o
KURSI_PIDRO = (0., .40)            # di tengah kelas; semua anak menghadap papan di z negatif
KURSI_ANAK = [((c-2)*1.12, -1.80+r*1.10) for r in range(6) for c in range(5) if not (r == 2 and c == 2)]+[(0., 4.80)]


@functools.lru_cache(None)
def warung():
    S_ = Set(); s = S_.sc; S_.flo(0, 0, 0, 60, 60, 'tanah', .25); S_.flo(0, .012, -1.5, 12, 14, 'ubin', .40)
    S_.wall(0, 1.95, -8.6, 14, 3.9, .25, '#ffffff', 'bata', .45); S_.sign(0, 2.50, -8.44, 6.4, 1.0, 'WARUNG BAKSO', '#f2b233', '#7a2418', px=1024, border='#ffffff')
    for sd in (-1, 1): S_.wall(sd*6.6, 1.0, -3, .25, 2.0, 11, '#ffffff', 'bata', .45); [pohon(S_, sd*9.5, -7+i*5, 1.2, i*7+sd) for i in range(3)]
    for x in (-5.9, 5.9):
        for z in (-8, -2.8): s.add(cyl(.07, 4.1, 10), T(x, 2.05, z), '#e4e9ee')
    s.add(rbox(12.6, .10, 6.4, .04), T(0, 4.20, -5.6)@RX(-.05), '#ffffff', tex=tile_tex('tenda'), tmode=2, tscale=.35, cast=False)
    for i in range(18):
        x = -5.9+i*.694; s.add(rbox(.66, .34, .05, .02), T(x, 3.90, -2.38), '#e84d3d' if i % 2 else '#ffffff', cast=False)
    for i in range(13): s.add(ball(10), T(-5.4+i*.9, 3.60-.16*math.sin(i*PI/3)**2, -2.3)@S(.075), ['#ffd24a', '#ff8f6b', '#8fe0a0'][i % 3], emit=True)
    for x, z, h, c in ((-13, -20, 7, '#f7a58c'), (-5, -22, 9, '#b9c8f5'), (4, -21, 6.5, '#ffd98a'), (12, -21, 8, '#a8dcc0')): S_.box(x, h/2, z, 6, h, 4, c, .08, spec=0)
    s.sh_ext = 10; s.sh_cen = np.array([0, .8, -2.5]); s.sky_amb = np.array([.54, .58, .66]); return s

def gerobak(sc, x, z, ry=0., tutup=0.):
    sc.own = 'latar'; M = T(x, 0, z)@RY(ry); A = lambda m, L, c, **q: sc.add(m, M@L, c, **q)
    A(rbox(1.7, .62, .72, .05), T(0, .62, 0), '#2f8fd8', tex=text_tex('BAKSO ENAK', 512, 187, None, '#ffffff'))
    A(rbox(1.84, .07, .84, .03), T(0, .96, 0), '#f3ead6'); [A(rbox(.06, 1.15, .06, .02), T(a*.84, 1.52, b*.34), '#f3ead6') for a in (-1, 1) for b in (-1, 1)]
    A(rbox(2.05, .09, 1.12, .04), T(0, 2.13, 0), '#ffffff', tex=tile_tex('tenda'), tmode=2, tscale=.7)
    for a in (-1, 1): A(cyl(.30, .09, 20), T(a*.55, .30, .40)@RX(PI/2), '#2b2b33'); A(cyl(.17, .11, 16), T(a*.55, .30, .40)@RX(PI/2), '#c9d3de')
    A(cyl(.27, .34, 22, .29), T(-.42, 1.16, 0), '#c9d3de', spec=.6); A(cyl(.25, .02, 22), T(-.42, 1.335, 0), '#e8c58a')
    for i in range(5): A(ball(12), T(-.42+.13*math.sin(i*1.26), 1.36, .13*math.cos(i*1.26))@S(.055), '#b98a66')
    A(cyl(.03, .20, 8), T(.62, 1.10, .1), '#d8483c'); A(cyl(.03, .20, 8), T(.72, 1.10, .1), '#2b2b33')
    if tutup > 0:   # terpal menutupi dagangan, lalu papan TUTUP menggantung
        k = min(1., tutup); A(rbox(1.80, 1.02*k, .80, .04), T(0, 2.06-.51*k, 0), '#7fa8c9'); A(rbox(1.0, .40, .05, .02), T(0, 1.55, .47), '#d8483c', tex=text_tex('TUTUP', 512, 205, '#d8483c', '#ffffff', border='#ffffff', radius=26)) if tutup >= 1 else None

MANGKUK_R, MANGKUK_H = .24, .27     # jari-jari dan tinggi sampai puncak bakso, untuk pegang_dua/pegang_satu/jaga (kalikan dengan s)
def mangkuk(sc, M, isi=1, s=1., n=1):
    """Mangkuk bakso dengan n butir."""
    q = M@S(s); sc.add(lathe([(0, 0), (.11, 0), (.11, .03), (.13, .045), (.215, .13), (.235, .20), (.215, .20), (.20, .165), (0, .16)], 28), q, '#ffffff', spec=.4)
    sc.add(lathe([(.196, .125), (.2205, .155)], 28), q@S(1.012), '#e84d3d'); sc.add(cyl(.20, .012, 24), q@T(0, .165, 0), '#dba65a', spec=.5)
    if isi:
        r = random.Random(2)
        for i in range(n): a = i*2.4; R = 0 if n == 1 else .10; sc.add(ball(20), q@T(R*math.sin(a), .19, R*math.cos(a))@S(.078), '#a87450', spec=.35)
        for i in range(9): a = r.uniform(0, 6.3); R = r.uniform(.10, .17); sc.add(rbox(.022, .006, .022, .003), q@T(R*math.sin(a), .174, R*math.cos(a))@RY(a), '#5fae3e', cast=False)

BANGKU_T, BANGKU_D = .215, .19     # bangku bakso
def bangku(sc, x, z, c='#4d8fe0', t=BANGKU_T):
    o = sc.own; sc.own = 'kursi'; sc.add(cyl(.19, .06, 16), T(x, t-.03, z), c); sc.add(cyl(.15, t-.05, 14, .17), T(x, (t-.05)/2, z), H(c)*.85); sc.own = o
def bangku_panjang(sc, x, z):
    """Bangku taman menghadap z positif: dudukan .47, tepi depan .26 dari tengah, sandaran di belakang."""
    o = sc.own; sc.own = 'kursi'; sc.add(rbox(1.9, .10, .52, .04), T(x, .42, z), '#b9814f'); [sc.add(rbox(.10, .40, .44, .03), T(x+a*.75, .2, z), '#5d6878') for a in (-1, 1)]; sc.add(rbox(1.9, .30, .07, .03), T(x, .78, z-.25), '#b9814f'); sc.own = o
def meja_panjang(sc, x, z, L=4.1, w=.62):
    sc.add(rbox(L, .07, w, .03), T(x, .62, z), '#f3d9a8'); sc.add(rbox(L*.9, .10, w*.7, .03), T(x, .54, z), '#b9814f')
    for a in (-1, 1): sc.add(rbox(.08, .52, w*.7, .03), T(x+a*(L/2-.10), .27, z), '#8a5a34')
MEJA_BAKSO = [(sx*2.36, -1.5-i*2.35) for i in range(3) for sx in (-1, 1)]
def kursi_bakso():
    """40 tempat duduk di 6 meja: (x, z, arah)."""
    L = []
    for mx, mz in MEJA_BAKSO:
        for i in range(4): L.append((mx+(i-1.5)*1.10, mz-.70, 0.)); L.append((mx+(i-1.5)*1.10, mz+.70, PI))
    return [p for p in L if p[2] == 0][:24]+[p for p in L if p[2] != 0][8:24]



NAMA_TOKO = ['TOKO SANDAL', 'KOPI PAGI', 'SALON CANTIK', 'ROTI HANGAT', 'APOTEK SEHAT', 'BENGKEL JAYA', 'CUCI KILAT', 'ES TEH SEGAR', 'FOTO SENYUM', 'BUKU PINTAR', 'JUS BUAH', 'PASAR MINI', 'KUE LAPIS', 'OPTIK TERANG']
@functools.lru_cache(None)
def kota(dinding=True, tanpa=0, z0=2.6, n=15):
    """Jalan buntu: tembok kosong menghadap +z di z=0, jalan memanjang ke +z. dinding=False untuk kamera dari sisi tembok."""
    S_ = Set(); s = S_.sc; jendela(S_, 0, -20, 0, .6, .8)
    S_.flo(0, -.02, 35, 110, 130, 'rumput', .22); S_.flo(0, 0., 34, 7.4, 82, 'aspal', .35)
    for sd in (-1, 1): S_.flo(sd*5.2, .10, 34, 3.0, 82, 'paving', .42); S_.box(sd*3.72, .05, 34, .18, .13, 82, '#f1efe8', .03)
    W = ['#ffd98a', '#f7a58c', '#a8dcc0', '#b9c8f5', '#f5c3da', '#ffe7bd', '#bfe3ee']; B = ['#d8483c', '#2f7fd0', '#8a55c4', '#1f9e78', '#e08a1f', '#c23f7a', '#3b5fc0']
    for i in range(2*n):
        sd = -1 if i % 2 == 0 else 1; ruko(S_, sd*6.9, z0+2.2+(i//2)*4.15, 3.9, [5.6, 4.6, 6.4, 5.0][(i*3) % 4], W[((i//2)*3+(i % 2)*2) % 7], NAMA_TOKO[i % 14], B[(i*2) % 7], ry=-sd*PI/2, seed=i, tenda='tenda' if i % 3 else 'tenda2')
    for i in range(n-2):
        for sd in (-1, 1):
            if sd == tanpa: continue
            if i % 2 == (sd > 0): pohon(S_, sd*4.75, 5.4+i*5.2, .85, i*3+sd)
            else: lampu(S_, sd*4.25, 5.4+i*5.2)
    if dinding:
        S_.wall(0, 1.55, -.20, 10.6, 3.1, .40, '#f7e6c4'); S_.box(0, 3.16, -.20, 10.9, .16, .56, '#e0c493', .04); S_.box(0, .10, .02, 10.6, .20, .10, '#e0c493', .03)
        for x, z, q in ((-7, -4, 1.5), (-2.5, -5, 1.3), (3, -4.6, 1.5), (7.5, -4, 1.4)): pohon(S_, x, z, q, int(x))
        for x, z, h in ((-12, -16, 9), (-5, -19, 11), (3, -18, 8), (10, -17, 12)): S_.box(x, h/2, z, 6, h, 4, '#c9d9ea', .1, spec=0)
    for x, z, h in ((-15, 88, 11), (-8, 92, 15), (0, 94, 12), (8, 91, 16), (15, 88, 10)): S_.box(x, h/2, z, 6, h, 4, '#c9d9ea', .1, spec=0)
    s.sh_ext = 11; s.sh_cen = np.array([0, 1., 3.]); return s


# ================================================================ sawah dan sumur (cerita Ayin)
def _tanah_retak():
    """Lumpur kering retak, bisa diulang tanpa sambungan."""
    if 'retak' in Tex.byname: return Tex.byname['retak']
    n = 512; r = np.random.default_rng(8); c = (np.stack(np.meshgrid(range(7), range(7)), -1).reshape(-1, 2)+r.uniform(.1, .9, (49, 2)))/7*n; y, x = np.mgrid[0:n, 0:n]; d1 = np.full((n, n), 1e9); d2 = d1.copy(); idx = np.zeros((n, n), int)
    wx = x+7*np.sin(y*2*PI/n*5); wy = y+7*np.sin(x*2*PI/n*4)
    for i, (a, b) in enumerate(c):
        dx = np.abs(wx-a) % n; dx = np.minimum(dx, n-dx); dy = np.abs(wy-b) % n; dy = np.minimum(dy, n-dy); d = np.hypot(dx, dy); m = d < d1; d2 = np.where(m, d1, np.minimum(d2, d)); idx = np.where(m, i, idx); d1 = np.where(m, d, d1)
    e = np.clip((d2-d1)/9, 0, 1)[..., None]; v = r.uniform(.90, 1.06, 49)[idx][..., None]; nz = _noise(n, 8, 5)[..., None]; im = H('#7a5a3c')*(1-e)+H('#cfa878')*v*(.94+.12*nz)*e
    return Tex.add(np.concatenate([np.clip(im, 0, 1), np.ones((n, n, 1))], 2), 'retak')

def _rumpun(seed=0, n=5, sisi=1.0):
    """Petak 1x1 m berisi n x n rumpun padi (bilah segitiga dua sisi), tinggi 1; diskalakan saat dipasang."""
    key = ('padi', seed, n)
    if key not in Lib.cache:
        r = random.Random(seed); P, N, F = [], [], []
        for a in range(n):
            for b in range(n):
                cx, cz = (a+.5)/n-.5+r.uniform(-.02, .02), (b+.5)/n-.5+r.uniform(-.02, .02)
                for i in range(7):
                    t = i*.9+r.random(); h = r.uniform(.72, 1.); L = r.uniform(.05, .12); w = .016; dx, dz = math.cos(t), math.sin(t); sx, sz = -dz*w, dx*w; o = len(P)
                    P += [(cx-sx, 0, cz-sz), (cx+sx, 0, cz+sz), (cx+dx*L*.45+sx*.8, h*.62, cz+dz*L*.45+sz*.8), (cx+dx*L*.45-sx*.8, h*.62, cz+dz*L*.45-sz*.8), (cx+dx*L*1.3, h, cz+dz*L*1.3)]; nn = np.array([dx*.5, 1., dz*.5]); nn /= np.linalg.norm(nn); N += [nn]*5; F += [(o, o+1, o+2), (o, o+2, o+3), (o+3, o+2, o+4)]
        Lib.cache[key] = Lib.add(np.array(P, float), np.array(N), np.zeros((len(P), 2)), np.array(F), np.ones(len(F), bool))
    return Lib.cache[key]

PETAK = [(i, j) for j in range(-6, 3) for i in range(-3, 4)]; PX, PZ = 6.0, 5.0     # petak sawah; (0, 0) = tanah lapang tempat warga berkumpul (x -2.7..2.7, z -2.2..2.2)
@functools.lru_cache(None)
def sawah(hijau=False):
    """Sawah terbuka, latar bukit di -z. Tanaman hidup digambar terpisah lewat padi()."""
    S_ = Set(); s = S_.sc; jendela(S_, 0, -30, 0, .6, .8); r = random.Random(4); rt = _tanah_retak()
    S_.flo(0, -.05, -20, 150, 130, 'rumput', .22, '#ffffff'); 
    if not hijau: s.col[-1] = H('#ffffff'); s.tex[-1] = tile_tex('tanah')
    for i, j in PETAK:
        x, z = i*PX, j*PZ
        if hijau and (i, j) != (0, 0): s.add(plane(PX-.7, PZ-.7), T(x, .0, z), '#5f93a8', cast=False, spec=.9)
        else: s.add(plane(PX-.6, PZ-.6), T(x, .0, z), '#ffffff', tex=rt if not hijau else tile_tex('tanah'), tmode=2, tscale=.30, cast=False, spec=0)
        if not hijau and (i, j) != (0, 0):          # jerami sisa
            for a in range(5):
                for b in range(4): s.add(_rumpun((a+b) % 3, 2), T(x-2.2+a*1.1, 0, z-1.7+b*1.1)@S(.8, .16+.08*r.random(), .8), '#c9a552', cast=False, spec=0)
    g = 'rumput' if hijau else 'tanah'
    for j in range(-7, 3): s.add(rbox(PX*7+.8, .20, .62, .07), T(0, .03, (j+.5)*PZ), '#ffffff', tex=tile_tex(g), tmode=2, tscale=.4, spec=0, cast=False)
    for i in range(-4, 4): s.add(rbox(.62, .20, PZ*9+.8, .07), T((i+.5)*PX, .032, -2*PZ), '#ffffff', tex=tile_tex(g), tmode=2, tscale=.4, spec=0, cast=False)
    for x, z, a, h in ((-30, -72, 26, 13), (2, -80, 30, 17), (34, -74, 25, 12), (-8, -62, 18, 7), (20, -62, 17, 6.5)): s.add(ball(28), T(x, -1, z)@S(a, h, 10), '#6fb55c' if hijau else '#d2a467', cast=False, spec=0)
    for x, z, q in ((-10.5, -14, 1.5), (-13, -9, 1.3), (11.5, -13, 1.4), (14, -8, 1.5), (-15.5, -21, 1.7), (15.5, -20, 1.7)):
        k = len(s.mesh); pohon(S_, x, z, q, int(x))
        if not hijau:
            for u in range(k+1, len(s.mesh)): s.col[u] = H(['#c9a04a', '#b98f45', '#d3b05c'][u % 3])
    # gubuk
    x, z = 7.6, -7.2; [S_.box(x+a*1.0, 1.0, z+b*.8, .10, 2.0, .10, '#8a5a34') for a in (-1, 1) for b in (-1, 1)]; S_.box(x, .60, z, 2.3, .10, 1.9, '#b9814f')
    for q in (-1, 1): s.add(rbox(2.9, .12, 1.5, .04), T(x, 2.32, z+q*.60)@RX(q*.62), '#d9b566')
    s.fog = H('#d8ecfb') if hijau else H('#f7e4bd'); s.fog_den = .006 if hijau else .005
    if not hijau: s.sky = (H('#4f9fe6'), H('#ffe7b0'), .10, 0.); s.sun_col = np.array([1., .88, .66])*1.95
    s.sh_ext = 9; s.sh_cen = np.array([0, .8, -.5]); return s

def padi(sc, g=0., k=1., i0=-2, i1=2, j0=-4, j1=1):
    """Padi hidup di petak selain (0, 0); k 0..1 = tumbuh. Bergoyang pelan."""
    if k <= 0: return
    o = sc.own; sc.own = 'latar'
    for i, j in PETAK:
        if (i, j) == (0, 0) or not (i0 <= i <= i1 and j0 <= j <= j1): continue
        for a in range(5):
            for b in range(4):
                x, z = i*PX-2.12+a*1.06, j*PZ-1.6+b*1.06; w = .10*math.sin(g*1.6+x*.6+z*.4); M = np.eye(4); M[0, 1] = w*.5; q = .62*k*(1+.08*math.sin(x*3+z*5))
                sc.add(_rumpun((a*2+b) % 4), T(x, -.01, z)@S(1.05, q, 1.05)@M, ['#7ccb45', '#8ad44e', '#6fc040'][(a+b*2+i) % 3], cast=False, spec=.05)
    sc.own = o

def sumur(sc, x, z, air=1., s=1., ember=None):
    """Sumur bata beratap; air 0 kering .. 1 hampir penuh. Jari-jari luar .62*s, bibir .74*s."""
    o = sc.own; sc.own = 'latar'; M = T(x, 0, z)@S(s); A = lambda m, L, c, **q: sc.add(m, M@L, c, **q); D = -1.0
    A(lathe([(.62, 0), (.62, .66)], 28), np.eye(4), '#ffffff', tex=tile_tex('bata'), tmode=2, tscale=.9, spec=0); A(lathe([(.68, .64), (.68, .74), (.46, .74), (.46, .64)], 28), np.eye(4), '#cfd4da')
    A(lathe([(.47, .70), (.47, .02)], 28), np.eye(4), '#8a5c48', spec=0)
    if air > 0: A(cyl(.468, .01, 28), T(0, .06+.56*air, 0), AIR_SUMUR, spec=1.2)
    else: A(cyl(.468, .01, 28), T(0, .04, 0), '#ffffff', tex=_tanah_retak(), tmode=2, tscale=.8, spec=0)
    for a in (-1, 1): A(rbox(.09, 1.95, .09, .02), T(a*.60, .98, 0), '#8a5a34')
    A(cyl(.05, 1.25, 12), T(0, 1.55, 0)@RZ(PI/2), '#b9814f')
    for q in (-1, 1): A(rbox(1.65, .07, .66, .025), T(0, 2.06, q*.26)@RX(q*.60), '#d8483c')
    y = ember or (1.06 if air > 0 else 1.20); A(cyl(.012, 1.52-y-.14, 6), T(0, (1.52+y+.14)/2, 0), '#e9dcc0'); A(cyl(.12, .22, 16, .15), T(0, y, 0), '#4d8fe0'); A(torus(.12, .010, 16, 6), T(0, y+.10, 0)@RX(PI/2), '#c9d3de'); sc.own = o
AIR_SUMUR = '#4fa9e8'


# ================================================================ rumah Ibu dan panggung
@functools.lru_cache(None)
def rumah(malam=False):
    """Ruang makan. Dinding belakang z=-2.4, kamera dari +z."""
    S_ = Set(); s = S_.sc; S_.flo(0, 0, 1, 9, 9, 'papan', .45); S_.wall(0, 2.5, -2.5, 8.2, 5.0, .2, '#ffe3b8'); S_.box(0, .42, -2.38, 8.2, .84, .06, '#f2a07a', .02); S_.box(0, .87, -2.36, 8.2, .07, .09, '#ffffff', .02)
    for sd in (-1, 1): S_.wall(sd*3.6, 2.5, 1, .2, 5.0, 7.2, '#ffd9a3'); S_.box(sd*3.48, .42, 1, .06, .84, 7.2, '#f2a07a', .02)
    kc = '#22305e' if malam else '#9fd4f2'; jendela(S_, -1.55, 1.95, -2.36, 1.15, 1.15, kaca=kc)
    for sd in (-1, 1): S_.box(-1.55+sd*.74, 1.92, -2.30, .30, 1.42, .08, '#e8604f', .03)
    if malam: s.add(cyl(.15, .02, 24), T(-1.32, 2.20, -2.27)@RX(PI/2), '#fff3c4', emit=True, cast=False)
    # lemari, kulkas, jam, bingkai
    S_.box(2.35, .48, -2.05, 1.7, .96, .62, '#b9814f', .04); S_.box(2.35, .99, -2.05, 1.8, .08, .70, '#f3ead6', .03); [S_.box(2.35+a*.42, .50, -1.73, .74, .74, .04, '#d99c5f', .02) for a in (-1, 1)]
    s.add(cyl(.20, .22, 20, .22), T(1.95, 1.14, -2.05), '#c9d3de', spec=.5); s.add(cyl(.21, .03, 20), T(1.95, 1.26, -2.05), '#8d9db0', spec=.5); s.add(ball(10), T(1.95, 1.30, -2.05)@S(.035), '#2b2b33'); pot(S_, 2.75, -2.02, .01)
    S_.box(2.30, 1.95, -2.33, .9, .62, .05, '#8a5a34', .02); S_.sign(2.30, 1.95, -2.30, .80, .52, 'RUMAH JUJUR\nLANTAI KERING', '#fff6e6', '#c8413b', px=512)
    s.add(cyl(.27, .06, 28), T(.55, 2.45, -2.36)@RX(PI/2), '#e8604f'); s.add(cyl(.23, .07, 28), T(.55, 2.45, -2.355)@RX(PI/2), '#ffffff'); a = 0 if malam else 2.2
    S_.box(.55+.07*math.sin(a+2.6), 2.45+.07*math.cos(a+2.6), -2.31, .03, .03, .02, '#1c1a22', .005); s.add(rbox(.025, .17, .015, .005), T(.55, 2.45, -2.31)@RZ(0)@T(0, .07, 0), '#1c1a22'); s.add(rbox(.03, .12, .015, .005), T(.55, 2.45, -2.31)@RZ(1.9)@T(0, .05, 0), '#1c1a22'); pot(S_, -3.0, -1.9, 1.3)
    s.fog_den = 0; s.sh_ext = 5; s.sh_cen = np.array([0, .8, 0])
    if malam: s.sky = (H('#1b2550'), H('#33407a'), 0, .6); s.sun_dir = np.array([.30, .95, .60]); s.sun_col = np.array([1., .80, .54])*1.35; s.sky_amb = np.array([.42, .42, .56]); s.gnd_amb = np.array([.36, .30, .30])
    else: s.sky = (H('#8cc8f0'), H('#e6f4fd'), 0, 0); s.sun_dir = np.array([.35, .9, .62]); s.sun_col = np.array([1., .93, .80])*1.55; s.sky_amb = np.array([.56, .58, .62]); s.gnd_amb = np.array([.46, .40, .34])
    return s
MJ_Z = .10                          # tengah meja makan; Ayin duduk di z = -.55 menghadap +z
def meja_makan(sc, x=0., z=MJ_Z, w=1.7, d=.70):
    sc.add(rbox(w, .06, d, .025), T(x, .52, z), '#d99c5f'); sc.add(rbox(w*.52, .012, d*.86, .005), T(x, .553, z), '#fff3d6', cast=False); [sc.add(rbox(.07, .49, .07, .02), T(x+a*(w/2-.10), .245, z+b*(d/2-.09)), '#a86f3f') for a in (-1, 1) for b in (-1, 1)]
def kursi_depan(sc, x, z, c='#e8604f'):
    """Kursi menghadap +z, sandaran di belakang punggung."""
    o = sc.own; sc.own = 'kursi'; sc.add(rbox(.44, .05, .40, .022), T(x, KURSI_T-.025, z), c); sc.add(rbox(.44, .40, .05, .022), T(x, KURSI_T+.23, z-.21), c); [sc.add(rbox(.04, KURSI_T-.03, .04, .012), T(x+a*.18, (KURSI_T-.03)/2, z+b*.16), '#a86f3f') for a in (-1, 1) for b in (-1, 1)]; sc.own = o
def sayur(sc, x, z, y=.56, n=0):
    """Mangkuk sayur; n = tinggi tumpukan (lapis)."""
    r = random.Random(3); q = T(x, y, z); sc.add(lathe([(0, 0), (.11, 0), (.11, .03), (.13, .045), (.215, .13), (.235, .20), (.215, .20), (.20, .165), (0, .16)], 28), q, '#ffffff', spec=.4); sc.add(cyl(.20, .012, 24), q@T(0, .165, 0), '#9cc46a', spec=.5)
    for L in range(n+1):
        R_ = .15*(1-L/(n+3)); m = 7 if L < n else 4
        for i in range(m): a = i*6.283/m+L*.7; sc.add(rbox(.13, .035, .10, .015), q@T(R_*math.sin(a), .19+.065*L, R_*math.cos(a))@RY(a)@RX(r.uniform(-.5, .5)), ['#5fae3e', '#7ccb45', '#f29b38', '#4f9a3a'][(i+L) % 4], cast=L == n)
def buku_pr(sc, x, z, y=.56, ry=.15):
    M = T(x, y+.012, z)@RY(ry); sc.add(rbox(.34, .024, .24, .008), M, '#4d8fe0'); sc.add(rbox(.31, .012, .22, .004), M@T(0, .014, 0), '#ffffff'); t = text_tex('PR', 128, 96, None, '#d8483c'); sc.add(plane(.16, .12), M@T(0, .0215, 0), '#ffffff', tex=t, cast=False); sc.add(cyl(.011, .22, 8), M@T(.24, .0, 0)@RX(PI/2), '#f2c94c')

PG_Z, PG_H, PG_W, PG_D = -1.0, .42, 3.9, 1.9
def panggung(sc, tulis='PESTA HUJAN'):
    """Panggung di tanah lapang sawah, jalan naik miring di sisi -x."""
    o = sc.own; sc.own = 'latar'; sc.add(rbox(PG_W, PG_H, PG_D, .03), T(0, PG_H/2, PG_Z), '#ffffff', tex=tile_tex('papan'), tmode=2, tscale=.5); sc.add(rbox(PG_W+.06, .12, .05, .02), T(0, PG_H-.08, PG_Z+PG_D/2+.01), '#d8483c')
    for a in (-1, 1): sc.add(cyl(.05, 2.9, 10), T(a*1.85, 1.45, PG_Z-.88), '#8a5a34')
    sc.add(rbox(3.6, .72, .05, .02), T(0, 2.62, PG_Z-.86), '#d8483c', tex=text_tex(tulis, 1024, 205, '#d8483c', '#ffffff', border='#ffffff', radius=26)); cl = ['#ffd24a', '#4d8fe0', '#46b17b', '#ff6fb5', '#ffffff']
    for i in range(13): sc.add(rbox(.20, .20, .02, .008), T(-1.80+i*.30, 2.10-.10*math.sin(i*PI/12*3)**2, PG_Z-.84)@RZ(PI/4), cl[i % 5], cast=False)
    sc.own = o
def medali(sc, M, s=1.):
    """M = tengah kalung; kepingnya menghadap +z."""
    sc.add(cyl(.085, .022, 28), M@S(s)@RX(PI/2), '#ffcf33', spec=1.); sc.add(torus(.082, .013, 28, 8), M@S(s)@T(0, 0, .004)@RX(PI/2), '#f0b010', spec=1.); t = text_tex('#1', 96, 96, None, '#b06a00'); sc.add(card(.11, .11), M@S(s)@T(0, 0, .0125), '#ffcf33', tex=t, spec=1.)
