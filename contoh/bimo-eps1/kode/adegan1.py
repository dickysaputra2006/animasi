"""A05 bagian 1: Jumat, permintaan Bimo dan daftar kesalahan (kata 0-316)."""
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
@ad(47)
def s010(t, g, d):
    s = kios('jumat', 'kanan', False); juru(s, g, MB+V3(0, .1, 0), ng=(47, 52), by=.4); c = bimo_berdiri(s, g); uang(s.sc, T(.40, MEJA5_Y, -2.02)@RY(PI/2)); return bidik(s, 'sisi', t/d, g, (1.12, 1.2), geser=(0, .06, 0))
@ad(53)
def s011(t, g, d):
    s = kios(); juru(s, g, MB); bimo_berdiri(s, g, ng=(53, 57)); return s.cam((1.15, 1.32, -3.95), (-.18, .92, -1.3), 32, k=t/d, g=g, fov2=30).fokus((-.2, 1, -1.3))
@ad(58)
def s012(t, g, d):   # sebelum hari Minggu: ia menunjuk kalender
    s = kios(); k = ss(t, .9, 1.4)*(1-ss(t, 2.1, 2.5)); juru(s, g, mix(MB, (.6, 1.5, -1.5), .4*k)); c = bimo_berdiri(s, g, -.2, -1.30, build=False, ng=(58, 64), lihat=mix(MA, (1.35, 1.6, -4.1), k), by=.4); p = mix((-.40, .55, -1.30), (.10, 1.02, -1.80), k); c.raih(kanan=(-.46, .55, -1.38), kiri=mix((.06, .55, -1.38), (.22, 1.0, -1.72), k), maks=1.8); c.build(s.sc); return s.cam((-1.55, 1.35, -3.85), (-.2, .92, -1.3), 35, k=t/d, g=g, fov2=32)
@ad(65)
def s013(t, g, d):   # kios di samping kantor pos
    s = Shot(dunia, 'jumat', 'seberang'); luar(s, g); s.sc.sh_cen = V3(-3, 1, 0); return s.cam((-3.2, 2.1, 14.6), (-4.0, 2.4, 0), 46, (-.3, 1.95, 12.8), (-.2, 2.05, 0), 42, ss(t/d, 0, 1.), g)
def melayani(s, g, i, t, nyodor=1., bingung=0.):
    c = tamu(s, g, pelanggan, (i,), build=False, mouth='datar' if bingung else 'senyum', ba=.6*bingung, lihat=MA if not bingung else V3(-.2+.5*math.sin(t*1.6), 1.9, -2.6)); return c
@ad(74)
def s014(t, g, d):   # orang membawa contoh surat
    s = kios('minggu'); a = juru(s, g, ML, mouth='senyum'); c = melayani(s, g, 0, t); k = ss(t, .2, .9); m = mix((-.40, .72, -1.62), (.10, .82, -1.98), k); c.raih(kanan=m, kiri=(.02, .66, -1.75), maks=1.9); c.build(s.sc); kertas(s.sc, T(m[0]+.10, m[1]+.06, m[2]-.06)@RY(PI)@RX(-.9), t_contoh(), .26, .35); return s.cam((1.9, 1.75, -3.3), (-.15, .98, -1.9), 50, k=t/d, g=g, fov2=46)
def ketik_dekat(s, g, baris, naik, t, d, f=(40, 34)): pov(s, g, 1., 0, naik, kertas_=t_contoh(baris)); return s.cam((.04, 1.46, -2.98), (-.19, .90, -2.36), f[0], k=t/d, g=g, fov2=f[1])
@ad(81, 0)
def s015(t, g, d):   # tinggal mengganti nama, tanggal, alamat
    s = kios('minggu'); return ketik_dekat(s, g, 2+min(3, int(t*1.7)), .13+.0215*min(3, int(t*1.7)), t, d)
@ad(88)
def s016(t, g, d):   # yang tidak tahu harus menulis apa
    s = kios('minggu'); juru(s, g, ML); c = melayani(s, g, 2, t, bingung=1.); w = .05*math.sin(t*10); c.raih(kanan=c.di_wajah(.46, .20, .14)+V3(0, w*.6, 0), kiri=(.02, .66, -1.75), maks=2.); c.build(s.sc); return bidik(s, 'L', t/d, g, (1., 1.08), fokus=ML)
