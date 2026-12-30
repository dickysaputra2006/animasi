"""Benda-benda A05. M = matriks dunia; y ke atas, +z ke arah pemakai kecuali disebut lain."""
from bulat import *
from lokasi import tile_tex, _noise
from PIL import Image, ImageDraw, ImageFont
import cv2, os, random
PI = math.pi
_IN = HURUF+'Inter-%s.otf'; _TIK = HURUF+'MesinTik.pfb'      # huruf mesin tik (Bitstream Courier)
def rgb(c, a=255): return tuple(int(round(v*255)) for v in H(c))+(a,)
def _A(sc, M): return lambda m, L, c, **q: sc.add(m, M@L, c, **q)

# ------------------------------------------------------------ mesh bantu
def segi(w, h, uv=(0, 0, 1, 1)):
    """Lembar tegak di bidang xy, tengah di 0; uv = (u0, v0, u1, v1) bagian gambar (v0 = atas)."""
    key = ('segi', round(w, 4), round(h, 4), uv)
    if key not in Lib.cache:
        u0, v0, u1, v1 = uv; P = np.array([[-w/2, -h/2, 0], [w/2, -h/2, 0], [w/2, h/2, 0], [-w/2, h/2, 0]]); Lib.cache[key] = Lib.add(P, np.tile([0, 0, 1.], (4, 1)), np.array([[u0, v1], [u1, v1], [u1, v0], [u0, v0]], float), np.array([[0, 1, 2], [0, 2, 3]]), np.ones(2, bool))
    return Lib.cache[key]
def _halus(P, F):
    n = np.cross(P[F[:, 1]]-P[F[:, 0]], P[F[:, 2]]-P[F[:, 0]]); N = np.zeros_like(P); [np.add.at(N, F[:, i], n) for i in range(3)]; return N/(np.linalg.norm(N, axis=1, keepdims=True)+1e-12)
def _petak(nx, ny): I = np.arange((nx+1)*(ny+1)).reshape(ny+1, nx+1); a, b, c, d = I[:-1, :-1].ravel(), I[:-1, 1:].ravel(), I[1:, 1:].ravel(), I[1:, :-1].ravel(); return np.concatenate([np.stack([a, c, b], 1), np.stack([a, d, c], 1)])
def lembar(w, h, lengkung=0., kusut=0., seed=0, gulung=0.):
    """Kertas di bidang xy menghadap +z. lengkung = tepi atas/bawah maju (meter), kusut = tinggi kerut (meter), gulung = lengkung ke belakang di sisi atas."""
    key = ('lbr', w, h, round(lengkung, 3), round(kusut, 3), seed, round(gulung, 3))
    if key not in Lib.cache:
        nx, ny = 26, 34; x, y = np.meshgrid(np.linspace(-1, 1, nx+1), np.linspace(1, -1, ny+1)); z = lengkung*y*y-gulung*np.clip(y, 0, 1)**2
        if kusut:
            r = np.random.default_rng(seed); q = np.zeros_like(x)
            for i in range(9): a = r.uniform(0, PI); d = x*math.cos(a)+y*math.sin(a)-r.uniform(-.8, .8); q += r.uniform(.4, 1)*(np.abs(d)-np.abs(d+r.uniform(.1, .5)))
            z = z+kusut*(q-q.mean())/np.abs(q-q.mean()).max()
        P = np.stack([x.ravel()*w/2, y.ravel()*h/2, z.ravel()], 1); F = _petak(nx, ny); N = _halus(P, F)
        if N[:, 2].mean() < 0: F = F[:, ::-1]; N = -N
        Lib.cache[key] = Lib.add(P, N, np.stack([(x.ravel()+1)/2, (1-y.ravel())/2], 1), F, np.ones(len(F), bool))
    return Lib.cache[key]
def ekstrusi(pts, d, nama):
    """Bentuk pipih dari garis tepi (berlawanan jarum jam, bentuk bintang terhadap titik tengah), tebal d di z."""
    key = ('eks', nama, d)
    if key not in Lib.cache:
        q = np.array(pts, float); n = len(q); c = q.mean(0); P, N, F = [], [], []
        for sg in (1, -1):
            o = len(P); P += [(*c, sg*d/2)]+[(*p, sg*d/2) for p in q]; N += [(0, 0, sg)]*(n+1); F += [((o, o+1+i, o+1+(i+1) % n) if sg > 0 else (o, o+1+(i+1) % n, o+1+i)) for i in range(n)]
        e = np.roll(q, -1, 0)-q
        for i in range(n):
            o = len(P); a, b = q[i], q[(i+1) % n]; m = np.array([e[i][1], -e[i][0], 0])/(np.linalg.norm(e[i])+1e-9); P += [(*a, d/2), (*b, d/2), (*b, -d/2), (*a, -d/2)]; N += [tuple(m)]*4; F += [(o, o+2, o+1), (o, o+3, o+2)]
        P = np.array(P); Lib.cache[key] = Lib.add(P, np.array(N, float), np.stack([(P[:, 0]-q[:, 0].min())/np.ptp(q[:, 0]), (q[:, 1].max()-P[:, 1])/np.ptp(q[:, 1])], 1), np.array(F), np.array([True]*n+[False]*(len(F)-n)))
    return Lib.cache[key]

