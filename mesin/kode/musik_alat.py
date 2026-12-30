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
AK.update(Em=(40, (59, 64, 67, 71, 76)), Bb=(46, (58, 62, 65, 70, 74)))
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
# gema ruang pendek + pemanis
def ruang(x, wet=.16, rt=.9):
    n = int(rt*1.3*SR); t = np.arange(n)/SR; o = np.zeros_like(x); L = x.shape[1]+n; m = 2**int(math.ceil(math.log2(L)))
    for c in range(2): ir = lp(rng.normal(0, 1, n), 4200)*np.exp(-6.9*t/rt)*np.minimum(1, t/.008); ir /= np.sqrt((ir**2).sum()); o[c] = np.fft.irfft(np.fft.rfft(x[c], m)*np.fft.rfft(ir, m), m)[:x.shape[1]]
    return x+wet*o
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

def simpan():
    global mus, fx
    mus = ruang(mus); fx = ruang(fx, .10, .5)
    ud = np.stack([lp(rng.normal(0, 1, N), 420)+.25*bp(rng.normal(0, 1, N), 700, 1800) for _ in range(2)]); fx = fx+ud*.0040/np.sqrt((ud**2).mean())*np.interp(np.arange(N)/SR, [0, .5, AKHIR-.6, AKHIR], [0, 1, 1, 0])
    sf.write(f'{R}/audio/musik.wav', (mus*.9/max(1, np.abs(mus).max())).T[:int(AKHIR*SR)], SR, subtype='PCM_16'); sf.write(f'{R}/audio/efek.wav', (fx*.9/max(1, np.abs(fx).max())).T[:int(AKHIR*SR)], SR, subtype='PCM_16')
    print('puncak musik', np.abs(mus).max(), 'efek', np.abs(fx).max())
