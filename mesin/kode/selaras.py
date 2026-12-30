"""Waktu per kata: penyelarasan paksa PocketSphinx dengan naskah, lalu ditempel ke batas hening.
Pakai: python selaras.py asli.wav naskah.txt keluar.json whisper_kata.json [kata_penahan]"""
import sys, re, json, os, tempfile
import numpy as np, librosa
from pocketsphinx import Decoder
wav, txt, out = sys.argv[1:4]
VD = {'a': 'AA', 'i': 'IY', 'u': 'UW', 'o': 'AO', 'e': 'EH'}
def phones(w, sch):
    p = []; i = 0
    while i < len(w):
        two = w[i:i+2]
        if two == 'ng': p.append('NG'); i += 2; continue
        if two == 'ny': p += ['N', 'Y']; i += 2; continue
        if two == 'ai' and i+2 == len(w): p.append('AY'); i += 2; continue
        if two == 'au' and i+2 == len(w) and w != 'mau': p.append('AW'); i += 2; continue
        c = w[i]; i += 1
        if c == 'e': p.append('AH' if sch else 'EH')
        elif c in VD: p.append(VD[c])
        else: p.append({'c': 'CH', 'j': 'JH', 'h': 'HH', 'y': 'Y'}.get(c, c.upper()))
    q = [p[0]]
    for a in p[1:]:
        if a != q[-1]: q.append(a)
    return q
tok = open(txt).read().split()
nor = [re.sub('[^a-z]', '', t.lower()) for t in tok]
d = tempfile.mkdtemp()
with open(d+'/id.dict', 'w') as f:
    for w in sorted(set(nor) | {'laras', 'tapi'}):
        vs = []
        for s in (True, False):
            p = phones(w, s)
            if p not in vs: vs.append(p)
        if w.endswith(('ah', 'uh', 'eh', 'ih', 'oh')): vs += [v[:-1] for v in list(vs)]
        for k, v in enumerate(vs): f.write(w + ('' if k == 0 else f'({k+1})') + ' ' + ' '.join(v) + '\n')
a, sr = librosa.load(wav, sr=16000)
# batas ucapan (hening >= 0.12 dtk)
iv = librosa.effects.split(a, top_db=38, frame_length=400, hop_length=80)/sr
m = [list(iv[0])]
for s, e in iv[1:]:
    if s-m[-1][1] < .12: m[-1][1] = e
    else: m.append([s, e])
m = [x for x in m if x[1]-x[0] > .06]
ons = np.array([x[0] for x in m]); off = np.array([x[1] for x in m])
# tiap kalimat disejajarkan sendiri; batas kalimat dari Whisper, ditempel ke hening terdekat
import difflib
K = json.load(open(sys.argv[4])); kn = [re.sub('[^a-z]', '', x['word'].lower()) for x in K]
anc = {}
for b in difflib.SequenceMatcher(None, nor, kn, autojunk=False).get_matching_blocks():
    for q in range(b.size): anc[b.a+q] = K[b.b+q]['start']
awal = [0] + [i+1 for i, t in enumerate(tok[:-1]) if re.search(r'[.?!]"?$', t)]
kal = [i for i in awal if i == 0 or i in anc]
mulai = [float(ons[np.argmin(abs(ons-anc.get(i, 0)))]) for i in kal]
# dua kalimat tanpa hening di antaranya: digabung, supaya tidak menempel ke awal kalimat sebelumnya
_k, _m = [], []
for i_, t_ in zip(kal, mulai):
    if _m and (t_ <= _m[-1]+.05 or abs(t_-anc[i_]) > .45): print('digabung', tok[i_], round(anc[i_], 2), round(t_, 2)); continue
    _k.append(i_); _m.append(t_)
kal, mulai = _k, _m
# penahan: potongan 'Bram' yang bersih ditempel di ujung, agar kata terakhir tidak hilang dari hasil
def cari_jangkar(n=3):
    """Kata yang berdiri sendiri di antara dua hening (mis. "Bram." atau "Tapi"), dipakai sebagai penahan."""
    c = {}
    for s_, e_ in m:
        w = [i for i, t in anc.items() if s_-.12 <= t < e_-.03]
        if len(w) == 1 and .22 < e_-s_ < .95 and len(nor[w[0]]) > 3:
            q = (abs((e_-s_)-.45), w[0]); c[nor[w[0]]] = min(q, c.get(nor[w[0]], q))
    return [i for _, i in sorted(c.values())[:n]]
JK = sys.argv[5].lower() if len(sys.argv) > 5 else None
IB = [next(i for i, w in enumerate(nor) if w == JK and i in anc)] if JK else cari_jangkar()
JANGKAR = []
if not IB:      # tidak ada kata yang berdiri sendiri di WAV ini: pakai potongan bersih dari WAV eps 1
    JANGKAR = [(w, librosa.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'aset', f'penahan_{w}.wav'), sr=16000)[0]) for w in ('laras', 'tapi')]
