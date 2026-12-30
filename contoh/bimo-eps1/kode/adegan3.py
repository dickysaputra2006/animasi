"""A05 bagian 3: Sabtu hujan dan Minggu cerah (kata 688-1087)."""
from adegan2 import *
from cuaca import payung
def hujan_luar(s, g, n=170, deras=1.): hujan5(s.sc, g, s.eye, x=(-3.2, 3.2), z=(.5, 6), n=int(n*deras))
def sab(tanpa='', jauh=True): return kios('sabtu', tanpa, jauh)
def payung_basah(s): payung(s.sc, T(2.05, .92, .95)@RX(PI)@RZ(.10), r=.80, buka=.13, c=('#e84d3d', '#fff6e6'), gagang=.80)
@ad(688)
def s201(t, g, d):   # Sabtu sore, hujan
    s = Shot(dunia, 'sabtu'); q = t*.85; c = di(tk(laras), 3.75-q, 2.45-.10*q, -PI/2-.08).napas(g); c.jalan(q); c.face(mouth='datar'); py = pakai_payung(c, s.sc, 1., x=.74, r=1.0); s.sc.sh_cen = V3(3, 1, 1); s.cam((1.2, 1.7, 8.0), (2.85, 1.35, 1.6), 42, (.9, 1.6, 7.4), (2.0, 1.30, 1.6), 40, t/d, g); hujan5(s.sc, g, s.eye, x=(-2, 7), z=(.5, 7.5), n=420, pay=(py,), kepala=(c,)); return s
@ad(694)
def s202(t, g, d):   # amplop cokelat di tangannya
    s = sab('belakang'); c = di(tk(laras), 1.40, -.55, PI+.15).napas(g); c.face(mouth='datar'); c.hadap((0, 1.1, -2.6), .6); f, e = arah(c); m = c.pos+f*.50+V3(0, .80, 0); c.raih(kanan=m+e*.16, kiri=m-e*.16, maks=1.8); c.build(s.sc)
    with c.memegang(s.sc): amplop(s.sc, sumbu(m+f*.02, -e, V3(0, 1, 0), f)@RY(0.)@RX(-.2))
    payung_basah(s); juru(s, g, V3(1.3, 1.4, -.6), .8, naik=.05); s.cam((.75, 1.55, -4.1), (1.38, 1.02, -.6), 42, (.85, 1.35, -3.3), (1.40, .86, -.6), 34, ss(t/d, .15, 1.), g); hujan_luar(s, g); return s
@ad(704)
def s203(t, g, d):
    s = sab(); c = di(tk(laras), 1.40, -.75, PI+.25).napas(g); c.face(mouth='sedih', by=.4); c.hadap(MA, .7); ngomong(c, g, 704, 707); f, e = arah(c); m = c.pos+f*.50+V3(0, .84, 0); c.raih(kanan=m+e*.16, kiri=m-e*.16, maks=1.8); c.build(s.sc)
    with c.memegang(s.sc): amplop(s.sc, sumbu(m+f*.02, -e, V3(0, 1, 0), f)@RX(-.2))
    payung_basah(s); s.cam((.55, 1.58, -4.1), (1.36, 1.18, -.8), 36, k=t/d, g=g, fov2=32); hujan_luar(s, g); return s
@ad(708)
def s204(t, g, d): s = sab(); a = juru(s, g, V3(1.3, 1.4, -.8), .8, mouth='senyum', naik=.05) if False else None; b = ptk().napas(g); b.hadap(V3(1.2, 1.35, -.8), .85); b.face(mouth='senyum'); b.hp += .16*max(0, math.sin(t*8))*(t < 1.0); mengetik(b, s.sc, g, 0, t_surat(0, False), .05, 0, henti=.03); return bidik(s, 'A', t/d, g, (1.02, 1.06))
@ad(710)
def s205(t, g, d):   # duduk di kursi yang sama, kakinya menapak
    s = sab('kanan', False); k = ss(t, .5, 1.1); juru(s, g, ML, naik=.05); kursi_p(s.sc, DUDUK_T[0], DUDUK_T[1], PI, geser=.62-.20*k); c = di(tk(laras), DUDUK_T[0], -1.36, PI).napas(g, 1); c.hadap(MA, .9); c.face(mouth='datar'); c.hR = (.1, -.62, .4); c.raih(kiri=(.04, .80, DUDUK_T[1]+.62-.20*k+.14), maks=2.4); c.lean -= .05; c.build(s.sc); return bidik(s, 'sisi', t/d, g, (.94, .99), geser=(0, .02, .42))
@ad(715, .1)
def s206(t, g, d): s = sab('kanan', False); tamu(s, g, laras); return s.cam((1.9, .42, -2.0), (-.15, .26, -1.40), 34, k=t/d, g=g, fov2=30)
def amplop_meja(s, dx=0.): amplop(s.sc, T(.42+dx, MEJA5_Y+.012, -1.98)@RY(PI+.1)@RX(-PI/2))
@ad(718)
def s207(t, g, d):
    s = sab(); juru(s, g, ML, naik=.05); tamu(s, g, laras, ng=(718, 720), mouth='sedih', ba=.4); amplop_meja(s); bidik(s, 'L', t/d, g, (1.02, 1.08), fokus=ML); hujan_luar(s, g, 120); return s
@ad(721)
def s208(t, g, d):
    s = sab(); juru(s, g, ML, naik=.05); tamu(s, g, laras, ng=(721, 726), mouth='sedih', ba=.5, lihat=mix(ML+V3(.6, -.5, -.9), MA, ss(t, .8, 1.3))); amplop_meja(s); bidik(s, 'L2', t/d, g, (1.02, 1.10)); hujan_luar(s, g, 120); return s
@ad(727)
def s209(t, g, d):   # surat ditarik dari amplop
    s = sab(); a = ptk().napas(g); x, z = DUDUK_K; kursi_k(s.sc, x, z); a.duduk_di(KT_T, KT_D); a.hadap((0, .8, -2.2), .9); a.face(mouth='datar'); k = ss(t, .25, 1.1); e_ = V3(-.02, .74, -2.02); m = e_+V3(.02, .06+.17*k, 0); a.raih(kanan=e_+V3(-.18, -.02, -.02), kiri=m+V3(.15, .02, -.03), maks=2.5); a.build(s.sc); kertas(s.sc, T(*m)@RY(PI)@RX(-.12), t_surat(basah=.9), .28, .38, balik=t_polos()); amplop(s.sc, T(*(e_+V3(0, 0, .012)))@RX(.12), 1.); amplop(s.sc, T(*(e_+V3(0, 0, -.022)))@RX(.12), 0) if False else None; mesin_tik(s.sc, T(-.68, MEJA5_Y, -2.10)@RY(PI)); tamu(s, g, laras); return s.cam((1.15, 1.45, -.45), (-.08, .98, -2.6), 42, k=t/d, g=g, fov2=37)
