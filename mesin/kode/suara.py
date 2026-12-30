"""Narasi: semua WAV dipakai APA ADANYA (keputusan Dicky). Hanya: ke 48 kHz, satu pengali keras per bagian, lalu disambung.
Tidak ada percepatan, potongan jeda, perubahan nada, pembatas atau saringan. Masukan voice/wav_N.wav + audio/kata_N.json.
Keluaran audio/narasi.wav, audio/kata.json, audio/kalimat.txt (satu baris per kalimat), cerita.json (bagian, akhir)."""
import json, os, glob, subprocess, tempfile, numpy as np, soundfile as sf
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SR = 48000; C = json.load(open(f'{R}/cerita.json')); T_ = tempfile.mkdtemp(); JEDA = C.get('jeda_bagian', .75); AWAL = C.get('awal', .30); NB = len(glob.glob(f'{R}/voice/wav_*.wav'))
def lufs(p):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr; return float([l for l in e.splitlines() if l.strip().startswith('I:')][-1].split()[1])
X, L, KS = [], [], []
for n in range(1, NB+1): o = f'{T_}/{n}.wav'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{R}/voice/wav_{n}.wav', '-af', f'aresample={SR}:resampler=soxr:precision=28', '-ac', '1', '-c:a', 'pcm_f32le', o], check=True); X.append(sf.read(o)[0]); L.append(lufs(o)); KS.append(json.load(open(f'{R}/audio/kata_{n}.json')))
pk = [20*np.log10(np.abs(x).max()) for x in X]; tj = min(l-p for l, p in zip(L, pk))-1.0          # sasaran bersama: puncak tertinggi tepat -1 dBFS, jadi tidak perlu pembatas
W, P, S0 = [], [], []; t = 0.
for n, (x, K) in enumerate(zip(X, KS)):
    a, b = K[0][1], K[-1][2]; sisa = len(X[n-1])/SR-KS[n-1][-1][2] if n else 0; isi = max(0., (JEDA if n else AWAL)-a-sisa); P.append(np.zeros(int(round(isi*SR)))); t += len(P[-1])/SR; S0.append(round(t, 3))
    W += [[w, round(t+u, 3), round(t+v, 3)] for w, u, v in K]; P.append(x*10**((tj-L[n])/20)); t += len(x)/SR; print(f'bagian {n+1}: mulai {S0[-1]:.1f} dtk, {len(K)/(b-a)*60:.0f} kata/menit, pengali {tj-L[n]:+.1f} dB')
y = np.concatenate(P); sf.write(f'{R}/audio/narasi.wav', y, SR, subtype='PCM_24'); json.dump(W, open(f'{R}/audio/kata.json', 'w'), ensure_ascii=False); C['bagian'] = S0; C['akhir'] = round(W[-1][2]+C.get('ekor', 2.8), 2); json.dump(C, open(f'{R}/cerita.json', 'w'), ensure_ascii=False, indent=1)
i = 0
with open(f'{R}/audio/kalimat.txt', 'w') as f:
    f.write('# kata_awal-kata_akhir detik_awal lama | kalimat\n')
    for j, (w, a, b) in enumerate(W):
        if w.rstrip('"”')[-1] in '.?!' or j == len(W)-1: f.write(f'{i}-{j} {W[i][1]:.1f} {b-W[i][1]:.1f} | '+' '.join(q[0] for q in W[i:j+1])+'\n'); i = j+1
print(f'narasi {C["akhir"]} dtk | {len(W)} kata | {len(W)/W[-1][2]*60:.0f} kata/menit')