# ------------------------------------------------------------ gambar kertas
def tangan_anak(im, x, y, txt, s, c=(70, 72, 84), seed=0, th=2):
    """Tulisan pensil: huruf garis yang naik turun."""
    r = random.Random(seed+len(txt)); f = cv2.FONT_HERSHEY_SIMPLEX
    for ch in txt:
        q = s*r.uniform(.92, 1.10); cv2.putText(im, ch, (int(x), int(y+r.uniform(-2.5, 2.5)*s)), f, q, (*c, 255), th, cv2.LINE_AA); x += cv2.getTextSize(ch, f, q, th)[0][0]+1.5*s
def tangan_dewasa(im, x, y, txt, s, c=(38, 60, 140), seed=0, th=2):
    r = random.Random(seed); f = cv2.FONT_HERSHEY_SCRIPT_SIMPLEX; cv2.putText(im, txt, (int(x), int(y+r.uniform(-2, 2))), f, s, (*c, 255), th, cv2.LINE_AA)
def _simpan(nama, im): return Tex.add(im, nama)
def t_daftar():
    """Daftar kesalahan tulisan Bimo di kertas buku tulis."""
    if 'daftar5' in Tex.byname: return Tex.byname['daftar5']
    im = np.zeros((700, 520, 4), np.uint8); im[:] = rgb('#fdfaf0')
    for i in range(16): cv2.line(im, (0, 74+i*40), (520, 74+i*40), rgb('#a9c6e6'), 2)
    cv2.line(im, (62, 0), (62, 700), rgb('#ef9a9a'), 2)
    for i, t in enumerate(('1. ROTI', '2. BOHONG', '    SUDAH MAKAN', '3. SEPATU BOCOR', '4. KACAMATA', '    MIRING', '5. KIPAS ANGIN')): tangan_anak(im, 78, 64+i*80, t, 1.12, seed=i, th=3)
    for a in (.25, .5, .75): cv2.line(im, (0, int(700*a)), (520, int(700*a)), rgb('#e4dfd0'), 3)
    cv2.line(im, (260, 0), (260, 700), rgb('#e4dfd0'), 3); return _simpan('daftar5', im)
def t_formulir():
    if 'form5' in Tex.byname: return Tex.byname['form5']
    im = Image.new('RGBA', (560, 760), rgb('#fffdf6')); d = ImageDraw.Draw(im); F = lambda z, n='Bold': ImageFont.truetype(_IN % n, z)
    d.rectangle([0, 0, 560, 96], fill=rgb('#d8587a')); d.text((280, 48), 'SANGGAR TARI', font=F(50, 'ExtraBold'), fill=(255, 255, 255, 255), anchor='mm'); d.text((280, 128), 'FORMULIR MURID BARU', font=F(25), fill=rgb('#5b4a55'), anchor='mm')
    for i, t in enumerate(('Nama', 'Umur', 'Pengalaman menari', 'Nomor telepon', 'Tanda tangan')): y = 180+i*104; d.text((44, y), t, font=F(23), fill=rgb('#5b4a55'), anchor='lm'); d.rounded_rectangle([40, y+20, 520, y+68], 8, outline=rgb('#c9b8c0'), width=3)
    im = np.asarray(im).copy()
    for i, t in enumerate(('Laras', '18', '12 tahun', '08')): tangan_dewasa(im, 58, 180+i*104+55, t, 1.35, seed=i, th=2)
    o = im.copy(); cv2.ellipse(o, (400, 690), (74, 40), 12, 0, 360, rgb('#6b3a1e'), -1, cv2.LINE_AA); cv2.ellipse(o, (478, 654), (15, 12), 0, 0, 360, rgb('#6b3a1e'), -1, cv2.LINE_AA); cv2.ellipse(o, (318, 724), (12, 9), 0, 0, 360, rgb('#6b3a1e'), -1, cv2.LINE_AA)
    im = cv2.addWeighted(o, .62, im, .38, 0); r = random.Random(3)
    for i in range(16): a = (r.randint(0, 560), r.randint(0, 760)); b = (a[0]+r.randint(-260, 260), a[1]+r.randint(-260, 260)); cv2.line(im, a, b, rgb(r.choice(['#e6dfd0', '#efe9dc', '#dcd3c2'])), 2, cv2.LINE_AA)
    return _simpan('form5', im)