def surat_pov(s, g, t, d, y0, y1, f0, f1, tx=None, x0=.0, x1=.0):
    """Surat dipegang juru ketik, dari matanya."""
    M = T(-.10, 1.02, -2.28)@RY(PI)@RX(-.42); q = lambda x, y_, z_=0.: (M@np.array([x, y_, z_, 1]))[:3]; mesin_tik(s.sc, T(-.70, MEJA5_Y, -2.10)@RY(PI)); pov(s, g, tangan=(q(-.165, -.10, .02), q(.165, -.10, .02)), mesin=None); kertas(s.sc, M, tx if tx is not None else t_surat(basah=.9), .30, .41, lengkung=.012, balik=t_polos()); a, b = q(x0, y0), q(x1, y1); n = M[:3, 2]; return s.cam(a+n*.95, a, f0, b+n*.95, b, f1, t/d, g)
BASAH_Y = .41*(.5-500/760)
@ad(731)
def s210(t, g, d): s = sab(); tamu(s, g, laras, mouth='sedih'); return surat_pov(s, g, t, d, -.02, BASAH_Y, 37, 26, x0=.0, x1=.0)     # huruf yang luntur
def baca(s, g, ng=None, kepala=None, tx=None, angkat=0., **muka):
    a = ptk().napas(g, 1); x, z = DUDUK_K; kursi_k(s.sc, x, z); a.duduk_di(KT_T, KT_D); a.face(mouth='datar'); a.face(**muka); a.hadap(kepala if kepala is not None else V3(-.2, .92, -2.25), .8)
    if ng: ngomong(a, g, *ng)
    M = pegang_kertas(a, s.sc, tx if tx is not None else t_surat(basah=.9), balik=t_balik(), maju=.62, tinggi=.93+angkat, miring=.55); return a
@ad(744)
def s211(t, g, d): s = sab('kanan', False); baca(s, g); tamu(s, g, laras, mouth='sedih', ba=.4); return bidik(s, 'sisi', t/d, g, (1.08, 1.16), geser=(0, .04, 0))
@ad(747)
def s212(t, g, d): s = sab(); baca(s, g, (747, 761)); return bidik(s, 'A', t/d, g, (1.04, 1.08))
def baris_y(i): return .41*(.5-(58+34*i)/760)
@ad(750)
def s213(t, g, d): s = sab(); tamu(s, g, laras); return surat_pov(s, g, t, d, baris_y(3), baris_y(4.5), 35, 32)
@ad(756, 0)
def s214(t, g, d):
    s = sab(); baca(s, g); tamu(s, g, laras, mouth='sedih', ba=.5, by=.3); bidik(s, 'L', t/d, g, (1.02, 1.08), fokus=ML); hujan_luar(s, g, 120); return s
@ad(762)
def s215(t, g, d): s = sab(); baca(s, g, (747, 775)); return bidik(s, 'A2', t/d, g, (1.04, 1.12))
@ad(768)
def s216(t, g, d):   # Ibu Rini di atas televisi
    s = Shot(rumah5, 'pagi'); bingkai_foto(s.sc, T(*FOTO5)); return s.cam((-2.15, 1.62, .9), (-2.45, 1.40, -2.1), 32, (-2.35, 1.55, -.2), (-2.45, 1.47, -2.1), 26, t/d, g)
@ad(776)
def s217(t, g, d):
    s = sab(); baca(s, g); c = tamu(s, g, laras, mouth='sedih', ba=.6, build=False); c.build(s.sc); bidik(s, 'L2', t/d, g, (1.06, 1.16)); hujan_luar(s, g, 120); return s
@ad(785)
def s218(t, g, d):   # dulu punya dua-duanya
    s = Shot(teras); c = di(tk(ibu_rini), -.55, 1.5, .18).napas(g); a = di(tk(laras, 'lama', warna='#9fd0c0'), .72, 1.45, -.18).napas(g, 1); b = di(tk(kecil), .08, 1.95, 0).napas(g, 2); b.pos[1] += .09*abs(math.sin(t*5)); b.lantai = b.pos[1]; [k.face(eyes='senang', mouth='tawa', mo=.4) for k in (a, b)]; c.face(eyes='senang', mouth='senyum')
    b.hR = (.55, .55, .2); b.hL = (.55, .55, .2); b.build(s.sc); c.raih(kanan=b.tangan[-1]+V3(-.02, .02, -.02), maks=1.9); a.raih(kiri=b.tangan[1]+V3(.02, .02, -.02), maks=1.9); c.build(s.sc); a.build(s.sc); return s.cam((.1, 1.45, 7.3), (.08, 1.02, 1.6), 41, k=t/d, g=g, fov2=36)
@ad(790)
def s219(t, g, d):
    s = sab(); baca(s, g); k = ss(t, .1, .8); c = tamu(s, g, laras, mouth='sedih', ba=.6, build=False, lihat=mix(MA, (-.2, .55, -1.8), k), eyes='tutup' if t > .7 else 'titik'); c.build(s.sc); bidik(s, 'L', t/d, g, (1.08, 1.12), fokus=ML); hujan_luar(s, g, 120); return s
@ad(792)
def s220(t, g, d): s = sab(); tamu(s, g, laras, mouth='sedih'); return surat_pov(s, g, t, d, -.03, BASAH_Y-.01, 28, 25)
def makan_pulang(s, g, t, laras_diam=True, sore=False, tatap=0.):
    x, z = MJR; kursi_p(s.sc, x-.42, z-.78, 0, '#4d8fe0'); b = di(tk(bapak5), x-.42, z-.78).napas(g, 1); b.duduk_di(KP_T, KP_D); return b