@ad(98)
def s017(t, g, d):
    s = kios('minggu'); a = juru(s, g, ML, ketik=1., mouth='senyum', kertas_=t_contoh(8), naik=.24); c = melayani(s, g, 2, t); c.face(eyes='senang'); c.hp += .10*math.sin(t*5); c.raih(kanan=(-.36, .67, -1.78), kiri=(-.04, .67, -1.78), maks=1.9); c.build(s.sc); return s.cam((1.7, 1.65, -.45), (-.2, 1.0, -2.3), 50, k=t/d, g=g, fov2=46)
@ad(102)
def s018(t, g, d):   # kembali ke Jumat: buntu
    s = kios(); juru(s, g, mix((-.2, .85, -2.2), MB+V3(0, .1, 0), ss(t, 1.5, 1.9)), mouth='gugup', ba=.5, by=.4, keringat=ss(t, .6, 2.2)*.9); bimo_berdiri(s, g); return bidik(s, 'A', t/d, g, (1.05, 1.18))
@ad(110)
def s019(t, g, d):   # kertas masih kosong, dari mata juru ketik
    s = kios(); pov(s, g, 0., 0, .24); bimo_berdiri(s, g); return s.cam((.04, 1.46, -2.98), (-.19, .92, -2.36), 44, k=t/d, g=g, fov2=36)
@ad(115)
def s020(t, g, d):   # kursi ditarik, anak itu disuruh duduk
    s = kios('jumat', 'belakang'); k = ss(t, .15, 1.0); kursi_p(s.sc, DUDUK_T[0]+.08*(1-k), DUDUK_T[1]+.62*(1-k)-.0, PI, geser=0.); a = di(tk(pengetik), .78, -.55-.30*(1-ss(t, .15, 1.)), -PI/2-.35).napas(g); a.face(mouth='senyum'); a.hadap((-.2, .9, -1.6)); m = V3(DUDUK_T[0]+.08*(1-k)+.20, KP_T+.44, DUDUK_T[1]+.62*(1-k)+.26); a.raih(kanan=m, maks=1.9); a.hL = (.35, -.3+.05*math.sin(t*4), .55); a.build(s.sc); meja_ = mesin_tik(s.sc, T(-.2, MEJA5_Y, -2.24)@RY(PI), kertas_=t_surat(0, False)); c = bimo_berdiri(s, g, -1.05, -1.25, 1.2, lihat=(-.2, .5, -1.0), by=.3); return s.cam((.5, 1.75, -6.6), (-.24, .92, -1.0), 42, k=t/d, g=g, fov2=39)
@ad(124)
def s021(t, g, d):   # kaki menggantung
    s = kios('jumat', 'kanan', False); tamu(s, g, ayun=1.2); return s.cam((1.9, .42, -2.0), (-.15, .26, -1.35), 32, k=t/d, g=g, fov2=28)
@ad(129)
def s022(t, g, d):   # kertas kecil dari saku
    s = kios(); juru(s, g, MB); c = tamu(s, g, build=False, tangan=False, lihat=mix((.15, .35, -1.9), MA, ss(t, .9, 1.4))); k = ss(t, .55, 1.35); m = mix((.32, .36, -1.30), (.22, .80, -1.88), k)+V3(.22, 0, -.12)*bump(k, 0, 1); c.raih(kiri=m, kanan=(-.38, .67, -1.80), maks=1.9); c.build(s.sc)
    if t > .55:
        with c.memegang(s.sc): s.sc.add(rbox(.085, .115, .014, .004), T(m[0], m[1]+.085, m[2]-.02)@RZ(.2), '#fdfaf0')
    return bidik(s, 'B', t/d, g, (1., 1.10), fokus=MB)
