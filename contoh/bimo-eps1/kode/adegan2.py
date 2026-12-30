"""A05 bagian 2: tiga tahun lalu, Bapak, menyusun surat (kata 317-687)."""
from adegan1 import *
def kecil(**k): return bimo('rumah', kecil=True, **k)
@ad(317, -.12)
def s101(t, g, d):   # foto Ibu di atas televisi
    s = Shot(rumah5, 'sore'); bingkai_foto(s.sc, T(*FOTO5)); return s.cam((-2.0, 1.75, 1.7), (-2.45, 1.18, -2.1), 36, (-2.35, 1.58, .3), (-2.45, 1.38, -2.1), 32, t/d, g)
@ad(323)
def s102(t, g, d):   # kecelakaan di tempat kerja: hanya helm yang jatuh
    s = Shot(proyek); h = 2.6; tj = math.sqrt(2*h/9.8); q = t-.55
    if q < 0: y, x, r = h, -.5, 0
    elif q < tj: y, x, r = h-4.9*q*q, -.5+.35*q, q*3
    else: b = q-tj; y = abs(math.sin(min(b, .9)*7))*.35*math.exp(-b*4); x = -.5+.35*tj+.55*(1-math.exp(-b*2)); r = tj*3+2.0*(1-math.exp(-b*2))
    helm(s.sc, T(x, y+.08, .2)@RZ(-r)@T(0, -.05, 0)); s.sc.add(cyl(.02, 2.8, 8), T(.9, 1.35, -1.0)@RX(-.30), '#b9814f'); s.sc.add(cyl(.02, 2.8, 8), T(1.3, 1.35, -1.0)@RX(-.30), '#b9814f'); [s.sc.add(cyl(.016, .4, 8), T(1.1, .3+.36*i, -.70-.105*i)@RZ(PI/2), '#c98f5a') for i in range(7)]; return s.cam((.2, .75, 4.6), (-.05, 1.0, 0), 40, (.35, .55, 3.0), (.0, .35, .1), 36, ss(t/d, 0, 1.), g)
@ad(333)
def s103(t, g, d):   # berdua saja di meja makan
    s = Shot(rumah5, 'sore'); x, z = MJR; [kursi_p(s.sc, x+a, z+b, r, c) for a, b, r, c in ((-.45, -.76, 0, '#4d8fe0'), (.45, -.76, 0, '#4d8fe0'), (-1.25, .0, PI/2, '#e8b34a'), (1.25, .0, -PI/2, '#e8b34a'))]
    b = di(tk(kecil), x-.45, z-.76).napas(g, 1); b.duduk_di(KP_T, KP_D); b.face(mouth='sedih', ba=.4); b.hadap((x-.45, .5, z+.1)); b.raih(kanan=(x-.60, .67, z-.24), kiri=(x-.30, .67, z-.24), maks=2.2); b.build(s.sc)
    c = di(tk(laras, 'lama'), x+.45, z-.76).napas(g); c.duduk_di(KP_T, KP_D); c.hadap(mix((x+.45, .6, z), b.titik('mata'), ss(t, 1.0, 1.6)), .8); c.face(mouth='senyum' if t > 1.6 else 'sedih', ba=.4); c.raih(kanan=mix((x+.30, .67, z-.2), b.titik('atas')+V3(.03, -.07, .10), ss(t, 1.7, 2.4)), kiri=(x+.62, .67, z-.2), maks=2.8); c.build(s.sc); meja5(s.sc); [piring(s.sc, T(x+a, .60, z-.02)) for a in (-.45, .45)]; return s.cam((x, 1.55, z+4.9), (x, .92, z-.3), 42, k=t/d, g=g, fov2=36)
@ad(342)
def s104(t, g, d):   # latihan berjalan di pusat rehabilitasi
    s = Shot(rehab); q = t*.32; x = -1.0+q; c = di(tk(bapak5), x, 0, PI/2).napas(g); c.jalan(q, .55, ayun=.0); c.face(mouth='gigi' if t < 2.2 else 'senyum', ba=.3, keringat=.3+.3*math.sin(t)); c.hp += .1; c.raih(kanan=(x+.14+.05*math.sin(q*9), .79, -.50), kiri=(x+.14-.05*math.sin(q*9), .79, .50), maks=1.9); c.build(s.sc); return s.cam((x+1.9, 1.35, 4.4), (x+.05, 1.02, 0), 38, k=t/d, g=g, fov2=35)
@ad(352)
def s105(t, g, d):   # pulang untuk seterusnya
    s = Shot(teras); s.sc.sh_cen = V3(0, .8, 2.); q = min(t*.55, 1.1); c = di(tk(bapak5), .15, 4.4-q, PI).napas(g); c.jalan(q, .5, ayun=.2) if q < 1.1 else None; c.hL = (.7, -.1, .5); pakai_tongkat(c, s.sc); w = min(1.35, max(0, t-.2)*1.6); b = di(tk(bimo, 'rumah'), -.62, 1.25+w*.62, .35).napas(g, 1); b.jalan(w*.8, 1.) if w < 1.35 else None; b.hR = b.hL = (.45, .35, .6); b.face(mouth='tawa', mo=.7, eyes='senang'); b.build(s.sc); return s.cam((-2.7, 1.6, 6.2), (-.15, 1.0, 2.6), 44, k=t/d, g=g, fov2=40)