SURAT = ['Untuk Saudari Laras.', '', 'Terhitung mulai hari Minggu,', 'Saudari resmi diberhentikan', 'dari jabatan sebagai ibu saya.', '', 'Alasan pemberhentian,', 'saya sudah punya ibu.', 'Namanya Ibu Rini.', 'Fotonya ada di atas televisi.']
def t_surat(baris=99, bapak=True, basah=0.):
    """Surat ketik; baris = jumlah baris yang sudah diketik, bapak = bagian tulisan tangan, basah = huruf luntur."""
    key = ('surat5', baris, bapak, basah)
    if key in Tex.byname: return Tex.byname[key]
    im = Image.new('RGBA', (560, 760), rgb('#fffdf5')); d = ImageDraw.Draw(im); f = ImageFont.truetype(_TIK, 28)
    for i, t in enumerate(SURAT[:baris]): d.text((44, 44+i*34), t, font=f, fill=(34, 30, 42, 255), stroke_width=1)
    im = np.asarray(im).copy()
    if bapak:
        for i, t in enumerate(('Ras, waktu Bapak pulang', 'dari rumah sakit, kamu', 'menyuguhkan nasi ...', '', 'Maaf, Nak.')): tangan_dewasa(im, 48, 436+i*50, t, 1.15, seed=i, th=3)
    if basah:
        for x, y, q in ((330, 470, 46), (250, 520, 26), (392, 556, 20)):
            m = np.zeros((760, 560), np.float32); cv2.circle(m, (x, y), q, 1, -1, cv2.LINE_AA); m = cv2.GaussianBlur(m, (0, 0), 3)[..., None]*basah; b = cv2.GaussianBlur(im, (0, 0), 5).astype(np.float32); b[..., :3] = b[..., :3]*np.array([.90, .92, .98]); im = (im*(1-m)+b*m).astype(np.uint8); cv2.circle(im, (x, y), q, rgb('#cfd0d8'), 2, cv2.LINE_AA)
    return _simpan(key, im)
CONTOH = ['SURAT KETERANGAN', '', 'Nama    : Budi', 'Tanggal : 3 Mei', 'Alamat  : Jl. Melati', '', 'Dengan ini menerangkan', 'bahwa nama di atas benar', 'warga setempat.']
def t_contoh(baris=99):
    """Contoh surat orang lain (untuk pelanggan biasa)."""
    key = ('contoh5', baris)
    if key in Tex.byname: return Tex.byname[key]
    im = Image.new('RGBA', (560, 760), rgb('#fffdf5')); d = ImageDraw.Draw(im); f = ImageFont.truetype(_TIK, 28)
    for i, t in enumerate(CONTOH[:baris]): d.text((44, 44+i*44), t, font=f, fill=(34, 30, 42, 255), stroke_width=1)
    return _simpan(key, np.asarray(im))
def t_balik():
    """Belakang surat: hanya bekas tekanan pensil yang samar, tidak terbaca (barisnya disampaikan lewat suara)."""
    if 'balik5' in Tex.byname: return Tex.byname['balik5']
    im = np.zeros((760, 560, 4), np.uint8); im[:] = rgb('#fbf8ee'); r = random.Random(4); x = 70
    while x < 480: w = r.randint(24, 60); p = np.array([(x+i*w/8, 640+r.uniform(-9, 9)) for i in range(9)], np.int32); cv2.polylines(im, [p], False, rgb('#b9b5ab'), 3, cv2.LINE_AA); x += w+16
    return _simpan('balik5', im)
def t_polos(c='#fdfaf0'):
    k = 'polos'+c
    return Tex.byname[k] if k in Tex.byname else _simpan(k, np.tile(np.array(rgb(c), np.uint8), (8, 8, 1)))
def kertas(sc, M, tx, w=.30, h=.41, lengkung=0., kusut=0., gulung=0., balik=None, seed=0, **q):
    """Selembar kertas menghadap +z; balik = gambar sisi belakang."""
    sc.add(lembar(w, h, lengkung, kusut, seed, gulung), M, '#ffffff', tex=tx, spec=.02, **q)
    if balik is not None: sc.add(lembar(w, h, -lengkung, -kusut, seed, -gulung), M@T(0, 0, -.004)@RY(PI)@S(1, 1, 1), '#ffffff', tex=balik, spec=.02, cast=False)