def buka_lipat(s, g, k, c):
    kr = V3(-.31, MEJA5_Y+.012, -1.90); w_, h_ = .34, .46; M = sumbu(kr, V3(1, 0, 0), V3(0, 0, -1), V3(0, 1, 0)); bk = [w_/4*(1+ss(k)), w_/2, w_/2*(1+ss(k, 2, 3))][min(2, int(k))]; ty = [0, h_/2*ss(k, 1, 2), h_/2][min(2, int(k))]
    c.raih(kiri=kr+V3(bk+.02, .055, -.05-ty*.6), kanan=kr+V3(-.045, .055, -.05), maks=2.4); c.build(s.sc); kertas_lipat(s.sc, M, t_daftar(), k, w_, h_)
@ad(135)
def s023(t, g, d):   # dibuka lipatan demi lipatan
    s = kios(); c = tamu(s, g, build=False, tangan=False, lihat=(-.1, .6, -2.0)); buka_lipat(s, g, min(3, 3.1*t/(d-.25)), c); mesin_tik(s.sc, T(-.70, MEJA5_Y, -2.24)@RY(PI)); return s.cam((-.12, 1.55, -3.05), (-.14, .72, -1.92), 42, (-.15, 1.54, -2.92), (-.15, .64, -2.02), 37, ss(t/d, .1, 1.), g)
@ad(142)
def s024(t, g, d):
    s = kios(); juru(s, g, MB); c = tamu(s, g, ng=(142, 147), build=False, tangan=False, by=.3); k = ss(t, .5, 1.1); c.raih(kanan=(-.30, .67, -1.86-.10*k), kiri=(.06, .67, -1.86-.10*k), maks=2.0); c.build(s.sc); kertas(s.sc, T(-.12, MEJA5_Y+.008, -1.98-.14*k)@RY(PI)@RX(-PI/2), t_daftar(), .32, .43, kusut=.008); return bidik(s, 'B', t/d, g, (1.05, 1.12), fokus=MB)
@ad(148)
def s025(t, g, d):   # Namanya Bimo
    s = kios(); juru(s, g, MB); c = tamu(s, g, mouth='senyum', by=.4); s.sc.labels.append((c.titik('atas')+V3(0, .10, 0), 'BIMO', spring(t-.15, 2.4, 7), 'bimo', 1.)); return s.cam((.75, 1.10, -3.7), (-.2, .98, -1.2), 36, k=t/d, g=g, fov2=34).fokus(MB)
def daftar_dekat(t, g, d, baris, z=(24, 20)):
    """Sorotan satu baris daftar di atas meja; telunjuk juru ketik menyusuri barisnya."""
    s = kios(); M = T(.0, MEJA5_Y+.012, -2.14)@RY(PI)@RX(-PI/2); y = .43*(.5-(64+80*baris-14)/700); q = lambda x, y_, z_=0.: (M@np.array([x, y_, z_, 1]))[:3]
    tamu(s, g, lihat=(0, .6, -2.1)); pov(s, g, tangan=(q(-.21, -.12, .06), q(.205-.02*math.sin(t*2), y-.03-.02*ss(t, .1, d), .055)), mesin=(-.72, -2.10)); kertas(s.sc, M, t_daftar(), .32, .43, kusut=.006); c = q(0, y)
    return s.cam(c+V3(.03, .85, -.50), c+V3(0, -.03, -.035), z[0]+6, k=t/d, g=g, fov2=z[1]+4)
@ad(150)
def s026(t, g, d): return daftar_dekat(t, g, d, 0)
def torso(s, g, c): return c
@ad(156)
def s027(t, g, d):   # kilas balik: pinggiran roti dipotong
    s = Shot(rumah5, 'pagi'); x, z = MJR; c = di(tk(laras, 'rumah'), x, z-.72, 0).napas(g); q = (t*1.3) % 1.; kp = min(1., t/(d*.8)); m = V3(x-.02-.13*kp, .70+.03*abs(math.sin(t*9)), z-.02); c.raih(kanan=(x+.20, .67, z-.02), kiri=m+V3(-.0, .10, -.05), maks=1.9); c.build(s.sc); meja5(s.sc); piring(s.sc, T(x, .60, z), .19)
    roti(s.sc, T(x-.02, .665, z)@RX(-PI/2), t < d*.80); s.sc.add(rbox(.012, .035, .24, .004), T(m[0], m[1]-.01, m[2]+.05), '#dfe6ec', spec=.9); s.sc.add(rbox(.022, .035, .10, .008), T(m[0], m[1]+.03, m[2]-.10), '#8a5a34'); piring(s.sc, T(x-.45, .60, z+.05)); pinggiran(s.sc, T(x-.45, .61, z+.05)) if t > d*.5 else None; return s.cam((x-.75, 1.28, z+1.75), (x-.12, .64, z), 27, k=t/d, g=g, fov2=24)
