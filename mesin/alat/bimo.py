"""Semua kerja mesin lewat satu perintah. Jalankan dari akar repo: .venv/bin/python mesin/alat/bimo.py PERINTAH
  gaya                              uji gaya: 10 bingkai eps 1 dirender ulang dan dibandingkan dengan video yang disetujui
  tokoh                             lembar semua tokoh dari kode -> hasil-uji/tokoh.jpg
  contoh eps1 | uji                 siapkan cerita/bimo-eps1 (eps 1 utuh) atau cerita/uji-bimo (18 detik)
  suara NAMA naskah.txt WAV...      cerita baru: cek ucapan, waktu tiap kata, contoh suara 30 detik. Beberapa WAV = naskah dipisah baris ---
  contoh30 NAMA                     buat ulang contoh suara 30 detik sesudah musik.py diubah
  periksa NAMA [no,no]              duduk, benda, lantai, tangan bersilang, kacamata, laju kamera
  lihat NAMA [no,no]                gambar kecil tiap adegan -> bukti/lihat_N.jpg
  jadi NAMA [--latar]               render, subtitle, gabung, uji video jadi, paket upload (bila ada paket/paket.json)
  ulang NAMA no,no [--latar]        render ulang adegan itu saja, lalu semua langkah jadi
  status NAMA                       kemajuan render dalam satu baris
  pulang                            ZIP untuk dikembalikan ke Claude Duet (tanpa klip dan model)
Keluaran di layar sengaja pendek; rinciannya di cerita/NAMA/bukti/."""
import glob, json, os, re, shutil, subprocess as S, sys, time
A = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); M = f'{A}/mesin'; PY = sys.executable; NP = os.cpu_count() or 2; ALAT = f'{M}/alat'
sys.stdout.reconfigure(line_buffering=True)
def mati(p): sys.exit('GAGAL: '+p)
def folder(n):
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]*', n): mati('NAMA hanya huruf kecil, angka, tanda hubung')
    return f'{A}/cerita/{n}'
def jalan(a, cwd, log=None, env=None, wajib=True):
    r = S.run(a, cwd=cwd, stdout=S.PIPE, stderr=S.STDOUT, text=True, env={**os.environ, **(env or {})})
    if log: open(log, 'w').write(r.stdout)
    if r.returncode and wajib: print(r.stdout[-1500:]); mati(' '.join(map(os.path.basename, map(str, a[:3])))+(f' (lengkapnya {log})' if log else ''))
    return r.stdout
def sejajar(K, cwd, env=None):
    P = [(n, S.Popen(a, cwd=cwd, stdout=open(l, 'w'), stderr=S.STDOUT, env={**os.environ, 'NUMBA_NUM_THREADS': '1', **(env or {})}), l) for n, a, l in K]; return [(n, p.wait(), l) for n, p, l in P]
def rangka(R, nama):
    if os.path.exists(R): mati(f'{R} sudah ada, tidak ditimpa')
    for x in ('kode', 'voice', 'audio', 'aset', 'klip', 'klip_bersih', 'hasil', 'bukti'): os.makedirs(f'{R}/{x}')
    for f in glob.glob(f'{M}/kode/*.py'): shutil.copy(f, f'{R}/kode/')
    for f in glob.glob(f'{A}/contoh/bimo-eps1/aset/*'): shutil.copy(f, f'{R}/aset/')
def wav(i, o): S.run(['ffmpeg', '-v', 'error', '-y', '-i', i, '-c:a', 'pcm_s16le', o], check=True)

def contoh(j):
    if j == 'eps1':
        R = folder('bimo-eps1'); rangka(R, j); shutil.copytree(f'{A}/contoh/bimo-eps1', R, dirs_exist_ok=True); wav(f'{R}/audio/narasi.flac', f'{R}/audio/narasi.wav'); os.remove(f'{R}/audio/narasi.flac'); print('Siap: cerita/bimo-eps1')
    elif j == 'uji':
        U = f'{A}/contoh/uji'; suara('uji-bimo', f'{U}/naskah.txt', [f'{U}/voice.flac']); R = folder('uji-bimo'); shutil.copy(f'{U}/adegan1.py', f'{R}/kode/'); shutil.copytree(f'{U}/paket', f'{R}/paket')
    else: mati('contoh eps1 atau contoh uji')