@ad(359)
def s106(t, g, d):   # baru lulus sekolah
    s = Shot(teras); c = di(tk(laras_sma), 0, 1.7, .1).napas(g); c.pos[1] += .10*abs(math.sin(t*5.5)); c.face(eyes='senang', mouth='tawa', mo=.5); m = V3(.0, 1.02+c.pos[1], 2.32); c.raih(kanan=m+V3(.26, -.02, -.03), kiri=m+V3(-.26, -.02, -.03), maks=2.); c.lantai = c.pos[1]; c.build(s.sc)
    with c.memegang(s.sc): s.sc.add(rbox(.50, .28, .012, .004), T(*m)@RX(-.25), '#fff6e0', tex=text_tex('LULUS', 384, 215, '#fff6e0', '#c8413b', border='#d9a520', radius=14))
    return s.cam((.35, 1.45, 5.9), (0, 1.0, 1.8), 40, k=t/d, g=g, fov2=36)
@ad(365)
def s107(t, g, d):   # menari
    s = Shot(teras); a = t*2.1; c = di(tk(laras, 'lama', rok=True, celana='#a14fb0', warna='#f7c6d9'), .1, 2.0, .4*math.sin(t*2.2)).napas(g); c.face(eyes='senang'); c.hR = (.75, .35+.35*math.sin(a), .25); c.hL = (.75, .35-.35*math.sin(a), .25); c.side += .10*math.sin(a); c.fR = (0, .06*max(0, math.sin(a)), .08); c.fL = (0, .06*max(0, -math.sin(a)), .08); c.build(s.sc)
    for sd in (-1, 1):   # selendang dari tangan
        p = np.array(c.tangan[sd], float)
        for i in range(7): w = V3(sd*(.035*i+.05*math.sin(a*1.4+i*.7)), -.085*i-.02*i*math.cos(a+i*.5), .04*math.sin(a*1.7+i)); s.sc.add(rbox(.13, .16, .026, .012, 2), T(*(p+w-V3(0, .10, 0)))@RZ(.22*math.sin(a+i*.8)), '#ffc53a')
    return s.cam((-.2, 1.35, 6.4), (.1, 1.0, 1.9), 40, k=t/d, g=g, fov2=37)
@ad(374)
def s108(t, g, d):   # tas sudah siap di samping tangga
    s = Shot(teras); tas_tari(s.sc, T(-1.62, 0, 1.15)@RY(.2)); k = 1-ss(t, .1, .5); c = di(tk(laras, 'lama'), -1.62, .55, 0).napas(g) if False else None; return s.cam((-.3, .95, 3.9), (-1.35, .42, .9), 34, (-.6, .85, 3.4), (-1.48, .36, 1.0), 31, t/d, g)
def ikat_sepatu(s, g, t, longgar=1e9, kecil_=True):
    c = di(tk(laras, 'lama'), -.42, .06, .55, .18).napas(g); c.duduk_di(.36, .16); c.lean += .58; b = di(tk(bimo, 'rumah'), .40, 1.26, -2.60).napas(g, 1); b.fL = (0, .185/b.skala, .42/b.skala); b.hp += .2; b.ikat = float(t > longgar); b.hL = (.3, -.6, .3); b.tali_sisi = -1; b.build(s.sc); F = b.F_kaki[-1][:3, 3]+V3(0, .13, 0); w_ = .02*math.sin(t*8)
    c.raih(kanan=F+V3(-.07-w_, w_, -.03), kiri=F+V3(.07+w_, -w_, -.03), maks=2.4); c.build(s.sc); return c, b
@ad(381)
def s109(t, g, d):
    s = Shot(teras); tas_tari(s.sc, T(-1.62, 0, 1.15)@RY(.2)); ikat_sepatu(s, g, t, 2.6); return s.cam((-2.9, 1.35, 5.3), (-.25, .78, .6), 38, k=t/d, g=g, fov2=34)
@ad(392)
def s110(t, g, d):   # tali lepas tiap kali dia berlari
    s = Shot(teras); s.sc.sh_cen = V3(0, .5, 3); q = t*.9; b = di(tk(bimo, 'rumah'), -1.75+q, 2.0, PI/2).napas(g); b.jalan(q, 1.2); b.ikat = float(t < .7); b.build(s.sc); return s.cam((-1.25+q*.82, .58, 3.98), (-1.50+q*.82, .28, 2.0), 50, g=g)
@ad(401)
def s111(t, g, d):   # kapan Kakak berangkat? (satu)
    s = Shot(rumah5, 'pagi'); x, z = 2.45, -1.32; c = di(tk(laras, 'rumah'), x, z, PI).napas(g); w = .06*math.sin(t*7); c.raih(kanan=(x-.12+w, .88, z-.62), kiri=(x+.18, .88, z-.62), maks=1.9); c.hadap((x-1.2, .95, z+.35), .55); c.face(mouth='senyum'); c.build(s.sc); piring(s.sc, T(x+.02, .86, z-.64)@RX(.5)); b = di(tk(kecil), x-1.05, z+.40, 1.95).napas(g, 1); b.hadap(c.titik('mata')); b.face(mouth='bicara', mo=.5*abs(math.sin(t*10))*(t < 1.2), by=.5); b.build(s.sc); return s.cam((x-1.9, 1.35, z+3.6), (x-.42, .98, z), 40, k=t/d, g=g, fov2=37)
@ad(407)
def s112(t, g, d):   # (dua) melipat seragam, Bimo sudah lebih tinggi
    s = Shot(rumah5, 'sore'); x, z = MJR; c = di(tk(laras, 'rumah'), x+.35, z-.82, 0).napas(g); w = .04*math.sin(t*4); c.raih(kanan=(x+.10, .72+w, z-.20), kiri=(x+.62, .72+w, z-.20), maks=1.9); c.hadap((x-.7, .9, z-.5), .6); c.face(mouth='senyum'); c.build(s.sc); meja5(s.sc); [seragam(s.sc, T(x+.36, .605+.10*i, z-.05)) for i in range(2)]; b = di(tk(bimo, 'rumah', skala=.67), x-.72, z-.78, .9).napas(g, 1); b.hadap(c.titik('mata')); b.face(mouth='bicara', mo=.5*abs(math.sin(t*10))*(t < 1.3), by=.5); b.build(s.sc); return s.cam((x-.3, 1.5, z+4.0), (x-.12, .98, z-.5), 42, k=t/d, g=g, fov2=39)