@ad(797, -.15)
def s221(t, g, d):   # Laras menyuguhkan nasi
    s = Shot(rumah5, 'pagi'); x, z = MJR; b = makan_pulang(s, g, t); b.hadap((x-.35, .6, z)); b.face(mouth='senyum'); b.raih(kanan=(x-.22, .67, z-.24), kiri=(x-.70, .67, z-.24), maks=1.9); b.build(s.sc); meja5(s.sc); tongkat(s.sc, T(x-1.05, 0, z-.55)@RZ(.14)); k = ss(t, .8, 1.7); m = mix((x+.45, .80, z-.35), (x-.10, .645, z-.08), k); mu = ss(t, 1.8, 2.5); c = di(tk(laras, 'rumah'), x+.66, z-.80, -.35).napas(g); c.hadap((x-.42, 1.1, z-.6), .7); c.face(mouth='senyum'); p = mix(m+V3(.14, .03, -.10), (x+.40, .62, z-.42), mu); c.raih(kiri=p, kanan=mix(m+V3(.24, .03, .02), (x+.86, .60, z-.45), mu), maks=2.1); c.build(s.sc); piring(s.sc, T(*(m-V3(0, .04, 0)))); s.sc.add(ball(18), T(*(m-V3(0, .012, 0)))@S(.085, .055, .085), '#fffdf4', spec=0)
    return s.cam((x+.1, 1.6, z+5.0), (x+.05, 1.02, z-.4), 42, k=t/d, g=g, fov2=38)
def berdiri_menunggu(s, g, t, waktu_, senyum=True, makan=True, nengok=0.):
    x, z = MJR; b = makan_pulang(s, g, t); c = di(tk(laras, 'rumah'), x+.66, z-.80, -.35).napas(g); u = .5-.5*math.cos(t*3.4) if makan else 0.; sd = mix((x-.52, .72, z-.20), b.di_wajah(0, -.24, .13)-V3(0, .02, 0), u); b.hadap(mix((x-.35, .6, z), c.titik('mata'), nengok), .9*(1-.5*u*(nengok < .1))); b.face(mouth='o' if u > .75 and makan else ('datar' if nengok > .3 else 'kunyah'), mo=.5+.5*math.sin(t*12) if makan else .3)
    b.raih(kiri=sd+V3(-.03, -.03, -.02), kanan=(x-.22, .67, z-.24), maks=2.1); b.build(s.sc); meja5(s.sc); piring(s.sc, T(x-.35, .60, z-.08)); s.sc.add(ball(18), T(x-.35, .632, z-.08)@S(.085, .045, .085), '#fffdf4', spec=0); tongkat(s.sc, T(x-1.05, 0, z-.55)@RZ(.14)); c.hadap((x-.42, 1.1, z-.6), .75); c.face(mouth='senyum' if senyum else 'datar'); c.hR = c.hL = (-.42, -.62, .42); c.build(s.sc); s.sc.add(cyl(.045, .10, 16, .05), T(x-.05, .65, z-.02), '#cfe6f2', spec=.6); return b, c
@ad(809)
def s222(t, g, d):   # berdiri di sebelah meja menunggu Bapak selesai
    s = Shot(rumah5, 'pagi'); berdiri_menunggu(s, g, t, 0); x, z = MJR; return s.cam((x-.2, 1.5, z+4.2), (x+.12, 1.02, z-.5), 42, (x+.5, 1.45, z+3.3), (x+.45, 1.05, z-.6), 38, t/d, g)
@ad(819)
def s223(t, g, d):
    s = Shot(rumah5, 'pagi'); berdiri_menunggu(s, g, t, 0); x, z = MJR; return s.cam((x-1.0, 1.35, z+3.0), (x-.38, .98, z-.7), 38, k=t/d, g=g, fov2=35)
@ad(824)
def s224(t, g, d):   # besoknya begitu lagi
    s = Shot(rumah5, 'sore'); berdiri_menunggu(s, g, t+.6, 0); x, z = MJR; return s.cam((x-.2, 1.5, z+4.2), (x+.12, 1.02, z-.5), 42, k=t/d, g=g, fov2=41)
@ad(827)
def s225(t, g, d):   # lama-lama berhenti bertanya
    s = Shot(rumah5, 'subuh'); s.sc.points.append((.2, 2.2, .6, 1.2, .95, .62, 4.5)); berdiri_menunggu(s, g, t, 0, False, False, bump(t, .2, 1.6)); x, z = MJR; return s.cam((x-.2, 1.5, z+4.2), (x+.12, 1.02, z-.5), 41, k=t/d, g=g, fov2=36)
@ad(831)
def s226(t, g, d):   # memasak sambil duduk
    s = Shot(rumah5, 'pagi'); x, z = 3.0, -1.26; s.sc.add(cyl(.17, .05, 20), T(x, .50, z), '#8a5a34'); o = s.sc.own; s.sc.own = 'kursi'; s.sc.add(rbox(.46, .05, .40, .02, 2), T(x, .485, z), '#8a5a34'); [s.sc.add(rbox(.05, .46, .05, .015), T(x+a*.18, .23, z+b*.15), '#6d4527') for a in (-1, 1) for b in (-1, 1)]; s.sc.own = o; del s.sc.mesh[-6:-5]; [getattr(s.sc, k).__delitem__(slice(-6, -5)) for k in ('M', 'col', 'tex', 'tmode', 'tscale', 'flag', 'spec', 'owner', 'part')]
    c = di(tk(bapak5), x, z, PI).napas(g); c.duduk_di(.51, .245); c.lantai = 0; c.hadap((x+.1, .9, z-.8), .6); c.yaw = PI+.62; c.face(mouth='senyum'); p = V3(x+.02, .865, -2.20); w = t*5; m = p+V3(.16+.03*math.sin(w), .16, .16+.03*math.cos(w)); c.raih(kanan=m, kiri=(x+.32, .90, -1.98), maks=2.2) if False else c.raih(kiri=m, kanan=(x-.34, .88, -1.86), maks=2.5); c.build(s.sc); s.sc.add(cyl(.15, .05, 28, .17, .01), T(*p), '#3a3f4a', spec=.4); s.sc.add(cyl(.013, .26, 8), T(*(p+V3(-.05, .03, .24)))@RX(PI/2)@RZ(0), '#2b2b33'); s.sc.add(ball(18), T(*(p+V3(.02, .028, 0)))@S(.08, .018, .075), '#fff6e6'); s.sc.add(ball(14), T(*(p+V3(.02, .045, 0)))@S(.032, .018, .032), '#ffb52e'); M, L = bone(p+V3(.02, .05, .02), m, V3(0, 0, 1)); s.sc.add(cyl(.009, L, 8), M, '#c9d3de', spec=.6); tongkat(s.sc, T(x-.62, 0, -1.72)@RX(-.10)); uap_(s, p, g); return s.cam((x-3.1, 1.60, z+1.35), (x-.05, 1.10, z-.20), 40, k=t/d, g=g, fov2=36)
def uap_(s, p, g):
    for i in range(6): q = (g*.42+i/6) % 1.; s.sc.sprite((p[0]+.05*math.sin(q*7+i*2), p[1]+.05+q*.5, p[2]), .05+.10*q, '#ffffff', .20*math.sin(q*PI))