for ib in IB: tb = float(ons[np.argmin(abs(ons-anc[ib]))]); JANGKAR.append((nor[ib], a[int(tb*sr):int(off[off > tb].min()*sr)]))
print('penahan', [w for w, _ in JANGKAR])
S = []
for n, i in enumerate(kal):
    i2 = kal[n+1] if n+1 < len(kal) else len(tok)
    t0 = mulai[n]; t1 = off[off < mulai[n+1]].max() if n+1 < len(kal) else off[-1]
    HS = []   # hasil tiap penahan; waktu akhir = median
    for (JK, tahan), (ekor, jeda, nz) in [(x, y) for y in ((1, .3, 0), (1, .15, 1), (0, .4, 0), (1, .6, 2), (0, .2, 3), (2, .3, 4), (1, .45, 5), (0, .8, 6), (2, .6, 7)) for x in JANGKAR]:
        if len(HS) >= 3: break
        z = np.zeros(int(jeda*sr))
        seg = np.concatenate([np.zeros(3200), a[int(t0*sr):int((t1+.03)*sr)], z] + [tahan, z]*ekor)
        seg = seg + np.random.default_rng(nz).normal(0, 3e-4, len(seg))
        dec = Decoder(dict=d+'/id.dict', lm=None, beam=1e-300, wbeam=1e-300, pbeam=1e-300, maxhmmpf=-1, loglevel='ERROR')
        dec.set_align_text(' '.join(nor[i:i2]+[JK]*ekor)); dec.start_utt()
        dec.process_raw((np.clip(seg, -1, 1)*32767).astype(np.int16).tobytes(), full_utt=True); dec.end_utt()
        g = [(s.word, s.start_frame/100-.2+t0, (s.end_frame+1)/100-.2+t0) for s in dec.seg()]
        g = [s for s in g if not s[0].startswith('<') and s[0] != '(NULL)' and not s[0].startswith('[')]
        if len(g) >= i2-i and g[i2-i-1][1] < t1-.05: HS.append(g[:i2-i])
    q = [(HS[0][x][0], float(np.median([h[x][1] for h in HS])), float(np.median([h[x][2] for h in HS]))) for x in range(i2-i)] if HS else None
    if q is None:
        print('GAGAL', tok[i:i2], round(t0, 2), round(t1, 2)); q = [(nor[x], anc.get(x, t0), anc.get(x, t0)+.3) for x in range(i, i2)]
    # tempel ke batas hening di dalam kalimat ini saja
    q = [[tok[i+x], max(v[1], t0), min(v[2], t1)] for x, v in enumerate(q)]
    o1 = ons[(ons >= t0-.01) & (ons < t1)]; f1 = off[(off > t0) & (off <= t1+.01)]
    for x, v in enumerate(q):
        y = o1[np.argmin(abs(o1-v[1]))]
        if abs(y-v[1]) < .22 and (x == 0 or y > q[x-1][1]+.08): v[1] = float(y)
    for x, v in enumerate(q):
        lim = q[x+1][1] if x+1 < len(q) else t1
        v[2] = min(v[2], lim) if x+1 < len(q) else t1
        c = f1[(f1 > v[1]+.05) & (f1 <= lim+.02)]
        if len(c): v[2] = float(c[-1]) if x+1 == len(q) or abs(c[-1]-v[2]) < .3 else v[2]
    S += q
W = S
print('kata', len(W), '| segmen ucapan', len(m))
print('pendek', [(w[0], round(w[1], 2), round(w[2]-w[1], 2)) for w in W if w[2]-w[1] < .08])
json.dump([[w, round(s, 3), round(e, 3)] for w, s, e in W], open(out, 'w'), ensure_ascii=False)
json.dump([[round(float(x), 3) for x in y] for y in m], open(out.replace('.json', '_segmen.json'), 'w'))
if len(sys.argv) > 4:
    import difflib
    K = json.load(open(sys.argv[4])); kn = [re.sub('[^a-z]', '', x['word'].lower()) for x in K]
    r = []
    for b in difflib.SequenceMatcher(None, nor, kn, autojunk=False).get_matching_blocks():
        for q in range(b.size): r.append((K[b.b+q]['start']-W[b.a+q][1], b.a+q))
    v = np.array([x[0] for x in r]); print('vs Whisper', len(r), 'kata: median |%.0f| ms, p90 %.0f ms' % (1000*np.median(abs(v)), 1000*np.quantile(abs(v), .9)))
    print([(tok[i], round(W[i][1], 2), round(x, 2)) for x, i in sorted(r, key=lambda z: -abs(z[0]))[:12]])
