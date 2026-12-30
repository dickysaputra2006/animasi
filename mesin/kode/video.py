"""Render: python video.py intip KELUAR.jpg [no,no..] [n bingkai per adegan] [skala] | klip NO.. | gabung"""
import sys, os, time, subprocess
from adegan import *
from mesin import _buf
from PIL import Image, ImageDraw, ImageFont
W, HH, FPS = 1080, 1920, 30
C_ = json.load(open(f'{R}/cerita.json')); SOROT = C_.get('sorot', [])
KLIP = os.environ.get('KLIP', f'{R}/klip_bersih'); FD = HURUF+'Inter-%s.otf'      # klip_bersih = tanpa tulisan; klip = sudah bersubtitle (video.py tempel)
@functools.lru_cache(None)
def F(n, z): return ImageFont.truetype(FD % n, z)

def hiasan(im, s, cam):
    """Label nama dan efek 2D yang menempel di posisi dunia."""
    d = ImageDraw.Draw(im, 'RGBA'); L = []; u = im.width/1080
    for p, txt, k, who, f in s.sc.labels:
        q = project(p, cam, s.fov, im.width, im.height)
        if q and k > .03 and -90 < q[0] < im.width+90 and -60 < q[1] < im.height+60: L.append((q[2], q[0], q[1], txt, k, f))
    DP = _buf[(im.width, im.height)][0]   # kedalaman bingkai ini: label ikut tertutup benda yang lebih dekat
    for z, x, y, txt, k, f in sorted(L, reverse=True):
        a = max(.42, min(1.45, 5.2/z))*u*k; w0 = F('ExtraBold', max(6, int(40*a))); tw = d.textlength(txt, font=w0); hw = (tw/2+20*a)*max(.04, f); h = 60*a; bg, fg = ((255, 214, 64), (28, 26, 34)) if txt in SOROT else ((255, 255, 255), (28, 26, 34))
        X0, Y0, X1, Y1 = max(0, int(x-hw-6)), max(0, int(y-h-6)), min(im.width, int(x+hw+8)), min(im.height, int(y+13*a+4))
        if X1 <= X0 or Y1 <= Y0: continue
        old = np.asarray(im.crop((X0, Y0, X1, Y1))).copy()
        d.polygon([(x-10*a*f, y-2), (x+10*a*f, y-2), (x, y+13*a)], fill=(28, 26, 34)); d.rounded_rectangle([x-hw, y-h, x+hw, y], radius=int(min(17*a, hw)), fill=bg, outline=(28, 26, 34), width=max(1, int(4*a)))
        if f > .97: d.text((x, y-h/2), txt, font=w0, fill=fg, anchor='mm')
        elif f > .15:
            t = Image.new('RGBA', (int(tw)+8, int(h))); ImageDraw.Draw(t).text((t.width/2, h/2), txt, font=w0, fill=fg, anchor='mm'); t = t.resize((max(1, int(t.width*f)), t.height)); im.paste(t, (int(x-t.width/2), int(y-h)), t)
        dep = DP[2*Y0:2*Y1, 2*X0:2*X1].reshape(Y1-Y0, 2, X1-X0, 2); m = (dep > 1/max(.1, z-.45)).mean((1, 3))[..., None]
        if m.any(): nw = np.asarray(im.crop((X0, Y0, X1, Y1))).astype(np.float32); im.paste(Image.fromarray((nw*(1-m)+old*m).astype(np.uint8)), (X0, Y0))
    for o in s.over:
        q = project(o[1], cam, s.fov, im.width, im.height)
        if not q: continue
        x, y, z = q
        if o[0] == 'ring': r = o[2]*560*u; d.ellipse([x-r, y-r*.8, x+r, y+r*.8], outline=(255, 255, 255, int(210*(1-o[2]))), width=int(15*u*(1-o[2]))+1)
        if o[0] == 'teriak': f = F('ExtraBold', max(8, int(120*u*back(o[2])))); d.text((x+random.Random(int(s.g*30)).uniform(-7, 7)*u, y), o[3], font=f, fill=(255, 90, 60), anchor='mm', stroke_width=int(12*u), stroke_fill=(255, 255, 255))
        if o[0] == 'bintang':
            k = o[2]; r0, r1 = (30+150*k)*u, (70+260*k**.6)*u
            for i in range(10): a = i*PI/5+.3; d.line([(x+r0*math.cos(a), y+r0*math.sin(a)), (x+r1*math.cos(a), y+r1*math.sin(a))], fill=(255, 224, 90, int(255*(1-k))), width=int(14*u*(1-k))+1)