@ad(416)
def s113(t, g, d):   # "Nanti, kalau kamu sudah bisa sendiri."
    s = Shot(teras); c, b = ikat_sepatu(s, g, t, 0) if False else (di(tk(laras, 'lama'), -.30, .06, .40, .18).napas(g), None); c.duduk_di(.36, .16); c.lean += .16; c.hadap((.35, .95, 2.2), .8); c.face(mouth='senyum'); ngomong(c, g, 416, 421); c.build(s.sc); b = di(tk(bimo, 'rumah'), .62, 1.75, -2.75).napas(g, 1); b.hadap(c.titik('mata')); b.build(s.sc); return s.cam((1.15, 1.55, 4.6), (-.12, 1.02, .2), 38, k=t/d, g=g, fov2=31)
@ad(422)
def s114(t, g, d):   # Bimo turun dari kursi
    s = kios(); luar(s, g); juru(s, g, MB, naik=.05); x, z = DUDUK_T; k = ss(t, .2, 1.1); zk = z+.30*0; c = di(tk(bimo), x, z, PI).napas(g, 1); c.duduk_di(KP_T, KP_D); c.kduduk = 1-k; kursi_p(s.sc, x, z, PI, geser=0); c.pos[1] += 0; c.hadap(mix(MA, (x, .3, z-.5), .6*k)); c.hR = c.hL = (.35, -.6, .35); c.build(s.sc); return bidik(s, 'tiga', t/d, g, (1.15, 1.25), geser=(-.35, .05, .1))
def kaki_di_kursi(s, g, t, sampai, ng=None, lihat=None):
    x, z = DUDUK_T; z += .30; kursi_p(s.sc, x, z, PI); c = di(tk(bimo), x+.56, z-.02, -PI/2).napas(g); u = c.skala; k = ss(t, .1, .6) if sampai < 1e8 else 1.; c.ikat = float(t > sampai); c.tali_sisi = -1; q = ss(t, 0, .5) if lihat is None else 0; c.lean += .45*q; c.hp += .25*q; c.fL = (0, KP_T/u+.062, .46/u); c.fR = (0, 0, -.06); p = V3(x+.10, KP_T+.15, z+.10); w_ = .02*math.sin(t*9)*(t < sampai)
    if lihat is not None: c.hadap(lihat); c.ikat = 1.; c.lean += .10
    if ng: ngomong(c, g, *ng)
    if lihat is None: c.raih(kanan=p+V3(.02, w_, -.075-w_), kiri=p+V3(.02, -w_, .075+w_), maks=2.3)
    else: c.hR = c.hL = (.10, -.62, .25)
    return c
@ad(426)
def s115(t, g, d):   # satu kaki naik ke dudukan
    s = kios(); luar(s, g); c = kaki_di_kursi(s, g, t, 2.6); c.build(s.sc); juru(s, g, V3(0, .5, -1.), naik=.05); return s.cam((-1.85, 1.05, -2.75), (.12, .68, -.95), 42, (-1.55, .85, -2.35), (.02, .48, -.92), 34, ss(t/d, .3, 1.), g)
@ad(438)
def s116(t, g, d):   # dua simpul, rapi sekali
    s = kios(); c = kaki_di_kursi(s, g, t+1, -1); k = ss(t, .1, .6); p = V3(DUDUK_T[0]+.10, KP_T+.15, DUDUK_T[1]+.40); c.tR = c.tL = None; c.ulur = 1.; c.raih(kanan=p+V3(.06, .06*k, -.09-.12*k), kiri=p+V3(.06, .06*k, .09+.12*k), maks=2.3); c.build(s.sc); F = c.F_kaki[-1][:3, 3]; return s.cam(F+V3(-1.05, .60, -.75), F+V3(0, -.03, 0), 27, k=t/d, g=g, fov2=21)
@ad(442)
def s117(t, g, d):
    s = kios(); luar(s, g); c = kaki_di_kursi(s, g, 1., 0, (442, 447), MA); c.face(by=.4) if False else None; c.build(s.sc); juru(s, g, V3(.2, 1., -.95), naik=.05, mouth='senyum'); return s.cam((-1.35, 1.32, -3.7), (.22, .92, -.95), 40, k=t/d, g=g, fov2=35)
@ad(448)
def s118(t, g, d):
    s = kios('jumat', 'kanan', False); juru(s, g, MB); k = ss(t, .1, .7); c = duduk_tamu(tk(bimo), s.sc, k=k).napas(g, 1); c.hadap(MA); c.face(mouth='datar'); c.build(s.sc); benda_meja(s, 'daftar'); return bidik(s, 'sisi', t/d, g, (1.12, 1.18), geser=(0, .02, .05))
@ad(451)
def s119(t, g, d):
    s = kios(); juru(s, g, MB); tamu(s, g, ng=(451, 456)); return bidik(s, 'B', t/d, g, (1.02, 1.08), fokus=MB)
@ad(457)
def s120(t, g, d):   # kertasnya di keranjang sampah
    s = Shot(rumah5, 'sore'); x, z = -.55, 1.0; keranjang(s.sc, x, z); [bola_kertas(s.sc, (x+a, .22+.03*i, z+b), .8) for i, (a, b) in enumerate(((-.05, .03), (.06, -.04)))]; k = ss(t, .5, .95); n = ss(t, 1.05, 1.6); b = di(tk(bimo, 'rumah'), x+.05, z-.62, 0).napas(g, 1); b.lean += .30*(1-.7*n); b.hadap((x, .3, z), .8*(1-.5*n)); m = mix(mix((x+.02, .60, z-.08), (x, .36, z), k), (x+.02, .66, z+.06), n); b.raih(kanan=m+V3(-.05, .06, -.03), kiri=m+V3(.10, .08, -.05) if n > .5 else None, maks=2.1); b.build(s.sc); bola_kertas(s.sc, m if t > .95 else (x, .33, z), .95); return s.cam((x+1.1, 1.05, z+2.6), (x+.02, .60, z-.3), 38, k=t/d, g=g, fov2=34)
