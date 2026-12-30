"""Tempat A05. Jalan + kios jadi satu dunia: dinding depan kios di z=0, dalam kios z -4.2..0, trotoar z 0..2.7, jalan z 2.8..8.4.
Dari depan (kamera di +z): gang di kiri kios (x -4.5..-2.6), kantor pos di kirinya lagi, halte di kanan (x 8). Rumah dan teras tersendiri."""
from benda5 import *
from benda5 import _A
from tempat import *
MEJA5_Y = .60; MEJA5 = (-.2, -2.10)                 # permukaan dan tengah meja kerja
KT_T, KT_D = .285, .20                             # kursi juru ketik
KP_T, KP_D = .26, .20                               # kursi plastik tamu
DUDUK_K = (-.2, -3.02); DUDUK_T = (-.2, -1.20)      # tengah kursi juru ketik (menghadap +z) dan kursi tamu (menghadap -z)
PINTU5 = (1.45, .62); JEND5 = (-.95, .98)           # tengah dan setengah lebar

def kursi_p(sc, x, z, ry=0., c='#e86a4f', geser=0.):
    """Kursi plastik tamu; menghadap +z lokal."""
    o = sc.own; sc.own = 'kursi'; M = T(x, 0, z)@RY(ry)@T(0, 0, -geser); A = lambda m, L, c_=c, **q: sc.add(m, M@L, c_, **q)
    A(rbox(.46, .045, .42, .02, 2), T(0, KP_T-.0225, -.01)); A(rbox(.46, .36, .045, .02, 2), T(0, KP_T+.24, -.245)@RX(-.10))
    for a in (-1, 1): A(rbox(.05, .14, .04, .015), T(a*.19, KP_T+.04, -.222)); [A(rbox(.05, KP_T-.03, .05, .015, 1, .8), T(a*.19, (KP_T-.03)/2, b*.17-.01)) for b in (-1, 1)]
    sc.own = o
def kursi_k(sc, x, z, ry=0.):
    """Kursi kayu juru ketik; menghadap +z lokal."""
    o = sc.own; sc.own = 'kursi'; M = T(x, 0, z)@RY(ry); A = lambda m, L, c_='#8a5a34', **q: sc.add(m, M@L, c_, **q)
    A(rbox(.48, .05, .40, .02, 2), T(0, KT_T-.025, 0), '#5d8a72'); A(rbox(.48, .16, .05, .02, 2), T(0, KT_T+.42, -.26)@RX(-.08), '#8a5a34')
    for a in (-1, 1): A(rbox(.05, .56, .045, .015), T(a*.20, KT_T+.24, -.245)@RX(-.06)); [A(rbox(.05, KT_T-.04, .05, .015), T(a*.19, (KT_T-.04)/2, b*.15)) for b in (-1, 1)]
    sc.own = o
def meja_kerja(sc):
    x, z = MEJA5; sc.add(rbox(1.75, .06, .78, .025, 2), T(x, MEJA5_Y-.03, z), '#a8774c'); [sc.add(rbox(.08, .54, .08, .02), T(x+a*.79, .27, z+b*.31), '#8a5a34') for a in (-1, 1) for b in (-1, 1)]; sc.add(rbox(1.5, .16, .03, .01), T(x, .46, z+.32), '#8a5a34')