def kertas_lipat(sc, M, tx, k, w=.34, h=.46):
    """Kertas dibuka lipatan demi lipatan; k 0 (terlipat kecil) .. 3 (terbuka penuh). Tepi kiri bawah tetap di tempat. Kembalikan (lebar, tinggi) yang sudah terbuka."""
    k = clamp(k, 0, 3); n = min(2, int(k)); a = ss(k-n) if k < 3 else 1.; W = [w/2, w/2, w][n]; Hh = [h/2, h, h][n]; pl = t_polos(); ker = '#ffffff'
    if n == 2:
        akhir = tx; L = M@T(w/4, h/2, 0); sc.add(segi(w/2, h, (0, 0, .5, 1)), L, ker, tex=akhir, cast=False); sc.add(segi(w/2, h, (.5, 0, 1, 1)), M@T(w/2, h/2, .001)@RY(-PI*(1-a))@T(w/4, 0, 0), ker, tex=akhir if a > .5 else pl)
    elif n == 1: sc.add(rbox(W, h/2, .006, .002, 1), M@T(W/2, h/4, 0), '#fdfaf0'); sc.add(rbox(W, h/2, .005, .002, 1), M@T(0, h/2, .005)@RX(PI*(1-a))@T(W/2, h/4, 0), '#fbf6e8')
    else: sc.add(rbox(w/4, h/2, .011, .003, 1), M@T(w/8, h/4, 0), '#fdfaf0'); sc.add(rbox(w/4, h/2, .010, .003, 1), M@T(w/4, 0, .010)@RY(-PI*(1-a))@T(w/8, h/4, 0), '#fbf6e8')
    return W, Hh

# ------------------------------------------------------------ meja kerja
def mesin_tik(sc, M, geser=0., kertas_=None, naik=.16, tekan=()):
    """Mesin tik; tombol di sisi +z. geser -1..1 = kereta; kertas_ = gambar kertas; naik = panjang kertas di atas rol; tekan = nomor tombol yang turun. Tinggi .23."""
    A = _A(sc, M); c = '#3f9e97'; g = '#2f3a42'; A(rbox(.56, .10, .46, .035, 2), T(0, .05, 0), c, spec=.4); A(rbox(.54, .12, .20, .04, 2), T(0, .13, -.12), c, spec=.4); A(rbox(.40, .03, .10, .012), T(0, .185, -.04)@RX(.5), g)
    for r in range(4):
        for i in range(10):
            j = r*10+i; y = .118+.021*(3-r)-(.016 if j in tekan else 0); z = .205-.052*(3-r); A(cyl(.0185, .012, 12), T((i-4.5)*.048+(r % 2)*.012, y, z), '#fff6e0' if j not in (0, 39) else '#e8604f', cast=False, spec=.3)
    A(rbox(.26, .012, .024, .005), T(0, .108, .222), '#fff6e0', cast=False)
    x = geser*.13; A(cyl(.030, .54, 18), T(x, .215, -.13)@RZ(PI/2), '#26282e'); [A(cyl(.034, .035, 16), T(x+q*.292, .215, -.13)@RZ(PI/2), '#c9d3de', spec=.6) for q in (-1, 1)]; A(rbox(.012, .012, .10, .004), T(x-.30, .235, -.08)@RX(-.3), '#c9d3de', spec=.6)
    if kertas_ is not None:   # kertas keluar dari rol, menghadap pengetik
        h = .41; v = clamp(naik/h, .02, 1); sc.add(segi(.30, naik, (0, 0, 1, round(v, 3))), M@T(x, .235, -.152)@RX(-.14)@T(0, naik/2, 0), '#ffffff', tex=kertas_); sc.add(segi(.30, naik), M@T(x, .235, -.155)@RX(-.14)@T(0, naik/2, 0)@RY(PI), '#fdfaf0', cast=False)
