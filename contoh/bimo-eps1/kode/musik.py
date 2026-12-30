"""Backsound komedi "te-ne-net" dan efek suara, semua disintesis dari nol (gubahan sendiri).
Gaya petik hangat mengikuti ukuran video referensi (petikan C4-C6, pola pendek berulang, bas berkelanjutan); melodinya baru.
Keluaran: audio/musik.wav, audio/efek.wav (48 kHz stereo)."""
import json, math
import numpy as np, soundfile as sf
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SR = 48000; KATA = json.load(open(f'{R}/audio/kata.json')); K = lambda i: KATA[i][1]; E = lambda i: KATA[i][2]
AKHIR = json.load(open(f'{R}/cerita.json'))['akhir']; N = int((AKHIR+1)*SR); rng = np.random.default_rng(7)
mus = np.zeros((2, N)); fx = np.zeros((2, N)); hz = lambda m: 440*2**((m-69)/12)
def put(buf, x, t, pan=0., g=1.):
    i = int(t*SR); 
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), buf.shape[1]-i)
    if n > 0: a = (pan+1)*math.pi/4; buf[0, i:i+n] += x[:n]*g*math.cos(a)*1.2; buf[1, i:i+n] += x[:n]*g*math.sin(a)*1.2
def tt(d): return np.arange(int(d*SR))/SR
def lp(x, fc):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR); return np.fft.irfft(X/(1+(f/fc)**4)**.5, len(x))
def bp(x, a, b):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR); return np.fft.irfft(X*np.exp(-((np.log(np.maximum(f, 1)/math.sqrt(a*b)))/(math.log(b/a)/2))**2), len(x))
def tail(x, d=.01): n = int(d*SR); x = x.copy(); x[-n:] *= np.linspace(1, 0, n); return x
_c = {}
def kal(m, v=1.):
    """kalimba hangat"""
    if m not in _c:
        t = tt(1.5); f = hz(m); x = np.sin(2*np.pi*f*t)*(.75*np.exp(-t/.16)+.25*np.exp(-t/.55))+.20*np.sin(2*np.pi*2*f*t)*np.exp(-t/.09)+.05*np.sin(2*np.pi*5.4*f*t)*np.exp(-t/.02)
        x += lp(rng.normal(0, 1, len(t)), 2500)*np.exp(-t/.004)*.25; _c[m] = tail(x*np.minimum(1, t/.0015))
    return _c[m]*v
def mar(m, v=1.):
    if ('m', m) not in _c: t = tt(.7); f = hz(m); _c['m', m] = tail((np.sin(2*np.pi*f*t)*np.exp(-t/.14)+.25*np.sin(2*np.pi*3.93*f*t)*np.exp(-t/.035))*np.minimum(1, t/.002))
    return _c['m', m]*v
def piz(m, v=1., d=.45):
    t = tt(d); f = hz(m); x = sum(np.sin(2*np.pi*f*k*t+k)/k**1.5*np.exp(-t*(6+3.0*k)) for k in range(1, 8)); return tail(x*np.minimum(1, t/.003)*v)
def sub(m, d, v=1.):
    t = tt(d+.15); f = hz(m); x = np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t); e = np.minimum(1, t/.02)*np.minimum(1, np.maximum(0, (d+.15-t)/.15)); return x*e*v*(.6+.4*np.exp(-t/.4))
def siul(m, d, v=1., m0=None):
    t = tt(d+.08); f = hz(m)*(1+.006*np.sin(2*np.pi*5.5*t)*np.minimum(1, t/.2))
    if m0: f = f*(hz(m0)/hz(m))**np.exp(-t/.03)
    x = np.sin(2*np.pi*np.cumsum(f)/SR)+.08*np.sin(4*np.pi*np.cumsum(f)/SR); x += bp(rng.normal(0, 1, len(t)), hz(m)*.9, hz(m)*1.15)*.25; return x*np.minimum(1, t/.03)*np.minimum(1, np.maximum(0, (d+.08-t)/.08))*v