@ad(840)
def s227(t, g, d):   # jam empat pagi
    s = Shot(rumah5, 'subuh'); x, z = 2.1, -1.32; s.sc.points.append((x-.3, 2.1, -1.9, 1.5, 1.15, .70, 3.2)); y = 2.42; X = 1.28; s.sc.add(cyl(.27, .05, 36), T(X, y, -2.66)@RX(PI/2), '#e8604f', cast=False); s.sc.add(cyl(.235, .06, 36), T(X, y, -2.655)@RX(PI/2), '#ffffff', cast=False); [s.sc.add(rbox(.018, .04, .01, .003), T(X, y, -2.62)@RZ(i*PI/6)@T(0, .20, 0), '#8d95a5', cast=False) for i in range(12)]; s.sc.add(rbox(.024, .17, .012, .005), T(X, y, -2.612)@T(0, .075, 0), '#1c1a22', cast=False); s.sc.add(rbox(.032, .12, .012, .005), T(X, y, -2.612)@RZ(-PI*2/3)@T(0, .05, 0), '#1c1a22', cast=False)
    c = di(tk(laras, 'rumah'), x, z, PI).napas(g); w = .05*math.sin(t*8); c.raih(kanan=(x-.10+w, .90, z-.62), kiri=(x+.18, .88, z-.62), maks=1.9); c.hp += .14+.05*math.sin(t*1.8); c.build(s.sc); piring(s.sc, T(x, .80, z-.72)); return s.cam((x-1.1, 1.6, 3.4), (x-.42, 1.55, z-.4), 44, (x-.9, 1.55, 3.0), (x-.22, 1.36, z-.4), 40, t/d, g)
@ad(850)
def s228(t, g, d):   # "Maaf, Nak."
    s = sab(); baca(s, g); c = tamu(s, g, laras, mouth='sedih', ba=.7, eyes='tutup', build=False, lihat=(-.2, .8, -2.2)); c.build(s.sc); air_mata(s, c, t, .2); bidik(s, 'L2', t/d, g, (1.14, 1.2)); hujan_luar(s, g, 120); return s
def air_mata(s, c, t, a, sisi=(1, -1)):
    for sd in sisi:
        q = clamp((t-a-(.35 if sd < 0 else 0))/1.3)
        if 0 < q < 1: s.sc.add(ball(12), T(*c.di_wajah(sd*(.185+.03*q), -.11-.20*q, .006))@S(.018, .026, .012), '#bfe6ff', spec=1., cast=False)
@ad(852)
def s229(t, g, d):   # Bapak menaruh dua piring
    s = Shot(rumah5, 'pagi'); x, z = MJR; kursi_p(s.sc, x-.42, z-.78, 0, '#4d8fe0'); kursi_p(s.sc, x+.50, z-.78, 0, '#e8b34a'); b = di(tk(bapak5), x-.42, z-.78).napas(g, 1); b.duduk_di(KP_T, KP_D); b.face(mouth='senyum'); k = ss(t, .5, 1.4); m = mix((x-.05, .74, z-.12), (x+.46, .60, z-.08), k); b.hadap(m+V3(0, .2, 0), .8); b.raih(kanan=m+V3(-.16, .05, -.05), kiri=(x-.68, .67, z-.24), maks=2.3); b.build(s.sc); meja5(s.sc); piring(s.sc, T(x-.42, .60, z-.05)); piring(s.sc, T(*m)); roti(s.sc, T(x-.42, .645, z-.05)@RX(-PI/2)); roti(s.sc, T(*(m+V3(0, .045, 0)))@RX(-PI/2)); tongkat(s.sc, T(x-1.05, 0, z-.55)@RZ(.14)); return s.cam((x+.2, 1.6, z+4.2), (x+.02, .95, z-.4), 40, k=t/d, g=g, fov2=36)
@ad(858)
def s230(t, g, d): s = sab(); baca(s, g, (858, 862), ba=.3); return bidik(s, 'A', t/d, g, (1.08, 1.14))
@ad(863)
def s231(t, g, d): s = sab(); baca(s, g, kepala=mix((-.2, .92, -2.25), ML, ss(t, .3, .8)), mouth='sedih', ba=.4, angkat=-.05); tamu(s, g, laras, mouth='sedih'); return bidik(s, 'A', t/d, g, (1.10, 1.14))
def tutup_wajah(s, g, k, t):
    b = duduk_tamu(tk(laras), s.sc).napas(g); b.lean += .10*k; b.hp += .20*k+.02*math.sin(t*6)*k; b.bob += .008*math.sin(t*7)*k; b.face(mouth='sedih', eyes='tutup', ba=.6); ke_mata(b, s.sc, k, True, s_meja=True); return b
@ad(866)
def s232(t, g, d): s = sab(); baca(s, g, mouth='sedih', ba=.4, kepala=ML, angkat=-.05); b = tutup_wajah(s, g, ss(t, .1, .9), t); b.build(s.sc); bidik(s, 'L', t/d, g, (1.0, 1.06), fokus=ML); hujan_luar(s, g, 120); return s
@ad(872)
def s233(t, g, d):   # tertahan sampai "Utuh."
    s = sab(); b = tutup_wajah(s, g, 1., t); q = ss(g, K(879)-.35, K(879)); b.hp -= .07*q; b.build(s.sc) if not (K(879)-.03 <= g <= E(879)+.05) else ngomong(b, g, 879, 879).build(s.sc); s.cam((.62, 1.40, -4.0), (-.28, 1.02, -1.2), 39, (.22, 1.30, -3.85), (-.27, 1.00, -1.2), 34, t/d, g).fokus(ML); hujan_luar(s, g, 120); return s
@ad(880)
def s234(t, g, d):   # tisu
    s = sab('kanan', False); k = ss(t, .1, .9); b = tutup_wajah(s, g, 1-.25*ss(t, 1.0, 1.5), t); b.build(s.sc); a = ptk().napas(g, 1); x, z = DUDUK_K; kursi_k(s.sc, x, z); a.duduk_di(KT_T, KT_D); a.face(mouth='sedih', ba=.5); a.hadap(ML, .9); m = V3(x+.42, MEJA5_Y, lerp(-2.32, -2.00, k)); a.lean += .14*k; a.raih(kanan=m+V3(.02, .07, -.13), kiri=(x-.35, .68, -2.42), maks=2.); a.build(s.sc); tisu(s.sc, T(*m)); mesin_tik(s.sc, T(x-.45, MEJA5_Y, -2.10)@RY(PI)); return bidik(s, 'sisi', t/d, g, (1.10, 1.18), geser=(0, .03, 0))