def uang(sc, M, n=2):
    """Lembar sepuluh ribu dan dua koin seribu di atas meja (y=0)."""
    def f(g, w, h): g.rectangle([0, 0, w, h], fill=rgb('#b48ad0')); g.rectangle([w*.03, h*.07, w*.97, h*.93], outline=rgb('#7d53a0'), width=int(h*.03)); g.ellipse([w*.10, h*.22, w*.36, h*.78], fill=rgb('#d9bfe8')); g.text((w*.67, h*.5), '10.000', font=ImageFont.truetype(_IN % 'ExtraBold', int(h*.34)), fill=rgb('#4e2f6b'), anchor='mm')
    sc.add(rbox(.27, .004, .115, .001), M@T(0, .004, 0), '#b48ad0'); sc.add(plane(.265, .11), M@T(0, .0075, 0), '#ffffff', tex=paint('uang10', 320, 136, f), cast=False)
    for i in range(n): L = M@T(.17+.06*i, .008+.0*i, .03-.075*i); sc.add(cyl(.034, .012, 24, b=.003), L, '#e3c35a', spec=.8); sc.add(cyl(.024, .013, 24), L, '#d8dde2', spec=.8)
def tisu(sc, M, k=1.):
    A = _A(sc, M); A(rbox(.26, .11, .15, .02, 2), T(0, .055, 0), '#8fc7e8'); A(cyl(.05, .004, 20), T(0, .111, 0)@S(1.4, 1, .6), '#ffffff')
    if k > 0: A(_kerucut2(), T(0, .108, 0)@S(.06, .13*k, .035), '#ffffff')
def _kerucut2(): return lathe([(0, 0), (.5, 0), (.62, .35), (1.0, .85), (.80, 1.0), (0, .7)], 9)
def pensil(sc, M, c='#ffb52e'):
    """Pensil sepanjang y; ujung di 0."""
    A = _A(sc, M); A(cyl(.004, .02, 8, .0085), T(0, .010, 0), '#e9c79a'); A(cyl(.0085, .15, 8), T(0, .095, 0), c); A(cyl(.0088, .02, 10), T(0, .178, 0), '#f08a9a')
def pena(sc, M): A = _A(sc, M); A(cyl(.003, .02, 8, .009), T(0, .010, 0), '#c9d3de', spec=.6); A(cyl(.0095, .15, 12), T(0, .095, 0), '#27407a', spec=.5)
def amplop(sc, M, buka=0., w=.34, h=.22):
    """Amplop cokelat menghadap +z; buka 0..1 = tutupnya."""
    A = _A(sc, M); A(rbox(w, h, .010, .003), np.eye(4), '#a87c52'); k = ('tutup', w, h)
    if k not in Lib.cache: P = np.array([[-w/2, 0, 0], [w/2, 0, 0], [0, -h*.56, 0.]]); Lib.cache[k] = Lib.add(P, np.tile([0, 0, 1.], (3, 1)), np.zeros((3, 2)), np.array([[0, 2, 1]]), np.ones(1, bool))
    A(Lib.cache[k], T(0, h/2, .0065)@RX(-PI*.94*buka), '#966c45', cast=False)

# ------------------------------------------------------------ makanan
def roti(sc, M, pinggir=True, s=1.):
    """Roti tawar iris menghadap +z; tanpa pinggiran bila pinggir=False."""
    A = _A(sc, M@S(s))
    if pinggir: A(rbox(.24, .20, .040, .018, 2), T(0, 0, 0), '#b9713a'); A(rbox(.25, .09, .040, .018, 3), T(0, .085, 0), '#b9713a')
    A(rbox(.205, .165, .046, .014, 2), T(0, 0, 0), '#fff0cf'); A(rbox(.205, .06, .046, .014, 3), T(0, .083, 0), '#fff0cf')