def tulis_malam(s, g, t, bola=None):
    x, z = MJR; s.sc.points.append((x-.55, 1.15, z-.1, 1.5, 1.15, .70, 2.6)); s.sc.add(cyl(.10, .02, 20), T(x-.62, .61, z-.12), '#c98f5a'); s.sc.add(cyl(.012, .34, 8), T(x-.62, .78, z-.12), '#c98f5a'); s.sc.add(lathe([(.14, 0), (.07, .16), (0, .16)], 24), T(x-.62, .92, z-.12), '#ffe9b0', emit=True); s.sc.add(cyl(.02, .06, 12), T(x-.62, .63, z-.12), '#8a5a34'); meja5(s.sc); kursi_p(s.sc, x+.05, z-.78, 0, '#4d8fe0'); c = di(tk(laras, 'rumah', celemek=None), x+.05, z-.78).napas(g); c.duduk_di(KP_T, KP_D); return c
@ad(463)
def s121(t, g, d):   # malam: Laras mengisi formulir
    s = Shot(rumah5, 'subuh'); c = tulis_malam(s, g, t); x, z = MJR; q = V3(x-.02+.07*math.sin(t*3.2), .66, z-.06+.02*math.sin(t*9)); c.hadap((x+.05, .6, z), .75); c.face(mouth='senyum'); c.raih(kiri=q+V3(-.03, .07, -.05), kanan=(x+.30, .67, z-.16), maks=2.); c.build(s.sc); kertas(s.sc, T(x+.05, .608, z-.02)@RX(-PI/2)@RZ(PI), t_formulir(), .32, .43)
    with c.memegang(s.sc): pena(s.sc, T(*q)@T(0, -.04, 0)@RX(-.35)@RZ(.35))
    return s.cam((x+.9, 1.55, z+3.4), (x, .98, z-.45), 38, k=t/d, g=g, fov2=33)
@ad(471)
def s122(t, g, d):   # terus dibuang
    s = Shot(rumah5, 'subuh'); x, z = -.55, 1.0; s.sc.points.append((x+.8, 1.3, z+.3, 1.3, 1., .65, 3.)); keranjang(s.sc, x, z); q = clamp((t-.12)/.42); p = (x+.75*(1-q), .95+.55*q-1.27*q*q, z-.10*(1-q)); bola_kertas(s.sc, p if q < 1 else (x, .23, z), .95); return s.cam((x+.55, .85, z+1.9), (x+.08, .38, z), 34, k=t/d, g=g, fov2=31)
@ad(473)
def s123(t, g, d):   # formulir dikeluarkan dari tas
    s = kios(); juru(s, g, MB, naik=.05); c = tamu(s, g, build=False, tangan=False, lihat=mix((.3, .3, -1.6), MA, ss(t, 1.2, 1.9))); k = ss(t, .3, 1.8); m = mix((.62, .40, -1.34), (.0, .76, -1.94), k)+V3(.26, .22, -.22)*bump(k, 0, 1); c.raih(kiri=m+V3(.05, -.08, .05), kanan=mix((-.36, .67, -1.80), m+V3(-.22, -.08, .05), ss(t, 1.5, 2.1)), maks=2.8); c.build(s.sc); s.sc.add(rbox(.30, .30, .20, .07, 3), T(.42, .16, -1.22), '#3f78c9')
    if t > .3:
        with c.memegang(s.sc): kertas(s.sc, T(m[0]-.09, m[1]+.02, m[2]-.02)@RY(PI)@RX(-.35), t_formulir(), .32, .43, kusut=.03, balik=t_polos())
    return bidik(s, 'B', t/d, g, (.98, 1.04), geser=(.08, -.02, 0), fokus=MB)
def form_dekat(s, g, t, d, y0, y1, f0, f1, x=.03):
    M = T(.0, MEJA5_Y+.024, -2.14)@RY(PI)@RX(-PI/2); q = lambda x, y_, z_=0.: (M@np.array([x, y_, z_, 1]))[:3]; tamu(s, g, lihat=(0, .6, -2.1)); pov(s, g, tangan=(q(-.225, -.12, .05), q(.225, -.14+.02*math.sin(t), .05)), mesin=(-.72, -2.10)); kertas(s.sc, M, t_formulir(), .32, .43, kusut=.018); a, b = q(x, y0), q(x, y1); return s.cam(a+V3(.03, .85, -.50), a, f0, b+V3(.03, .83, -.48), b, f1, t/d, g)
@ad(480)
def s124(t, g, d): return form_dekat(kios(), g, t, d, -.05, -.10, 30, 26)     # noda kecap
@ad(486)
def s125(t, g, d): return form_dekat(kios(), g, t, d, -.02, -.02, 27, 24, x=-.065)    # dua belas tahun
@ad(491)
def s126(t, g, d):   # fokus berpindah ke sosok di luar kaca
    s = kios(); luar(s, g); juru(s, g, V3(-.9, 1.3, 1.3), k=ss(t, .1, .7), mouth='datar', by=.4, naik=.05); tamu(s, g); return s.cam((-1.45, 1.55, -3.45), (-.68, 1.18, .2), 44, (-1.42, 1.55, -3.42), (-.90, 1.26, 1.2), 32, ss(t/d, 0, 1.), g)