def bingkai(fn, t, g, w=W, h=HH):
    s = fn(t, g); s.g = g; img, cam = render(s.sc, s.eye, s.tgt, s.fov, w, h, s.roll, g, sres=2048 if w < 1000 or s.sc.sh_ext <= 5.5 else 3072); a = finish(img, s.sc); im = Image.fromarray(a); hiasan(im, s, cam)
    if s.fade < 1: im = Image.fromarray((np.asarray(im)*s.fade).astype(np.uint8))
    return im, s

# ------------------------------------------------------------ subtitle
def frasa():
    """Potongan 1-5 kata menurut tanda baca dan jeda; isinya persis naskah."""
    out, sat, cur = [], [], []
    for i, (w, a, b) in enumerate(KATA):
        cur.append((w, a, b)); nx = KATA[i+1] if i+1 < len(KATA) else None; n = sum(len(x[0])+1 for x in cur); e = w.rstrip('"')[-1]
        if nx is None or e in '.?!' or (e == ',' and n >= 9) or nx[1]-b > .28: sat.append(cur); cur = []
    for u in sat:                       # satuan panjang dibagi rata, tanpa kata yatim
        L = lambda q: sum(len(x[0])+1 for x in q)
        m = -(-L(u)//27)
        while m > 1: q = min(range(1, len(u)), key=lambda q: abs(L(u[:q])-L(u)/m)+(6 if u[q-1][0].lower() in ('di', 'ke', 'satu', 'yang', 'atas', 'jadi', 'dan') else 0)); out.append(u[:q]); u = u[q:]; m -= 1
        out.append(u)
    R_ = []
    for c in out: R_.append(dict(kata=c, a=c[0][1]-.06, b=c[-1][2]+.30))
    for x, y in zip(R_, R_[1:]): x['b'] = min(x['b'], y['a'])
    return R_
def subtitle(im, fr, g, batas):
    c = next((c for c in fr if c['a'] <= g < c['b']), None)
    if not c or g >= batas(c): return
    d = ImageDraw.Draw(im); u = im.width/1080; ws = c['kata']; z = 82
    while True:
        f = F('ExtraBold', int(z*u)); sp = z*u*.36; wd = [d.textlength(w, font=f) for w, _, _ in ws]
        if max(wd) <= im.width*.86: break
        z -= 4
    ln, cur, cw = [], [], 0
    for i, w in enumerate(wd):
        if cur and cw+sp+w > im.width*.84: ln.append(cur); cur, cw = [], 0
        cw += w+(sp if cur else 0); cur.append(i)
    ln.append(cur)
    if len(ln) == 2 and len(ln[1]) == 1 and len(ln[0]) > 2: ln = [ln[0][:-1], [ln[0][-1]]+ln[1]]
    p = min(1, (g-c['a'])/.12); y0 = im.height*.715+(1-back(p))*26*u; lh = z*u*1.24; y = y0-lh*(len(ln)-1)/2; now = max([i for i, w in enumerate(ws) if g >= w[1]-.03], default=-1)
    items = []
    for L in ln:
        tw = sum(wd[i] for i in L)+sp*(len(L)-1); x = (im.width-tw)/2
        for i in L: items.append((i, x+wd[i]/2, y)); x += wd[i]+sp
        y += lh
    for i, x, y in sorted(items, key=lambda q: q[0] == now):
        k = 1.0
        if i == now: k = 1+.07*math.sin(PI*min(1, max(0, (g-ws[i][1]+.03)/.20)))
        d.text((x, y), ws[i][0], font=F('ExtraBold', int(z*u*k)), fill=(255, 214, 54) if i == now else (255, 255, 255), anchor='mm', stroke_width=int(10*u), stroke_fill=(22, 18, 28))

def batas_adegan(U):
    """Subtitle tidak terbawa ke adegan berikutnya, kecuali katanya sendiri masih diucapkan."""
    P0 = [u['f0']/FPS for u in U[1:]]
    def fn(c):
        e = c['kata'][-1][2]; nx = [p for p in P0 if p >= e-.02]; return min(c['b'], nx[0]) if nx else c['b']
    return fn

IKUTI = C_.get('ikuti')      # [kata awal, kata akhir] saat ikon ikuti kecil muncul; null = tidak ada
@functools.lru_cache(None)
def tanda_air():
    im = Image.new('RGBA', (300, 60)); ImageDraw.Draw(im).text((8, 30), 'premiera', font=F('SemiBold', 34), fill=(255, 255, 255, 120), anchor='lm', stroke_width=2, stroke_fill=(20, 18, 28, 60)); return im
def tempel(im, fr, g, bt):
    """Lapisan di atas gambar bersih: tanda air kecil, ikon ikuti, subtitle."""
    w = tanda_air(); im.paste(w, (44, 150), w); a, b = (K(IKUTI[0])+.15, E(IKUTI[1])) if IKUTI else (1, 0)
    if a < g < b:
        k = spring(g-a, 2.2, 7)*min(1, (b-g)/.2); d = ImageDraw.Draw(im); x, y, r = 912, 470, 58*max(.02, k); tk = 1+.10*bump(g, a+1.1, a+1.5); r *= tk
        d.ellipse([x-r, y-r, x+r, y+r], fill=(255, 255, 255), outline=(22, 18, 28), width=5); d.ellipse([x-r*.27, y-r*.58, x+r*.27, y-r*.04], fill=(40, 36, 48)); d.pieslice([x-r*.52, y+r*.04, x+r*.52, y+r*1.02], 180, 360, fill=(40, 36, 48))
        q = r*.36; X, Y = x+r*.70, y+r*.70; done = g > a+1.3; d.ellipse([X-q, Y-q, X+q, Y+q], fill=(64, 178, 92) if done else (232, 60, 70), outline=(255, 255, 255), width=4)
        if done: d.line([(X-q*.45, Y), (X-q*.1, Y+q*.38), (X+q*.5, Y-q*.36)], fill=(255, 255, 255), width=max(2, int(q*.24)))
        else: d.line([(X-q*.5, Y), (X+q*.5, Y)], fill=(255, 255, 255), width=max(2, int(q*.24))); d.line([(X, Y-q*.5), (X, Y+q*.5)], fill=(255, 255, 255), width=max(2, int(q*.24)))
    subtitle(im, fr, g, bt); return im

if __name__ == '__main__':
    U = urutan(); cmd = sys.argv[1]
    if cmd == 'daftar': [print(u['no'], u['fn'].__name__, round(u['f0']/30, 2), round((u['f1']-u['f0'])/30, 2)) for u in U]
    if cmd == 'kata': [print(i, *k) for i, k in enumerate(KATA)]
    if cmd == 'intip1':    # bingkai kecil terpisah: AWALAN no,no n lebar
        sel = [int(x) for x in sys.argv[3].split(',')]; n = int(sys.argv[4]); w = int(sys.argv[5]); fr = frasa(); bt = batas_adegan(U)
        for u in U:
            if u['no'] not in sel: continue
            N = u['f1']-u['f0']
            for j in range(n):
                f = u['f0']+int((j+.5)*N/n); g = f/FPS
                try: im, s = bingkai(u['fn'], g-u['f0']/FPS, g, 540, 960)
                except Exception as e: print('GALAT', u['no'], u['fn'].__name__, repr(e)); import traceback; traceback.print_exc(limit=-3); im = Image.new('RGB', (540, 960), (200, 0, 0))
                subtitle(im, fr, g, bt); im = im.resize((w, w*16//9), Image.LANCZOS); ImageDraw.Draw(im).text((5, 3), f"{u['no']} {u['fn'].__name__} {g:.1f}", font=F('Bold', 13), fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0)); im.save(f"{sys.argv[2]}_{u['no']}_{j}.png")
    if cmd == 'intip':
        sel = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 and sys.argv[3] != '-' else [u['no'] for u in U]; n = int(sys.argv[4]) if len(sys.argv) > 4 else 1; w = int(sys.argv[5]) if len(sys.argv) > 5 else 270; h = w*16//9; fr = frasa(); bt = batas_adegan(U); ims = []; cols = int(sys.argv[6]) if len(sys.argv) > 6 else 8
        for u in U:
            if u['no'] not in sel: continue
            N = u['f1']-u['f0']
            for j in range(n):
                f = u['f0']+int((j+.5)*N/n); g = f/FPS; r = 540
                try: im, s = bingkai(u['fn'], g-u['f0']/FPS, g, r, 960)
                except Exception as e: print('GALAT', u['no'], repr(e)); import traceback; traceback.print_exc(limit=-3); im = Image.new('RGB', (r, 960), (200, 0, 0))
                subtitle(im, fr, g, bt); im = im.resize((w, h), Image.LANCZOS); ImageDraw.Draw(im).text((5, 3), f"{u['no']} {g:.2f}", font=F('Bold', 15), fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0)); ims.append(im)
        R_ = -(-len(ims)//cols); sh = Image.new('RGB', (min(cols, len(ims))*w, R_*h)); [sh.paste(im, (i % cols*w, i//cols*h)) for i, im in enumerate(ims)]; sh.save(sys.argv[2], quality=88)
    if cmd == 'klip':
        os.makedirs(KLIP, exist_ok=True); fr = frasa(); bt = batas_adegan(U)
        for u in U:
            if len(sys.argv) > 2 and str(u['no']) not in sys.argv[2:]: continue
            o = f"{KLIP}/a{u['no']:03d}.mp4"
            try: os.close(os.open(o+'.kunci', os.O_CREAT | os.O_EXCL))
            except FileExistsError: continue
            t0 = time.time(); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HH}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '11', '-threads', '1', '-pix_fmt', 'yuv420p', o+'.tmp.mp4'], stdin=subprocess.PIPE)
            for f in range(u['f0'], u['f1']):
                g = f/FPS; im, s = bingkai(u['fn'], g-u['f0']/FPS, g); p.stdin.write(np.asarray(im).tobytes())
            p.stdin.close(); p.wait(); os.replace(o+'.tmp.mp4', o); print('selesai', u['no'], u['f1']-u['f0'], 'bingkai', round(time.time()-t0, 1), 'dtk', flush=True)
    if cmd == 'tempel':     # bersih -> bersubtitle, per klip: python video.py tempel k n
        k, n = int(sys.argv[2]), int(sys.argv[3]); O = f'{R}/klip'; os.makedirs(O, exist_ok=True); fr = frasa(); bt = batas_adegan(U); pil = sys.argv[4:]
        for u in U:
            if u['no'] % n != k or (pil and str(u['no']) not in pil): continue
            i, o = f"{KLIP}/a{u['no']:03d}.mp4", f"{O}/a{u['no']:03d}.mp4"
            if not pil and os.path.exists(o) and os.path.getmtime(o) > os.path.getmtime(i): continue
            a = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', i, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
            p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HH}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-threads', '1', '-pix_fmt', 'yuv420p', o+'.tmp.mp4'], stdin=subprocess.PIPE)
            for f in range(u['f0'], u['f1']):
                b = a.stdout.read(W*HH*3); assert len(b) == W*HH*3, ('klip pendek', u['no'], f)
                p.stdin.write(np.asarray(tempel(Image.frombuffer('RGB', (W, HH), b, 'raw', 'RGB', 0, 1).copy(), fr, f/FPS, bt)).tobytes())
            assert not a.stdout.read(1); p.stdin.close(); p.wait(); os.replace(o+'.tmp.mp4', o)