@ad(162)
def s028(t, g, d):
    s = kios(); benda_meja(s, 'daftar'); juru(s, g, MB, ng=(162, 164), by=.4); tamu(s, g); return bidik(s, 'A', t/d, g, (1.02, 1.08))
@ad(165)
def s029(t, g, d):
    s = kios(); juru(s, g, MB); c = tamu(s, g, ng=(165, 169), build=False); c.hy += .30*math.sin(t*15)*(1-ss(t, .5, .7)); c.build(s.sc); return bidik(s, 'B', t/d, g, (1.08, 1.12), fokus=MB)
@ad(170)
def s030(t, g, d):
    s = kios('jumat', 'kanan', False); benda_meja(s, 'daftar'); juru(s, g, MB, ng=(170, 173), by=.5); tamu(s, g, ayun=.8); return bidik(s, 'sisi', t/d, g, (1.08, 1.16), geser=(0, .02, 0))
@ad(174)
def s031(t, g, d):   # ia makan pinggirannya
    s = Shot(rumah5, 'pagi'); x, z = MJR; kursi_p(s.sc, x-.40, z-.74, 0, '#4d8fe0'); b = di(tk(bimo, 'rumah'), x-.40, z-.74).napas(g, 1); b.duduk_di(KP_T, KP_D); k = ss(t, .5, 1.1); b.hadap(mix((x-.4, .6, z), (x+.55, 1.3, z-.1), k)); b.face(mouth='datar', ba=.2); b.raih(kanan=(x-.56, .68, z-.24), kiri=(x-.22, .68, z-.24), maks=1.9); b.build(s.sc); meja5(s.sc); piring(s.sc, T(x-.40, .60, z-.05)); roti(s.sc, T(x-.40, .645, z-.05)@RX(-PI/2), False)
    kursi_p(s.sc, x+.42, z+.86, PI, '#4d8fe0'); c = di(tk(laras, 'rumah'), x+.42, z+.86, PI).napas(g); c.duduk_di(KP_T, KP_D); c.hp += .1; u = bump(t, .3, 1.7); m = mix((x+.62, .72, z+.22), (x+.56, 1.02, z+.16), u); c.raih(kanan=(x+.24, .68, z+.30), kiri=m+V3(.05, 0, .05), maks=1.9); c.build(s.sc); piring(s.sc, T(x+.50, .60, z)); pinggiran(s.sc, T(x+.50, .61, z)); s.sc.add(rbox(.03, .026, .16, .010, 2), T(*m), '#b9713a'); return s.cam((x-.75, 1.55, z+3.9), (x-.02, .88, z-.1), 40, k=t/d, g=g, fov2=37)
@ad(179)
def s032(t, g, d):
    s = kios(); luar(s, g); juru(s, g, MB); tamu(s, g, ng=(179, 184), ba=.35); return bidik(s, 'B2', t/d, g, (1., 1.08))
@ad(185)
def s033(t, g, d):
    s = kios(); juru(s, g, V3(.1, .6, -2.1), mouth='sedih', by=.3, naik=.05); benda_meja(s, 'daftar'); tamu(s, g); return bidik(s, 'A2', t/d, g, (1.04, 1.12))
@ad(189)
def s034(t, g, d): return daftar_dekat(t, g, d, 1.5, (26, 23))
@ad(192)
def s035(t, g, d):   # "sudah makan belum?" jawabannya selalu sudah
    s = Shot(rumah5, 'pagi'); x, z = 2.0, -1.35; c = di(tk(laras, 'rumah'), x, z, PI).napas(g); c.hp += .10*max(0, math.sin((t-1.6)*7))*(1.6 < t < 3.0); c.raih(kanan=(x-.22, .86, z-.62), kiri=(x+.22, .86, z-.62), maks=1.9); c.build(s.sc); piring(s.sc, T(x, .80, z-.72)); b = di(tk(bimo, 'rumah'), x-1.10, z+.35, 1.9).napas(g, 1); b.hadap(c.titik('pusat')); b.face(mouth='o' if .2 < t < 1.3 else 'datar', mo=.5*abs(math.sin(t*9)), by=.6); b.build(s.sc); return s.cam((x-2.1, 1.35, z+3.9), (x-.45, .98, z), 38, k=t/d, g=g, fov2=34)