@ad(495)
def s127(t, g, d):   # kertas diratakan dengan telapak tangan
    s = kios(); M = T(.0, MEJA5_Y+.024, -2.14)@RY(PI)@RX(-PI/2); q = lambda x, y_, z_=0.: (M@np.array([x, y_, z_, 1]))[:3]; k = .5+.5*math.sin(t*4.2-1.5); tamu(s, g, lihat=(0, .6, -2.1)); pov(s, g, tangan=(q(-.20, -.12, .06), q(.02+.13*k, -.02-.05*k, .072)), mesin=(-.72, -2.10)); kertas(s.sc, M, t_formulir(), .32, .43, kusut=round(.020*(1-.7*ss(t, .3, d)), 3)); return s.cam((.05, 1.55, -2.72), (0, .62, -2.08), 36, k=t/d, g=g, fov2=33)
@ad(502)
def s128(t, g, d): s = kios(); benda_meja(s, 'form'); juru(s, g, MB, ng=(502, 506), by=.4); tamu(s, g); return bidik(s, 'A', t/d, g, (1.05, 1.12))
@ad(507)
def s129(t, g, d):   # menunjuk ke luar dengan jempol
    s = kios(); luar(s, g); juru(s, g, MB, naik=.05); c = tamu(s, g, build=False, tangan=False, ng=(507, 509), mouth='senyum'); k = ss(t, .1, .45); c.raih(kanan=mix((-.36, .67, -1.80), (-.72, .92, -1.22), k), kiri=(-.02, .67, -1.80), maks=1.9); c.build(s.sc); return s.cam((1.05, 1.40, -3.95), (-.42, .95, -.9), 36, k=t/d, g=g, fov2=34)
@ad(510)
def s130(t, g, d):   # Bapak di atas motor
    s = Shot(dunia, 'jumat'); luar(s, g); return s.cam((2.4, 1.6, 8.6), (-.5, 1.15, .9), 36, (.6, 1.5, 7.2), (-1.0, 1.10, .9), 34, t/d, g)
@ad(518)
def s131(t, g, d):   # tongkat bersandar
    s = Shot(dunia, 'jumat'); luar(s, g); return s.cam((-2.1, 1.0, 4.2), (-1.55, .62, .5), 38, k=t/d, g=g, fov2=31)
@ad(524)
def s132(t, g, d):   # lambaian dari balik jendela
    s = Shot(dunia, 'jumat'); a = di(tk(pengetik), -.35, -.72, -.15).napas(g); a.face(mouth='senyum'); a.raih(kanan=(.36+.07*math.sin(t*11), 1.42, -.46), maks=2.); a.build(s.sc); motor(s.sc, T(-.9, 0, 1.45)); return s.cam((.9, 1.55, 6.2), (-.55, 1.30, -.3), 34, k=t/d, g=g, fov2=30)
@ad(529)
def s133(t, g, d):   # masuk membawa tiga bungkus nasi
    s = kios('jumat', 'belakang'); q = min(t*.62, 1.9); c = di(tk(bapak5), 1.45, .95-q, PI).napas(g); c.jalan(q, .55, ayun=.15) if t*.62 < 1.9 else None; c.hadap((-.2, 1.1, -2.4), .5); c.face(mouth='senyum'); f, e = arah(c); m = c.pos-e*.46*c.skala+f*.14+V3(0, .64, 0); c.raih(kiri=m); pakai_tongkat(c, s.sc)
    with c.memegang(s.sc): kantong(s.sc, sumbu(m, e, V3(0, 1, 0), f)@S(.92))
    juru(s, g, c.titik('mata'), .8, naik=.05); tamu(s, g, lihat=c.titik('mata'), k=.7); return s.cam((.3, 1.75, -6.9), (.55, 1.0, -.9), 42, k=t/d, g=g, fov2=38)
def bapak_di_kios(s, g, lihat=MA, ng=None, build=True, k=1., nasi=True, **muka):
    c = di(tk(bapak5), 1.30, -1.25, -2.35).napas(g, 2); c.face(mouth='datar'); c.face(**muka); c.hadap(lihat, k)
    if ng: ngomong(c, g, *ng)
    if build: pakai_tongkat(c, s.sc)
    if nasi: nasi_bungkus(s.sc, T(.40, MEJA5_Y, -1.92)@RY(PI))
    return c
@ad(538)
def s134(t, g, d):
    s = kios(); s.sc.dof = None; motor(s.sc, T(-.9, 0, 1.45)); bapak_di_kios(s, g, ng=(538, 545), mouth='senyum'); juru(s, g, V3(1.2, 1.4, -1.3), .8, naik=.05); tamu(s, g, lihat=V3(1.2, 1.4, -1.3), k=.6); return bidik(s, 'P', t/d, g, (.94, 1.0))
@ad(547)
def s135(t, g, d):   # Bimo menggeleng
    s = kios(); motor(s.sc, T(-.9, 0, 1.45)); juru(s, g, MB, naik=.05); c = tamu(s, g, build=False, lihat=V3(1.2, 1.4, -1.6), k=.55, eyes='tutup' if .2 < t < .9 else 'titik'); c.hy += .32*math.sin(t*11)*bump(t, .05, 1.2); c.build(s.sc); return bidik(s, 'B', t/d, g, (1.02, 1.06), fokus=MB)
@ad(549)
def s136(t, g, d):
    s = kios(); motor(s.sc, T(-.9, 0, 1.45)); juru(s, g, MB, naik=.05); tamu(s, g, lihat=V3(1.3, 1.45, -1.9), k=.7, ng=(549, 562), by=.3); return bidik(s, 'B', t/d, g, (1.04, 1.10), fokus=MB)