def pinggiran(sc, M, s=1.):
    A = _A(sc, M@S(s)); [A(rbox(.23, .026, .045, .010, 2), T(.01*(-1)**i, .014+.026*(i // 2), (.03 if i % 2 else -.03))@RY((-1)**i*.35), '#b9713a') for i in range(4)]
def roti_bapak(sc, M, s=1.):
    """Roti utuh buatan Bapak: penyok di satu sisi, pinggirannya lengkap."""
    key = 'rotibapak'
    if key not in Lib.cache:
        nx, ny = 96, 64; u, v = np.meshgrid(np.linspace(-PI, PI, nx+1), np.linspace(-PI/2, PI/2, ny+1)); sp = lambda q, e: np.sign(q)*np.abs(q)**e
        # superelips: tabung persegi memanjang di sumbu x, atasnya mengembang
        x = .235*sp(np.sin(v), .32); r = sp(np.cos(v), .32); y = .115*r*sp(np.sin(u), .45); z = .120*r*sp(np.cos(u), .45)
        at = np.clip(y/.115, 0, 1); y = y+at*.050*np.sqrt(np.clip(1-(x/.25)**2, 0, 1)); z = z*(1+.12*at)
        y = y-at*.085*np.exp(-(((x-.075)/.070)**2+((z-.035)/.075)**2))
        P = np.stack([x, y, z], -1).reshape(-1, 3).astype(float); F = _petak(nx, ny); N = _halus(P, F)
        if (N*P).sum() < 0: F = F[:, ::-1]; N = -N
        Lib.cache[key] = Lib.add(P, N, np.zeros((len(P), 2)), F, np.zeros(len(F), bool))
    A = _A(sc, M@S(s)); A(Lib.cache[key], T(0, .115, 0), '#b9713a', spec=.10); A(rbox(.012, .165, .185, .006, 2), T(.232, .118, 0), '#fff0cf', spec=.05)   # ujungnya diiris: putih, dikelilingi pinggiran
def piring(sc, M, r=.17): sc.add(lathe([(0, 0), (.6*r, 0), (.68*r, .008), (r, .030), (.98*r, .034), (.66*r, .014), (0, .012)], 32), M, '#ffffff', spec=.4)
def nasi_bungkus(sc, M, n=3):
    """Tiga bungkus nasi berkaret."""
    for i in range(n):
        L = M@T((i-(n-1)/2)*.23, 0, .02*(-1)**i)@RY(.25*(i-1)); sc.add(rbox(.21, .12, .19, .035, 2, .62), L@T(0, .06, 0), '#c08f5c'); sc.add(rbox(.030, .122, .194, .010, 1, .7), L@T(0, .061, 0), '#e8604f', cast=False)
def kantong(sc, M, c='#e4453a', isi=1.):
    """Kantong plastik; M = titik gantungan (tangan). Tinggi .46 ke bawah."""
    A = _A(sc, M); A(rbox(.36*isi, .28, .24*isi, .085, 3, .80), T(0, -.32, 0), c, spec=.5); A(rbox(.30*isi, .05, .06, .02, 2), T(0, -.175, 0), H(c)*.92, spec=.5); [A(torus(.075, .012, 22, 6), T(q*.045, -.10, 0)@RX(PI/2)@S(.75, 1, 1.25), c, spec=.5) for q in (-1, 1)]
def penanak(sc, M, buka=1., rata=1., jempol=True, uap_=0):
    """Penanak nasi, terbuka ke atas; rata 0..1 = nasi rata; jempol = bekas jempol. Permukaan nasi y .20."""
    A = _A(sc, M); A(lathe([(0, 0), (.19, 0), (.225, .04), (.235, .22), (.215, .245), (.196, .245), (.190, .16)], 36), np.eye(4), '#f3f0ea', spec=.4); A(torus(.215, .014, 36, 8), T(0, .245, 0), '#c9d3de', spec=.6); A(rbox(.12, .07, .02, .01), T(0, .09, .226), '#e8604f'); A(ball(10), T(0, .095, .238)@S(.012), '#ffe066', emit=True)
    q = round(rata, 1); key = ('nasi', q, jempol)
    if key not in Lib.cache:
        n = 56; x, y = np.meshgrid(np.linspace(-1, 1, n+1), np.linspace(1, -1, n+1)); r = np.maximum(np.abs(x), np.abs(y)); d = np.hypot(x, y)+1e-9; X, Y = x*r/d*.194, y*r/d*.194; rn = np.random.default_rng(2); z = .0022*rn.random(X.shape)+(1-q)*(.020*np.sin(X*34+1)*np.cos(Y*29)+.012)
        if jempol: z = z-.034*np.exp(-(((X-.045)/.026)**2+((Y+.02)/.036)**2)**2)
        P = np.stack([X.ravel(), z.ravel(), -Y.ravel()], 1); F = _petak(n, n); N = _halus(P, F)
        if N[:, 1].mean() < 0: F = F[:, ::-1]; N = -N
        Lib.cache[key] = Lib.add(P, N, np.zeros((len(P), 2)), F, np.zeros(len(F), bool))
    A(Lib.cache[key], T(0, .20, 0), '#fffdf4', spec=0, cast=False)
    if buka < 1: a = -1.5*buka; A(lathe([(.225, 0), (.215, .03), (.12, .065), (0, .07)], 36), T(0, .25, -.215)@RX(a)@T(0, 0, .215), '#f3f0ea', spec=.4); A(rbox(.07, .03, .03, .012, 2), T(0, .25, -.215)@RX(a)@T(0, .075, .215), '#4a4e57')
    else: A(cyl(.215, .03, 36, .16, .01), T(0, .25, -.215)@RX(-1.65)@T(0, .012, .215), '#e6e1d8', spec=.4)
RASA = dict(cokelat=('#7a4528', '#5a3019'), stroberi=('#f58aa6', '#ffd9e2'))
def es_krim(sc, M, rasa='cokelat', gigit=0):
    """Es batang; M = titik genggam pada stik, +y ke ujung es, +z ke depan. gigit = 0, 1 atau 2 gigitan di ujung atas."""
    a = np.linspace(-PI/2, PI*1.5, 120, endpoint=False); w, h, r = .062, .125, .055; pts = []
    for t in a: c, s_ = math.cos(t), math.sin(t); m = max(abs(c)**4+abs(s_)**4, 1e-9)**-.25; pts.append([w*c*m, .235+h*s_*m])
    for i in range(gigit):      # gigitan = lekuk bundar di ujung atas; titik tepi ditarik ke arah tengah sampai keluar dari lingkarannya
        cx, cy, R_ = (.040, .372, .050) if i == 0 else (-.034, .366, .046)
        for p in pts:
            k = 1.
            while k > .3 and math.hypot(p[0]*k-cx, .235+(p[1]-.235)*k-cy) < R_: k -= .01
            p[0] *= k; p[1] = .235+(p[1]-.235)*k
    c1, c2 = RASA[rasa]; A = _A(sc, M); A(rbox(.022, .20, .010, .004), T(0, .045, 0), '#e9cfa0'); A(ekstrusi(pts, .042, ('es', gigit)), np.eye(4), c1, spec=.4)
def bungkus_es(sc, M, rasa='cokelat', robek=0.):
    c1, c2 = RASA[rasa]; A = _A(sc, M); h = .34*(1-.62*robek); A(rbox(.17, h, .055, .022, 2), T(0, .05+h/2, 0), c1, spec=.6); A(rbox(.175, .022, .02, .006), T(0, .05, 0), '#fff6e6', spec=.6); A(rbox(.10, .10, .058, .02, 2), T(0, .05+h*.5, 0), '#fff6e6', spec=.6)
    if robek <= 0: A(rbox(.175, .022, .02, .006), T(0, .05+h, 0), '#fff6e6', spec=.6)

# ------------------------------------------------------------ benda lain
def tongkat(sc, M, h=.74):
    """Tongkat jalan; ujung karet di 0, pegangan di y=h mengarah +z."""
    A = _A(sc, M); A(cyl(.016, h, 12), T(0, h/2, 0), '#8a5a34', spec=.3); A(cyl(.022, .035, 12), T(0, .0175, 0), '#2b2b33'); A(cyl(.021, .15, 14, b=.006), T(0, h, .02)@RX(PI/2), '#5d3a20', spec=.3)
def kipas(sc, M, g=0., arah=0.):
    """Kipas angin duduk; tinggi .62, tiupan ke +z."""
    A = _A(sc, M); A(cyl(.14, .04, 28, .12, .01), T(0, .02, 0), '#f3f0ea'); A(cyl(.018, .30, 12), T(0, .19, 0), '#c9d3de'); K_ = T(0, .42, 0)@RY(arah); A(cyl(.055, .13, 18, b=.02), K_@T(0, 0, -.07)@RX(PI/2), '#f3f0ea')
    for i in range(4): A(rbox(.075, .145, .010, .004, 1, 1.35), K_@T(0, 0, .035)@RZ(g*19+i*PI/2)@T(0, .095, 0)@RY(.45), '#5fb3d8', cast=False)
    A(ball(16), K_@T(0, 0, .05)@S(.034, .034, .022), '#f3f0ea'); [A(torus(r, .006, 40, 6), K_@T(0, 0, z)@RX(PI/2), '#c9d3de', spec=.5, cast=False) for r, z in ((.195, .0), (.198, .035), (.195, .07), (.10, .085))]
    for i in range(16): A(cyl(.0032, .165, 5), K_@T(0, 0, .076)@RZ(i*PI/8)@T(0, .115, 0), '#c9d3de', cast=False)
def pengering(sc, M): A = _A(sc, M); A(cyl(.06, .20, 20, .05, .015), RX(PI/2), '#e8788a', spec=.4); A(cyl(.045, .06, 20, .035), T(0, 0, .12)@RX(PI/2), '#3a3f4a'); A(rbox(.05, .17, .06, .02, 2), T(0, -.12, -.02)@RX(.2), '#e8788a')
def tas_tari(sc, M):
    """Tas tari dengan selendang menyembul; alas di y=0."""
    A = _A(sc, M); A(rbox(.56, .30, .28, .13, 4), T(0, .15, 0), '#a14fb0', spec=.2); A(rbox(.565, .05, .285, .02, 2), T(0, .15, 0), '#ffd24a'); [A(torus(.12, .014, 24, 6), T(0, .30, q*.07)@RX(PI/2)@S(1.1, 1, .9), '#6f2f7d') for q in (-1, 1)]; A(rbox(.12, .24, .05, .02, 2), T(.20, .24, .13)@RX(.35)@RZ(.2), '#ffd24a'); A(rbox(.07, .20, .04, .015, 2), T(.27, .22, .13)@RX(.35)@RZ(-.15), '#e8604f')
def motor(sc, M, c='#d8443c'):
    """Motor bebek menghadap +x lokal; panjang 1.75, jok di y .62 dekat x=-.25."""
    A = _A(sc, M); hit = '#2b2b33'; prk = '#c9d3de'
    for x in (-.62, .66): A(torus(.225, .055, 32, 10), T(x, .28, 0)@RX(PI/2), hit); A(cyl(.17, .035, 24), T(x, .28, 0)@RX(PI/2), prk, spec=.6); A(cyl(.05, .13, 14), T(x, .28, 0)@RX(PI/2), '#7d8794')
    A(rbox(.62, .22, .22, .08, 3), T(-.38, .50, 0), c, spec=.5); A(rbox(.40, .13, .16, .05, 3), T(.02, .33, 0), '#5d6673', spec=.5); A(rbox(.13, .56, .30, .05, 3), T(.36, .52, 0)@RZ(.28), c, spec=.5); A(rbox(.66, .10, .25, .045, 3), T(-.34, .645, 0), hit, spec=.3)
    A(rbox(.30, .06, .16, .025, 2), T(.64, .55, 0)@RZ(-.15), c, spec=.5); [A(cyl(.022, .52, 10), T(.55, .52, q*.085)@RZ(.42), prk, spec=.6) for q in (-1, 1)]; A(rbox(.20, .17, .24, .07, 3), T(.42, .88, 0), c, spec=.5); A(ball(18), T(.515, .88, 0)@S(.045, .07, .09), '#fff3c4', emit=False, spec=1.)
    A(cyl(.018, .62, 10), T(.36, .95, 0)@RX(PI/2), prk, spec=.6); [A(cyl(.028, .13, 12), T(.36, .95, q*.27)@RX(PI/2), hit) for q in (-1, 1)]; [A(cyl(.008, .16, 6), T(.38, 1.04, q*.20), prk) for q in (-1, 1)]; [A(rbox(.02, .09, .13, .015, 2), T(.38, 1.15, q*.21), hit) for q in (-1, 1)]
    A(cyl(.045, .55, 14, .035), T(-.52, .26, .15)@RZ(PI/2), prk, spec=.7); A(rbox(.06, .06, .16, .02, 2), T(-.70, .55, 0), '#ff6a4a'); A(rbox(.02, .11, .17, .008), T(-.77, .43, 0), '#26242e'); A(cyl(.016, .26, 8), T(-.12, .14, .16)@RX(.35), prk)
def bingkai_foto(sc, M, w=.30, h=.38):
    A = _A(sc, M); A(rbox(w, h, .030, .012, 2), np.eye(4), '#8a5a34'); A(segi(w-.05, h-.05), T(0, 0, .0165), '#ffffff', tex=t_foto(), spec=.3, cast=False); A(rbox(.03, h*.8, .02, .005), T(0, -.02, -.07)@RX(.35), '#8a5a34')
def t_foto():
    """Potret Ibu Rini, dirender dengan mesin yang sama (sekali, lalu disimpan)."""
    if 'fotorini' in Tex.byname: return Tex.byname['fotorini']
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'aset', 'foto_rini.png'); return _simpan('fotorini', np.asarray(Image.open(p).convert('RGBA')))
def buat_foto():
    from pemain5 import ibu_rini
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'aset', 'foto_rini.png'); os.makedirs(os.path.dirname(p), exist_ok=True)
    s = Scene(); s.sky = (H('#8fb7a0'), H('#d9e6c8'), 0, 0); s.fog_den = 0; c = ibu_rini(); c.reset(); c.res = 512; c.face(eyes='senang'); c.hr = .06; c.build(s); s.add(rbox(6, 6, .1), T(0, 1, -1.4), '#b9d0b0', spec=0); y = 1.26
    im = finish(render(s, (0, y, 4.2), (0, y-.03, 0), 20, 400, 520, sres=2048)[0], s); Image.fromarray(im).save(p)
if __name__ == '__main__': buat_foto()
