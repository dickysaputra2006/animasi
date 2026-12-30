"""Tokoh kotak bersudut bulat (orisinal): rangka dengan IK dua ruas untuk tangan dan kaki, wajah 2D yang digambar per bingkai."""
import contextlib
import math
import numpy as np, cv2
from mesin import *

def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ss(x, a=0., b=1.):
    x = clamp((x-a)/(b-a) if b != a else float(x >= a)); return x*x*(3-2*x)
def lerp(a, b, k): return a+(b-a)*k
def back(x, s=1.9):
    x = clamp(x)-1; return 1+x*x*((s+1)*x+s)
def spring(t, f=2.6, d=5.0):
    """0 ke 1 dengan pantulan kecil; t detik sejak mulai."""
    return 0. if t <= 0 else 1-math.exp(-d*t)*math.cos(2*math.pi*f*t)
def bump(t, a, b):
    """0-1-0 halus antara a dan b."""
    return 0. if t <= a or t >= b else math.sin(math.pi*(t-a)/(b-a))**2


# ---------------------------------------------------------------- wajah
def _rgb(c): return tuple(float(x)*255 for x in (H(c) if isinstance(c, str) else c))
INK = (38, 26, 30)

def draw_face(res, f):
    K = 2; n = res*K; im = np.zeros((n, n, 4), np.uint8)
    skin = _rgb(f['skin']); im[..., :3] = np.uint8(skin)
    q = lambda v: int(round(v*n*16))
    def ell(x, y, a, b, col, ang=0, s0=0, s1=360, th=-1):
        cv2.ellipse(im, (q(x), q(y)), (max(1, q(a)), max(1, q(b))), ang, s0, s1, (*col, 255), th, cv2.LINE_AA, 4)
    def line(pts, col, th):
        cv2.polylines(im, [np.array([(q(x), q(y)) for x, y in pts], np.int32)], False, (*col, 255), max(1, int(th*n)), cv2.LINE_AA, 4)
    def poly(pts, col): cv2.fillPoly(im, [np.array([(q(x), q(y)) for x, y in pts], np.int32)], (*col, 255), cv2.LINE_AA, 4)
    dark = tuple(x*.55 for x in skin); ex, ey = f['ex'], f['ey']; es = f['es']
    if f['blush']:
        for sd in (-1, 1): ell(.5+sd*(ex+.10), ey+.17, .065, .036, tuple(lerp(a, b, .55) for a, b in zip(skin, (255, 110, 110))))
    if f['freck']:
        for sd in (-1, 1):
            for dx, dy in ((0, 0), (.035, .022), (-.03, .025)): ell(.5+sd*(ex+.02)+dx, ey+.135+dy, .008, .008, tuple(x*.72 for x in skin))
    op = f['open']; typ = f['eyes']
    for sd in (-1, 1):
        x = .5+sd*ex; o = clamp(op, 0, 1.25)
        if typ == 'polos': continue
        if typ in ('senang', 'tutup') and f.get('bulat'): line([(x+.055*v, ey+(.024-.050*(1-v*v) if typ == 'senang' else -.006+.028*(1-v*v))) for v in np.linspace(-1, 1, 19)], INK, .018)
        elif typ == 'senang': line([(x-.07, ey+.03), (x-.035, ey-.025), (x, ey-.042), (x+.035, ey-.025), (x+.07, ey+.03)], INK, .024)
        elif typ == 'kejap': line([(x-.06, ey-.045), (x+.05*1, ey), (x-.06, ey+.045)] if sd < 0 else [(x+.06, ey-.045), (x-.05, ey), (x+.06, ey+.045)], INK, .024)
        elif typ == 'tutup' or o < .14: line([(x-.07, ey+.005), (x-.03, ey+.026), (x+.03, ey+.026), (x+.07, ey+.005)], INK, .022)
        elif typ == 'kedip1' and sd > 0: line([(x-.07, ey+.03), (x-.035, ey-.025), (x, ey-.042), (x+.035, ey-.025), (x+.07, ey+.03)], INK, .024)
        elif typ == 'titik':   # style 2: mata lonjong hitam dengan kilau putih
            w, h = .031*es, .056*es*o; px = x+f['gx']*.030; py = ey+f['gy']*.026
            ell(px, py, w, h, INK); ell(px+.006*es, py-h*.42, .0125*es, .019*es*min(1, o), (255, 255, 255))
            if f['lash']: line([(px+sd*w*.55, py-h*.72), (px+sd*(w+.024), py-h*1.18)], INK, .013)
        else:
            w, h = .080*es, .098*es*o; cy = ey+(1-min(1, o))*.03
            ell(x, cy, w+.012, h+.012, INK); ell(x, cy, w, h, (255, 255, 255))
            pr = f['pupil']*.050*es; px = x+f['gx']*(w-pr*.8)*.92; py = cy+f['gy']*max(0, h-pr*.8)*.92; pv = min(pr*1.12, h)
            ell(px, py, pr, pv, INK); ell(px-pr*.32, py-pv*.38, pr*.32, pv*.30, (255, 255, 255))
            if o < .9: line([(x-w-.012, cy-h*.55), (x, cy-h-.004), (x+w+.012, cy-h*.55)], INK, .020)
            if f['lash']: line([(x+sd*(w+.004), cy-h*.35), (x+sd*(w+.045), cy-h*.75)], INK, .016)
        if f.get('bulat'):   # alis lengkung tipis
            by = ey-.115*es-f['by']*.04; ba = f['ba']; line([(x+.058*v, by+sd*ba*.05*v-.004+.026*v*v) for v in np.linspace(-1, 1, 17)], INK, .016); continue
        bc = _rgb(f['browc']); by = ey-.098*es*max(.75, min(1.2, op if typ == 'biasa' else 1))-.052-f['by']*.05; ba = f['ba']; bw = .078
        line([(x-bw, by-sd*ba*.06+.006), (x, by-.012), (x+bw, by+sd*ba*.06+.006)], bc, f['bth'])
    mx, my = .5+f['mx'], f['my']; m = f['mouth']; mo = f['mo']; red = (150, 40, 48); tg = (236, 110, 118); w = f['mw']
    if f['stache']:
        sc_ = _rgb(f['stache']); yy = my-.055
        poly([(.5-.13, yy+.03), (.5-.10, yy-.02), (.5, yy-.035), (.5+.10, yy-.02), (.5+.13, yy+.03), (.5+.06, yy+.022), (.5, yy+.01), (.5-.06, yy+.022)], sc_)
    if m == 'senyum' and f.get('bulat'): line([(mx+w*v, my-.014+.036*(1-v*v)) for v in np.linspace(-1, 1, 21)], INK, .017)
    elif m == 'senyum': line([(mx-w, my-.012), (mx-w*.5, my+.018), (mx, my+.028), (mx+w*.5, my+.018), (mx+w, my-.012)], INK, .020)
    elif m == 'miring': line([(mx-w, my+.012), (mx, my+.016), (mx+w*.6, my-.004), (mx+w*1.1, my-.03)], INK, .020)
    elif m == 'datar': line([(mx-w*.8, my), (mx+w*.8, my)], INK, .020)
    elif m == 'sedih': line([(mx-w*.9, my+.026), (mx-w*.4, my+.002), (mx, my-.004), (mx+w*.4, my+.002), (mx+w*.9, my+.026)], INK, .020)
    elif m == 'gugup': line([(mx-w+2*w*i/6, my+(.013 if i % 2 else -.013)) for i in range(7)], INK, .018)
    elif m == 'gigi':
        poly([(mx-w*1.15, my-.035), (mx+w*1.15, my-.035), (mx+w*.8, my+.045), (mx-w*.8, my+.045)], INK); poly([(mx-w*1.0, my-.022), (mx+w*1.0, my-.022), (mx+w*.72, my+.032), (mx-w*.72, my+.032)], (255, 255, 255))
        line([(mx-w*.9, my+.005), (mx+w*.9, my+.005)], (170, 170, 180), .006)
    elif m == 'tawa':
        poly([(mx-w*1.2, my-.04)]+[(mx+w*1.2*math.cos(a), my-.04+(.05+.07*mo)*math.sin(a)) for a in np.linspace(math.pi, 0, 14)], INK)
        poly([(mx-w*1.05, my-.03)]+[(mx+w*1.05*math.cos(a), my-.03+(.035+.065*mo)*math.sin(a)) for a in np.linspace(math.pi, 0, 14)], red)
        poly([(mx-w*1.02, my-.03), (mx+w*1.02, my-.03), (mx+w*.95, my-.008), (mx-w*.95, my-.008)], (255, 255, 255))
        ell(mx, my-.01+.05*mo+.01, w*.5, .022, tg)
    elif m == 'o': ell(mx, my+.01, .034+.02*mo, .042+.045*mo, INK); ell(mx, my+.012, .022+.018*mo, .030+.042*mo, red)
    elif m == 'teriak':
        ell(mx, my+.03, .10, .05+.075*mo, INK); ell(mx, my+.03, .085, .036+.072*mo, red); ell(mx, my+.055+.045*mo, .055, .028, tg); poly([(mx-.06, my-.008-.055*mo), (mx+.06, my-.008-.055*mo), (mx+.05, my+.012-.05*mo), (mx-.05, my+.012-.05*mo)], (255, 255, 255))
    elif m == 'bicara':
        if mo < .1: line([(mx-w*.75, my), (mx, my+.010), (mx+w*.75, my)], INK, .020)
        else:
            a = w*(.72+.2*(1-mo)); b = .014+.062*mo; ell(mx, my+.008, a+.010, b+.012, INK); ell(mx, my+.008, a, b, red)
            if mo > .35: ell(mx, my+.008+b*.55, a*.55, b*.4, tg)
            if mo > .25: poly([(mx-a*.7, my+.008-b*.8), (mx+a*.7, my+.008-b*.8), (mx+a*.6, my+.008-b*.45), (mx-a*.6, my+.008-b*.45)], (255, 255, 255))
    elif m == 'kunyah':
        line([(mx-w*.55, my+.012*mo), (mx, my-.008+.022*mo), (mx+w*.55, my+.012*mo)], INK, .020)
        for sd in (-1, 1): line([(mx+sd*w*.75, my-.03), (mx+sd*w*.9, my+.0), (mx+sd*w*.72, my+.035)], dark, .013)
    if f['remah']:
        r = np.random.default_rng(5)
        for i in range(int(f['remah'])):
            a = (.115, .02, .14, .05, .16, -.10, -.14, .10)[i % 8]+r.uniform(-.01, .01); b = (.045, .055, .01, .075, .055, .055, .02, -.01)[i % 8]
            s_ = r.uniform(.011, .019); ell(mx+a, my+b, s_+.005, s_*.8+.005, (120, 66, 20), 30*i); ell(mx+a, my+b, s_, s_*.8, (232, 164, 62), 30*i)
    if f['keringat'] > 0:
        y = ey-.06+.22*f['keringat']; x = .5+ex+.135; poly([(x, y-.05), (x+.026, y+.004), (x-.026, y+.004)], (120, 200, 250)); ell(x, y+.010, .027, .027, (120, 200, 250)); ell(x-.008, y+.006, .008, .012, (235, 250, 255))
    if f['mulus']: pass
    im = cv2.resize(im, (res, res), interpolation=cv2.INTER_AREA); im[..., 3] = 255; return im