@ad(556)
def s137(t, g, d):   # berdua mendengarkan logika Bimo
    s = kios(); motor(s.sc, T(-.9, 0, 1.45)); juru(s, g, MB, .9, naik=.05); bapak_di_kios(s, g, MB, by=.5); c = tamu(s, g, build=False, lihat=V3(1.3, 1.45, -1.9), k=.7, ng=(549, 562)); c.build(s.sc); return s.cam((-1.9, 1.62, -2.95), (.50, 1.0, -1.5), 54, k=t/d, g=g, fov2=50)
@ad(563)
def s138(t, g, d):   # mulut terbuka lalu tertutup lagi
    s = kios(); motor(s.sc, T(-.9, 0, 1.45)); bapak_di_kios(s, g, V3(.1, 1.15, -3.4), mouth='o' if .35 < t < 1.35 else 'datar', mo=.55, by=.8*ss(t, .1, .4), open=1.15); return bidik(s, 'P', t/d, g, (1.02, 1.12))
@ad(569)
def s139(t, g, d):   # daftar disodorkan
    s = kios('jumat', 'belakang'); motor(s.sc, T(-.9, 0, 1.45)); k = ss(t, .3, 1.1); m = mix((.10, .80, -2.20), (.48, .98, -2.00), k); a = ptk().napas(g); x, z = DUDUK_K; kursi_k(s.sc, x, z); a.duduk_di(KT_T, KT_D); a.hadap(V3(1.2, 1.4, -1.3), .8); a.face(mouth='datar'); a.lean += .22*k; a.raih(kiri=m+V3(-.10, -.05, -.10), kanan=(-.42, .68, -2.42), maks=2.7); a.build(s.sc); mesin_tik(s.sc, T(x-.35, MEJA5_Y, -2.12)@RY(PI)); kertas(s.sc, T(*m)@RY(PI+.5)@RX(-.8), t_daftar(), .30, .41, kusut=.008, balik=t_polos()); c = bapak_di_kios(s, g, m, k=.8, build=False); c.raih(kiri=mix((1.0, .70, -1.55), (.64, .95, -1.86), k), maks=2.4); pakai_tongkat(c, s.sc); tamu(s, g, lihat=m, k=.6); return s.cam((.45, 1.75, -6.6), (.45, 1.0, -1.7), 38, k=t/d, g=g, fov2=35)
def bapak_baca(s, g, t, **muka):
    c = di(tk(bapak5), 1.30, -1.25, -2.35).napas(g, 2); c.face(mouth='sedih', **muka); return c
@ad(574)
def s140(t, g, d):   # membacanya lama sekali
    s = kios(); motor(s.sc, T(-.9, 0, 1.45)); c = bapak_baca(s, g, t, ba=.4); c.hp += .24; c.f['gx'] = .8*math.sin(t*5.0); c.f['gy'] = .5; pegang_kertas(c, s.sc, t_daftar(), .32, .43, maju=.52); return bidik(s, 'P', t/d, g, (1.02, 1.10))
@ad(578)
def s141(t, g, d):   # sampai di bagian nasi
    s = kios(); motor(s.sc, T(-.9, 0, 1.45)); c = bapak_baca(s, g, t); c.hp += .24; M = pegang_kertas(c, s.sc, t_daftar(), .32, .43, maju=.52); y = .43*(.5-(64+80*1.5-14)/700); p = (M@np.array([.0, y, 0, 1]))[:3]; n = M[:3, 2]; u_ = M[:3, 1]; hapus(s, 'bapak'); return s.cam(p+n*.80+u_*.05, p, 34, k=t/d, g=g, fov2=29)
@ad(583)
def s142(t, g, d):   # kacamata dilepas, mata diusap
    s = kios(); motor(s.sc, T(-.9, 0, 1.45)); c = bapak_baca(s, g, t, ba=.5); f, e = arah(c); lepas = t > 1.05; k1 = ss(t, .15, .8); turun = ss(t, 1.05, 1.8); us = ss(t, 2.0, 2.6); c.hp += .16; m0 = c.di_wajah(0, -.045, .10); m1 = c.pos+(-e*.44+f*.44)*c.skala+V3(0, .72, 0); m = mix(m0, m1, turun)+f*.25*bump(turun, 0, 1)
    if lepas: c.kacamata = None
    c.face(eyes='tutup' if t > 1.6 else 'titik'); A_ = ke_mata(c, s.sc, us, usap=t) if us > 0 else None; diam = c.pos+(e*.5+f*.12)*c.skala+V3(0, .55, 0)
    kiri = mix(c.pos+(-e*.5+f*.12)*c.skala+V3(0, .55, 0), c.di_wajah(-.33, -.06, .07), k1)+f*.22*bump(k1, 0, 1) if not lepas else m-e*.13; c.raih(kiri=kiri, maks=2.1); (c.raih(kanan=diam) if us <= 0 else None); c.build(s.sc)
    if lepas:
        with c.memegang(s.sc, makan=turun < .55): kacamata_lepas(s.sc, sumbu(m+f*.03, e, V3(0, 1, 0), f)@RZ(-.4*turun), '#3a2a2a', .105)
    c.kacamata = '#3a2a2a'; return bidik(s, 'P', t/d, g, (1.02, 1.14))
@ad(593)
def s143(t, g, d):
    s = kios(); motor(s.sc, T(-.9, 0, 1.45)); c = tk(bapak5); c.kacamata = None; c = di(c, 1.30, -1.25, -2.35).napas(g, 2); c.face(mouth='sedih', ba=.5); c.hadap(MA, .8); ngomong(c, g, 593, 595); ngomong(c, g, 598, 601); f, e = arah(c); m = c.pos+(-e*.40+f*.46)*c.skala+V3(0, .80, 0); c.raih(kiri=m-e*.10); c.build(s.sc)
    with c.memegang(s.sc): kacamata_lepas(s.sc, sumbu(m+f*.03+e*.05, e, V3(0, 1, 0), f)@RZ(-.3), '#3a2a2a', .105)
    c.kacamata = '#3a2a2a'; juru(s, g, V3(1.2, 1.4, -1.3), .7, naik=.05); return bidik(s, 'P', t/d, g, (1.0, 1.08))