@ad(883)
def s235(t, g, d):   # duduk diam sampai hujan reda
    s = Shot(dunia, 'sabtu'); s.sc.sh_cen = V3(0, 1, -.5); a = juru(s, g, V3(-.2, .8, -1.6), .6, mouth='datar', naik=.05); c = tamu(s, g, laras, mouth='datar', lihat=(-.3, .7, -2.0), k=.6); payung_basah(s); s.cam((.15, 1.75, 7.6), (-.10, 1.50, -.5), 40, (-.1, 1.65, 5.6), (-.40, 1.40, -.8), 36, t/d, g); hujan5(s.sc, g, s.eye, x=(-4, 4), z=(.4, 5), n=int(360*(1-.85*ss(t/d, .25, .95)))); [genangan(s.sc, p, .5, 1., i) for i, p in enumerate(((-.8, .0, 2.0), (1.4, .0, 1.7)))]; return s
@ad(894)
def s236(t, g, d):   # formulir disodorkan lagi
    s = sab('kanan', False); juru(s, g, mix(ML, (.2, .7, -2.0), ss(t, .6, 1.2)), naik=.05); c = tamu(s, g, laras, build=False, tangan=False, mouth='sedih'); k = ss(t, .3, 1.3); m = mix((.05, .72, -1.62), (.12, .665, -1.98), k); c.lean += .12*k; c.raih(kanan=m+V3(-.22, .03, .08), kiri=m+V3(.18, .03, .08), maks=2.1); c.build(s.sc); kertas(s.sc, T(m[0], m[1]-.01, m[2])@RY(PI)@RX(-PI/2+.10*(1-k)), t_formulir(), .32, .43, kusut=.018); tisu(s.sc, T(.50, MEJA5_Y, -2.24)); return s.cam((3.4, 1.85, -2.2), (-.05, .92, -2.0), 46, k=t/d, g=g, fov2=42)
@ad(903)
def s237(t, g, d): s = sab(); juru(s, g, ML, naik=.05); benda_meja(s, 'form'); tamu(s, g, laras, ng=(903, 910), mouth='senyum', ba=.4); return bidik(s, 'L', t/d, g, (1.04, 1.10), fokus=ML)
@ad(911)
def s238(t, g, d): s = sab(); juru(s, g, ML, naik=.05); benda_meja(s, 'form'); tamu(s, g, laras, ng=(911, 919), mouth='sedih', ba=.6, lihat=mix(MA, (.1, .6, -2.0), bump(t, .8, 2.6))); return bidik(s, 'L2', t/d, g, (1.04, 1.12))
@ad(920)
def s239(t, g, d):   # surat dibalik
    s = sab(); a = ptk().napas(g, 1); x, z = DUDUK_K; kursi_k(s.sc, x, z); a.duduk_di(KT_T, KT_D); a.face(mouth='datar', by=.4); m = V3(-.14, .98, -2.26); a.hadap(m, .8); k = ss(t, .25, 1.05); r = PI*k; a.raih(kanan=m+V3(-.17, -.09, -.02), kiri=m+V3(.17*math.cos(r)*0+.17, -.09, -.02), maks=2.); a.build(s.sc); kertas(s.sc, T(*m)@RX(.42)@RY(PI+r), t_surat(basah=.9), .30, .41, balik=t_balik()); mesin_tik(s.sc, T(-.70, MEJA5_Y, -2.10)@RY(PI)); return bidik(s, 'A', t/d, g, (1.08, 1.14))
@ad(924)
def s240(t, g, d): s = sab(); tamu(s, g, laras); return surat_pov(s, g, t, d, -.11, .41*(.5-640/760)-.01, 33, 26, tx=t_balik())   # hanya bekas pensil
@ad(933)
def s241(t, g, d):   # Bimo menambahkannya diam-diam di rumah
    s = Shot(rumah5, 'subuh'); x, z = MJR; s.sc.points.append((x-.55, 1.15, z-.1, 1.5, 1.15, .70, 2.6)); s.sc.add(cyl(.10, .02, 20), T(x-.62, .61, z-.12), '#c98f5a'); s.sc.add(cyl(.012, .34, 8), T(x-.62, .78, z-.12), '#c98f5a'); s.sc.add(lathe([(.14, 0), (.07, .16), (0, .16)], 24), T(x-.62, .92, z-.12), '#ffe9b0', emit=True); meja5(s.sc); kursi_p(s.sc, x+.08, z-.72, 0, '#4d8fe0'); c = di(tk(bimo, 'rumah'), x+.08, z-.72).napas(g); c.duduk_di(KP_T, KP_D); nk = bump(t, 1.8, 3.1); c.hadap(mix((x, .6, z), (x+1.6, 1.1, z+.6), nk), .8); c.face(mouth='senyum'); gr = 1-ss(nk, .1, .5); q = V3(x-.02+.05*math.sin(t*4)*gr, .655, z-.10+.012*math.sin(t*11)*gr); c.raih(kiri=q+V3(-.03, .07, -.05), kanan=(x+.28, .67, z-.16), maks=2.2); c.build(s.sc); kertas(s.sc, T(x+.02, .609, z-.05)@RX(-PI/2)@RZ(PI), t_balik(), .30, .41)
    with c.memegang(s.sc): pensil(s.sc, T(*q)@T(0, -.035, 0)@RX(-.35)@RZ(.35))
    return s.cam((x+.8, 1.45, z+3.0), (x+.02, .90, z-.45), 36, k=t/d, g=g, fov2=31)
@ad(941)
def s242(t, g, d): s = sab(); baca(s, g, (941, 946), mouth='senyum', tx=t_balik(), angkat=-.02); return bidik(s, 'A2', t/d, g, (1.08, 1.14))
@ad(944, .35)
def s243(t, g, d):   # tertawa di sela tangis
    s = sab(); baca(s, g, tx=t_balik()); c = tamu(s, g, laras, mouth='tawa', mo=.35+.25*abs(math.sin(t*8)), eyes='senang', build=False, lihat=MA); c.bob += .012*abs(math.sin(t*9)); c.build(s.sc); air_mata(s, c, t, .1, (1,)); bidik(s, 'L', t/d, g, (1.08, 1.12), fokus=ML); hujan_luar(s, g, 30); return s

