"""Paket upload satu episode: video ber-hook, sampul, judul, caption dan tag. Jalan tanpa internet.
Pakai: .venv/bin/python mesin/paket/paket.py FOLDER_EPISODE intip | hook | video | sampul | teks | semua
FOLDER_EPISODE berisi paket.json (contoh: contoh/roland/paket) dan sampul.py (def sampul(g, lebar) -> Shot). Folder cerita hanya dibaca, tidak diubah."""
import os, sys
os.environ.setdefault('NUMBA_NUM_THREADS', '1' if len(sys.argv) > 2 and sys.argv[2] in ('hook', 'semua') else '4'); sys.dont_write_bytecode = True
import json, math, subprocess, importlib.util, multiprocessing as mp
EP = os.path.abspath(sys.argv[1]); C = json.load(open(f'{EP}/paket.json', encoding='utf8')); CER = os.path.abspath(os.environ.get('CERITA') or os.path.join(EP, C['cerita'])); OUT = os.environ.get('KELUAR') or f'{EP}/hasil'; TMP = f"/tmp/w/paket-{C['nama']}"
os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True); sys.path.insert(0, f'{CER}/kode'); _argv, sys.argv = sys.argv, sys.argv[:1]
import video as V
sys.argv = _argv
import numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw
FPS, SR = V.FPS, 48000; NAMA = C['nama']; H = C['hook']; KATA = V.KATA; KUNING, PUTIH, GELAP = (255, 214, 54), (255, 255, 255), (22, 18, 28)
def lerp(a, b, k): return a+(b-a)*k
def halus(k): k = min(1, max(0, k)); return k*k*(3-2*k)
# ------------------------------------------------------------ tulisan besar
def tulisan(im, baris, y, skala=1., lebar=.88, maks=190, miring=3., x=.5, sorot=()):
    """baris: daftar teks; baris yang nomornya ada di sorot berwarna kuning. y, x = titik tengah blok (pecahan gambar). Ukuran huruf menyesuaikan lebar."""
    u = min(im.width, im.height)/1080; W_ = im.width*lebar if im.width < im.height else im.width*lebar
    d0 = ImageDraw.Draw(im); L = []
    for t in baris:
        z = maks
        while d0.textlength(t, font=V.F('ExtraBold', int(z*u))) > W_-40*u: z -= 3
        L.append((t, z*u))
    ht = sum(z*1.06 for _, z in L); lay = Image.new('RGBA', (im.width, int(ht+120*u)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); q = 60*u
    for bay in (True, False):                                   # bayangan tepi dulu, lalu hurufnya, supaya tepi satu baris tidak menimpa baris lain
        q = 60*u
        for i, (t, z) in enumerate(L):
            f = V.F('ExtraBold', int(z)); c = (im.width/2, q+z*.53)
            if bay: d.text((c[0], c[1]+z*.05), t, font=f, fill=GELAP, anchor='mm', stroke_width=int(z*.115), stroke_fill=GELAP)
            else: d.text(c, t, font=f, fill=KUNING if i in sorot else PUTIH, anchor='mm')
            q += z*1.06
    lay = lay.rotate(miring, Image.BICUBIC, expand=True)
    if skala != 1: lay = lay.resize((max(1, int(lay.width*skala)), max(1, int(lay.height*skala))), Image.LANCZOS)
    im.paste(lay, (int(im.width*x-lay.width/2), int(im.height*y-lay.height/2)), lay)
# ------------------------------------------------------------ hook: cuplikan cerita di antara dua waktu, tanpa subtitle, dengan tulisan besar
def rentang():
    a = KATA[H['dari_kata']][1]-H.get('awal', .10); f0 = round(a*FPS); n = round(H.get('detik', 3.)*FPS); return f0, n
DORONG = 7                                                       # bingkai peralihan ke cerita
def muncul(x): return round((KATA[x['kata']][1]-.12)*FPS)      # sama dengan aturan pergantian adegan di urutan(), jadi tulisan ganti tepat saat gambar ganti
def gambar_hook(j, w=1080, h=1920):
    """Bingkai ke-j. Waktunya waktu cerita asli, jadi mulut dan gerak tetap cocok dengan potongan suaranya."""
    f0, n = rentang(); f = f0+j; g = f/FPS; u = next(u for u in V.urutan() if u['f0'] <= f < u['f1']); km = H.get('kamera', {}).get(str(u['no'])); fn = u['fn']; t = g-u['f0']/FPS
    if km:
        q0 = max(f0, u['f0']); q = halus((f-q0)/max(1, min(f0+n, u['f1'])-q0-1)); z = lerp(*km.get('zoom', [1, 1]), q); asli = fn
        def fn(t, g):
            s = asli(t, g); s.fov = math.degrees(2*math.atan(math.tan(math.radians(s.fov)/2)/z))
            if 'bidik' in km: s.tgt = lerp(np.asarray(s.tgt, float), np.array(km['bidik'], float), q)
            return s
    im, s = V.bingkai(fn, t, g, w, h)
    T_ = [x for x in H['tulisan'] if muncul(x) <= f or x is H['tulisan'][0]]
    x = T_[-1]; b = 1. if x is H['tulisan'][0] else min(1., (f-muncul(x)+2)/5); tulisan(im, x['baris'], x.get('y', H.get('y', .74)), skala=1 if b >= 1 else .55+.45*V.back(b), sorot=x.get('sorot', [len(x['baris'])-1]))
    return im
def alih(im, nx, k0, k1):
    """Hook didorong ke atas, bingkai pertama cerita masuk dari bawah; buram gerak mengikuti kecepatan."""
    h = im.shape[0]; two = np.concatenate([im, nx]); a = int(h*k1); v = max(1, int(h*(k1-k0)*.45)); two = cv2.blur(two, (1, v)) if k1 < 1 and v > 1 else two; return two[a:a+h]
def _satu(j): im = gambar_hook(j); p = f'{TMP}/h{j:03d}.png'; im.save(p, compress_level=1); return p
def hook():
    _, n = rentang()
    with mp.get_context('spawn').Pool(os.cpu_count() or 2, initializer=_siap, initargs=(sys.argv,)) as pool: ps = pool.map(_satu, range(n), chunksize=4)
    kl = f'{CER}/klip/a001.mp4'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', kl, '-frames:v', '1', f'{TMP}/awal.png'], check=True); nx = np.asarray(Image.open(f'{TMP}/awal.png').convert('RGB'))
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', f'{TMP}/hook.mp4'], stdin=subprocess.PIPE)
    for j, q in enumerate(ps):
        im = np.asarray(Image.open(q).convert('RGB')); m = j-(n-DORONG)
        if m >= 0: im = alih(im, nx, halus(m/DORONG), halus((m+1)/DORONG))
        p.stdin.write(im.tobytes())
    p.stdin.close(); assert p.wait() == 0; print('hook', n, 'bingkai', n/FPS, 'detik')
def _siap(a): sys.argv = a
# ------------------------------------------------------------ suara hook: potongan campuran cerita yang sama + desir peralihan + hentakan di tiap tulisan
def suara():
    x, sr = sf.read(f'{CER}/audio/campuran.wav', always_2d=True); assert sr == SR; f0, n = rentang(); a = int(f0/FPS*SR); N = int(n/FPS*SR); h = x[a:a+N].copy(); assert len(h) == N; rng = np.random.default_rng(3)
    e = int(.02*SR); h[:e] *= np.linspace(0, 1, e)[:, None]; e = int(.22*SR); h[-e:] *= np.linspace(1, 0, e)[:, None]
    def hentak(): t = np.arange(int(.30*SR))/SR; return np.sin(2*np.pi*np.cumsum(55+90*np.exp(-t/.02))/SR)*np.exp(-t/.08)*np.minimum(1, t/.002)
    def taruh(buf, y, t, g): i = max(0, int(t*SR)); m = min(len(y), len(buf)-i); buf[i:i+m] += (y[:m]*g)[:, None]
    for i, s in enumerate(H['tulisan']): taruh(h, hentak(), 0 if i == 0 else (muncul(s)-f0)/FPS, .22)
    o = np.concatenate([h, x]); d = .5; t = np.arange(int(d*SR))/SR; X = np.fft.rfft(rng.normal(0, 1, len(t))); f = np.fft.rfftfreq(len(t), 1/SR); w = np.fft.irfft(X*np.exp(-(np.log(np.maximum(f, 1)/1400)/.8)**2), len(t)); w *= np.sin(np.pi*(t/d))**2/np.abs(w).max(); taruh(o, w, N/SR-.36, .20)
    p = np.abs(o).max(); o *= min(1, 10**(-2/20)/p); sf.write(f'{TMP}/suara.wav', o, SR, subtype='PCM_24'); return len(o)/SR
def video():
    n = len(V.urutan()); k = [f'{CER}/klip/a{i:03d}.mp4' for i in range(1, n+1)]; assert all(map(os.path.exists, k)), 'klip cerita belum lengkap'; dur = suara()
    open(f'{TMP}/daftar.txt', 'w').write(''.join(f"file '{p}'\n" for p in [f'{TMP}/hook.mp4']+k)); o = f'{OUT}/{NAMA}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{TMP}/daftar.txt', '-i', f'{TMP}/suara.wav', '-map', '0:v', '-map', '1:a', '-af', 'loudnorm=I=-14.5:TP=-1.5:LRA=11,aresample=48000' if C.get('loudnorm', True) else 'anull', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', o], check=True)
    print('video', o, round(dur, 2), 'detik'); 
    if dur > 180: print('PERHATIAN: lebih dari 3 menit, YouTube tidak menganggapnya Shorts')
# ------------------------------------------------------------ sampul
UKUR = {'9x16': (2160, 3840), '16x9': (3840, 2160)}
def sampul(kecil=False):
    sp = importlib.util.spec_from_file_location('sampul_ep', f'{EP}/sampul.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); S = C['sampul']; L = []
    for r in S.get('rasio', ['9x16']):
        w, h = UKUR[r]
        if kecil: w, h = w//4, h//4
        im, s = V.bingkai(lambda t, g: m.sampul(g, r), 0, S.get('detik', 0.), w, h); q = S.get(r, {}); tulisan(im, S['baris'], **{**dict(y=.70, maks=230, sorot=[len(S['baris'])-1]), **q})
        if S.get('episode', True): lencana(im, S.get('lencana_teks') or f"EPS {C['episode']}", *S.get('lencana', {}).get(r, (.5, .16)))
        p = f'{OUT}/{NAMA}_sampul_{r}.jpg' if not kecil else f'{TMP}/sampul_{r}.jpg'; im.save(p, quality=93, subsampling=0); assert os.path.getsize(p) < 50e6; print('sampul', p, im.size, round(os.path.getsize(p)/1e6, 2), 'MB'); L.append(p)
    return L
def lencana(im, t, x, y):
    u = min(im.width, im.height)/1080; d = ImageDraw.Draw(im); f = V.F('ExtraBold', int(64*u)); w = d.textlength(t, font=f)+64*u; h = 104*u; X, Y = im.width*x, im.height*y
    d.rounded_rectangle([X-w/2, Y-h/2, X+w/2, Y+h/2], radius=int(h*.32), fill=KUNING, outline=GELAP, width=int(9*u)); d.text((X, Y), t, font=f, fill=GELAP, anchor='mm')
# ------------------------------------------------------------ teks: ditulis Claude saat cerita dibuat, disimpan di paket.json; di sini hanya diperiksa batasnya
def teks():
    y, t = C['youtube'], C['tiktok']; G = []
    def cek(ok, p): G.append(('PASS' if ok else 'FAIL')+' '+p)
    # Sumber batas: developers.google.com/youtube/data/reference/rest/v3/videos (judul 100, deskripsi 5000, tag 500), support.google.com/youtube/answer/6390658 (60 tagar), developers.tiktok.com/docs/en/content-posting-api-reference-direct-post (2200)
    ytag = y['tag']; n = sum(len(s)+(2 if ' ' in s else 0) for s in ytag)+len(ytag)-1; ds = y['caption']+'\n\n'+' '.join('#'+s for s in y['tagar']); tk = t['caption']+' '+' '.join('#'+s for s in t['tagar']); u16 = len(tk.encode('utf-16-le'))//2
    cek(len(y['judul']) <= 100, f"judul YouTube {len(y['judul'])}/100"); cek(len(ds) <= 5000, f'deskripsi YouTube {len(ds)}/5000'); cek(not set('<>') & set(y['judul']+ds), 'tanpa tanda < >'); cek(n <= 500 and len(set(map(str.lower, ytag))) == len(ytag) and max(map(len, ytag)) <= 100, f'tag YouTube {n}/500'); cek(len(y['tagar']) <= 60, f"tagar YouTube {len(y['tagar'])}/60")
    cek(u16 <= 2200, f'caption TikTok {u16}/2200'); cek(len(t['tagar']) <= 5, f"tagar TikTok {len(t['tagar'])}/5 (angka 5 hanya dari sumber pihak ketiga)"); cek(all(s.isalnum() for s in y['tagar']+t['tagar']), 'tagar tanpa spasi atau tanda')
    o = f"{C['seri']}, EPS {C['episode']}\nJudul hook: {C['judul_hook']}\n\n=== YOUTUBE ===\nJudul:\n{y['judul']}\n\nDeskripsi:\n{ds}\n\nTag:\n{', '.join(ytag)}\n\n=== TIKTOK ===\nCaption:\n{tk}\n"
    open(f'{OUT}/{NAMA}_teks.txt', 'w', encoding='utf8').write(o); print('\n'.join(G)); assert not any(g.startswith('FAIL') for g in G)
def intip():
    f0, n = rentang(); ims = [gambar_hook(j, 540, 960).resize((360, 640), Image.LANCZOS) for j in [0, 10, 25, 45, 52, 55, 58, 65, 75, n-DORONG]]; sh = Image.new('RGB', (1800, 1280)); [sh.paste(im, (i % 5*360, i//5*640)) for i, im in enumerate(ims)]; sh.save(f'{TMP}/intip.jpg', quality=88); print(f'{TMP}/intip.jpg'); sampul(True)
if __name__ == '__main__':
    p = sys.argv[2]
    for q in (('teks', 'sampul', 'hook', 'video') if p == 'semua' else (p,)): globals()[q]()