def suara(nama, naskah, wavs):
    R = folder(nama); bag = [b.strip() for b in re.split(r'(?m)^\s*---\s*$', open(naskah, encoding='utf8').read())]
    if len(bag) != len(wavs): mati(f'naskah {len(bag)} bagian, WAV {len(wavs)}. Pisahkan bagian naskah dengan baris berisi ---')
    for n, b in enumerate(bag, 1):
        x = [w for w in b.split() if not re.search('[A-Za-z]', w)]
        if x: mati(f'bagian {n}: tulis angka dan tanda sebagai huruf: {x[:8]}')
    rangka(R, nama)
    for f in ('adegan', 'adegan1', 'musik'): shutil.copy(f'{M}/templat/{f}.py', f'{R}/kode/')
    open(f'{R}/naskah.txt', 'w').write('\n\n'.join(bag)+'\n'); json.dump(dict(judul='', sorot=[], awal=.3, ekor=2.8, jeda_bagian=.75, musik_db=-21.8, apa_adanya=True, ikuti=None), open(f'{R}/cerita.json', 'w'), indent=1)
    for n, (b, w) in enumerate(zip(bag, wavs), 1):
        wav(w, f'{R}/voice/wav_{n}.wav'); open(f'{R}/voice/naskah_{n}.txt', 'w').write(b+'\n')
        jalan(['bash', f'{ALAT}/kenali.sh', f'{R}/voice/wav_{n}.wav', f'{R}/bukti/ucap_{n}'], A, f'{R}/bukti/kenali_{n}.log'); o = jalan([PY, f'{ALAT}/banding.py', f'{R}/bukti/ucap_{n}/kata.json', f'{R}/voice/naskah_{n}.txt'], A, f'{R}/bukti/banding_{n}.txt'); print(f'bagian {n}:', ' | '.join(o.splitlines()[:2]))
        jalan([PY, 'selaras.py', f'../voice/wav_{n}.wav', f'../voice/naskah_{n}.txt', f'../audio/kata_{n}.json', f'../bukti/ucap_{n}/kata.json'], f'{R}/kode', f'{R}/bukti/selaras_{n}.txt')
    print(jalan([PY, 'suara.py'], f'{R}/kode', f'{R}/bukti/suara.txt').strip()); contoh30(nama); print(f'Nomor kata per kalimat: cerita/{nama}/audio/kalimat.txt')
def contoh30(nama):
    R = folder(nama); jalan([PY, 'musik.py'], f'{R}/kode', f'{R}/bukti/musik.txt'); print(jalan([PY, 'campur.py', 'suara'], f'{R}/kode').strip()); S.run(['ffmpeg', '-v', 'error', '-y', '-t', '30', '-i', f'{R}/audio/campuran.wav', '-b:a', '192k', f'{R}/hasil/contoh_suara_30_detik.mp3'], check=True); print(f'Kirim ke Dicky dan tunggu jawabannya: cerita/{nama}/hasil/contoh_suara_30_detik.mp3')