# ================================================================ Minggu
def tas_pintu(s, k=1., catatan=True, uang_=True):
    """Kantong berisi roti, uang dan catatan di depan pintu kios."""
    x, z = 1.38, 1.02; kantong(s.sc, T(x-.12, .46, z), isi=1.05, c='#58b4e4'); roti_bapak(s.sc, T(x+.30, .012, z+.10)@RY(-.3), .95) if False else None
    if uang_: uang(s.sc, T(x-.12, .004, z+.40)@RY(.15))
    if catatan: s.sc.add(rbox(.17, .13, .004, .001), T(x-.10, .235, z+.155)@RX(-.18)@RZ(-.12), '#fffdf0', tex=t_catatan())
def t_catatan():
    if 'catatan5' in Tex.byname: return Tex.byname['catatan5']
    im = np.zeros((260, 340, 4), np.uint8); im[:] = rgb('#fffdf0')
    for i, q in enumerate(('Untuk Mbak,', 'biaya ketik', '- Laras')): tangan_dewasa(im, 26 if i < 2 else 150, 74+i*72, q, 1.55, seed=i, th=3)
    return Tex.add(im, 'catatan5')
@ad(947)
def s301(t, g, d):   # Minggu cerah, kios dibuka
    s = Shot(dunia, 'minggu'); q = min(t*.75, 1.65); a = di(tk(pengetik), 3.2-q, 1.75, -PI/2-.1).napas(g); a.jalan(q) if q < 1.65 else None; a.face(mouth='senyum' if t < 1.9 else 'datar'); a.hadap((1.35, .3, 1.0), .7*ss(t, 1.7, 2.3)); a.build(s.sc); tas_pintu(s, catatan=False, uang_=False); return s.cam((1.6, 1.75, 9.6), (.9, 1.85, .4), 40, (1.4, 1.5, 7.4), (1.5, 1.25, .8), 38, t/d, g)
@ad(955)
def s302(t, g, d):   # kantong plastik di depan pintu
    s = Shot(dunia, 'minggu'); a = di(tk(pengetik), 1.35, 2.05, PI).napas(g); a.hp += .2; a.build(s.sc); hapus(s, 'pengetik', 0, ('kepala', 'rambut')); tas_pintu(s, catatan=False); return s.cam((.35, .95, 2.9), (1.32, .24, 1.1), 38, k=t/d, g=g, fov2=30) if True else s
@ad(962)
def s303(t, g, d):   # isinya: sebungkus roti, dua belas ribu rupiah
    s = Shot(dunia, 'minggu'); x, z = 1.35, 1.0; k = ss(t, .1, .8); kantong(s.sc, T(x-.42, .46, z-.05), c='#58b4e4'); roti_bapak(s.sc, T(lerp(x-.35, x+.02, k), .012+.16*math.sin(PI*k), z+.12)@RY(.25)); uang(s.sc, T(x+.10, .004, z+.40)@RY(.12)); return s.cam((x+.05, 1.05, z+1.85), (x+.0, .10, z+.22), 42, k=t/d, g=g, fov2=38)
@ad(970)
def s304(t, g, d):   # catatan dari Laras
    s = Shot(dunia, 'minggu'); tas_pintu(s, uang_=False); return s.cam((1.45, .55, 2.35), (1.29, .195, 1.1), 22, k=t/d, g=g, fov2=18)
@ad(974)
def s305(t, g, d):
    s = Shot(dunia, 'minggu'); a = di(tk(pengetik), 1.45, 1.25, .25).napas(g); a.face(mouth='senyum', eyes='titik'); a.hp += .16; a.build(s.sc) if False else None; M = pegang_kertas(a, s.sc, t_catatan(), .24, .18, maju=.52, tinggi=.86, satu=False); return s.cam((1.0, 1.55, 4.9), (1.45, 1.10, 1.2), 38, k=t/d, g=g, fov2=34)
@ad(980)
def s306(t, g, d):   # Bapak dengan roti buatannya
    s = Shot(rumah5, 'pagi'); x, z = 1.6, -1.05; c = di(tk(bapak5), x, z, -.15).napas(g); c.face(eyes='senang', mouth='senyum'); m = c.pegang_dua(.20, .22); c.build(s.sc)
    with c.memegang(s.sc): roti_bapak(s.sc, T(*m)@RY(c.yaw))
    return s.cam((x-.35, 1.5, z+4.0), (x, 1.02, z), 38, k=t/d, g=g, fov2=35)
@ad(983)
def s307(t, g, d):   # agak penyok, tapi pinggirannya lengkap
    s = kios('minggu'); piring(s.sc, T(.30, MEJA5_Y, -2.0), .26); roti_bapak(s.sc, T(.30, MEJA5_Y+.02, -2.0)@RY(PI-.35*t/d), 1.0); return s.cam((.05, 1.20, -3.15), (.30, .70, -2.0), 42, (.0, 1.22, -3.1), (.30, .71, -2.0), 35, t/d, g)
@ad(989)
def s308(t, g, d):   # bus di halte
    s = Shot(dunia, 'minggu'); s.sc.sh_cen = V3(8, 1, 2); b = 11.2-2.4*(1-(1-clamp(t/1.3))**3)*.8; bus(s.sc, b); k = ss(t, 1.5, 2.6)
    if t > 1.5: c = di(tk(laras, 'minggu'), b-1.43, lerp(3.75, 2.6, k), PI).napas(g); c.pos[1] = lerp(.15, 0, ss(k, .2, .5)); c.lantai = c.pos[1]; c.jalan(1.6*k, .8); c.build(s.sc)
    return s.cam((4.0, 1.8, 1.0), (7.45, 1.15, 2.85), 50, k=t/d, g=g, fov2=47)
@ad(998, -.05)
def s309(t, g, d):   # nomor peserta di dada
    s = Shot(dunia, 'minggu'); s.sc.sh_cen = V3(7, 1, 2); bus(s.sc, 9.3); q = t*.7; c = di(tk(laras, 'minggu'), 7.2-q, 2.6, -PI/2+.18).napas(g); c.jalan(q); c.face(mouth='senyum'); c.build(s.sc); return s.cam((3.9-q, 1.30, .95), (7.0-q, .92, 2.6), 40, (3.9-q*.75, 1.15, .95), (7.0-q, .84, 2.6), 37, t/d, g)
@ad(1006)
def s310(t, g, d):   # Bimo berlari menyambut
    s = Shot(dunia, 'minggu', 'seberang'); q = t*1.8; b = di(tk(bimo, 'minggu'), -.6+q, 1.7, PI/2).napas(g); b.jalan(q, 1.2); b.face(mouth='tawa', mo=.7, eyes='senang'); es_dua(b, s.sc, g, bA=0., bB=0.); return s.cam((1.75+q*.55, 1.25, 6.8), (.05+q*.6, .85, 1.7), 40, g=g)