HARI = dict(jumat='JUMAT', sabtu='SABTU', minggu='MINGGU')
def _dinding(S_, x, y, z, w, h, d, c, **q): S_.sc.add(rbox(w, h, d, .02), T(x, y, z), c, cast=False, spec=0, **q)
@functools.lru_cache(None)
def dunia(hari='jumat', tanpa='', jauh=True):
    """tanpa: dinding yang dilepas untuk kamera ('kanan', 'depan', 'belakang'), boleh digabung dengan koma."""
    S_ = Set(); s = S_.sc; r = random.Random(5); tn = tanpa.split(','); krem, hj = '#f6dfb4', '#7fb8a4'
    S_.flo(0, -.13, 20, 120, 110, 'rumput', .22); S_.flo(0, -.10, 5.6, 80, 5.6, 'aspal', .35); S_.flo(0, 0, 1.35, 80, 2.7, 'paving', .42); S_.box(0, -.045, 2.76, 80, .11, .16, '#f1efe8', .03); S_.flo(0, 0, 9.9, 80, 3.0, 'paving', .42); S_.box(0, -.045, 8.46, 80, .11, .16, '#f1efe8', .03)
    for i in range(-9, 10): s.add(plane(1.4, .12), T(i*3.2, -.094, 5.6), '#fff8e6', cast=False, spec=0)
    # kios: lantai, dinding belakang dan samping, langit-langit
    S_.flo(4.2 if 'kanan' in tn else 0, .006, -2.1, 13.6 if 'kanan' in tn else 5.2, 4.2, 'ubin', .42)
    if 'belakang' not in tn: _dinding(S_, 0, 1.6, -4.28, 5.3, 3.2, .16, krem); S_.box(0, .36, -4.18, 5.2, .72, .05, hj, .015, cast=False)
    for nm, sd in (('kiri', -1), ('kanan', 1)):
        if nm in tn: continue
        _dinding(S_, sd*2.60, 1.6, -2.1, .16, 3.2, 4.3, krem); S_.box(sd*2.50, .36, -2.1, .05, .72, 4.2, hj, .015, cast=False)
    s.add(rbox(5.4, .12, 4.5, .03), T(0, 3.24, -2.1), '#fff3dc', cast=False, spec=0)
    if 'depan' not in tn:   # dinding depan berlubang: jendela dan pintu terbuka
        px, pw = PINTU5; jx, jw = JEND5; F = '#e9b06a'; bag = [((-2.6+jx-jw)/2, 1.6, jx-jw+2.6, 3.2), ((jx+jw+px-pw)/2, 1.6, px-pw-jx-jw, 3.2), ((px+pw+2.6)/2, 1.6, 2.6-px-pw, 3.2), (jx, .36, 2*jw, .72), (jx, 2.72, 2*jw, .96), (px, 2.72, 2*pw, .96)]
        for x, y, w, h in bag: _dinding(S_, x, y, 0, w, h, .16, F)
        for x, y, w, h in ((jx, .74, 2*jw+.16, .08), (jx, 2.22, 2*jw+.12, .08), (jx-jw, 1.48, .08, 1.5), (jx+jw, 1.48, .08, 1.5), (jx, 1.48, .05, 1.46), (px-pw, 1.1, .08, 2.24), (px+pw, 1.1, .08, 2.24), (px, 2.22, 2*pw+.12, .08)): S_.box(x, y, 0, w, h, .22, '#fff6e6', .02, cast=False)
        S_.box(px+pw+.06, 1.08, .62, .06, 2.1, 1.16, '#4f8f7c', .02, cast=False); s.add(ball(12), T(px+pw+.0, 1.0, 1.06)@S(.035), '#e3c35a', spec=.8)
        s.add(rbox(3.2, .07, 1.05, .03), T(-.6, 2.62, .60)@RX(.30), '#ffffff', tex=tile_tex('tenda2'), tmode=2, tscale=.55, cast=False); S_.sign(0, 3.25, .16, 4.4, .80, 'JASA KETIK', '#2f6b4a', px=768, border='#fff3dc'); S_.box(0, 3.78, -.02, 5.4, .16, .40, '#c98a4a', .04, cast=False)
        pot(S_, -2.25, .38, .9); pot(S_, .42, .38, .8)
    # isi kios
    if 'belakang' not in tn:
        for y in (1.55, 2.12): S_.box(-1.15, y, -4.02, 2.1, .06, .34, '#8a5a34', .015, cast=False)
        for i in range(9): h = r.uniform(.26, .40); S_.box(-2.0+i*.115, 1.58+h/2, -4.04, .095, h, .26, r.choice(['#d8604f', '#4d8fe0', '#46a17b', '#e8b34a', '#8a62cf', '#f2ead8']), .01, cast=False)
        for i in range(3): S_.box(-.62+i*.0, 1.61+i*.07, -4.02, .42, .06, .28, ['#fffdf5', '#f3ead6', '#fffdf5'][i], .01, cast=False)
        for i in range(4): S_.box(-1.85+i*.48, 2.15+.13, -4.03, .40, .26, .28, ['#c98f5a', '#b57f4e'][i % 2], .02, cast=False); S_.box(-1.85+i*.48, 2.29, -3.88, .18, .08, .01, '#fff6e6', .004, cast=False)
        S_.sign(1.35, 1.95, -4.17, .86, .30, HARI[hari], '#c8413b', px=384); S_.box(1.35, 1.52, -4.17, .86, .60, .05, '#fffdf5', .01, cast=False)
        for i in range(21): S_.box(1.02+(i % 7)*.11, 1.70-(i//7)*.17, -4.14, .065, .075, .01, '#c8413b' if i % 7 == 6 else '#c9c2b4', .004, cast=False)
        s.add(cyl(.24, .05, 32), T(.38, 2.35, -4.16)@RX(PI/2), '#8a5a34', cast=False); s.add(cyl(.205, .06, 32), T(.38, 2.35, -4.155)@RX(PI/2), '#fffdf5', cast=False); s.add(rbox(.022, .16, .012, .004), T(.38, 2.35, -4.12)@RZ(-.5)@T(0, .07, 0), '#2b2b33', cast=False); s.add(rbox(.026, .11, .012, .004), T(.38, 2.35, -4.12)@RZ(-2.0)@T(0, .045, 0), '#2b2b33', cast=False)
    if 'kiri' not in tn:   # contoh surat dan rak di dinding kiri
        for i in range(6): z = -3.5+(i % 3)*.62; y = 2.30-(i//3)*.62; S_.box(-2.49, y, z, .03, .50, .40, '#fffdf5', .006, cast=False); [S_.box(-2.47, y+.16-.07*j, z, .01, .018, .28-.05*(j % 3), '#b8b2a6', .003, cast=False) for j in range(5)]; s.add(ball(8), T(-2.46, y+.22, z)@S(.02), '#e8604f', cast=False)
        S_.box(-2.28, .40, -2.8, .44, .80, 1.7, '#b57f4e', .02); [S_.box(-2.05, .40, -3.36+.56*i, .02, .62, .50, '#c98f5a', .01) for i in range(3)]; S_.box(-2.28, .88, -3.2, .30, .14, .40, '#fffdf5', .01); s.add(cyl(.09, .20, 16, .11), T(-2.28, .90, -2.55), '#4d8fe0'); [s.add(cyl(.010, .24, 6), T(-2.28+.03*math.cos(i*2), 1.05, -2.55+.03*math.sin(i*2))@RX(.1*math.sin(i)), ['#ffb52e', '#e8604f', '#2f3850', '#46a17b'][i % 4]) for i in range(5)]
    if 'kanan' not in tn: S_.sign(2.49, 1.95, -2.6, 1.3, .8, 'KETIK RAPI\nHATI TENANG', '#fff3dc', '#8a4a2c', ry=-PI/2, border='#c98a4a'); S_.box(2.30, .34, -3.3, .40, .68, .9, '#7fb8a4', .03); pot(S_, 2.25, -1.0, 1.1)
    meja_kerja(s)
    if jauh:
        # gang di kiri kios, kantor pos
        S_.flo(-3.55, .004, -5, 1.95, 10, 'semen', .5); S_.wall(-3.55, 1.6, -10, 1.9, 3.2, .2, '#ffffff', 'bata', .5); S_.wall(-2.72, 1.8, -5.4, .10, 3.6, 10.4, '#f0c890'); pot(S_, -3.1, -8.8, 1.2)
        for i in range(4): s.add(cyl(.006, 1.7, 5), T(-3.55, 2.9, -2.2-i*1.5)@RZ(PI/2), '#7d8794'); [S_.box(-4.0+j*.42, 2.66, -2.2-i*1.5, .30, .42, .02, ['#e87aa4', '#4d8fe0', '#ffd24a', '#ffffff', '#7ccb7a'][(i+j) % 5], .01) for j in range(3)]
        S_.box(-8.2, 2.2, -2.6, 7.3, 4.4, 5.2, '#f2a55c', .05, spec=0); S_.box(-8.2, 4.45, -2.5, 7.6, .24, 5.5, '#c86a34', .04, spec=0); S_.sign(-8.2, 3.45, .06, 5.2, .95, 'KANTOR POS', '#fff6e6', '#c85a28', px=768); [jendela(S_, -10.4+i*1.35, 1.65, .02, .95, 1.2) for i in range(5) if i != 2]
        S_.box(-7.7, 1.05, .04, 1.2, 2.1, .10, '#7a4a2c', .02); s.add(card(1.0, 1.9), T(-7.7, 1.02, .10), '#8fc4de', spec=.4); S_.box(-5.4, .62, .85, .46, .92, .42, '#d8443c', .10, k=3); S_.box(-5.4, .92, 1.065, .28, .05, .02, '#2b2b33', .01); s.add(cyl(.07, .2, 12), T(-5.4, .10, .85), '#6d2a26')
        # deretan kanan, halte
        W = ['#ffd98a', '#a8dcc0', '#f5c3da', '#b9c8f5', '#f7a58c']; B = ['#2f7fd0', '#8a55c4', '#c23f7a', '#1f9e78', '#e08a1f']
        if 'kanan' not in tn:
          for i, n in enumerate(('FOTOKOPI', 'ES TEH SEGAR', 'ROTI HANGAT', 'BENGKEL JAYA')): ruko(S_, 4.75+i*4.1, 0, 3.9, [5.4, 4.6, 6.2, 5.][i], W[i], n, B[i], seed=i+1, tenda='tenda' if i % 2 else 'tenda2')
        if 'seberang' not in tn:
          for i, n in enumerate(('APOTEK SEHAT', 'KOPI PAGI', 'KUE LAPIS', 'BUKU PINTAR', 'SALON CANTIK', 'PASAR MINI', 'JUS BUAH', 'OPTIK TERANG')): ruko(S_, -15+i*4.2, 11.6, 3.9, [5.0, 5.8, 4.6, 6.2][i % 4], W[(i*2+1) % 5], n, B[(i*3+1) % 5], ry=PI, seed=i+3, tenda='tenda2' if i % 2 else 'tenda')
        if 'kanan' not in tn: halte(S_, 8.0, 1.75); lampu(S_, 4.3, 2.35)
        [pohon(S_, x, z, .9, int(x*3)) for x, z in ((-6.6, 2.1), (12.6, 2.1), (-9, 9.4), (-1.6, 9.4), (5.8, 9.4), (13, 9.4)) if not (z > 9 and 'seberang' in tn) and not (x > 2 and 'kanan' in tn)]; lampu(S_, -10.8, 2.35)
        for x, h in ((-22, 9), (-15, 12), (-7, 10), (1, 13), (9, 10), (17, 12)): S_.box(x, h/2, -16, 6, h, 4, '#c9d9ea', .1, spec=0)
    s.sh_ext = 9; s.sh_cen = np.array([0, 1., 0.]); s.fog_den = .004
    if hari == 'jumat': s.sky = (H('#5fa3dc'), H('#ffe2b4'), .35, 0.); s.sun_dir = np.array([-.55, .72, .62]); s.sun_col = np.array([1., .86, .64])*1.72; s.sky_amb = np.array([.50, .52, .60]); s.gnd_amb = np.array([.42, .36, .30])
    if hari == 'sabtu': s.sky = (H('#6d7d92'), H('#aab6c3'), .75, 0.); s.fog = H('#aab6c3'); s.fog_den = .018; s.sun_dir = np.array([.2, .95, .5]); s.sun_col = np.array([.80, .88, 1.])*.80; s.sky_amb = np.array([.62, .68, .78]); s.gnd_amb = np.array([.42, .42, .44]); s.sat = 1.12
    if 'kanan' in tn: s.fog_den = 0
    if hari == 'minggu': s.sun_dir = np.array([.50, .85, .60]); s.sun_col = np.array([1., .95, .84])*1.78; s.sky_amb = np.array([.50, .57, .68])
    return s
def halte(S_, x, z):
    s = S_.sc; [S_.box(x+a*1.15, 1.2, z, .10, 2.4, .10, '#3d6ea5') for a in (-1, 1)]; S_.box(x, 2.45, z+.10, 2.8, .10, 1.25, '#3d6ea5', .04); S_.sign(x, 2.72, z+.10, 1.7, .42, 'HALTE', '#3d6ea5', px=384, border='#ffffff'); S_.box(x, .40, z-.05, 1.9, .08, .42, '#b57f4e', .03); [S_.box(x+a*.75, .18, z-.05, .08, .36, .34, '#5d6878') for a in (-1, 1)]
def bus(sc, x, z=4.35):
    """Bus kota sejajar jalan, pintunya di sisi trotoar (-z)."""
    o = sc.own; sc.own = 'latar'; A = _A(sc, T(x, -.10, z)); c = '#f2b134'; A(rbox(6.2, 2.1, 1.9, .22, 3), T(0, 1.45, 0), c, spec=.4); A(rbox(6.25, .22, 1.94, .05), T(0, .95, 0), '#ffffff'); A(rbox(6.22, .12, 1.92, .04), T(0, 2.40, 0), '#d8873a')
    for q in (-1, 1): [A(rbox(.86, .72, .04, .06, 2), T(-2.45+i*1.02, 1.85, q*.945), '#86b8d4', spec=.7) for i in range(6) if not (q < 0 and i == 1)]; [A(cyl(.36, .20, 24), T(a*2.0, .36, q*.84)@RX(PI/2), '#2b2b33') for a in (-1, 1)]; [A(cyl(.17, .22, 18), T(a*2.0, .36, q*.84)@RX(PI/2), '#c9d3de', spec=.6) for a in (-1, 1)]
    A(rbox(.86, 1.72, .05, .03), T(-1.43, 1.35, -.975), '#4a5564'); [A(rbox(.05, 1.0, 1.5, .02), T(q*3.10, 1.80, 0), '#86b8d4', spec=.7) for q in (-1, 1)]; [A(ball(14), T(-3.10, .85, q*.62)@S(.05, .12, .14), '#fff3c4') for q in (-1, 1)]; sc.own = o

# ================================================================ rumah
MJR = (.55, -.10)                    # tengah meja makan
TV5 = (-2.45, -2.05); FOTO5 = (-2.45, 1.485, -2.10)
@functools.lru_cache(None)
def rumah5(waktu='pagi', tanpa=''):
    """Ruang TV (kiri) menyatu dengan dapur (kanan). Dinding belakang z=-2.7. waktu: pagi, sore, subuh."""
    S_ = Set(); s = S_.sc; tn = tanpa.split(','); w = '#ffe8c4'; bw = '#8fbfae'; S_.flo(0, 0, 3.2, 8.6, 12.4, 'papan', .45)
    _dinding(S_, 0, 2.8, -2.80, 8.6, 5.6, .2, w); S_.box(0, .40, -2.68, 8.4, .80, .05, bw, .015, cast=False); S_.box(0, .83, -2.66, 8.4, .06, .08, '#ffffff', .02, cast=False)
    for nm, sd in (('kiri', -1), ('kanan', 1)):
        if nm not in tn: _dinding(S_, sd*4.2, 2.8, 3.2, .2, 5.6, 12.2, '#ffdfb0'); S_.box(sd*4.09, .40, .8, .05, .80, 7.2, bw, .015, cast=False)
    # ruang TV
    x, z = TV5; S_.box(x, .33, z, 1.7, .66, .62, '#b57f4e', .03); [S_.box(x+a*.42, .33, z+.32, .76, .50, .03, '#c98f5a', .015) for a in (-1, 1)]; S_.box(x, .98, z, .92, .62, .46, '#3a3f4a', .06, k=2); s.add(rbox(.72, .48, .03, .04, 3), T(x-.05, .99, z+.225), '#6f8fa2', spec=1.); [s.add(cyl(.025, .03, 12), T(x+.385, 1.12-.10*i, z+.235)@RX(PI/2), '#c9d3de') for i in range(3)]
    s.add(plane(2.6, 1.7), T(-2.3, .008, -.2), '#d8705a', cast=False, spec=0); s.add(plane(2.3, 1.4), T(-2.3, .011, -.2), '#f0c27a', cast=False, spec=0)
    kc = dict(pagi='#a9dcf5', sore='#ffd9a0', subuh='#26345f')[waktu]
    jendela(S_, -.70, 1.95, -2.67, 1.15, 1.15, kaca=kc); [S_.box(-.70+sd*.74, 1.92, -2.60, .30, 1.44, .08, '#e8907a', .03, cast=False) for sd in (-1, 1)]
    # dapur: meja dapur, kompor, rak piring
    S_.box(2.55, .36, -2.25, 2.7, .72, .78, '#f3ead6', .03); S_.box(2.55, .745, -2.25, 2.8, .06, .86, '#a8774c', .02); [S_.box(1.45+i*.55, .37, -1.85, .50, .58, .03, '#7fb8a4', .015) for i in range(5)]
    S_.box(3.25, .80, -2.25, .74, .07, .50, '#4a4e57', .02); [s.add(torus(.10, .014, 22, 6), T(3.25+a*.18, .85, -2.25), '#2b2b33') for a in (-1, 1)]; s.add(cyl(.15, .16, 24), T(3.43, .94, -2.25), '#c9d3de', spec=.6); s.add(cyl(.155, .02, 24), T(3.43, 1.03, -2.25), '#8d9db0', spec=.6); s.add(ball(10), T(3.43, 1.055, -2.25)@S(.025), '#2b2b33')
    S_.box(2.6, 1.85, -2.52, 2.4, .06, .34, '#8a5a34', .015, cast=False); [s.add(lathe([(0, 0), (.06, 0), (.10, .10), (.085, .10), (0, .03)], 20), T(1.75+i*.26, 1.88, -2.50), ['#ffffff', '#8fc7e8', '#ffd24a'][i % 3], cast=False) for i in range(4)]; [s.add(cyl(.075, .20, 18, .07), T(2.9+i*.22, 1.98, -2.52), ['#e8604f', '#46a17b', '#ffd24a'][i], cast=False) for i in range(3)]
    pot(S_, -3.75, -1.0, 1.25); s.fog_den = 0; s.sh_ext = 6; s.sh_cen = np.array([0, .8, -.4])
    if waktu == 'subuh': s.sky = (H('#1b2550'), H('#33407a'), 0, .6); s.sun_dir = np.array([.30, .95, .60]); s.sun_col = np.array([1., .80, .54])*1.10; s.sky_amb = np.array([.38, .40, .56]); s.gnd_amb = np.array([.34, .29, .30])
    elif waktu == 'sore': s.sun_dir = np.array([-.55, .75, .60]); s.sun_col = np.array([1., .84, .60])*1.60; s.sky_amb = np.array([.50, .51, .58]); s.gnd_amb = np.array([.44, .37, .30])
    else: s.sun_dir = np.array([.40, .88, .62]); s.sun_col = np.array([1., .93, .80])*1.55; s.sky_amb = np.array([.55, .58, .64]); s.gnd_amb = np.array([.46, .40, .34])
    return s
def meja5(sc, x=MJR[0], z=MJR[1]):
    sc.add(rbox(1.7, .06, .86, .025, 2), T(x, .57, z), '#a8774c'); [sc.add(rbox(.07, .54, .07, .02), T(x+a*.75, .27, z+b*.34), '#8a5a34') for a in (-1, 1) for b in (-1, 1)]; sc.add(rbox(.9, .010, .60, .004), T(x, .603, z), '#fff3d6', cast=False)
ANAK_T = [.54, .36, .18]            # tinggi teras dan dua anak tangga
@functools.lru_cache(None)
def teras(pagi=True):
    """Muka rumah: teras di y .54, dua anak tangga turun ke halaman di +z. Teras z -1.2..0, anak tangga z 0..45 dan .45..90."""
    S_ = Set(); s = S_.sc; S_.flo(0, 0, 6, 60, 60, 'rumput', .25); S_.flo(.0, .006, 5.2, 1.9, 8.6, 'paving', .45); w = '#ffe3b8'
    _dinding(S_, 0, 3.0, -1.32, 7.4, 6.0, .24, w); S_.box(0, .27, -.60, 7.4, .54, 1.2, '#d9c3a2', .03); S_.box(0, .535, -.60, 7.45, .03, 1.24, '#c8795a', .012)
    for i in (0, 1): h = ANAK_T[i+1]; S_.box(0, h/2, .225+.45*i, 2.5, h, .45, '#d9c3a2', .02); S_.box(0, h-.012, .235+.45*i, 2.54, .028, .46, '#c8795a', .012)
    S_.box(0, 1.55, -1.18, 1.25, 2.05, .10, '#ffffff', .03); S_.box(0, 1.53, -1.14, 1.05, 1.96, .08, '#4f8f7c', .03); s.add(ball(12), T(.40, 1.45, -1.07)@S(.04), '#e3c35a', spec=.8); [jendela(S_, sd*2.2, 1.75, -1.18, 1.2, 1.15) for sd in (-1, 1)]
    for sd in (-1, 1): S_.box(sd*3.35, 1.8, -.12, .14, 2.6, .14, '#ffffff', .02); pot(S_, sd*1.75, .32, 1.25); pohon(S_, sd*5.6, -.8, 1.15, 3+sd)
    s.add(rbox(8.0, .14, 2.2, .04), T(0, 3.22, -.45)@RX(.16), '#c86a4a', cast=False)
    for i in range(-8, 9): 
        if abs(i) > 2: S_.box(i*.62, .36, 4.2, .12, .72, .05, '#ffffff', .02)
    [S_.box(sd*3.4, .50, 4.2, 3.9, .07, .05, '#ffffff', .02) for sd in (-1, 1)]
    s.sh_ext = 6.5; s.sh_cen = np.array([0, .8, .6])
    if pagi: s.sky = (H('#6fb4ea'), H('#ffe9c8'), .5, 0.); s.sun_dir = np.array([.55, .62, .62]); s.sun_col = np.array([1., .88, .68])*1.70
    return s