PNK = (1.75, .775, -2.22)
def nasi_dekat(t, g, d, waktu, rata, jempol, fv=(24, 22)): s = Shot(rumah5, waktu); penanak(s.sc, T(*PNK), rata=rata, jempol=jempol); return s
@ad(201)
def s036(t, g, d):   # nasi di penanak sejak pagi
    s = nasi_dekat(t, g, d, 'pagi', 0., False); return s.cam((1.95, 1.75, -1.25), (1.76, .98, -2.2), 30, k=t/d, g=g, fov2=24)
def dingklik(sc, x, z): sc.add(rbox(.52, .06, .42, .025), T(x, .27, z), '#e8b34a'); [sc.add(rbox(.06, .25, .06, .015), T(x+a*.19, .125, z+b*.14), '#c98a3a') for a in (-1, 1) for b in (-1, 1)]
@ad(214)
def s037(t, g, d):   # meratakan nasi dengan sendok
    s = Shot(rumah5, 'pagi'); x, y, z = PNK; dingklik(s.sc, x-.12, -1.52); b = di(tk(bimo), x-.12, -1.52, PI, .30).napas(g, 1); b.lantai = .30; b.lean += .12; b.hadap((x, 1.0, z), .8); w = .09*math.sin(t*5); k = ss(t, 0, d*.8); m = V3(x+w, y+.245, z+.02); b.raih(kanan=m+V3(-.06, .10, .16), kiri=(x+.26, y+.24, z+.16), maks=2.); b.build(s.sc); penanak(s.sc, T(x, y, z), rata=k, jempol=False)
    M, L = bone(m, m+V3(-.06, .10, .16), V3(0, 0, 1)); s.sc.add(cyl(.009, L, 8), M, '#c9d3de', spec=.6); s.sc.add(ball(14), T(*m)@S(.034, .012, .045), '#c9d3de', spec=.6); return s.cam((x+1.45, 1.72, -.35), (x-.05, 1.12, -1.95), 40, k=t/d, g=g, fov2=36)
SUDUT_NASI = ((1.90, 1.66, -1.52), (1.765, .975, -2.215))
@ad(221)
def s038(t, g, d):   # bekas jempol pagi
    s = nasi_dekat(t, g, d, 'pagi', 1., t > .55); b = di(tk(bimo), PNK[0]-.12, -1.52, PI, .30).napas(g, 1); q = bump(t, .15, 1.0); m = mix((1.80, 1.30, -1.75), (PNK[0]+.045, PNK[1]+.215, PNK[2]+.02), q); b.raih(kanan=m+V3(0, .06, .045), maks=2.2); b.build(s.sc); s.sc.add(ball(12), T(*(m+V3(0, .0, 0)))@S(.020, .036, .022), b.kulit); return s.cam((2.35, 1.62, -1.62), SUDUT_NASI[1], 26, k=t/d, g=g, fov2=24)
@ad(225)
def s039(t, g, d):   # sore: masih rata
    s = nasi_dekat(t, g, d, 'sore', 1., True); return s.cam((2.35, 1.62, -1.62), SUDUT_NASI[1], 23, k=t/d, g=g, fov2=20)
@ad(230)
def s040(t, g, d):
    s = kios(); juru(s, g, MB); c = tamu(s, g, ng=(230, 235), build=False, tangan=False, by=.3); m = V3(.20, .90, -1.74); c.raih(kiri=m, kanan=(-.36, .67, -1.80), maks=1.9); c.build(s.sc)
    with c.memegang(s.sc): s.sc.add(ball(12), T(*(m+V3(0, .075, -.01)))@S(.022, .045, .022), c.kulit)
    return bidik(s, 'B', t/d, g, (1.08, 1.16), fokus=MB)