JL = -1.62   # arah berjalan menuju kios
LX, LZ, YB, YL = 2.35, 1.75, 2.07, -1.07     # Laras berhenti di sini; Bimo dan Laras saling berhadapan
def berdua(s, g, x, jarak, bA, bB, gA=0, gB=0, mulut=None, k=0., lihat=None, jalan=True, muka=None, yaw=None):
    """Laras dan Bimo berjalan berdampingan ke arah kios (-x). x = letak Bimo."""
    b = di(tk(bimo, 'minggu'), x, 2.35, JL+.30 if yaw is None else yaw).napas(g, 1); b.jalan(jarak, .8, ayun=0.) if jalan else None; b.face(mouth='senyum'); b.face(**(muka or {})); b.hadap(lihat, .9) if lihat is not None else None; es_dua(b, s.sc, g, gA, gB, mulut, k, bA=bA, bB=bB)
    c = di(tk(laras, 'minggu'), x+1.10, LZ, JL+.15).napas(g); c.jalan(jarak*.8+.2, .8) if jalan else None; return b, c
@ad(1009)
def s311(t, g, d):   # dua batang es krim
    s = Shot(dunia, 'minggu', 'seberang'); s.sc.sh_cen = V3(4, 1, 1); b, c = berdua(s, g, 3.0-t*.45, t*.45, 0., 0.); c.hadap(b.titik('mata'), .6); c.face(mouth='senyum'); c.build(s.sc); return s.cam((.8-t*.4, 1.35, 5.3), (3.50-t*.45, 1.0, 1.8), 43, k=t/d, g=g, fov2=38)
@ad(1015)
def s312(t, g, d):   # bungkus pertama dibuka, digigit
    s = Shot(dunia, 'minggu', 'seberang'); s.sc.sh_cen = V3(3, 1, 1); g1 = K(1022); bA = ss(g, K(1019)-.1, K(1021)); m = bump(g, g1-.35, g1+.55); gA = int(g > g1+.12); b, c = berdua(s, g, 2.75-t*.30, t*.30, bA if bA < 1 else None, 0., gA, 0, 'A', m, muka=dict(mouth='o' if m > .5 and not gA else ('kunyah' if gA else 'senyum'), mo=.7 if not gA else .5+.5*math.sin(t*14))); c.hadap(b.titik('mata'), .6); c.face(mouth='senyum'); c.build(s.sc); return s.cam((.30-t*.30, 1.25, 4.8), (3.18-t*.30, .95, 2.1), 41, k=t/d, g=g, fov2=34)
@ad(1023)
def s313(t, g, d):   # lalu bungkus yang satu lagi
    s = Shot(dunia, 'minggu', 'seberang'); s.sc.sh_cen = V3(2, 1, 1); bB = ss(g, K(1025), K(1028)); b, c = berdua(s, g, 1.9-t*.4, t*.4, None, bB if bB < 1 else None, 1, 0, muka=dict(mouth='kunyah', mo=.5+.5*math.sin(t*14))); c.hadap(b.titik('mulut'), .75); c.face(mouth='datar', by=.6*ss(t, .8, 1.4)); c.build(s.sc); return s.cam((.9-t*.4, 1.35, 5.8), (2.36-t*.4, 1.0, 1.9), 44, k=t/d, g=g, fov2=36)
@ad(1029)
def s314(t, g, d):   # menggigit yang kedua sambil menatap lurus
    s = Shot(dunia, 'minggu'); s.sc.sh_cen = V3(1.5, 1, 1); g1 = K(1031); m = bump(g, g1-.45, g1+.65); gB = int(g > g1+.10); c0 = V3(3.2, 1.40, 1.20); b, c = berdua(s, g, 1.25, 0, None, None, 1, gB, 'B', m, lihat=c0, jalan=False, yaw=YB, muka=dict(mouth='o' if m > .5 and not gB else ('kunyah' if gB else 'senyum'), mo=.7 if not gB else .5+.5*math.sin(t*12), by=.3)); return s.cam((4.1, 1.45, 1.05), (1.24, .86, 2.35), 34, (3.7, 1.35, 1.10), (1.25, .94, 2.35), 28, t/d, g)
@ad(1039)
def s315(t, g, d):   # Laras berhenti
    s = Shot(dunia, 'minggu'); s.sc.sh_cen = V3(1.5, 1, 1); c = di(tk(laras, 'minggu'), LX, LZ, YL).napas(g); k = ss(t, .35, .75); c.hadap(mix((1.25, 1.0, 2.35), (1.2, .72, 2.35), k), .9); c.f['gy'] = .6*k; c.face(mouth='datar', by=-.1); c.build(s.sc); return s.cam((.5, 1.35, 4.5), (LX, 1.22, LZ), 38, k=t/d, g=g, fov2=33)
@ad(1041)
def s316(t, g, d):
    s = Shot(dunia, 'minggu', 'seberang'); s.sc.sh_cen = V3(1.5, 1, 1); b, c = berdua(s, g, 1.25, 0, None, None, 1, 1, lihat=V3(LX, 1.45, LZ), jalan=False, yaw=YB, muka=dict(mouth='kunyah' if t < 1.4 else 'gugup', mo=.5+.5*math.sin(t*12))); c.pos[0] = LX; c.yaw = YL; c.hadap(b.titik('mata')-V3(0, .15*(t > 1), 0), .9); c.face(mouth='datar', ba=-.4); ngomong(c, g, 1041, 1046); c.build(s.sc); return s.cam((1.3, 1.4, 6.9), (1.76, 1.02, 2.0), 44, k=t/d, g=g, fov2=32)
@ad(1047)
def s317(t, g, d):   # ancang-ancang
    s = Shot(dunia, 'minggu', 'seberang'); s.sc.sh_cen = V3(1, 1, 1); k = ss(t, .1, .7); b = di(tk(bimo, 'minggu'), 1.25-.15*k, 2.35, lerp(YB, -PI/2+.25, k)).napas(g, 1); b.sq = 1-.10*k; b.lean += .22*k; b.fR = (0, 0, -.22*k); b.fL = (0, 0, .16*k); b.hadap((1.2, 1.1, 6.), .6); b.face(mouth='senyum', ba=-.4, gx=-.6); es_dua(b, s.sc, g, 1, 1); c = di(tk(laras, 'minggu'), LX, LZ, YL).napas(g); c.hadap(b.titik('mata'), .9); c.face(mouth='datar', ba=-.4); c.build(s.sc); return s.cam((.9, 1.25, 6.9), (1.42, 1.0, 2.0), 45, k=t/d, g=g, fov2=34)
