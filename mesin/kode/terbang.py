"""Gerak melayang cerita Roland: naik pelan, mengambang, hanyut, lalu jatuh "gedebuk" sampai terduduk.
Semua hanya bergantung pada waktu global g, jadi bingkai mana pun bisa dirender sendiri-sendiri.
Urutan: atur posisi dan wajah, panggil melayang(), tambah pose lain, build(sc), lalu gedebuk(sc, ...)."""
from tokoh import *
G_ = 15.                                    # percepatan jatuh (m/dtk2), sedikit lebih cepat dari asli supaya lucu
def lama_jatuh(h): return math.sqrt(2*h/G_)
def tinggi(g, naik, h, lama=1.1, tiba=None, ph=0., ayun=.06, alas=0.):
    """Tinggi di atas alas. naik = detik lepas dari tanah; tiba = detik menyentuh tanah (samakan dengan kata "Gedebuk")."""
    def apung(q): k = clamp((q-naik)/lama); e = k*k*(3-2*k); return h*(e+.06*math.sin(PI_*k)*k)+ayun*e*math.sin((q-naik)*2.1+ph)
    if tiba is not None:
        if g >= tiba: return 0.
        y0 = apung(tiba-lama_jatuh(h)); t0 = tiba-lama_jatuh(max(.01, y0)); y0 = apung(t0); q = clamp((g-t0)/(tiba-t0)) if g > t0 else 0.
        if g > t0: return y0*(1-q*q)
    return max(0., apung(g)) if g > naik else 0.
PI_ = math.pi
def melayang(c, g, naik, h, lama=1.1, tiba=None, ph=0., ayun=.06, alas=0., bangun=None, gaya='kaget', duduk=True, miring=0.):
    """Atur tinggi dan pose tokoh. gaya: 'kaget' tangan mengepak, 'tenang' mengambang santai, 'anggun' lengan di samping, None = tangan tidak diatur, atau (gaya1, gaya2, q) = campuran.
    duduk: mendarat terduduk; bangun = detik mulai berdiri lagi. alas = tinggi lantai pendaratan. Mengembalikan tinggi sekarang."""
    y = tinggi(g, naik, h, lama, tiba, ph, ayun); c.pos[1] = alas+y; c.lantai = alas; k = clamp(y/.45); jatuh = tiba is not None and g > tiba-lama_jatuh(h); udara = y > 0 and g > naik
    if naik-.12 < g < naik+.10: c.sq *= 1-.05*bump(g, naik-.12, naik+.10)
    c.terbang = bool(udara or (tiba is not None and abs(g-tiba) < .10))
    if k > 0:                                # kaki menggantung dan mengayuh pelan; peralihan ke pose jatuh .12 detik supaya tangan tidak meloncat
        J = ss(g, tiba-lama_jatuh(h), tiba-lama_jatuh(h)+.12) if jatuh else 0.; r_ = .35 if c.rok else 1; dua = gaya if isinstance(gaya, tuple) else (gaya, gaya, 0.)
        def kaki(z): q = lambda f: math.sin(g*f+ph+z); biasa = lerp(q(6.5 if dua[0] == 'kaget' else 2.6), q(6.5 if dua[1] == 'kaget' else 2.6), dua[2]); return lerp(.34*biasa, .7*q(15), J)*r_
        a, b = kaki(0), kaki(2.4); c.fR = (.02*k, .05*k+.10*k*max(0, a), (-.05+.30*a)*k); c.fL = (.02*k, .05*k+.10*k*max(0, b), (-.05+.30*b)*k)
        c.tilt += (.06*math.sin(g*1.3+ph)+miring)*k; c.guling += .07*math.sin(g*1.05+ph*1.7)*k
        def lengan(n): return {'kaget': (.62, .12+.22*math.sin(g*13+ph), .16), 'tenang': (.46, -.62+.07*math.sin(g*2+ph), .22), 'anggun': (.72, -.18+.10*math.sin(g*2+ph), .20)}[n]
        if gaya: p = tuple(lerp(u, v, dua[2]) for u, v in zip(lengan(dua[0]), lengan(dua[1]))); p = tuple(lerp(u, v, J) for u, v in zip(p, (.62, .62+.22*math.sin(g*26+ph), .16))); c.hR = tuple(lerp(u, v, k) for u, v in zip(c.hR, p)); c.hL = tuple(lerp(u, v, k) for u, v in zip(c.hL, p))
    if duduk and tiba is not None and g > tiba-.30:      # menekuk jadi duduk di udara, terduduk, lalu berdiri
        c.duduk_di(.03 if c.rok else .01, 0., berdiri=0.); c.kduduk = ss(g, tiba-.28, tiba-.02)*(1-(ss(g, bangun, bangun+.55) if bangun else 0)); c.melompat = True; q = 1-c.kduduk; c.tilt *= q; c.guling *= q
    if tiba is not None and g >= tiba:
        u = g-tiba; c.sq *= 1-.24*math.exp(-u*9)*math.cos(u*24); 
        if gaya and c.kduduk > .5 and duduk: e = ss(u, 0, .16); p = (.42, -.80, -.06); z = (.62, .62, .16); c.hR = tuple(lerp(a, b, e) for a, b in zip(z, p)); c.hL = c.hR
    return y