def jentik(v=1.): t = tt(.12); return bp(rng.normal(0, 1, len(t)), 1300, 3000)*np.exp(-t/.018)*3*v
def kocok(v=1.): t = tt(.07); return bp(rng.normal(0, 1, len(t)), 5000, 9500)*np.exp(-((t-.012)/.016)**2)*2.2*v
def kayu(f=900, v=1.): t = tt(.12); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.51*t))*np.exp(-t/.022)*v
def kick(v=1.): t = tt(.35); return np.sin(2*np.pi*np.cumsum(52+90*np.exp(-t/.03))/SR)*np.exp(-t/.11)*np.minimum(1, t/.002)*v
def tuba(m, d, v=1., wah=False, turun=0.):
    t = tt(d+.1); f = hz(m)*2**(-turun*np.maximum(0, t-d*.35)/d/12)*(1+.012*np.sin(2*np.pi*5*t)*np.minimum(1, t/.25)); p = 2*np.pi*np.cumsum(f)/SR; w = (.5-.5*np.cos(2*np.pi*np.minimum(t/d, 1)))**.5 if wah else np.ones_like(t)
    x = sum(np.sin(k*p)/k**(1.0+.9*(1-w)) for k in range(1, 9)); return x*np.minimum(1, t/.025)*np.minimum(1, np.maximum(0, (d+.1-t)/.1))*v*.5

