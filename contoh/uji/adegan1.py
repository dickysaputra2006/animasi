"""Cerita uji: sembilan adegan pertama eps 1."""
from alat5 import *
from benda5 import _A
FA = dict(mouth='datar')
def bimo_berdiri(s, g, x=-.2, z=-1.30, yaw=PI, lihat=MA, ng=None, build=True, **muka):
    c = di(tk(bimo), x, z, yaw).napas(g, 1); c.face(mouth='datar'); c.face(**muka); c.hadap(lihat, 1) if lihat is not None else None
    if ng: ngomong(c, g, *ng)
    if build: c.build(s.sc)
    return c
def kursi_samping(s, k=0.): kursi_p(s.sc, lerp(1.35, DUDUK_T[0], k), lerp(-.75, DUDUK_T[1], k), PI+.5*(1-k))
@ad(0, -.3)
def s001(t, g, d):   # uang masuk gambar
    s = kios(); c = bimo_berdiri(s, g, .30, -1.38, build=False); k = ss(t, .05, .75); m = mix((.42, MEJA5_Y, -1.62), (.40, MEJA5_Y, -2.02), k); l = 1-ss(t, 1.25, 1.7)
    c.raih(kanan=m+V3(-.02, .055+.10*(1-l), .10+.12*(1-l)), kiri=(.62, .66, -1.74), maks=2.0); c.build(s.sc); uang(s.sc, T(*m)@RY(PI)); juru(s, g, TENGAH, .6); return s.cam((.52, 1.10, -3.15), (.38, .52, -1.85), 44, (.50, 1.20, -3.30), (.32, .72, -1.70), 46, t/d, g)
@ad(5)
def s002(t, g, d):   # Bimo diperkenalkan, matanya baru muncul di atas meja
    s = kios(); juru(s, g, MB); c = bimo_berdiri(s, g, by=.3); uang(s.sc, T(.40, MEJA5_Y, -2.02)@RY(PI)); return s.cam((1.15, 1.42, -3.95), (-.18, .88, -1.3), 38, k=t/d, g=g, fov2=34).fokus((-.2, 1, -1.3))
@ad(10)
def s003(t, g, d):   # dari samping: Bimo berdiri di depan meja
    s = kios('jumat', 'kanan', False); juru(s, g, MB+V3(0, .1, 0), by=.5); c = bimo_berdiri(s, g, build=False); k = ss(t, .1, .7); c.raih(kanan=mix((-.36, .74, -1.62), (.10, .68, -1.86), k), maks=2.3); c.build(s.sc); uang(s.sc, T(lerp(.12, .40, k), MEJA5_Y, lerp(-1.92, -2.02, k))@RY(PI/2)); return bidik(s, 'sisi', t/d, g, (1., 1.12), geser2=(0, .06, 0))
@ad(19)
def s004(t, g, d):
    s = kios(); juru(s, g, MB); c = bimo_berdiri(s, g, ng=(19, 26), by=.35); uang(s.sc, T(.40, MEJA5_Y, -2.02)@RY(PI)); return s.cam((1.15, 1.32, -3.95), (-.18, .92, -1.3), 33, k=t/d, g=g, fov2=28.5).fokus((-.2, 1, -1.3))
@ad(27)
def s005(t, g, d):   # kertas dimasukkan ke mesin tik
    s = kios(); a = ptk().napas(g); a.face(mouth='datar'); x, z = DUDUK_K; kursi_k(s.sc, x, z); a.pos = V3(x, 0, z); a.duduk_di(KT_T, KT_D); a.hadap((-.2, .85, -2.1)); q = ss(t, .5, 1.9); p = t*9 if .5 < t < 1.9 else 0; kn = V3(.115, .815+.02*math.sin(p), -2.12+.025*math.cos(p)); kn = mix((.0, .92, -2.18), kn, ss(t, .15, .5))
    a.raih(kanan=(-.40, .74, -2.42), kiri=kn, maks=2.4); a.build(s.sc); mesin_tik(s.sc, T(x, MEJA5_Y, -2.24)@RY(PI), kertas_=t_surat(0, False), naik=lerp(.03, .18, q)); uang(s.sc, T(.40, MEJA5_Y, -2.02)@RY(PI)); return s.cam((.95, 1.35, -.75), (-.12, .92, -2.55), 46, k=t/d, g=g, fov2=40)
@ad(34)
def s006(t, g, d):
    s = kios(); juru(s, g, MB+V3(0, .1, 0), ng=(34, 37), by=.4); bimo_berdiri(s, g); return bidik(s, 'A', t/d, g, (1., 1.06))
@ad(38)
def s007(t, g, d):   # "Ibu saya."
    s = kios(); juru(s, g, MB); bimo_berdiri(s, g, ng=(38, 39), by=.2, ba=-.1); return s.cam((1.0, 1.22, -3.95), (-.2, .95, -1.3), 29, k=t/d, g=g, fov2=25).fokus((-.2, 1, -1.3))
@ad(40)
def s008(t, g, d):   # jari berhenti satu sentimeter di atas tombol
    s = kios(); a = ptk().napas(g); a.hadap(MB, .5); a.face(mouth='datar', by=.6); h = lerp(.075, .010, ss(t, 0, .35)); mengetik(a, s.sc, g, 0, t_surat(0, False), .18, 0, henti=h+.0015*math.sin(t*22)*(t > .35)); uang(s.sc, T(.40, MEJA5_Y, -2.02)@RY(PI)); return s.cam((1.15, .93, -2.62), (-.20, .74, -2.36), 22, k=t/d, g=g, fov2=20)
@ad(44)
def s009(t, g, d):
    s = kios(); a = juru(s, g, mix((-.2, .8, -2.2), MB+V3(0, .1, 0), ss(t, .15, .6)), by=.3+.5*ss(t, .2, .6), open=1.1, mouth='datar', henti=.012); bimo_berdiri(s, g); return bidik(s, 'A', t/d, g, (1.1, 1.2))