def periksa(nama, no=None):
    R = folder(nama); d = jalan([PY, 'video.py', 'daftar'], f'{R}/kode', f'{R}/bukti/daftar.txt'); n = len(d.splitlines()); x = [no] if no else []; print(n, 'adegan'); T = []
    for f in ('periksa', 'cek_silang', 'cek_kacamata', 'cek_kamera'):
        H = sejajar([(f, [PY, f'{f}.py', str(k), str(NP), *x], f'{R}/bukti/{f}_{k}.txt') for k in range(NP)], f'{R}/kode'); s = ''.join(open(l).read() for *_, l in H)
        open(f'{R}/bukti/{f}.txt', 'w').write(s); [os.remove(l) for *_, l in H]
        if 'Traceback' in s: print(s[s.index('Traceback'):][-900:]); mati(f'{f} (cerita/{nama}/bukti/{f}.txt)')
        if f == 'periksa':
            J = [re.findall(r'(lompat|DUDUK|BENDA|LANTAI) (\d+)', l) for l in s.splitlines() if l.startswith('JUMLAH')]; q = {}
            for j in J:
                for a, b in j: q[a] = q.get(a, 0)+int(b)
            print('gerak:', ' '.join(f'{a} {b}' for a, b in q.items()), 'PASS' if not any(q.values()) else 'LIHAT')
            for l in s.splitlines():
                p = [z.strip() for z in l.split(' | ') if re.match(r'(\d+ )?(LOMPAT|DUDUK|BENDA|LANTAI)', z.strip()) and not z.strip().endswith('[]')]
                if p and l[0].isdigit(): T.append(l.split()[0]+' '+' '.join(re.sub(r'^\d+ ', '', z) for z in p))
        elif f == 'cek_kamera':
            c = []
            for l in s.splitlines():
                z = l.split()
                try: c.append((float(z[2]), l))
                except (IndexError, ValueError): pass
            b = sorted((v, l) for v, l in c if v > 25); print(f'kamera: {len(b)} adegan di atas 25 px/frame', 'PASS' if not b else 'LIHAT'); T += ['kamera '+l for _, l in b]
        else:
            b = [l for l in s.splitlines() if l and l[0].isdigit()]; print(f"{'tangan bersilang' if f == 'cek_silang' else 'kacamata tertembus'}: {len(b)}", 'PASS' if not b else 'LIHAT'); T += [('silang ' if f == 'cek_silang' else 'kacamata ')+l for l in b]
    for t in T[:20]: print(' ', t[:190])
    if len(T) > 20: print(f'  ... {len(T)-20} lagi di cerita/{nama}/bukti/')
def lihat(nama, no=None, per=2):
    R = folder(nama); n = len(jalan([PY, 'video.py', 'daftar'], f'{R}/kode').splitlines()); L = [int(x) for x in no.split(',')] if no else list(range(1, n+1)); [os.remove(f) for f in glob.glob(f'{R}/bukti/lihat_*.jpg')]; B = [L[i:i+20] for i in range(0, len(L), 20)]
    for i in range(0, len(B), NP):
        for a, r, l in sejajar([(j, [PY, 'video.py', 'intip', f'{R}/bukti/lihat_{j+1}.jpg', ','.join(map(str, B[j])), str(per), '200', '8'], f'/tmp/w/lihat_{j}.log') for j in range(i, min(i+NP, len(B)))], f'{R}/kode'):
            s = open(l).read()
            if r or 'GALAT' in s: print(s[-900:])
    print(f'{len(B)} lembar: cerita/{nama}/bukti/lihat_1.jpg' + (f' sampai lihat_{len(B)}.jpg' if len(B) > 1 else ''))

def jadi(nama, no=None):
    R = folder(nama); K = f'{R}/kode'; t0 = time.time(); n = len(jalan([PY, 'video.py', 'daftar'], K, f'{R}/bukti/daftar.txt').splitlines())
    if no:
        for q in no.split(','): [os.remove(f) for x in ('klip', 'klip_bersih') for f in glob.glob(f'{R}/{x}/a{int(q):03d}.mp4*')]
    for f in glob.glob(f'{R}/klip_bersih/*.kunci')+glob.glob(f'{R}/klip*/*.tmp.mp4'):
        if not os.path.exists(f.replace('.kunci', '')) or f.endswith('.tmp.mp4'): os.remove(f)
    b = [l for a, r, l in sejajar([(k, [PY, 'video.py', 'klip'], f'{R}/bukti/render_{k}.log') for k in range(NP)], K) if r]
    if b: print(open(b[0]).read()[-900:]); mati('render')
    tr = time.time()-t0; print(f'render {n} adegan: {tr/60:.1f} menit'); b = [l for a, r, l in sejajar([(k, [PY, 'video.py', 'tempel', str(k), str(NP)], f'{R}/bukti/tempel_{k}.log') for k in range(NP)], K) if r]
    if b: print(open(b[0]).read()[-900:]); mati('subtitle')
    if not os.path.exists(f'{R}/audio/campuran.wav') or os.path.getmtime(f'{K}/musik.py') > os.path.getmtime(f'{R}/audio/campuran.wav'): jalan([PY, 'musik.py'], K, f'{R}/bukti/musik.txt'); jalan([PY, 'campur.py', 'suara'], K)
    v = 1
    while os.path.exists(f'{R}/hasil/{nama}_v{v}.mp4'): v += 1
    o = f'{R}/hasil/{nama}_v{v}.mp4'; jalan([PY, 'campur.py', 'gabung', o], K); jalan([PY, 'srt.py', '0', o[:-4]+'.srt'], K); print('jadi:', os.path.relpath(o, A), round(os.path.getsize(o)/1e6, 1), 'MB'); uji(nama, o)
    if os.path.exists(f'{R}/paket/paket.json'):
        p = jalan([PY, f'{M}/paket/paket.py', f'{R}/paket', 'semua'], A, f'{R}/bukti/paket.txt', env={'KELUAR': f'{R}/hasil/paket_v{v}'}); C = json.load(open(f'{R}/paket/paket.json')); jalan([PY, 'srt.py', str(C['hook'].get('detik', 3.)), f"{R}/hasil/paket_v{v}/{C['nama']}.srt"], K); print('paket upload:', 'FAIL' if 'FAIL' in p else 'PASS', f'cerita/{nama}/hasil/paket_v{v}/')
    print(f'SELESAI {(time.time()-t0)/60:.1f} menit')