FACE0 = dict(eyes='biasa', open=1.0, gx=0., gy=0., pupil=1.0, ba=0., by=0., mouth='senyum', mo=0., mx=0., mw=.085, remah=0, keringat=0., blush=False)


def text_tex(txt, w, h, bg=None, fg='#1c1a22', font='ExtraBold', size=None, border=None, sub=None, radius=0, pad=.08, name=None):
    from PIL import Image, ImageDraw, ImageFont
    name = name or ('txt', txt, w, h, bg, fg, size, border, sub, radius)
    if name in Tex.byname: return Tex.byname[name]
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = lambda x: tuple(int(v*255+.5) for v in H(x))
    if bg: d.rounded_rectangle([0, 0, w-1, h-1], radius, fill=c(bg)+(255,), outline=(c(border)+(255,)) if border else None, width=max(2, int(min(w, h)*.05)))
    F = lambda s: ImageFont.truetype(f'{HURUF}Inter-{font}.otf', s)
    ls = txt.split('\n'); s = size or h
    while s > 6 and (max(d.textlength(l, font=F(s)) for l in ls) > w*(1-2*pad) or s*1.12*len(ls) > h*(1-1.4*pad)*(1 if not sub else .7)): s = int(s*.95)-0 if s > 20 else s-1
    y0 = h/2-(s*1.12*(len(ls)-1))/2-(h*.13 if sub else 0)
    for i, l in enumerate(ls): d.text((w/2, y0+i*s*1.12), l, font=F(s), fill=c(fg)+(255,), anchor='mm')
    if sub:
        z = int(h*.16)
        while d.textlength(sub, font=F(z)) > w*.82: z -= 1
        d.text((w/2, h*.80), sub, font=F(z), fill=c(fg)+(255,), anchor='mm')
    return Tex.add(np.asarray(im), name)