@ad(236)
def s041(t, g, d): return daftar_dekat(t, g, d, 4.2, (32, 27))
@ad(240)
def s042(t, g, d):   # sepatu bocor, sudut pandang Bimo
    s = Shot(rumah5, 'pagi'); x, z = -.6, 1.2; c = di(tk(laras, 'rumah'), x, z, .25).napas(g); u = bump(t, .3, 1.3); c.fR = (0, .05*u, .10); c.build(s.sc); F = c.F_kaki[1]; s.sc.add(ball(18), F@T(.01, .030, .205)@S(.055, .040, .020), '#4a3228', cast=False, spec=0); s.sc.add(ball(14), F@T(.012, .026, .214)@S(.036, .026, .018), c.kulit, cast=False); return s.cam((x+.55, .52, z+1.55), (x+.0, .10, z+.10), 28, k=t/d, g=g, fov2=22)
@ad(242)
def s043(t, g, d):   # kacamata miring
    s = Shot(rumah5, 'pagi'); x, z = MJR; meja5(s.sc); c = di(tk(laras, 'rumah'), x+.02, z-.80, 0).napas(g); k = ss(t, .5, 1.2); m = mix((x, .665, z), (x+.02, .73, z-.02), k); c.raih(kanan=m+V3(.20, .03, -.10), kiri=(x-.35, .67, z-.16), maks=1.9); c.build(s.sc); kacamata_lepas(s.sc, T(*(m+V3(0, .085, 0)))@RX(-.25)@RZ(-.24+.18*k*0), '#2f3b66', .10); s.sc.add(rbox(.05, .035, .03, .008), T(*(m+V3(0, .10, 0)))@RX(-.25)@RZ(-.24), '#fff6e6'); return s.cam((x+.35, 1.05, z+1.35), (x+.02, .66, z), 32, k=t/d, g=g, fov2=28)
@ad(244)
def s044(t, g, d):   # mengeringkan rambut di depan kipas
    s = Shot(rumah5, 'pagi'); x, z = -1.3, .15; kipas(s.sc, T(x, .30, z-1.15)@S(1.25), g); s.sc.add(rbox(.6, .30, .5, .03), T(x, .15, z-1.15), '#b57f4e'); kursi_p(s.sc, x, z, PI, '#4d8fe0'); c = di(tk(laras_basah), x, z, PI).napas(g); c.duduk_di(KP_T, KP_D); c.hp += -.10; c.hr += .05*math.sin(t*3); w = .05*math.sin(t*4); c.raih(kanan=c.di_wajah(.46, .10, .08)*1.+V3(0, w, .10), kiri=c.di_wajah(-.46, .10, .08)+V3(0, -w, .10), maks=2.); c.build(s.sc); hd = c.frames()[4]
    for i in range(5): a = (i-2)*.155; q = .13*math.sin(g*7+i*1.3); s.sc.add(rbox(.20, .56, .10, .048, 3, 1.25), hd@T(a, -.20, -c.hd*.44)@RX(.42+q)@RZ(a*.5+q*.3)@T(0, -.16, 0), c.rambut, spec=.35)
    b = di(tk(bimo, 'rumah'), x+1.35, z+.55, PI+.75).napas(g, 1); b.hadap(hd[:3, 3]); b.face(mouth='sedih', ba=.4); b.build(s.sc); return s.cam((x+1.9, 1.45, z+3.4), (x+.35, .92, z-.2), 40, k=t/d, g=g, fov2=36)
@ad(255)
def s045(t, g, d):   # pengering rambut ditukar seragam
    s = Shot(rumah5, 'sore'); x, z = MJR; meja5(s.sc); k = ss(t, .7, 1.9); k2 = ss(t, 1.8, 3.0); p1 = lerp(x, x+.62, k); p2 = lerp(x-.66, x, k2); 
    if k < .99: pengering(s.sc, T(p1, .665, z)@RZ(-1.45)@RY(.3)); a = di(tk(laras, 'rumah'), x+.35, z-.85, 0).napas(g); a.raih(kanan=(p1+.05, .70, z-.22), kiri=(p1-.16, .70, z-.22), maks=2.6) if k < .6 else None; a.build(s.sc)
    else: a = di(tk(laras, 'rumah'), x+.35, z-.85, 0).napas(g); a.raih(kanan=(p2+.24, .68, z-.10), kiri=(p2-.24, .68, z-.10), maks=2.6) if k2 > .5 else None; a.build(s.sc)
    if k2 > 0: seragam(s.sc, T(p2, .605, z)@S(1.25))
    return s.cam((x+.15, 1.30, z+1.55), (x, .68, z-.05), 30, k=t/d, g=g, fov2=26)