# ---------------------------------------------------------------- pola
BPM = 106; S = 60/BPM/4   # not 1/16 = 0,1415 dtk ("te-ne-net")
AK = dict(C=(48, (60, 64, 67, 72, 76)), Am=(45, (57, 64, 69, 72, 76)), F=(41, (60, 65, 69, 72, 77)), G=(43, (59, 62, 67, 71, 74)), Dm=(50, (57, 62, 65, 69, 74)), E=(40, (59, 64, 68, 71, 76)), Fm=(41, (60, 65, 68, 72, 77)), A7=(45, (61, 64, 67, 73, 76)), D7=(50, (60, 66, 69, 74, 78)))
#   motif: (langkah 1/16, indeks nada akor, tekanan)
MA = [[(0, 3, 1), (1, 2, .7), (2, 3, .9), (4, 4, 1), (6, 2, .7), (8, 3, 1), (9, 2, .7), (10, 1, .8), (12, 2, .9)], [(0, 3, 1), (1, 2, .7), (2, 3, .9), (4, 1, .8), (6, 2, .8), (8, 4, 1), (9, 3, .7), (10, 4, .9), (14, 3, .7)]]
MB = [[(0, 1, 1), (2, 2, .8), (3, 3, .8), (6, 2, .8), (8, 1, .9), (10, 2, .8), (11, 3, .8), (14, 4, .8)]]
MC = [[(0, 2, 1), (1, 1, .6), (2, 2, .8), (8, 3, 1), (9, 2, .6), (10, 3, .8)], [(0, 2, 1), (1, 1, .6), (2, 2, .8), (7, 0, .8), (8, 1, .9)]]
def bagian(t0, t1, akor, motif, v=1., per=1, bas='oom', perk=1, S=S, tr=0, mel=None, inst=kal, swing=.10, okt=0):
    """Mainkan pola dari t0 sampai t1. akor diganti tiap 'per' birama 16 langkah."""
    b = 0; t = t0
    while t < t1-.05:
        r, tn = AK[akor[(b//per) % len(akor)]]; m = motif[b % len(motif)]
        put_ = lambda x, st, pan, g, buf=mus: put(buf, x, t+(st+(swing if st % 2 else 0))*S+rng.normal(0, .002), pan, g) if t+st*S < t1-.03 else None
        for st, i, a in m: put_(inst(tn[i]+tr+okt), st, (-.3, .3, -.12, .22, .05)[i], v*a*.30)
        if bas == 'oom':
            for st, q in ((0, 0), (4, 12), (8, 7), (12, 12)): put_(piz(r+q+tr-(12 if r+q > 55 else 0)), st, 0, v*.42)
        if bas == 'dua':
            for st in (0, 6, 8): put_(piz(r+tr, d=.5), st, 0, v*.46)
        if bas == 'panjang': put_(sub(r+tr-(12 if r > 47 else 0), min(15*S, t1-t-.05)), 0, 0, v*.20)
        if bas == 'jingkat':
            for st, q in ((0, 0), (4, 3), (8, 5), (12, 6)): put_(piz(r+q+tr, d=.35), st, 0, v*.46)
        if perk >= 1: [put_(kocok(), st, .35, v*.055*(1.4 if st % 4 == 2 else .8)) for st in range(0, 16, 2)]
        if perk >= 2: [put_(jentik(), st, -.15, v*.085) for st in (4, 12)]; put_(kick(), 0, 0, v*.30); put_(kick(), 7 if b % 2 else 8, 0, v*.24)
        if perk >= 3: [put_(kayu(820 if st % 3 else 1050), st, .4, v*.05) for st in (0, 3, 6, 10, 12, 14)]
        if mel:
            for st, n, d in mel[b % len(mel)]: put_(siul(n+tr, d*S*.92, m0=n+tr-2), st, .08, v*.085)
        t += 16*S; b += 1
def pukul(t, nada, v=1., inst=kal): [put(mus, inst(n), t+.012*i, (i-1)*.25, v*.34) for i, n in enumerate(nada)]
SIUL = [[(0, 76, 2), (3, 79, 1), (4, 81, 3), (8, 79, 2), (10, 76, 2), (12, 72, 3)], [(0, 74, 2), (3, 76, 1), (4, 77, 3), (8, 76, 2), (10, 74, 4)], [(0, 76, 2), (3, 79, 1), (4, 84, 3), (8, 81, 2), (10, 79, 2), (12, 76, 3)], [(0, 77, 2), (2, 76, 2), (4, 74, 2), (6, 71, 2), (8, 72, 6)]]

# ---------------------------------------------------------------- ARANSEMEN A05 (indeks kata: python video.py kata; P = awal adegan)
P = json.load(open(f'{R}/audio/adegan.json')); AK.update(Em=(40, (59, 64, 67, 71, 76)), Bb=(46, (58, 62, 65, 70, 74)))
def jeb(t, nada, v=1.0, inst=mar): pukul(t, nada, v, inst); put(mus, kick(), t, 0, .5*v)
def bant(t0, t1, akor, v=1., lama=3.2):
    """Bantalan lembut: nada panjang saling menyambung untuk bagian haru."""
    i = 0; t = t0
    while t < t1-.2:
        d = min(lama, t1-t); u = tt(d+.7); e = np.minimum(1, u/.7)*np.minimum(1, np.maximum(0, (d+.7-u)/.7)); r, tn = AK[akor[i % len(akor)]]
        for j, m in enumerate((r+12 if r < 45 else r, tn[0], tn[1], tn[2])): f = hz(m); put(mus, (np.sin(2*np.pi*f*u+.6*np.sin(2*np.pi*.23*u+j))+.18*np.sin(4*np.pi*f*u))*e, t, (-.3, .25, -.1, .35)[j], v*.040)
        t += d; i += 1
def lagu(t0, nada, S=.62, v=.13):
    """Melodi jarang: (ketukan, nada)."""
    [put(mus, kal(m), t0+q*S+rng.normal(0, .004), .12*(-1)**i, v) for i, (q, m) in enumerate(nada)]
PL = S*1.42                        # ketukan pelan untuk bagian haru
ringan = dict(perk=1, bas='jingkat'); T1 = [(0, 72), (1, 76), (2, 79), (4, 76), (5, 74), (6, 72)]; T2 = [(0, 69), (1, 72), (2, 76), (4, 74), (5, 72), (6, 67)]
# --- Jumat: ringan dan penasaran
pukul(0., (60, 64, 67, 72), .8); bagian(.28, K(20)-.1, ['C', 'F'], MB, .85, perk=1, bas='dua'); bagian(K(29)-.1, K(34)-.1, ['F', 'G'], MC, .7, **ringan)
jeb(E(39)+.12, (44, 56, 59, 62), .85); bagian(K(47)-.1, K(66)-.05, ['Am', 'E', 'Am', 'F'], MC, .7, **ringan)
bagian(K(66)-.05, K(105)-.15, ['C', 'F', 'G', 'C'], MA, .95, perk=2, mel=SIUL); bagian(K(105)-.1, K(116)-.1, ['Dm', 'G'], MC, .7, **ringan)
bagian(K(116)-.08, K(140)-.1, ['F', 'C', 'Dm', 'G'], MB, .85, perk=1, bas='dua'); pukul(K(148)-.05, (60, 64, 67, 72, 76), 1.); bagian(K(150)-.1, K(161)-.05, ['C', 'F'], MA, .85, perk=1)
bagian(K(162)-.1, K(185)-.1, ['F', 'C', 'Dm', 'C'], MC, .75, perk=0, bas='dua'); bagian(K(186)-.05, K(202)-.1, ['Am', 'E'], MC, .65, **ringan); jeb(K(200), (45, 57, 60), .6)
bagian(K(202), E(235)+.2, ['Dm', 'Am', 'F', 'E'], MC, .62, perk=0, bas='panjang', S=S*1.15); bagian(K(236), K(266)-.1, ['Am', 'F', 'C', 'E'], MB, .68, perk=0, bas='dua', S=S*1.1); bant(K(236), K(276), ['Am', 'F'], .8)
bagian(K(276)-.1, K(295)-.1, ['C', 'G', 'F'], MB, .72, perk=1, bas='dua'); [put(mus, kal(m), K(300)+i*.15, 0, .13) for i, m in enumerate((67, 71, 74, 79))]; pukul(K(312), (60, 64, 67, 72), .8); lagu(E(316)+.05, [(0, 72), (.35, 76), (.7, 79)], .5, .16)
# --- tiga tahun lalu: pelan
bant(K(317)-.1, K(359)-.05, ['Am', 'F', 'C', 'G'], 1.15); lagu(K(317)+.3, T2, .72, .12); lagu(K(332), T2, .70, .11); lagu(K(344), T1, .66, .11)
bagian(K(359)-.05, K(381)-.1, ['F', 'C', 'G', 'C'], MB, .8, perk=1, bas='dua'); bant(K(381), K(416), ['Am', 'F'], 1.); bagian(K(381), K(416)-.1, ['Am', 'F', 'Dm', 'E'], MC, .55, perk=0, bas='panjang', S=PL)
bagian(K(422)-.1, K(437)-.1, ['F', 'G'], MC, .75, **ringan); pukul(K(438), (60, 67, 72, 76), .9); pukul(K(440), (64, 67, 72, 79), .8); bagian(K(442)-.05, K(457)-.1, ['C', 'F'], MB, .72, perk=1, bas='dua')
bant(K(457)-.1, K(495), ['Am', 'F', 'Dm', 'Am'], 1.); lagu(K(463), T2, .62, .10); lagu(K(486), [(0, 69), (1, 72), (2, 76), (3, 74)], .6, .12)
bagian(K(503)-.05, K(509)-.1, ['C'], MC, .6, **ringan); bagian(K(510)-.05, K(537)+.6, ['F', 'C', 'G'], MB, .78, perk=1, bas='dua')
bagian(K(538)-.1, K(549)-.1, ['F', 'C'], MC, .72, **ringan); pukul(K(547), (59, 62), .6); bagian(K(549)-.05, E(562)+.1, ['C', 'F', 'G'], MA, .82, perk=1); jeb(K(564), (43, 55, 59), .55)
# --- Bapak membaca daftar: hampir sepi, lalu haru
bant(K(570), K(584), ['Am', 'F'], .9); bant(K(584)+.4, K(603), ['F', 'C', 'Dm', 'C'], .9, 2.8); lagu(K(586)+.6, [(0, 69), (2, 72), (4, 71)], .55, .10)
bagian(K(603)-.05, K(632)-.05, ['C', 'F', 'G', 'C'], MA, .85, perk=2); jeb(K(618), (43, 55, 59, 62), .7); bagian(K(632), K(640)-.1, ['F', 'G'], MC, .65, **ringan)
bagian(K(640), K(657)-.1, ['C', 'F'], MC, .58, perk=0, bas='dua'); bant(K(657), K(670)-.1, ['Dm', 'Am'], 1.); bagian(K(670)-.05, K(682)-.05, ['C', 'F', 'G'], MA, .95, perk=3); lagu(K(685)-.1, [(0, 72), (1, 76), (2, 79)], .42, .15)
# --- Sabtu, hujan
bant(K(688)-.1, K(746), ['Am', 'F', 'C', 'G'], 1.); lagu(K(690), T2, .74, .11); lagu(K(711), T2, .7, .09); lagu(K(730), [(0, 69), (2, 72), (4, 76)], .7, .10)
bagian(K(747), K(768)-.1, ['F', 'C'], MC, .52, perk=0, bas='panjang', S=PL); lagu(K(768), T1, .62, .11); bant(K(768), K(792), ['F', 'C', 'Am'], 1.05); lagu(K(785), T2, .5, .12)
bant(K(792), K(851), ['Am', 'F', 'C', 'G', 'Am', 'F', 'Dm', 'E'], 1.1, 3.0); lagu(K(804), T2, .8, .10); lagu(K(824), [(0, 69), (2, 67), (4, 64)], .7, .09); lagu(K(840), T2, .62, .09)
bant(K(853)-.1, K(862)+.4, ['F', 'C'], 1.); lagu(K(853), [(0, 72), (1, 74), (2, 76), (4, 79)], .55, .11)
# K(863) .. "Utuh": sepi, hanya hujan
lagu(E(879)+.45, [(0, 72), (1, 76), (2, 79), (3, 84)], .42, .13); bant(E(879)+.4, K(903), ['F', 'C', 'G', 'C'], 1.15); lagu(K(884), T1, .66, .11)
bagian(K(903), K(911)-.1, ['F', 'C'], MC, .6, perk=0, bas='dua'); bant(K(911), K(941), ['Am', 'F', 'Dm', 'G'], .95); lagu(K(929), [(0, 67), (1, 71), (2, 74)], .5, .10); pukul(K(946), (60, 64, 67, 72, 76), 1.)
# --- Minggu cerah
bagian(K(947)-.1, K(980)-.1, ['C', 'F', 'G', 'C'], MB, .9, perk=1, bas='dua', mel=SIUL); bant(K(980)-.1, K(989), ['F', 'C'], 1.); lagu(K(980), T1, .55, .12)
bagian(K(989)-.1, K(1015)-.1, ['F', 'G', 'C', 'Am'], MA, .95, perk=2); bagian(K(1015)-.08, K(1029)-.05, ['Dm', 'G'], MC, .75, **ringan); jeb(K(1031), (44, 56, 59, 62), .8); pukul(K(1040), (52, 55), .7, mar)
bagian(K(1047)-.05, K(1051)-.1, ['E'], MC, .7, perk=1, bas='jingkat', S=S*.8); jeb(K(1051), (36, 48, 55, 60, 64, 67), 1.05); bagian(K(1053)-.05, K(1057)-.1, ['C', 'F', 'G'], MA, 1.05, perk=3, S=S*.84)
bagian(K(1057)-.05, K(1079)-.05, ['F', 'C', 'G', 'Am'], MB, .75, perk=1, bas='panjang', S=S*1.1); bant(K(1071), AKHIR-.6, ['F', 'C'], 1.1); lagu(K(1079), T1, .50, .13); lagu(E(1087)+.15, [(0, 79), (1, 84)], .45, .13); pukul(AKHIR-1.35, (48, 60, 64, 67, 72), .7)

# gema ruang pendek + pemanis
def ruang(x, wet=.16, rt=.9):
    n = int(rt*1.3*SR); t = np.arange(n)/SR; o = np.zeros_like(x); L = x.shape[1]+n; m = 2**int(math.ceil(math.log2(L)))
    for c in range(2): ir = lp(rng.normal(0, 1, n), 4200)*np.exp(-6.9*t/rt)*np.minimum(1, t/.008); ir /= np.sqrt((ir**2).sum()); o[c] = np.fft.irfft(np.fft.rfft(x[c], m)*np.fft.rfft(ir, m), m)[:x.shape[1]]
    return x+wet*o
mus = ruang(mus)

# ---------------------------------------------------------------- efek suara
def desir(d=.35, a=500, b=3500, v=1.):
    t = tt(d); n = rng.normal(0, 1, len(t)); return (bp(n, a, a*2)*(1-t/d)+bp(n, b/2, b)*(t/d))*np.sin(np.pi*t/d)**2*2*v
def pop_(f=520, v=1.): t = tt(.09); return np.sin(2*np.pi*np.cumsum(f*(1+1.2*t/.09))/SR)*np.sin(np.pi*np.minimum(1, t/.09))**.6*v
def klik(f=2400, v=1.): t = tt(.10); return (np.sin(2*np.pi*f*t)*np.exp(-t/.012)+.7*np.sin(2*np.pi*f*1.47*t)*np.exp(-t/.02)+bp(rng.normal(0, 1, len(t)), 2000, 7000)*np.exp(-t/.004))*v
def ting(m=88, v=1.): t = tt(1.4); f = hz(m); return tail((np.sin(2*np.pi*f*t)*np.exp(-t/.4)+.4*np.sin(2*np.pi*2.76*f*t)*np.exp(-t/.12))*v)
def debuk(v=1., f=70): t = tt(.28); return (np.sin(2*np.pi*np.cumsum(f+70*np.exp(-t/.02))/SR)*np.exp(-t/.06)+lp(rng.normal(0, 1, len(t)), 900)*np.exp(-t/.025)*.8)*v
def boing(v=1., f=180): t = tt(.55); return np.sin(2*np.pi*np.cumsum(f*(1+.45*np.sin(2*np.pi*(13-8*t)*t)*np.exp(-t/.25))*(1+.6*t))/SR)*np.exp(-t/.17)*np.minimum(1, t/.004)*v
def jangkrik(d, v=1.):
    t = tt(d); g = (np.sin(2*np.pi*16*t) > 0)*((t % .62) < .26); return lp(np.sin(2*np.pi*4300*t)*g, 6000)*np.minimum(1, t/.05)*np.minimum(1, (d-t)/.05)*v
def kunyah_(v=1.): t = tt(.09); return bp(rng.normal(0, 1, len(t)), 350, 1500)*np.exp(-((t-.025)/.022)**2)*2.2*v
def endus(v=1.): t = tt(.16); return bp(rng.normal(0, 1, len(t)), 1200, 3800)*np.sin(np.pi*t/.16)**1.5*1.6*v
def peluit(d=.55, v=1.): t = tt(d); return np.sin(2*np.pi*np.cumsum(2350+160*np.sign(np.sin(2*np.pi*24*t)))/SR)*np.minimum(1, t/.01)*np.minimum(1, (d-t)/.04)*v
def napas_(v=1.): t = tt(.75); return bp(rng.normal(0, 1, len(t)), 450, 1600)*np.sin(np.pi*np.minimum(1, t/.75))**1.2*1.6*v
def kertas(v=1.): t = tt(.10); return bp(rng.normal(0, 1, len(t)), 2500, 8000)*np.exp(-t/.02)*1.8*v
F = lambda x, t, g=.3, pan=0.: put(fx, x, t, pan, g)
def hujan_(d, v=1., f=(900, 6500)):
    """Desis hujan dengan tetes-tetes."""
    t = tt(d); x = bp(rng.normal(0, 1, len(t)), *f)*.5
    for q in rng.uniform(0, max(.01, d-.03), int(70*d)): a = int(q*SR); u = tt(.02)[:len(x)-a]; x[a:a+len(u)] += np.sin(2*np.pi*rng.uniform(1500, 4200)*u)*np.exp(-u/.004)*rng.uniform(.2, .9)
    return x*np.minimum(1, t/.05)*np.minimum(1, np.maximum(0, (d-t)/.18))*v
def byur(v=1.): t = tt(1.0); n = rng.normal(0, 1, len(t)); return (bp(n, 250, 1400)*np.exp(-t/.16)*1.6+bp(n, 1500, 7000)*np.exp(-t/.30)*.9)*np.minimum(1, t/.012)*v
def guntur(v=1., d=2.0): t = tt(d); n = rng.normal(0, 1, len(t)); return tail((bp(n, 1200, 8000)*np.exp(-t/.05)*1.4+lp(n, 220)*5*np.exp(-t/.55)*(.7+.3*np.sin(2*np.pi*3.1*t+1)))*np.minimum(1, t/.004)*v, .2)
def tik(f=1500, v=1.): t = tt(.08); return np.sin(2*np.pi*np.cumsum(f*(1+.9*t/.08))/SR)*np.exp(-t/.018)*v
def slide(f0, f1, d, v=1.): t = tt(d); q = t/d; f = f0*(f1/f0)**q*(1+.012*np.sin(2*np.pi*7*t)); p = 2*np.pi*np.cumsum(f)/SR; return (np.sin(p)+.15*np.sin(2*p))*np.minimum(1, t/.02)*np.minimum(1, (d-t)/.03)*v
def gdb(t, g=.34, tinggi=2.5, sl=True):
    """Gedebuk: siulan turun, hantaman, kerikil."""
    d = math.sqrt(2*tinggi/15)
    if sl: F(slide(1500, 420, d), t-d, .045)
    F(debuk(1., 58), t, g); F(debuk(.7, 95), t+.012, g*.6); F(desir(.35, 200, 1200), t+.02, g*.35); [F(debuk(.5, 190), t+.10+i*.06, g*.10, .3*(-1)**i) for i in range(4)]
def angin_(a, b, v=1.):
    d = b-a; t = tt(d); n = rng.normal(0, 1, len(t)); m = .5+.5*np.sin(2*np.pi*.7*t+1); return (bp(n, 250, 700)*(.5+.5*m)+bp(n, 700, 1500)*m*.5)*np.minimum(1, t/.35)*np.minimum(1, (d-t)/.35)*1.6*v
def tepuk(d, v=1., n=16):
    t = tt(d); x = np.zeros(len(t))
    for q in rng.uniform(0, max(.01, d-.05), int(n*d)): a = int(q*SR); u = tt(.03)[:len(x)-a]; x[a:a+len(u)] += bp(rng.normal(0, 1, 1440), 900, 2600)[:len(u)]*np.exp(-u/.007)*rng.uniform(.6, 1.3)*2.5
    return x*v
# ---------------------------------------------------------------- EFEK A05
def tuts(v=1., n=0):   # satu ketukan mesin tik: palu logam pendek di atas karet
    r_ = np.random.default_rng(n); t = tt(.09); x = bp(r_.normal(0, 1, len(t)), 1400, 6500)*np.exp(-t/.007)*1.6+np.sin(2*np.pi*r_.uniform(230, 280)*t)*np.exp(-t/.016)*.8+np.sin(2*np.pi*2900*t)*np.exp(-t/.010)*.25; return x*v
def ketik(a, b, laju=6.5, v=.075, pan=0.):
    n0 = math.ceil((a*laju)); u = n0
    while (u+.55)/laju < b: F(tuts(1.+.25*math.sin(u*1.7), int(u) % 97), (u+.55)/laju, v, pan+.1*(-1)**int(u)); u += .5
def langkah(a, b, sela=.30, f=105, v=.07, pan0=0., pan1=0.):
    n = max(1, int((b-a)/sela)); [F(debuk(f=f+6*(i % 3)), a+i*sela, v, pan0+(pan1-pan0)*i/n) for i in range(n)]
def lembar_(t, v=.10): F(desir(.22, 1800, 6000), t, v); F(kertas(.8), t+.08, v*.8)
def hujan_luar(a, b, v0, v1=None, f=(700, 4200)):
    d = b-a; x = hujan_(d, 1., f); v1 = v0 if v1 is None else v1; F(x*np.linspace(v0, v1, len(x)), a, 1.)
p = lambda n: P[n]
F(klik(1500), .55, .10); F(ting(90), .60, .06); lembar_(p('s005')+.35); [F(klik(1900, .6), p('s005')+.6+i*.16, .05) for i in range(8)]; F(debuk(.5, 150), p('s008')+.1, .05)
for n in ('s015', 's017'): ketik(p(n)+.05, p(n)+1.6, 7. if n == 's015' else 6.5, .06)
langkah(p('s013')+.3, p('s013')+2.0, .42, 110, .035, -.3, .2); F(desir(.5, 300, 1200), p('s020')+.3, .08); F(debuk(.6, 120), p('s020')+1.5, .08); [F(kayu(420, .5), p('s021')+.2+i*.5, .03) for i in range(3)]
[lembar_(p('s023')+.15+i*.75, .08) for i in range(3)]; F(pop_(520), p('s025')+.15, .10); [F(debuk(.5, 170), p('s027')+.5+i*.55, .07) for i in range(4)]; [F(kunyah_(), p('s031')+.3+i*.28, .06) for i in range(4)]
F(klik(700, .7), p('s036')+.4, .07); F(desir(.4, 900, 2600), p('s037')+.5, .06); F(pop_(260), p('s038')+.6, .09); F(ting(84), p('s043')+.6, .04)
F(angin_(p('s044'), p('s045')), p('s044'), .06); F(desir(.5, 400, 1600), p('s045')+1.1, .06); F(debuk(.6, 140), p('s045')+2.9, .09); langkah(p('s054'), p('s054')+.7, .16, 110, .06)
gdb(p('s102')+1.6, .16, 1.2, False); F(kayu(520, .6), p('s102')+1.75, .05); [F(kayu(300, .6), p('s104')+.4+i*.62, .05) for i in range(5)]; [F(kayu(300, .6), p('s105')+.3+i*.6, .05) for i in range(3)]
[F(ting(m), p('s107')+.1+i*.22, .03) for i, m in enumerate((79, 84, 88, 91, 88, 84))]; langkah(p('s110')+.1, p('s110')+2.7, .27, 120, .06); F(debuk(.6, 130), p('s114')+.7, .08); [F(desir(.16, 1500, 4200), p('s115')+1.0+i*.62, .06) for i in range(4)]; F(ting(91), K(438), .05)
[F(kertas(1.), p('s120')+.55+i*.12, .08) for i in range(4)]; [F(desir(.10, 2500, 6000), p('s121')+.3+i*.24, .03) for i in range(6)]; [F(kertas(1.), p('s122')+.1+i*.07, .09) for i in range(4)]; F(debuk(.5, 170), p('s122')+.8, .05); lembar_(p('s123')+.9); F(desir(.7, 1200, 3500), p('s127')+.5, .07); F(desir(.7, 1200, 3500), p('s127')+1.4, .06)
[F(kayu(330, .8), p('s133')+.4+i*.75, .05) for i in range(4)]; F(desir(.4, 2000, 6000), p('s133')+1.2, .05); F(napas_(.5), p('s138')+1.2, .04); lembar_(p('s139')+.6); F(klik(1700, .5), p('s142')+1.05, .04); F(endus(.7), p('s142')+2.7, .05)
ketik(p('s145')+.1, p('s146')-.05, 6.5, .05); ketik(p('s146')+.05, p('s147')-.05, 7.5, .07); F(ting(93), p('s147')-.02, .06); [F(desir(.10, 2500, 6000), p('s148')+.4+i*.22, .035) for i in range(9)]
F(klik(900), p('s154')+.05, .07); langkah(p('s155'), p('s157')-.05, .19, 118, .06, .2, -.3)
# hujan Sabtu: di luar keras, di dalam teredam atap seng, reda sebelum "reda"
hujan_luar(p('s201')-.05, p('s202'), .14); hujan_luar(p('s202')-.05, p('s216'), .056); hujan_luar(p('s217'), p('s218'), .050); hujan_luar(p('s219'), p('s221'), .050); hujan_luar(p('s228'), p('s229'), .048); hujan_luar(p('s230'), p('s235'), .054); hujan_luar(p('s235')-.05, p('s236'), .16, .03); hujan_luar(p('s236')-.05, p('s239'), .022, .006)
langkah(p('s201')+.2, p('s201')+2.4, .45, 130, .05, .3, 0.); F(debuk(.5, 120), p('s205')+.9, .06); F(desir(.4, 300, 1200), p('s205')+.15, .06); lembar_(p('s209')+.5); F(klik(800, .6), p('s221')+1.6, .06); [F(klik(1500, .5), p('s222')+.6+i*.9, .025) for i in range(5)]
F(bp(rng.normal(0, 1, int(2.6*SR)), 1800, 7000)*.35, p('s226')+.03, .07); [F(klik(1200, .5), p('s227')+.5+i*.55, .035) for i in range(4)]; [F(tik(900, .5), p('s227')+.1+i*.5, .025, -.4) for i in range(5)]; F(klik(800, .6), p('s229')+1.4, .06); F(endus(.8), p('s232')+1.2, .05); F(endus(.6), p('s233')+2.6, .04); F(desir(.3, 700, 2500), p('s234')+.6, .05)
lembar_(p('s236')+.7); lembar_(p('s239')+.4); [F(desir(.10, 2500, 6000), p('s241')+.3+i*.24, .03) for i in range(6)]; F(jangkrik(3.4), p('s241')+.1, .014, .4)
langkah(p('s301')+.05, p('s301')+2.2, .42, 110, .05, .4, 0.); [F(slide(2600+300*(i % 2), 3300, .12), p('s301')+.5+i*.33, .012, -.4) for i in range(4)]; F(desir(.4, 2000, 6000), p('s302')+.4, .06); F(ting(90), p('s303')+1.7, .05); lembar_(p('s304')+.1, .07); F(debuk(.5, 120), p('s303')+.8, .07)
t_ = tt(2.0); F((lp(rng.normal(0, 1, len(t_)), 180)*4+np.sin(2*np.pi*52*t_)*.6)*np.minimum(1, t_/.2)*np.exp(-np.maximum(0, t_-1.1)/.4), p('s308'), .09, .3); F(bp(rng.normal(0, 1, int(.5*SR)), 2500, 8000)*np.exp(-tt(.5)/.15), p('s308')+1.3, .08, .3); langkah(p('s308')+1.8, p('s309')+2.3, .42, 112, .045)
langkah(p('s310'), p('s311'), .20, 120, .07, -.3, .3); [F(debuk(f=115), p('s311')+.2+i*.45, .035) for i in range(16)]; F(desir(.45, 2500, 7000), K(1019), .08); F(kunyah_(1.2), K(1022)+.05, .12); [F(kunyah_(), K(1022)+.4+i*.3, .05) for i in range(3)]; F(desir(.45, 2500, 7000), K(1025), .08); F(kunyah_(1.2), K(1031)+.05, .13); [F(kunyah_(), K(1031)+.5+i*.34, .055) for i in range(8)]
F(debuk(.6, 120), p('s315')+.1, .08); F(desir(.25, 300, 1400), p('s317')+.2, .07); F(slide(420, 980, .45), K(1053)-.1, .05); langkah(p('s319')+.02, p('s320')-.1, .155, 122, .085, .1, -.3)
langkah(p('s322')+.1, p('s323'), .19, 120, .06, .5, -.4)
for i in range(26): t0 = p('s323')+i*.185; F(debuk(f=118+5*(i % 3)), t0, .06*max(0., 1-i/26)**1.4, -.35-.3*i/26)          # langkah menjauh ke gang
[F(slide(700+90*(i % 3), 980, .16), p('s323')+.9+i*.42, .012*(1-i/8), -.6) for i in range(7)]

fx = ruang(fx, .10, .5)
ud = np.stack([lp(rng.normal(0, 1, N), 420)+.25*bp(rng.normal(0, 1, N), 700, 1800) for _ in range(2)]); fx += ud*.0052/np.sqrt((ud**2).mean())*np.interp(np.arange(N)/SR, [0, .5, AKHIR-.6, AKHIR], [0, 1, 1, 0])   # udara ruangan tipis, supaya jeda lelucon tidak mati total
sf.write(f'{R}/audio/musik.wav', (mus*.9/max(1, np.abs(mus).max())).T[:int(AKHIR*SR)], SR, subtype='PCM_16'); sf.write(f'{R}/audio/efek.wav', (fx*.9/max(1, np.abs(fx).max())).T[:int(AKHIR*SR)], SR, subtype='PCM_16')
print('puncak musik', np.abs(mus).max(), 'efek', np.abs(fx).max(), 'rms musik dB', 20*np.log10(np.sqrt((mus**2).mean())))