def paint(name, w, h, fn):
    """Tekstur digambar dengan PIL: fn(draw, w, h)."""
    if name in Tex.byname: return Tex.byname[name]
    from PIL import Image, ImageDraw
    im = Image.new('RGBA', (w*2, h*2), (0, 0, 0, 0)); fn(ImageDraw.Draw(im), w*2, h*2); return Tex.add(np.asarray(im.resize((w, h), Image.LANCZOS)), name)


def _apron(g, w, h, t):
    from PIL import ImageFont
    g.text((w/2, h*.27), t, font=ImageFont.truetype(HURUF+'Inter-ExtraBold.otf', int(w*.23)), fill=(200, 52, 40, 255), anchor='mm')
    g.rounded_rectangle([w*.22, h*.52, w*.78, h*.82], int(w*.04), outline=(200, 52, 40, 255), width=int(w*.018))


# ---------------------------------------------------------------- rangka
def bone(p0, p1, zref):
    y = p0-p1; L = np.linalg.norm(y)+1e-9; y = y/L; x = np.cross(y, zref); n = np.linalg.norm(x)
    x = np.cross(y, [0.3, 0.1, 1.]) if n < 1e-4 else x; x = x/np.linalg.norm(x); z = np.cross(x, y)
    M = np.eye(4); M[:3, 0] = x; M[:3, 1] = y; M[:3, 2] = z; M[:3, 3] = (p0+p1)/2; return M, L

def ik(a, c, l1, l2, pole):
    d = c-a; L = np.linalg.norm(d); mx = (l1+l2)*.999
    if L > mx: c = a+d/L*mx; d = c-a; L = mx
    L = max(L, abs(l1-l2)+1e-3, 1e-4); u = d/(np.linalg.norm(d)+1e-9); q = (l1*l1-l2*l2+L*L)/(2*L); h = math.sqrt(max(0, l1*l1-q*q))
    p = pole-(pole@u)*u; n = np.linalg.norm(p); p = p/n if n > 1e-5 else np.array([0, 0, 1.]); return a+u*q+p*h, c


# posisi tangan (sisi kanan; x ke luar) relatif bahu, satuan panjang lengan
P_TURUN = (.12, -.94, .10); P_ATAS = (.18, .92, .12); P_TUNJUK = (.02, .06, .98); P_PINGGANG = (.05, -.62, .16); P_DEPAN = (-.30, -.42, .62)
P_BORGOL = (-.50, -.42, .66); P_MULUT = (-.44, .22, .55); P_SAPA = (.50, .72, .25); P_LIPAT = (-.62, -.38, .42); P_BELAKANG = (-.25, -.70, -.35)
P_KEPALA = (-.05, .62, .30); P_SAMPING = (.86, -.05, .3)


def gambar_sandal(sc, M, c='#ffd21f', bunga='#ff4f6d'):
    """Sandal jepit tebal; M = tengah telapak bawah, +z ke ujung jari (satuan tokoh)."""
    A = lambda m, L, c_, **q: sc.add(m, M@L, c_, **q)
    A(rbox(.232, .030, .385, .014, 2), T(0, .015, 0), '#fff0b0'); A(rbox(.236, .032, .390, .015, 2), T(0, .044, 0), c)
    for x in (-1, 1): A(rbox(.042, .105, .085, .018, 1), T(x*.104, .085, .060)@RZ(x*.12), c)
    A(rbox(.215, .036, .085, .017, 2), T(0, .132, .068), c)
    for i in range(5): A(ball(10), T(.034*math.sin(i*1.257), .160, .080+.034*math.cos(i*1.257))@S(.024, .014, .024), bunga)
    A(ball(10), T(0, .168, .080)@S(.020, .014, .020), '#ffffff')