@ad(1051)
def s318(t, g, d):
    s = Shot(dunia, 'minggu', 'seberang'); s.sc.sh_cen = V3(1, 1, 1); b = di(tk(bimo, 'minggu'), 1.0, 2.35, -PI/2+.75).napas(g, 1); b.lean += .12; b.sq = .93; b.face(mouth='tawa', mo=.5, ba=-.2); ngomong(b, g, 1051, 1052); es_dua(b, s.sc, g, 1, 1); c = di(tk(laras, 'minggu'), LX, LZ, YL).napas(g); c.hadap(b.titik('mata'), .9); c.face(ba=-.5, mouth='datar'); c.build(s.sc); return s.cam((-.1, 1.10, 5.3), (1.22, .92, 2.2), 37, k=t/d, g=g, fov2=26)
@ad(1053, -.05)
def s319(t, g, d):   # lari sekencang-kencangnya
    s = Shot(dunia, 'minggu', 'seberang'); q = 2.5*t; s.sc.sh_cen = V3(.8-q, 1, 1.5); b = di(tk(bimo, 'minggu'), 1.0-q, 2.15, -PI/2).napas(g, 1); b.jalan(q, 1.3); b.face(mouth='tawa', mo=.8, eyes='senang'); es_dua(b, s.sc, g, 1, 1, maju=.42); q2 = 2.85*max(0, t-.40); c = di(tk(laras, 'minggu'), LX-q2, 1.9, -PI/2).napas(g); c.jalan(q2, 1.2) if q2 > 0 else None; c.hR = (0, .15+.1*math.sin(t*10), .95) if q2 > 0 else c.hR; c.face(mouth='tawa', mo=.6, ba=-.3); c.build(s.sc); m = (1.0-q+LX-q2)/2; return s.cam((m+.3, 1.45, 8.6), (m-.05, 1.02, 1.6), 50, g=g)
@ad(1057)
def s320(t, g, d):   # sore di kios
    s = Shot(dunia, 'minggu'); s.sc.sun_dir = np.array([-.62, .55, .60]); s.sc.sun_col = np.array([1., .80, .56])*1.72; s.sc.sky = (H('#5f98d0'), H('#ffdba6'), .4, 0.); a = di(tk(pengetik), 1.45, -.42, -.05).napas(g); a.face(mouth='senyum'); a.hy += -.30*ss(t, .8, 1.6)+.0; a.build(s.sc); return s.cam((.2, 1.9, 9.6), (.1, 1.95, 0), 42, (.9, 1.7, 7.2), (.95, 1.45, 0), 38, t/d, g)
def sore_minggu(s): s.sc.sun_dir = np.array([-.62, .55, .60]); s.sc.sun_col = np.array([1., .80, .56])*1.72; s.sc.sky = (H('#5f98d0'), H('#ffdba6'), .4, 0.); return s
@ad(1064)
def s321(t, g, d): s = sore_minggu(Shot(dunia, 'minggu')); a = di(tk(pengetik), 1.45, -.10, .10).napas(g); a.face(mouth='datar', by=.4); a.hadap((4.5, 1.2, 2.5), .7); a.build(s.sc); return s.cam((.7, 1.55, 4.6), (1.45, 1.18, 0), 38, k=t/d, g=g, fov2=33)
def kejar(s, g, x, t, dx=1.25):
    """Bimo di depan, Laras mengejar, sama-sama ke -x."""
    b = di(tk(bimo, 'minggu'), x, 2.0, -PI/2).napas(g, 1); b.jalan(-x+9, 1.25); b.face(mouth='tawa', mo=.7, eyes='senang'); es_dua(b, s.sc, g, 1, 2 if False else 1, maju=.42); c = di(tk(laras, 'minggu'), x+dx, 1.85, -PI/2).napas(g); c.jalan(-x+9.3, 1.2); c.hR = (0, .15+.1*math.sin(t*10), .95); c.face(mouth='tawa', mo=.6+.2*math.sin(t*9), eyes='senang'); c.build(s.sc); return b, c
@ad(1071)
def s322(t, g, d):   # mereka melewati kios
    s = sore_minggu(Shot(dunia, 'minggu', 'depan')); v = 1.75; x = 3.6-v*t; kejar(s, g, x, t); a = di(tk(pengetik), 1.62, -.62, .05).napas(g); a.hadap((x+.6, 1.0, 1.9), .85); k = ss(t, 1.5, 2.1); a.face(mouth='o' if 1.9 < t < 2.9 else 'datar', mo=.4, by=.5); a.raih(kiri=mix((1.16, .55, -.55), (.98, 1.30, -.12), k), maks=1.9); a.build(s.sc); s.sc.sh_cen = V3(1, 1, 1); return s.cam((1.15, 1.75, -3.9), (1.02, 1.20, 1.4), 50, k=t/d, g=g, fov2=47)
@ad(1079)
def s323(t, g, d):   # belok ke gang sebelah; kamera tetap di ambang kios
    s = sore_minggu(Shot(dunia, 'minggu', 'depan')); s.sc.sh_cen = V3(-2.5, 1, 0); v = 2.05
    def titik(j):   # lintasan: lurus ke -x di z=1.7 lalu berbelok masuk gang (x=-3.5) ke -z; j = jarak tempuh
        a, r = 3.55, .55
        if j < a: return (.6-j, 2.25), -PI/2
        q = j-a; L = r*PI/2
        if q < L: w = q/r; return (-2.95-r*math.sin(w), 2.25-r+r*math.cos(w)), -PI/2-w
        return (-3.50, 1.70-(q-L)), -PI
    for f_, mundur in ((bimo, 0.), (laras, 1.25)):
        j = v*t-mundur+1.3
        (x, z), yw = titik(max(j, -2)) if j >= 0 else ((.6-j, 2.25), -PI/2)
        if z < -9: continue
        c = di(tk(f_, 'minggu'), x, z, yw).napas(g); c.jalan(j+5, 1.2); c.face(mouth='tawa', mo=.6, eyes='senang')
        if f_ is bimo: es_dua(c, s.sc, g, 1, 1, maju=.42)
        else: c.hR = (0, .15, .95); c.build(s.sc)
    s.fade = 1-ss(t, d-.7, d-.05); return s.cam((1.7, 1.65, .75), (-2.4, 1.02, 1.75), 48, (1.45, 1.62, 1.0), (-3.0, 1.08, .30), 42, ss(t/d, .1, .8), g)