def bertiga(s, g, t, a_ketik=0., tulis=True, lihat_b=None, **m):
    motor(s.sc, T(-.9, 0, 1.45)); c = bapak_duduk(s, g, lihat=(.6, .6, -2.0), build=False, k=.8); q = V3(.66+.05*math.sin(t*3), MEJA5_Y+.05, -1.98+.015*math.sin(t*9)); c.lean += .06; c.raih(kiri=q+V3(.03, .075, .03), kanan=(.40, .67, -1.84), maks=2.1); c.build(s.sc)
    with c.memegang(s.sc): pena(s.sc, T(*q)@T(0, -.04, 0)@RX(.45)@RZ(-.35))
    kertas(s.sc, T(.55, MEJA5_Y+.008, -2.02)@RY(PI)@RX(-PI/2)@RZ(PI), t_surat(0, False), .28, .38); return c
@ad(602)
def s144(t, g, d):   # hampir satu jam: jarum jam berputar
    s = kios(); bertiga(s, g, t); juru(s, g, V3(-.2, .8, -2.2), .8, ketik=1., kertas_=t_surat(2+int(t*2), False), naik=.12+.04*t); tamu(s, g, lihat=V3(.3, .6, -2.0), k=.8, ayun=.8); s.sc.sun_dir = np.array([-.55-.25*t/d, .72-.22*t/d, .62]); return bidik(s, 'tiga', t/d, g, (.90, .98), geser=(0, .12, 0))
@ad(610)
def s145(t, g, d):   # Bimo bersikeras
    s = kios(); juru(s, g, MB, naik=.05); c = tamu(s, g, build=False, tangan=False, by=-.2, ba=-.6, mouth='datar'); y = .07*abs(math.sin(t*7))*(t < 1.7); c.raih(kanan=(-.40, .69+y, -1.82), kiri=(.0, .69+y, -1.82), maks=1.9); c.build(s.sc); bapak_duduk(s, g, lihat=MB, k=.7); return s.cam((.95, 1.45, -4.05), (.12, .92, -1.2), 42, k=t/d, g=g, fov2=38)
@ad(616)
def s146(t, g, d):   # kata "diberhentikan" diketik
    s = kios(); pov(s, g, 1., 5, .24, 7.5); return s.cam((.10, 1.46, -3.02), (-.09, 1.02, -2.38), 46, k=t/d, g=g, fov2=33)
@ad(621)
def s147(t, g, d):   # mengalah
    s = kios(); juru(s, g, MB, naik=.05); c = tamu(s, g, build=False, tangan=False, mouth='datar', lihat=V3(1., 1.35, -1.6), k=.7); c.hp += .16*bump(t, .3, 1.2); c.raih(kanan=(-.34, .67, -1.82), kiri=(-.06, .67, -1.82), maks=1.9); c.build(s.sc); b = bapak_duduk(s, g, lihat=MB, k=.8, mouth='senyum', build=False); b.raih(kanan=(.62, .68, -1.84), kiri=(1.06, .50, -1.50), maks=1.8); b.build(s.sc); return s.cam((.95, 1.45, -4.05), (.25, .98, -1.2), 44, k=t/d, g=g, fov2=42)
@ad(625)
def s148(t, g, d):   # menulis bagian penutup, ditutupi lengannya
    s = kios(); juru(s, g, V3(.0, .6, -2.0), .7, naik=.05, mouth='senyum'); c = tamu(s, g, build=False, tangan=False, lihat=(-.12, .62, -1.95), k=.8); q = V3(-.08+.05*math.sin(t*4), MEJA5_Y+.045, -1.95+.012*math.sin(t*11)); c.raih(kiri=q+V3(.03, .07, .03), kanan=(-.34, .67, -1.98), maks=2.2); c.build(s.sc)
    with c.memegang(s.sc): pensil(s.sc, T(*q)@T(0, -.035, 0)@RX(.45)@RZ(-.35))
    kertas(s.sc, T(-.10, MEJA5_Y+.008, -1.98)@RY(PI)@RX(-PI/2)@RZ(PI), t_polos(), .30, .40); return s.cam((1.0, 1.55, -3.35), (-.15, .78, -1.6), 38, k=t/d, g=g, fov2=33)
@ad(632)
def s149(t, g, d):
    s = kios(); juru(s, g, V3(-.2, .8, -2.2), .7, ketik=1., kertas_=t_surat(9, False), naik=.30, laju=8.); c = tamu(s, g, build=False, lihat=V3(-.2, .95, -2.25)); c.lean += .12; c.build(s.sc); bapak_duduk(s, g, lihat=V3(-.2, .9, -2.2), k=.7, mouth='senyum'); return bidik(s, 'tiga', t/d, g, (1.0, 1.08))
@ad(640)
def s150(t, g, d):
    s = kios(); motor(s.sc, T(-.9, 0, 1.45)); juru(s, g, MB, naik=.05); tamu(s, g, ng=(640, 651), ba=.2, by=.4); return bidik(s, 'B', t/d, g, (1.04, 1.12), fokus=MB)
@ad(652)
def s151(t, g, d): s = kios(); juru(s, g, MB, ng=(652, 656), by=.5); tamu(s, g); return bidik(s, 'A2', t/d, g, (1.05, 1.12))
@ad(657)
def s152(t, g, d): s = kios(); motor(s.sc, T(-.9, 0, 1.45)); juru(s, g, MB, naik=.05); tamu(s, g, ng=(657, 657), mouth='sedih', lihat=V3(-.1, .7, -2.2)); return bidik(s, 'B', t/d, g, (1.10, 1.12), fokus=MB)
def pintu_mandi(s, buka=0.):
    x, z = -.70, 0.; o = s.sc.own; _dinding_(s, x)
