"""Campur suara + gabung klip. python campur.py suara | gabung KELUAR.mp4"""
import sys, os, subprocess, json
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt, resample_poly
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A = f'{R}/audio'; SR = 48000; C_ = json.load(open(f'{R}/cerita.json')); AKHIR = C_['akhir']; OLAH = not C_.get('apa_adanya', True); N = int(AKHIR*SR); os.makedirs('/tmp/w', exist_ok=True); KLIP = os.path.abspath(os.environ.get('KLIP', f'{R}/klip'))
db = lambda x: 10**(x/20); rms = lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9)
def baca(p):
    x, s = sf.read(p, always_2d=True); assert s == SR; x = x.T; x = np.repeat(x, 2, 0) if len(x) == 1 else x; o = np.zeros((2, N)); o[:, :min(N, x.shape[1])] = x[:, :N]; return o
def halus(e, na, nl):   # naik cepat, turun lambat (blok 10 ms)
    o = np.zeros_like(e); v = 0
    for i, x in enumerate(e): v += (x-v)*(na if x > v else nl); o[i] = v
    return o
def campur():
    v, m, f = baca(f'{A}/narasi.wav'), baca(f'{A}/musik.wav'), baca(f'{A}/efek.wav')
    if OLAH: v = sosfiltfilt(butter(2, 85, 'hp', fs=SR, output='sos'), v)
    B = SR//100; nb = N//B; env = np.sqrt((v[0, :nb*B].reshape(nb, B)**2).mean(1)); aktif = env > db(-38)*env.max()/db(-6)
    va = np.repeat(aktif, B); va = np.r_[va, np.zeros(N-len(va), bool)]; v *= db(-18.5-rms(v[0][va]))
    mb = np.sqrt((m.mean(0)[:nb*B].reshape(nb, B)**2).mean(1)); ma = np.repeat(mb > db(-45), B); ma = np.r_[ma, np.zeros(N-len(ma), bool)]; m *= db(C_.get('musik_db', -21.0)-rms(m[:, ma]))
    # ducking musik di bawah suara: 6,5 dB, pulih dalam jeda
    d = halus(np.convolve(aktif, np.ones(9)/9, 'same') > .15, .25, .045); g = np.interp(np.arange(N)/SR, (np.arange(nb)+.5)*.01, db(-6.5*d)); m *= g
    # celah untuk konsonan: kurangi 1,8-4,5 kHz musik ketika narator bicara
    b = sosfiltfilt(butter(2, (1500, 4500), 'bp', fs=SR, output='sos'), m); m -= b*.45*(1-g)/(1-db(-6.5))
    f *= db(-6.0)/max(np.abs(f).max(), 1e-9); f *= np.interp(np.arange(N)/SR, (np.arange(nb)+.5)*.01, db(-3.0*d))
    x = v+m+f
    # pembatas puncak dengan pandangan ke depan
    c = db(-2.0); p = np.abs(x).max(0); w = 96; pk = p[:N//w*w].reshape(-1, w).max(1); need = np.minimum(1, c/np.maximum(pk, 1e-9)); k = 12
    mn = np.array([need[max(0, i-k):i+k+1].min() for i in range(len(need))]); gl = np.convolve(np.pad(mn, k, mode='edge'), np.hanning(2*k+1)/np.hanning(2*k+1).sum(), 'valid'); G = np.interp(np.arange(N), (np.arange(len(gl))+.5)*w, gl); x *= G
    e = int(.35*SR); x[:, -e:] *= np.linspace(1, 0, e)
    sf.write(f'{A}/campuran.wav', x.T, SR, subtype='PCM_24')
    for n_, q in (('suara', v), ('musik', m), ('efek', f)): sf.write(f'/tmp/w/st_{n_}.wav', q.T, SR, subtype='PCM_16')
    print('suara aktif', round(rms(v[0][va]), 1), '| musik saat bicara', round(rms(m[:, va]), 1), '| musik saat jeda', round(rms(m[:, ma & ~va]), 1), '| pembatas maks dB', round(20*np.log10(gl.min()), 1), '| puncak', round(20*np.log10(np.abs(x).max()), 2))
def gabung(o):
    k = sorted(p for p in os.listdir(KLIP) if p.endswith('.mp4') and '.tmp' not in p); n = len(__import__('adegan').urutan()); assert k == [f'a{i:03d}.mp4' for i in range(1, n+1)], ('klip kurang atau lebih', len(k), n)
    open('/tmp/w/daftar.txt', 'w').write(''.join(f"file '{KLIP}/{p}'\n" for p in k))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', '/tmp/w/daftar.txt', '-i', f'{A}/campuran.wav', '-map', '0:v', '-map', '1:a', *(['-af', 'loudnorm=I=-14.5:TP=-1.5:LRA=11,aresample=48000'] if OLAH else []), '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', o], check=True)
if __name__ == '__main__': campur() if sys.argv[1] == 'suara' else gabung(sys.argv[2])