def uji(nama, o):
    R = folder(nama); e = S.run(['ffmpeg', '-v', 'error', '-i', o, '-f', 'null', '-'], capture_output=True, text=True).stderr; print('berkas utuh:', 'FAIL '+e[:200] if e else 'PASS')
    f = jalan([PY, f'{ALAT}/cek_fps.py', o], A, f'{R}/bukti/fps.txt').splitlines(); print(' | '.join(x[:150] for x in f[:3]))
    l = jalan([PY, f'{ALAT}/cek_loncatan.py', f'{R}/klip_bersih'], A, f'{R}/bukti/loncatan.txt').splitlines(); print('loncatan teratas (adegan, rasio):', ', '.join(f'{x.split()[0]}:{x.split()[2]}' for x in l[:8]))
    s = S.run(['ffmpeg', '-hide_banner', '-i', o, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; pk = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', s)[-1]); print('keras suara:', re.findall(r'I:\s+(-?[\d.]+ LUFS)', s)[-1], '| puncak', pk, 'dBFS', 'PASS' if pk <= -1 else 'FAIL')
    shutil.rmtree(f'{R}/bukti/ucap_akhir', ignore_errors=True); r = S.run(['bash', f'{ALAT}/kenali.sh', o, f'{R}/bukti/ucap_akhir'], capture_output=True, text=True)
    if r.returncode: print('ucapan: UNAVAILABLE', (r.stdout+r.stderr)[-160:])
    else: print('ucapan di atas musik:', jalan([PY, f'{ALAT}/banding.py', f'{R}/bukti/ucap_akhir/kata.json', f'{R}/naskah.txt'], A, f'{R}/bukti/banding_akhir.txt').splitlines()[0])
def status(nama):
    R = folder(nama); n = len(open(f'{R}/bukti/daftar.txt').read().splitlines()) if os.path.exists(f'{R}/bukti/daftar.txt') else 0; k = len([f for f in glob.glob(f'{R}/klip_bersih/a???.mp4')]); l = f'{R}/bukti/jadi.log'; print(f'{k}/{n} adegan dirender |', (open(l).read().strip().splitlines() or ['baru mulai'])[-1][:200] if os.path.exists(l) else '')

def pulang():
    import zipfile; o = f'{A}/hasil-uji/pulang-ke-claude.zip'; os.makedirs(os.path.dirname(o), exist_ok=True); n = 0; besar = []
    with zipfile.ZipFile(o, 'w', zipfile.ZIP_DEFLATED) as z:
        for d, D, F in os.walk(A):
            D[:] = [x for x in D if x not in ('.git', '.venv', '.venv-ucap', '.model-whisper', '__pycache__', 'klip', 'klip_bersih', 'hasil-uji', 'bimo-eps1', 'uji-bimo') or d == f'{A}/contoh']
            for f in F:
                q = os.path.join(d, f); m = os.path.relpath(q, A)
                if f.endswith('.zip') or (f.endswith('.wav') and '/audio/' in m) or f.endswith('.mp4'): besar += [m] if f.endswith('.mp4') else []; continue
                z.write(q, m); n += 1
    print(f'{n} berkas, {os.path.getsize(o)/1e6:.1f} MB: hasil-uji/pulang-ke-claude.zip'); besar and print('Video dikirim terpisah:', ', '.join(besar))

GAYA = {402: 'pengetik', 646: 'Bimo, seragam', 2610: 'Bimo, seragam, bicara', 4670: 'Laras lama dan Bimo rumah', 5163: 'Laras rumah, malam', 5885: 'Bapak bertongkat', 8782: 'Ibu Rini, Bimo, Laras', 9198: 'Bapak dan Laras di meja', 11097: 'Bapak dan roti', 11339: 'Laras Minggu'}
def gaya():
    R = folder('bimo-eps1'); os.path.exists(R) or contoh('eps1'); O = f'{A}/hasil-uji/gaya'; os.makedirs(O, exist_ok=True); t0 = time.time(); r = S.run([PY, os.path.abspath(__file__), '_gaya'], cwd=f'{R}/kode', capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1200:]); mati('uji gaya')
    print(r.stdout, end=''); print(f'waktu {time.time()-t0:.0f} dtk, {NP} CPU | buka hasil-uji/gaya/banding.jpg (atas: video eps 1, bawah: hasil komputer ini)')
def _gaya():
    sys.argv = ['x']; sys.path.insert(0, os.getcwd()); import numpy as np, video as V; from PIL import Image; U = V.urutan(); fr = []; W = []; J = []
    for f, n in GAYA.items():
        t = time.time(); u = next(u for u in U if u['f0'] <= f < u['f1']); im, _ = V.bingkai(u['fn'], (f-u['f0'])/30, f/30); J.append(time.time()-t); b = im.resize((540, 960), Image.BOX); a = Image.open(f'{A}/contoh/acuan/{f:05d}.jpg').convert('RGB'); p = 10*np.log10(65025/((np.asarray(a, float)-np.asarray(b, float))**2).mean()); W.append(p); print('PASS' if p >= 30 else 'FAIL', n, f'{p:.1f} dB'); fr.append((a, b))
    sh = Image.new('RGB', (5*270, 4*480))
    for i, (a, b) in enumerate(fr): x = i % 5*270; y = i//5*960; sh.paste(a.resize((270, 480)), (x, y)); sh.paste(b.resize((270, 480)), (x, y+480))
    sh.save(f'{A}/hasil-uji/gaya/banding.jpg', quality=90); print('GAYA', 'PASS' if min(W) >= 30 else 'FAIL', f'{sum(p >= 30 for p in W)}/{len(W)} | {sum(J[1:])/len(J[1:]):.1f} dtk per bingkai 1080x1920')
def tokoh():
    R = folder('bimo-eps1'); os.path.exists(R) or contoh('eps1'); os.makedirs(f'{A}/hasil-uji', exist_ok=True); r = S.run([PY, 'lembar_tokoh.py', f'{A}/hasil-uji/tokoh.jpg'], cwd=f'{R}/kode', capture_output=True, text=True); print(r.stdout or r.stderr[-1200:], end='')

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] in ('-h', '--help'): print(__doc__); sys.exit()
    os.makedirs('/tmp/w', exist_ok=True)
    if '--latar' in a:
        a.remove('--latar'); R = folder(a[1]); S.Popen([PY, os.path.abspath(__file__), *a], cwd=A, stdout=open(f'{R}/bukti/jadi.log', 'w'), stderr=S.STDOUT, start_new_session=True); print(f'Berjalan di latar belakang. Lihat: bimo.py status {a[1]}'); sys.exit()
    c, x = a[0], a[1:]
    if c == 'suara' and len(x) >= 3: suara(x[0], x[1], x[2:])
    elif c == 'ulang' and len(x) == 2: jadi(*x)
    elif c in ('gaya', '_gaya', 'tokoh', 'contoh', 'contoh30', 'periksa', 'lihat', 'jadi', 'status', 'pulang'): globals()[c](*x)
    else: print(__doc__); sys.exit(2)