def _putar(hd, p): M = hd.copy(); M[:3, :3] /= np.linalg.norm(M[:3, :3], axis=0); M[:3, 3] = p; return M
def _dinding_(s, x):
    A = lambda *a, **q: s.sc.add(*a, **q); A(rbox(1.16, 2.16, .10, .03), T(x, 1.08, -2.62), '#ffffff', cast=False)
@ad(658)
def s153(t, g, d):   # pintu kamar mandi tertutup
    s = Shot(rumah5, 'sore'); x = -.70; _dinding_(s, x); s.sc.add(rbox(.98, 2.02, .08, .03), T(x, 1.03, -2.58), '#7fa8c9', cast=False); s.sc.add(ball(12), T(x+.38, 1.0, -2.51)@S(.035), '#e3c35a', spec=.8); s.sc.add(rbox(.90, .025, .02, .005), T(x, .02, -2.53), '#fff0b8', emit=True, cast=False); s.sc.add(rbox(.50, .18, .02, .008), T(x, 1.60, -2.53), '#ffffff', tex=text_tex('MANDI', 256, 92, '#ffffff', '#4d7fa5', radius=10)); b = di(tk(bimo, 'rumah'), x+.05, -1.55, PI).napas(g, 1); b.face(mouth='sedih'); b.hp += .12; b.build(s.sc); return s.cam((x+.55, 1.35, 3.0), (x, .98, -2.2), 36, k=t/d, g=g, fov2=30)
@ad(666)
def s154(t, g, d):   # keluar dengan mata merah, pura-pura tersenyum
    s = Shot(rumah5, 'sore'); x = -.70; _dinding_(s, x); s.sc.add(rbox(1.0, 2.04, .06, .02), T(x, 1.03, -2.575), '#4a5a68', cast=False); s.sc.add(rbox(.98, 2.02, .07, .03), T(x-.50, 1.03, -2.58)@RY(1.15)@T(.49, 0, 0)@RY(PI), '#7fa8c9', cast=False); q = min(.45, t*.5); c = di(tk(laras, 'rumah', kulit='#ffdccb'), x+.05, -2.05+q, .10).napas(g); c.jalan(q, .6) if q < .45 else None; c.face(mouth='senyum' if t > .9 else 'sedih', ba=.6); c.hadap((x+.6, .8, .6), .5)
    c.build(s.sc); hd = c.frames()[4]
    for sd in (-1, 1): s.sc.add(ball(12), _putar(hd, c.di_wajah(sd*.17, -.128, .014))@RY(sd*.36)@RX(.27)@S(.078, .022, .010), '#ec5f70', cast=False, spec=0)
    return s.cam((x+.45, 1.45, 1.7), (x+.05, 1.18, -1.7), 38, k=t/d, g=g, fov2=33)
@ad(670)
def s155(t, g, d):   # dulu: dikejar sampai gang sebelah
    s = Shot(dunia, 'minggu', 'seberang'); q = t*1.6; b = di(tk(kecil), 1.6-q, 1.55, -PI/2).napas(g); b.jalan(q, .9); b.face(mouth='tawa', mo=.7, eyes='senang'); f, e = arah(b); m = b.titik('mulut')+f*.25-V3(0, .30, 0)+e*.18; b.raih(kanan=m, maks=2.3); b.build(s.sc)
    with b.memegang(s.sc, makan=True): es_krim(s.sc, sumbu(m, e, V3(0, 1, 0), f), 'cokelat', 1)
    c = di(tk(laras, 'lama'), 3.0-q, 1.7, -PI/2).napas(g, 1); c.jalan(q+.3, 1.15); c.hR = (0, .15+.1*math.sin(t*9), .95); c.hL = (0, .10-.1*math.sin(t*9), .95); c.face(mouth='tawa', mo=.5+.3*math.sin(t*8), ba=-.4); c.build(s.sc); s.sc.sh_cen = V3(1-q, 1, 1); return s.cam((2.3-q*.95, 1.45, 8.0), (2.3-q, .98, 1.5), 40, g=g)
@ad(677)
def s156(t, g, d):   # belok ke gang
    s = Shot(dunia, 'minggu', 'seberang'); s.sc.sh_cen = V3(-3.4, 1, -1); q = t*2.4; z = 1.4-q; b = di(tk(kecil), -3.62, z, PI).napas(g); b.jalan(q, 1.2); b.build(s.sc); p = max(0, q-1.15); xz = (-2.4-min(q, 1.05), 1.55) if q < 1.05 else (-3.45, 1.55-(q-1.05)); c = di(tk(laras, 'lama'), *xz, lerp(-PI/2, -PI, ss(q, .7, 1.3))).napas(g, 1); c.jalan(q, 1.15); c.hR = (0, .15, .95); c.build(s.sc); return s.cam((-2.9, 1.65, 7.2), (-3.5, 1.05, 0), 40, k=t/d, g=g, fov2=34)
@ad(682)
def s157(t, g, d): s = kios(); motor(s.sc, T(-.9, 0, 1.45)); juru(s, g, MB, naik=.05); tamu(s, g, mouth='senyum' if t > .4 else 'datar', lihat=mix(V3(.3, .6, -2.2), MA, ss(t, 1.0, 1.5))); return bidik(s, 'B', t/d, g, (1.06, 1.14), fokus=MB)
@ad(685)
def s158(t, g, d):   # "Saya kangen dikejar."
    s = kios(); motor(s.sc, T(-.9, 0, 1.45)); juru(s, g, MB, naik=.05); tamu(s, g, ng=(685, 687), mouth='senyum', ba=.3); return s.cam((.95, 1.22, -3.95), (-.18, .92, -1.2), 31, k=t/d, g=g, fov2=26).fokus(MB)