def gedebuk(sc, p, g, tiba, kuat=1., bintang=None):
    """Debu, kerikil dan bintang di titik jatuh p, mulai detik tiba. Panggil juga sebelum tiba: tidak menggambar apa pun."""
    u = g-tiba
    if u < 0 or u > 1.5: return
    for i in range(14):
        a = i*6.283/14+.2; q = 1-(1-clamp(u/.9))**3; r = .30+.85*q*kuat*(1+.18*math.sin(i*2.3))
        if u < .9: sc.sprite((p[0]+math.cos(a)*r, p[1]+.08+.26*q*kuat*(1+.5*math.sin(i*1.7)), p[2]+math.sin(a)*r*.85), (.13+.22*q)*kuat, '#eadfca', .62*(1-u/.9))
    o = sc.own; sc.own = 'latar'
    for i in range(9):
        a = i*2.4; v = 1.1+.7*((i*37) % 10)/10; y = 2.6*kuat*u*(1-((i*13) % 7)/14)-6*u*u
        if y > 0: sc.add(rbox(.05, .05, .05, .012), T(p[0]+math.cos(a)*(.3+v*u), p[1]+y+.02, p[2]+math.sin(a)*(.3+v*u))@RY(a+u*9)@RX(u*11), '#b9a98c', cast=False)
    if bintang is not None and .12 < u:      # bintang kecil mengitari kepala (bintang = titik atas kepala)
        k = ss(u, .12, .3)*(1-ss(u, 1.2, 1.5))
        for i in range(4): a = i*PI_/2+u*5; sc.add(_bintang(), T(bintang[0]+.40*math.cos(a), bintang[1]+.10+.03*math.sin(a*2), bintang[2]+.40*math.sin(a))@S(.085*k+1e-3), '#ffd21f', cast=False, emit=True)
    sc.own = o
def _bintang():
    if 'bintang3d' not in Lib.cache:
        P = [(0, 0, .28), (0, 0, -.28)]; F = []
        for i in range(10): r = 1. if i % 2 == 0 else .45; P.append((r*math.sin(i*PI_/5), r*math.cos(i*PI_/5), 0))
        for i in range(10): a, b = 2+i, 2+(i+1) % 10; F += [(0, b, a), (1, a, b)]
        P = np.array(P, float); Q = P[np.array(F)].reshape(-1, 3); n = np.cross(Q[1::3]-Q[::3], Q[2::3]-Q[::3]); n /= np.linalg.norm(n, axis=1)[:, None]
        Lib.cache['bintang3d'] = Lib.add(Q, np.repeat(n, 3, 0), np.zeros((len(Q), 2)), np.arange(len(Q)).reshape(-1, 3), np.ones(len(F), bool))
    return Lib.cache['bintang3d']
def angin(sc, g, a, b, pusat=(0, 4., -4.), ruang=(9., 6., 14.), n=26, arah=-1, celah=0.):
    """celah = lebar kosong di kiri dan kanan pusat, supaya garis tidak menembus tokoh. Garis angin putih bertiup ke arah -z (atau +z), antara detik a dan b."""
    k = ss(g, a, a+.3)*(1-ss(g, b-.4, b)) if a < g < b else 0
    if k <= 0: return
    r = random.Random(7); o = sc.own; sc.own = 'latar'
    for i in range(n):
        x, y, z0, v, L = r.uniform(-.5, .5), r.uniform(-.5, .5), r.random(), r.uniform(.55, .9), r.uniform(1.0, 2.2); q = (z0+(g-a)*v) % 1.; e = math.sin(math.pi*q)*k; x_ = x*ruang[0]; x_ += math.copysign(celah, x_)
        for j in range(5): w = (j/4-.5)*L; sc.add(rbox(.030, .030, 1., .012), T(pusat[0]+x_+.16*math.sin(q*9+j*.6+i), pusat[1]+y*ruang[1]+.10*math.sin(q*7+j*.8+i*2), pusat[2]+arah*(q-.5)*ruang[2]+w)@S(e+1e-3, e+1e-3, L*.27), '#ffffff', cast=False, emit=True)
    sc.own = o
import random