class Tokoh:
    def __init__(s, nama='BRAM', skala=1.0, kulit='#f0c08e', baju='#4d8fe0', celana='#39465f', sepatu='#3a3338', rambut='#5a3a26', gaya='pendek',
                 lebar=1.0, tebal=1.0, perut=0.0, lengan='pendek', topi=None, topi_w='#d8483c', rok=False, dada=None, kepala=1.0, kacamata=None, kumis=None, celemek=None,
                 handuk=None, selempang=None, hijab=None, dasi=None, bulu=False, freck=False, es=1.0, tinggi=1.0, sabuk=None, id=None, celana_pendek=False, browc=None, bth=.030, kalung=None, lencana=None, sandal=None):
        s.__dict__.update({k: v for k, v in locals().items() if k != 's'}); s.id = id or nama
        s.hip = .50*tinggi; s.th = .54*(1+(tinggi-1)*.7); s.tw = .52*lebar; s.td = .32*tebal+perut; s.hw = .66*kepala; s.hh = .60*kepala; s.hd = .60*kepala
        s.al = .25*(1+(tinggi-1)*.6); s.aw = .150*(1+.25*(lebar-1)); s.reset()

    def reset(s):
        s.pos = np.zeros(3); s.yaw = 0.; s.lean = 0.; s.side = 0.; s.twist = 0.; s.hy = 0.; s.hp = 0.; s.hr = 0.; s.bob = 0.; s.sq = 1.
        s.hR = P_TURUN; s.hL = P_TURUN; s.tR = None; s.tL = None      # hR/hL lokal badan; tR/tL titik dunia
        s.fR = (0, 0, 0); s.fL = (0, 0, 0); s.duduk = None; s.kduduk = 1.; s.labf = 1.; s.f = dict(FACE0); s.pegR = None; s.pegL = None; s.label = None; s.labk = 1.; s.res = 256; s.telapak = 0.
        s.lepas = (False, False); s.F_kaki = {}; s.borgol = False; s.scale_all = 1.; s.ulur = 1.; s.kursi = None; s.melompat = False; s.basah = 0.; s.tilt = 0.; s.guling = 0.; s.putar = 0.; s.terbang = False; s.lantai = 0.; return s

    def face(s, **k): s.f.update(k); return s

    # ---- gerak siap pakai ----
    def napas(s, t, ph=0., amp=1.):
        s.bob += .006*amp*math.sin(t*2.4+ph); s.hr += .015*amp*math.sin(t*1.3+ph*2); s.lean += .012*amp*math.sin(t*1.7+ph)
        b = (t*.37+ph*.61) % 1.0
        if b > .955 and s.f['eyes'] == 'biasa': s.f['open'] = s.f['open']*(abs(b-.9775)/.0225)**1.5
        return s

    def jalan(s, jarak, k=1., ayun=1., langkah=.62):
        """Kaki menapak tanpa selip: jarak = meter dunia yang sudah ditempuh; k = besar langkah (0 berhenti)."""
        sc = s.skala; langkah = langkah*(.74 if s.rok else 1); st = langkah*s.tinggi; ph = jarak/sc/(2*st) % 1.0
        def foot(p):
            p %= 1.0
            if p < .5: return (0, 0, (st/2-p*2*st)*k)
            q = (p-.5)*2; e = q*q*(3-2*q); return (0, .16*math.sin(math.pi*q)*k, (-st/2+st*e)*k)
        s.fR = foot(ph); s.fL = foot(ph+.5); a = math.cos(2*math.pi*ph)*ayun*k
        s.hR = (.14, -.90+.10*abs(a), .10-.55*a); s.hL = (.14, -.90+.10*abs(a), .10+.55*a)
        s.bob += (.030*abs(math.sin(2*math.pi*ph))-.012)*k; s.twist += .10*a*k; s.lean += .06*k; s.side += .03*math.sin(2*math.pi*ph)*k; return s

    def hadap(s, p, k=1., badan=0., maxh=1.1):
        """Kepala menoleh ke titik dunia p."""
        d = np.asarray(p, float)-(s.pos+np.array([0, (s.hip+s.th+.3)*s.skala, 0])); a = math.atan2(d[0], d[2])-s.yaw; a = (a+math.pi) % (2*math.pi)-math.pi
        s.yaw += a*badan*k; a *= (1-badan); s.hy += clamp(a, -maxh, maxh)*k; s.hp += clamp(-math.atan2(d[1], math.hypot(d[0], d[2])), -.6, .6)*k; return s

    # ---- duduk dan memegang benda ----
    def ukur_kaki(s): return .185*(1+.3*(s.lebar-1)), (s.hip-.07)/2+.012      # tebal kaki, panjang paha = betis (satuan tokoh)

    def duduk_di(s, tinggi, depan, geser=0., berdiri=None):
        """Duduk di kursi. tinggi = permukaan dudukan di atas s.pos (meter); depan = jarak s.pos (tengah kursi) ke tepi depan dudukan.
        kduduk 1 = duduk, 0 = berdiri di depan kursi. geser = sejauh apa kursi didorong mundur saat berdiri (gambar kursinya ikut digeser).
        berdiri = majunya badan saat berdiri kalau mau ditentukan sendiri. Ayunkan kaki dengan fR/fL[1] (0..0.2)."""
        s.kursi = dict(tinggi=tinggi, depan=depan, geser=geser, berdiri=berdiri); s.duduk = tinggi; return s

    def _kotak(s):
        """Kotak kepala dan badan (M, setengah ukuran) untuk menjaga jarak benda."""
        _, _, tor, _, hd = s.frames(); u = s.skala*s.scale_all; dp = s.td/2+(.04 if s.celemek else .0)
        return [(hd, np.array([s.hw/2+(.05 if s.hijab else 0), s.hh/2, s.hd/2])), (tor@T(0, s.th/2-.02, 0), np.array([s.tw/2, s.th/2, dp]))]

    def jaga(s, m, r, h, sela=.03):
        """Geser benda (alas di m, jari-jari r, tinggi h, meter) mendatar menjauhi kepala dan badan sampai ada sela."""
        m = np.array(m, float); u = s.skala*s.scale_all; f = np.array([math.sin(s.yaw), 0, math.cos(s.yaw)]); e = np.array([f[2], 0, -f[0]]); c0 = s.frames()[0][:3, 3]
        for M, hf in s._kotak():
            P = np.array([(M@np.array([a*hf[0], b*hf[1], c*hf[2], 1]))[:3] for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]); lo, hi = P[:, 1].min(), P[:, 1].max()
            if m[1] > hi+sela or m[1]+h < lo-sela: continue
            fz, fx = (P-c0)@f, (P-c0)@e; z, x = (m-c0)@f, (m-c0)@e
            dz = fz.max()+r+sela-z; dx = (fx.max()+r+sela-x) if x >= 0 else (x-(fx.min()-r-sela))
            if dz > 0 and dx > 0: m = m+(f*dz if dz <= dx else e*(dx if x >= 0 else -dx))
        return m

    def raih(s, kanan=None, kiri=None, maks=1.6, lentur=False):
        """Tangan menuju titik dunia; lengan dipanjangkan secukupnya (ulur sampai maks) supaya tangan benar-benar sampai.
        lentur=True: titik yang terlalu jauh ditarik ke jangkauan (untuk menunjuk, atau benda yang ikut tangan). Kembalikan (kanan, kiri) yang dipakai."""
        tor = s.frames()[2]; u = s.skala*s.scale_all; aw = s.aw; s.ditukar = None
        # "kanan" = bahu di sumbu +x tokoh. Kalau dua titik diberikan terbalik (mudah terjadi karena sisinya berbalik saat tokoh menghadap kamera), tukar supaya lengan tidak bersilang.
        if kanan is not None and kiri is not None:
            ex = tor[:3, 0]; s.ditukar = bool((np.asarray(kanan, float)-np.asarray(kiri, float))@ex < 0)
            if s.ditukar: kanan, kiri = kiri, kanan
        for sd, p in ((1, kanan), (-1, kiri)):
            if p is None: continue
            p = np.asarray(p, float); sh = (tor@np.array([sd*(s.tw*.45+aw*.40), s.th-.105, 0, 1]))[:3]; L_ = np.linalg.norm(p-sh); R_ = 2*s.al*u*.985*max(maks, s.ulur)
            if lentur and L_ > R_: p = sh+(p-sh)*R_/L_
            s.ulur = max(s.ulur, min(maks, np.linalg.norm(np.asarray(p, float)-sh)/(2*s.al*u*.985)))
            if sd > 0: s.tR = kanan = p
            else: s.tL = kiri = p
        return kanan, kiri

    def serong(s, m, maks=.6):
        """Putar dada ke arah benda m (kepala tetap di arahnya) supaya lengan tidak perlu menyeberangi badan. Panggil sebelum raih."""
        r = s.frames()[0]; q = np.linalg.inv(r)@np.array([*m, 1.]); a = clamp(math.atan2(q[0], q[2])*1.15, -maks, maks); s.twist += a; s.hy -= a; return s

    def pegang_dua(s, r, h, sela=.03, y=None, atur=True):
        """Wadah dipegang dua tangan di depan perut, di bawah dagu. Kembalikan titik alasnya; gambar bendanya di situ. Panggil setelah semua pose diatur."""
        root, _, tor, _, hd = s.frames(); u = s.skala*s.scale_all; f = np.array([math.sin(s.yaw), 0, math.cos(s.yaw)]); e = np.array([f[2], 0, -f[0]])
        dagu = min((hd@np.array([a*s.hw/2, -s.hh/2, b*s.hd/2, 1]))[1] for a in (-1, 1) for b in (-1, 1)); bahu = (tor@np.array([0, s.th-.105, 0, 1]))[1]
        y = min(bahu-.28*u, dagu-sela-h) if y is None else y; m = root[:3, 3]+f*.1; m[1] = y; m = s.jaga(m, r, h, sela)
        if atur: s.raih(*[m+e*sd*(r*.80+.02*u)+np.array([0, h*.22, 0]) for sd in (1, -1)])
        return m

    def pegang_satu(s, r, h, x=.60, y=-.13, z=.46, sela=.03, atur=True):
        """Wadah di atas telapak kanan. x, z = samping dan depan; y = tinggi alas dari bahu (satuan tokoh). Otomatis digeser kalau kena kepala."""
        root, _, tor, _, _ = s.frames(); u = s.skala*s.scale_all; f = np.array([math.sin(s.yaw), 0, math.cos(s.yaw)]); e = np.array([f[2], 0, -f[0]])
        m = root[:3, 3]+(e*x+f*z)*u; m[1] = (tor@np.array([0, s.th-.105, 0, 1]))[1]+y*u; m = s.jaga(m, r, h, sela)
        if atur: s.raih(kanan=m-np.array([0, .05*u, 0]))
        return m

    @contextlib.contextmanager
    def memegang(s, sc, makan=False):
        """with tokoh.memegang(sc): mangkuk(...)  -> benda tercatat milik tokoh ini, jadi ikut diperiksa. makan=True untuk benda yang memang masuk mulut."""
        o = sc.own, sc.prt; sc.own, sc.prt = s.id, 'makan' if makan else 'benda'
        try: yield
        finally: sc.own, sc.prt = o

    # ---- titik bantu ----
    def frames(s):
        sc = s.skala*s.scale_all; sq = s.sq; root = T(*s.pos)@RY(s.yaw)@S(sc/math.sqrt(sq), sc*sq, sc/math.sqrt(sq))
        if s.tilt or s.guling: root = root@T(0, s.hip+.25, 0)@RX(s.tilt)@RZ(s.guling)@RY(s.putar)@T(0, -s.hip-.25, 0)   # seluruh tubuh miring di udara, poros di pinggang
        if s.kursi is None: hip = s.hip if s.duduk is None else lerp(s.hip, s.duduk/s.skala, s.kduduk); bob = s.bob
        else:   # pinggul tepat di atas dudukan; badan maju supaya lutut dan betis melewati tepi depan kursi
            K_ = s.kursi; u = s.skala*s.scale_all; k = clamp(s.kduduk); lw, l1 = s.ukur_kaki(); hip = lerp(s.hip, (K_['tinggi']/u+lw*.525)/sq, s.kduduk); bob = max(0., s.bob)
            md = max(0., K_['depan']+.115*u+.012-l1*u); mb = K_['berdiri'] if K_['berdiri'] is not None else max(0., K_['depan']-K_['geser']+(.22 if s.rok else .105)*u+.02)
            root = T(math.sin(s.yaw)*lerp(mb, md, k), 0, math.cos(s.yaw)*lerp(mb, md, k))@root
        pel = root@T(0, hip+bob, 0); tor = pel@RY(s.twist)@RZ(-s.side)@RX(s.lean); nk = tor@T(0, s.th-.01, 0)
        return root, pel, tor, nk, nk@RY(s.hy)@RX(s.hp)@RZ(s.hr)@T(0, s.hh/2, .015)

    def titik(s, bag='mulut'):
        hd = s.frames()[4]; p = {'mulut': (0, -.12*s.kepala, s.hd/2+.02), 'atas': (0, s.hh/2+(.30 if s.topi in ('peci', 'polisi', 'koki', 'caping') else .16), 0), 'mata': (0, .03, s.hd/2), 'pusat': (0, 0, 0)}[bag]
        return (hd@np.array([*p, 1]))[:3]

    def _baju(s):
        """tekstur dada"""
        d = s.dada
        if d is None and not s.dasi and s.lengan != 'panjang' and not s.selempang: return -1
        nm = ('baju', s.baju, d, s.dasi, s.selempang, s.lengan)
        def fn(g, w, h):
            from PIL import ImageFont
            c = lambda x: tuple(int(v*255) for v in H(x))+(255,)
            F = lambda z: ImageFont.truetype(HURUF+'Inter-ExtraBold.otf', z)
            dk = tuple(int(v*255*.80) for v in H(s.baju))+(255,)
            if s.lengan == 'panjang' or s.dasi:
                g.polygon([(w*.36, 0), (w*.5, h*.26), (w*.64, 0)], fill=(255, 255, 255, 255)); g.line([(w*.5, h*.26), (w*.5, h)], fill=dk, width=int(w*.012))
                g.line([(w*.36, 0), (w*.5, h*.26), (w*.64, 0)], fill=dk, width=int(w*.02))
                for i in (1, 2, 3): g.ellipse([w*.535-w*.014, h*(.25+.17*i)-w*.014, w*.535+w*.014, h*(.25+.17*i)+w*.014], fill=dk)
            if s.dasi: g.polygon([(w*.46, h*.02), (w*.54, h*.02), (w*.565, h*.52), (w*.5, h*.62), (w*.435, h*.52)], fill=c(s.dasi)); g.line([(w*.455, h*.11), (w*.545, h*.11)], fill=(0, 0, 0, 90), width=int(w*.012))
            if s.selempang:
                g.polygon([(w*.04, 0), (w*.24, 0), (w*1.0, h*.72), (w*1.0, h*.98)], fill=c(s.selempang[0])); g.line([(w*.04, 0), (w*1.0, h*.98)], fill=c('#fff2c0'), width=int(w*.012)); g.line([(w*.24, 0), (w*1.0, h*.72)], fill=c('#fff2c0'), width=int(w*.012))
            if d:
                k, a = d[0], d[1:]
                if k == 'logo':
                    g.ellipse([w*.32, h*.24, w*.68, h*.24+w*.36], fill=c(a[1])); g.text((w*.5, h*.24+w*.18), a[0], font=F(int(w*.24)), fill=c(a[2]), anchor='mm')
                if k == 'garis': 
                    for i in range(a[1]): g.rectangle([0, h*(.30+.17*i), w, h*(.38+.17*i)], fill=c(a[0]))
                if k == 'nomor': g.text((w*.5, h*.5), a[0], font=F(int(w*.42)), fill=c(a[1]), anchor='mm')
                if k == 'awan':
                    for x, y, q in ((.36, .50, .10), (.50, .43, .14), (.64, .50, .11)): g.ellipse([w*(x-q), h*y-w*q, w*(x+q), h*y+w*q], fill=c(a[0]))
                    g.rounded_rectangle([w*.27, h*.49, w*.74, h*.49+w*.12], int(w*.06), fill=c(a[0]))
                    for x in (.36, .50, .64): g.ellipse([w*(x-.025), h*.68, w*(x+.025), h*.76], fill=c(a[1]))
                if k == 'bintang':
                    p = [(w*.5+w*(.19 if i % 2 == 0 else .085)*math.sin(i*math.pi/5), h*.46-w*(.19 if i % 2 == 0 else .085)*math.cos(i*math.pi/5)) for i in range(10)]; g.polygon(p, fill=c(a[0]))
                if k == 'motif':
                    r = np.random.default_rng(3)
                    for i in range(26):
                        x, y, z = r.uniform(0, w), r.uniform(0, h), w*r.uniform(.03, .055); g.ellipse([x-z, y-z, x+z, y+z], fill=c(a[i % len(a)])); g.ellipse([x-z*.4, y-z*.4, x+z*.4, y+z*.4], fill=dk)
                if k == 'polisi':
                    g.rectangle([w*.10, h*.36, w*.36, h*.60], outline=dk, width=int(w*.014)); g.rectangle([w*.08, h*.32, w*.38, h*.40], fill=dk)
                    g.polygon([(w*.36, 0), (w*.5, h*.20), (w*.64, 0)], fill=dk); g.line([(w*.5, h*.20), (w*.5, h)], fill=dk, width=int(w*.012))
        return paint(nm, 256, 256, fn)

    # ---- bangun ----
    def build(s, sc, lod=1):
        i0 = len(sc.mesh); sc.own = s.id; k = 2 if s.res >= 512 else 1; sk = H(s.kulit); root, pel, tor, nk, hd = s.frames(); b3 = lambda p, M: (M@np.array([*p, 1.]))[:3]
        zf = root[:3, 2]/np.linalg.norm(root[:3, 2]); A = lambda m, M, c, **q: sc.add(m, M, c, **q); w, h, d = s.tw, s.th, s.td; u = s.skala*s.scale_all
        SQ = np.diag([1/math.sqrt(s.sq), s.sq, 1/math.sqrt(s.sq), 1]) if s.sq != 1 else None
        # kaki
        sc.prt = 'kaki'; lw = .185*(1+.3*(s.lebar-1)); l1 = l2 = (s.hip-.07)/2+.012
        for sd, ft in ((-1, s.fL), (1, s.fR)):
            a = b3((sd*w*.245, 0, 0), pel)
            if s.kursi is not None:   # paha mendatar di atas dudukan, betis turun di depan tepi kursi, telapak menapak atau menggantung
                kd = clamp(s.kduduk); L2 = l2*u; lantai = root[1, 3]+.085*u; ph = clamp(max(ft[1]*1.6, 0), 0, 1.2)
                if a[1]-math.cos(ph)*L2 < lantai: ph = max(ph, math.acos(clamp((a[1]-lantai)/L2, 0, 1)))
                cd = a+zf*(l1*u+math.sin(ph)*L2)-np.array([0, math.cos(ph)*L2, 0]); c = b3((sd*w*.245+ft[0]*sd, .085+ft[1], ft[2]), root)*(1-kd)+cd*kd
            elif s.duduk is None: c = b3((sd*w*.245+ft[0]*sd, .085+ft[1], ft[2]), root)
            else: c = b3((sd*w*.26+ft[0]*sd, .085+ft[1], .30*s.kduduk+ft[2]), root)
            kn, c = ik(a, c, l1*u, l2*u, zf+np.array([0, .25*s.kduduk if s.duduk is not None else 0, 0])); L1 = l1+.10; pc = H(s.celana)
            M, L = bone(a, kn, zf if s.kursi is None else zf*(1-clamp(s.kduduk))+np.array([0, clamp(s.kduduk), 0])); A(rbox(lw, L1, lw*1.05, .05, k), M@S(u, L/l1, u), pc)
            M, L = bone(kn, c, zf); sc2 = sk if s.celana_pendek else pc
            A(rbox(lw*(.80 if s.celana_pendek else .92), L1-.02, lw*(.80 if s.celana_pendek else .95), .045, k), M@S(u, L/l2, u), sc2)
            pit = clamp(ft[1]*2.2, 0, .5) if s.duduk is None else 0
            F = root.copy(); F[:3, 3] = c; s.F_kaki[sd] = F@RX(pit)
            if s.sandal is None: A(rbox(lw*1.12, .15, lw*1.62, .05, k), F@RX(pit)@T(0, -.010, .045), s.sepatu)
            else:   # kaki telanjang di atas sandal; lepas = (kiri, kanan) sandalnya sudah dilepas
                cop = s.lepas[0 if sd < 0 else 1]; A(rbox(lw*.98, .105, lw*1.48, .045, 2), F@RX(pit)@T(0, -.005 if not cop else -.030, .045), sk)
                if not cop: gambar_sandal(sc, F@RX(pit)@T(0, -.085, .050), s.sandal)
        if s.rok and (s.duduk is None or (s.kursi is not None and s.kduduk < .5)):
            dz = max(d*1.35, .44); lk = max(abs(s.fL[2]), abs(s.fR[2]))+.75*max(s.fL[1], s.fR[1], 0); A(rbox(w*1.16, .40, dz, .06, k, .82), pel@T(0, -.11, 0)@S(1, 1, (dz+1.45*lk)/dz), s.celana)   # rok mengembang mengikuti langkah supaya lutut tidak menembus
        elif s.rok: A(rbox(w*1.08, .24, .46, .06, k), pel@T(0, .06, .13), s.celana)
        sc.prt = 'badan'
        if s.kursi is not None and s.kduduk > .5: A(rbox(w*.92, .15, d*.92, .04, k), pel@T(0, .075-lw*.525, 0), s.celana)   # pantat menutup celah badan dan dudukan
        # badan
        sc.prt = 'badan'; tx = s._baju(); A(rbox(w, h, d, .075, k, .90 if not s.perut else .86), tor@T(0, h/2-.02, 0), s.baju, tex=tx)
        if s.sabuk: A(rbox(w*1.03, .075, d*1.05, .03, 1), tor@T(0, .02, 0), s.sabuk); A(rbox(.09, .07, .03, .012, 1), tor@T(0, .02, d/2+.02), '#f2c94c')
        if s.celemek:
            t2 = paint(('cel', s.celemek[1]), 256, 256, lambda g, W_, H_: _apron(g, W_, H_, s.celemek[1])) if s.celemek[1] else -1
            A(rbox(w*.80, h*.98, .05, .022, 1), tor@T(0, h*.30, d/2+.012), s.celemek[0], tex=t2)
        if s.handuk: A(rbox(.13, .34, d*1.10, .03, 1), tor@T(-w*.30, h-.13, 0), s.handuk)
        if s.lencana:
            tt = text_tex(s.lencana, 256, 96, '#f7f7f2', '#1c1a22', border='#1c1a22', radius=14); A(rbox(.235, .092, .022, .010, 1), tor@T(w*.215, h*.62, d/2+.006), '#f7f7f2', tex=tt)
        if s.kalung: A(rbox(.15, .11, .07, .02, 1), tor@T(0, h*.42, d/2+.05), '#2b2b33'); A(cyl(.036, .05, 12), tor@T(0, h*.42, d/2+.10)@RX(math.pi/2), '#7fc4e8')
        # lengan
        aw = s.aw; al = s.al*s.ulur; s.tangan = {}
        for sd, loc, wld, peg in ((-1, s.hL, s.tL, s.pegL), (1, s.hR, s.tR, s.pegR)):
            sc.prt = 'lengan'; sh = b3((sd*(w*.90/2+aw*.40), h-.105, 0), tor); al = s.al if wld is None else min(s.al*s.ulur, max(s.al, np.linalg.norm(np.asarray(wld, float)-sh)/(2*u*.985)))   # hanya lengan yang meraih yang memanjang
            if wld is not None: c = np.asarray(wld, float)
            elif s.borgol: c = b3((sd*w*.13, h-.105+loc[1]*2*s.al, d/2+(.05 if s.celemek else 0)+.17), tor); al = max(al, np.linalg.norm(c-sh)/(2*u*.985))   # borgol selalu di depan perut
            else: c = b3((sd*(w*.90/2+aw*.40+loc[0]*2*al), h-.105+loc[1]*2*al, loc[2]*2*al), tor)
            pole = tor[:3, :3]@np.array([sd*.75, -.55, -.75])
            el, c = ik(sh, c, al*u, al*u, pole); L1 = al+aw*.72; bc = H(s.baju)
            M, L = bone(sh, el, zf); A(rbox(aw*1.06, L1, aw*1.06, .055, k), M@S(u, L/al, u), bc)
            M2, L = bone(el, c, zf); lg = s.lengan == 'panjang'
            A(rbox(aw*(.98 if lg else .88), L1-.02, aw*(.98 if lg else .88), .05, k), M2@S(u, L/al, u), bc if lg else sk)
            hm = M2.copy(); hm[:3, 3] = c; Mh = hm@S(u)
            A(rbox(.150, .150, .150, .065, k), Mh@T(0, -.035, 0), sk); s.tangan[sd] = c
            if peg is not None: sc.prt = 'benda'; peg(sc, Mh@T(0, -.06, 0))
        if s.borgol:
            sc.prt = 'benda'; a, b = s.tangan[-1], s.tangan[1]
            for c in (a, b): Mq = root.copy(); Mq[:3, 3] = c; A(torus(.112, .026, 18, 7), Mq@T(0, .045, -.03)@RX(1.0), '#8d9db0', spec=.7)
            M, L = bone(a, b, zf); A(cyl(.022, 1, 8), M@S(u, L, u), '#76869a', spec=.6)
        s._kepala(sc, hd, sk, k, A, nk)
        if s.basah > 0:   # kain dan rambut basah: lebih gelap dan mengilap, kulit tetap
            for i in range(i0, len(sc.mesh)):
                if np.abs(sc.col[i]/max(1e-6, sc.col[i].max())-sk/sk.max()).max() > .02 and sc.part[i] != 'benda': sc.col[i] = sc.col[i]*(1-.30*s.basah); sc.spec[i] = max(sc.spec[i], .40*s.basah)
                elif sc.part[i] == 'lengan' or sc.part[i] == 'kaki': sc.spec[i] = max(sc.spec[i], .22*s.basah)
        if s.label: sc.labels.append((s.titik('atas')+np.array([0, .10*u, 0]), s.label, s.labk, s.id, s.labf))
        sc.own = 'latar'; sc.prt = ''; return s

    def _kepala(s, sc, hd, sk, k, A, nk):
        sc.prt = 'kepala'; w, h, d = s.hw, s.hh, s.hd; f = s.f; Q = lambda v, n: round(float(v)*n)/n
        g = dict(f); g.update(gx=Q(f['gx'], 24), gy=Q(f['gy'], 24), open=Q(f['open'], 20), mo=Q(f['mo'], 16), ba=Q(f['ba'], 12), by=Q(f['by'], 12), mx=Q(f['mx'], 60), pupil=Q(f['pupil'], 12), keringat=Q(f['keringat'], 24),
                 skin=s.kulit, es=s.es, ex=.185, ey=.47, my=.745, stache=s.kumis, browc=s.browc or s.rambut, bth=s.bth, freck=s.freck, lash=s.bulu, mulus=0)
        tx = Tex.ring(tuple(sorted(g.items(), key=lambda q: q[0])), s.res, lambda: draw_face(s.res, g), 40 if s.res >= 512 else 110)
        A(rbox(w, h, d, .125 if w > .5 else .1, 2 if s.res >= 512 else 1), hd, sk, tex=tx, spec=.04)
        if s.f['mouth'] == 'kunyah':
            for sd in (-1, 1): A(ball(14), hd@T(sd*w*.36, -h*.24, d*.30)@S(.105, .095, .10), sk, spec=.03)
        for sd in (-1, 1): A(ball(10), hd@T(sd*(w/2+.005), -.02, -.02)@S(.05, .075, .06), sk*.96)
        hc = H(s.rambut); g = s.gaya; q = lambda x, y, z, a, b, c, r=.05, R=None, col=None, kk=1: A(rbox(a, b, c, r, kk), hd@T(x, y, z)@(R if R is not None else np.eye(4)), hc if col is None else col, spec=.12)
        if s.hijab:
            c = H(s.hijab)
            A(rbox(w*1.13, h*.34, d*1.06, .12, 2), hd@T(0, h*.40, -.035), c); q(0, -.02, -d*.32, w*1.15, h*1.10, d*.52, .12, col=c, kk=2)
            for sd in (-1, 1): q(sd*w*.515, -.06, .02, .10, h*.92, d*.80, .045, col=c)
            A(rbox(w*1.10, .16, d*1.0, .07, 2), hd@T(0, -h*.49, -.01), c); A(rbox(max(w*1.02, s.tw*1.06), .30, max(s.td*1.25, .42), .10, 2, .8), nk@T(0, -.12, 0), c); q(0, h*.33, d*.47, w*.96, .07, .05, .025, col=c*.93)
        elif s.topi and g != 'botak':
            q(0, h*.02, -d*.44, w*1.05, h*(.62 if g != 'panjang' else 1.1), d*.18, .06); [q(sd*w*.50, h*.12, -d*.14, .07, h*.40, d*.5, .03) for sd in (-1, 1)]
            if g in ('bob', 'panjang', 'kuncir', 'sanggul'): [q(sd*w*.51, -h*.04, -d*.12, .10, h*.86, d*.52, .045) for sd in (-1, 1)]
        elif g != 'botak':
            top = .16
            if g in ('pendek', 'belah', 'pidro', 'bob', 'panjang', 'sanggul', 'jambul', 'kuncir'):
                q(0, h*.43, -.025, w*1.07, h*.30, d*1.04, .10, kk=2); q(0, h*.12, -d*.40, w*1.07, h*.74, d*.30, .09)
                for sd in (-1, 1): q(sd*w*.495, h*.17, -d*.10, .085, h*.42, d*.62, .035)
            if g == 'pendek':
                for x, z, r in ((-.21, .11, .1), (-.02, .13, -.05), (.17, .10, .08)): q(x*w/.66, h*.36, d*.47, .22, z+.05, .09, .035, RZ(r))
            if g == 'belah': q(-.10, h*.36, d*.46, w*.62, .16, .10, .04, RZ(-.14)); q(.22, h*.40, d*.46, .20, .11, .09, .035, RZ(.35))
            if g == 'jambul': q(0, h*.56, d*.28, w*.62, .22, d*.50, .09, RX(-.35))
            if g == 'pidro':
                for x, y, r, l in ((-.22, .36, .45, .20), (-.07, .35, .18, .24), (.09, .36, -.12, .22), (.23, .37, -.45, .18)): q(x, h*y+.02, d*.47, .155, l, .10, .04, RZ(-r))
                for x, z, r, r2, l in ((-.17, 0, .55, -.1, .22), (-.02, -.04, .12, -.35, .30), (.15, -.02, -.45, -.1, .24), (.03, -.2, -.1, -.75, .24)): q(x, h*.60, z, .15, l, .15, .05, RZ(r)@RX(r2))
            if g == 'ikal':
                r = np.random.default_rng(4); c = hc
                for x, y, z, R in ((0, .30, -.02, .30), (-.24, .24, .0, .21), (.24, .24, .0, .21), (-.27, .04, -.10, .17), (.27, .04, -.10, .17), (0, .10, -.25, .28), (-.13, .36, .16, .17), (.13, .36, .16, .17), (-.2, .0, -.24, .19), (.2, .0, -.24, .19), (0, .44, .02, .2)): A(ball(16), hd@T(x, y, z)@S(R), c, spec=.05)
            if g == 'bob':
                for sd in (-1, 1): q(sd*w*.51, -h*.03, -.02, .12, h*.92, d*.80, .05)
                q(0, h*.35, d*.47, w*.98, .15, .09, .04); q(0, -h*.08, -d*.43, w*1.09, h*1.0, .17, .07)
            if g in ('panjang', 'kuncir'):
                q(-.08, h*.36, d*.46, w*.70, .15, .09, .04, RZ(-.10)); q(.24, h*.36, d*.44, .17, .19, .09, .04, RZ(.3))
                if g == 'panjang': q(0, -h*.18, -d*.44, w*1.02, h*1.25, .17, .07); [q(sd*w*.50, -h*.10, -d*.12, .10, h*1.0, d*.50, .045) for sd in (-1, 1)]
                else: [(q(sd*w*.62, h*.08, -d*.18, .19, .30, .19, .08, RZ(sd*.35)), q(sd*w*.55, h*.22, -d*.18, .08, .08, .12, .03, col=H('#ff6f91'))) for sd in (-1, 1)]
            if g == 'sanggul': A(ball(16), hd@T(0, h*.62, -d*.22)@S(.17), hc); q(0, h*.36, d*.46, w*.92, .13, .09, .04)
            if g == 'cepak': q(0, h*.44, -.02, w*1.03, h*.20, d*1.02, .08, kk=2); q(0, h*.20, -d*.44, w*1.03, h*.50, d*.16, .06)
            if g == 'tepi':
                q(0, h*.10, -d*.45, w*1.05, h*.42, d*.18, .06); [q(sd*w*.50, h*.10, -d*.16, .07, h*.34, d*.5, .03) for sd in (-1, 1)]
        t = s.topi; tc = H(s.topi_w)
        if t == 'peci': A(rbox(w*1.07, .27, d*1.05, .075, 2, .93), hd@T(0, h*.36+.10, -.01), '#26242e', spec=.05); A(rbox(.05, .05, .02, .008, 1), hd@T(0, h*.36+.12, d*.525), '#f2c94c')
        if t == 'polisi':
            A(rbox(w*1.08, .15, d*1.07, .06, 2), hd@T(0, h*.40, -.01), '#2c221c'); A(rbox(w*1.32, .15, d*1.30, .07, 2, 1.0), hd@T(0, h*.40+.13, .0)@RX(-.06), '#7a5433')
            A(rbox(w*.90, .035, .22, .016, 1), hd@T(0, h*.35, d*.62)@RX(.20), '#1f1a1a', spec=.5, cast=False); A(cyl(.060, .03, 16), hd@T(0, h*.40+.10, d*.655)@RX(math.pi/2-.1), '#ffd24a', spec=.5)
        if t == 'topi': A(rbox(w*1.10, .24, d*1.08, .10, 2), hd@T(0, h*.44, -.02), tc); A(rbox(w*.86, .045, .27, .02, 1), hd@T(0, h*.36, d*.62)@RX(.12), tc*.86, cast=False)
        if t == 'koki': A(cyl(.33, .16, 20), hd@T(0, h*.50, 0), '#ffffff'); A(ball(20), hd@T(0, h*.50+.19, 0)@S(.40, .18, .40), '#ffffff')
        if t == 'caping': A(lathe([(.62, 0), (.60, .03), (.30, .17), (.06, .27), (0, .28)], 24), hd@T(0, h*.40, 0), '#dcb56c', cast=False)
        if t == 'kupluk': A(rbox(w*1.12, .28, d*1.10, .12, 2), hd@T(0, h*.40, -.02), tc); A(rbox(w*1.15, .09, d*1.13, .04, 1), hd@T(0, h*.27, -.02), tc*.85); A(ball(12), hd@T(0, h*.69, -.02)@S(.085), '#ffffff')
        if t == 'helm': A(rbox(w*1.16, .34, d*1.16, .14, 2), hd@T(0, h*.38, -.02), tc, spec=.5)
        if s.kacamata:
            for sd in (-1, 1): A(torus(.118*s.es, .013, 22, 6), hd@T(sd*.185*w, .03*h, d/2+.018)@RX(math.pi/2), s.kacamata); A(rbox(.02, .02, d*.5, .006, 1), hd@T(sd*(w/2+.012), .03*h, d*.24), s.kacamata)
            A(rbox(w*.12, .02, .02, .006, 1), hd@T(0, .04*h, d/2+.018), s.kacamata)