@ad(266)
def s046(t, g, d):
    s = kios(); juru(s, g, V3(.4, .6, -2.0), mouth='sedih', by=.2, henti=.05); uang(s.sc, T(.40, MEJA5_Y, -1.92)@RY(PI)); return s.cam((.95, 1.02, -1.05), (.05, .92, -2.45), 46, k=t/d, g=g, fov2=40)
@ad(275)
def s047(t, g, d):
    s = kios(); juru(s, g, MB, ng=(275, 283), by=.3, ba=.3); tamu(s, g); return bidik(s, 'A2', t/d, g, (1.02, 1.12))
@ad(284)
def s048(t, g, d):
    s = kios(); juru(s, g, MB); tamu(s, g, ng=(284, 289), mouth='senyum'); return bidik(s, 'B', t/d, g, (1.04, 1.08), fokus=MB)
@ad(290)
def s049(t, g, d):   # menekuk lututnya sendiri sebagai contoh
    s = kios('jumat', 'kanan', False); juru(s, g, MB); c = tamu(s, g, ng=(290, 294), build=False, lihat=mix(MA, (-.2, .3, -1.7), bump(t, .5, 2.))); q = abs(math.sin(t*4))*.16*ss(t, .3, .6); c.fR = (0, q, 0); c.build(s.sc); benda_meja(s, 'daftar'); return bidik(s, 'sisi', t/d, g, (1.2, 1.28), geser=(0, 0, .15))
@ad(295)
def s050(t, g, d):
    s = kios(); juru(s, g, MB, ng=(295, 299), by=.5); tamu(s, g); return bidik(s, 'A', t/d, g, (1.10, 1.18))
@ad(300)
def s051(t, g, d):   # heran
    s = kios(); luar(s, g); juru(s, g, MB); c = tamu(s, g, build=False, by=.7, open=1.15); c.hr += .22*ss(t, .3, .8); c.build(s.sc); return bidik(s, 'B2', t/d, g, (1.02, 1.10))
@ad(306)
def s052(t, g, d):
    s = kios('jumat', 'kanan', False); juru(s, g, MB, by=.4); c = tamu(s, g, build=False, by=.7, ayun=.5); c.hr += .22; c.build(s.sc); benda_meja(s, 'daftar uang'); return bidik(s, 'sisi', t/d, g, (1.1, 1.2))
@ad(312, -.45)
def s053(t, g, d):
    s = kios(); juru(s, g, MB); c = tamu(s, g, build=False, ng=(312, 316), by=.3); c.hr += .22*(1-ss(t, .1, .4)); c.face(mouth='senyum') if g > E(316)+.05 else None; c.build(s.sc); return s.cam((.75, 1.18, -3.8), (-.2, .95, -1.2), 32, k=t/d, g=g, fov2=25).fokus(MB)
@ad(316, .05, True)
def s054(t, g, d):   # sekelebat: kakak mengejar adiknya
    s = Shot(dunia, 'minggu', 'seberang'); b = di(tk(bimo, 'rumah', kecil=True), .50-t*1.9, 1.65, -PI/2).napas(g); b.jalan(t*1.9+.2, 1.25); b.face(mouth='tawa', mo=.7, eyes='senang'); b.build(s.sc); c = di(tk(laras, 'lama'), 1.9-t*1.9, 1.75, -PI/2).napas(g, 1); c.jalan(t*1.9, 1.2); c.hR = (.0, .1, .95); c.face(mouth='tawa', mo=.6, eyes='senang'); c.build(s.sc); return s.cam((.7-t*1.5, 1.35, 7.2), (.95-t*1.5, .95, 1.6), 40, g=g)
