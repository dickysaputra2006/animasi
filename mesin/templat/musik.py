"""Musik dan efek satu episode. Alat musik dan efek ada di musik_alat.py (gubahan sendiri, disintesis dari kode).
Isi SUASANA: [kata awal, suasana]. Suasana berlaku sampai baris berikutnya. Nomor kata: audio/kalimat.txt.
  ringan   petikan te-ne-net pelan, penasaran      cerah    te-ne-net penuh dengan siulan
  lari     cerah yang lebih cepat                  haru     bantalan lembut dan melodi jarang
  tegang   akor minor tipis                        sepi     tanpa musik (sebelum kalimat penting)
PUKUL: kata yang diberi satu pukulan nada (lelucon atau kejutan). Musik sebelumnya diberi 'sepi' dulu.
Efek bebas: F(suara, detik, keras .03-.12, kiri-kanan -1..1), misalnya F(pop_(), K(12), .08). Pilihan: ting klik debuk desir pop_ boing kertas lembar_ ketik langkah kunyah_ endus angin_ hujan_luar jangkrik kayu."""
import json, os
from musik_alat import *
import musik_alat as MZ
SUASANA = [[0, 'ringan']]
PUKUL = []
def efek():
    pass

def main(t0, t1, s, n):
    if t1-t0 < .4 or s == 'sepi': return
    if s == 'ringan': bagian(t0, t1, ['C', 'F', 'Dm', 'G'], MB if n % 2 else MC, .78, perk=1, bas='dua' if n % 2 else 'jingkat')
    if s == 'cerah': bagian(t0, t1, ['C', 'F', 'G', 'C'], MA, .92, perk=2, mel=SIUL)
    if s == 'lari': bagian(t0, t1, ['C', 'F', 'G'], MA, 1.0, perk=3, S=S*.84)
    if s == 'tegang': bagian(t0, t1, ['Am', 'E', 'Dm', 'E'], MC, .62, perk=0, bas='panjang', S=S*1.12)
    if s == 'haru':
        bant(t0, t1, ['Am', 'F', 'C', 'G'], 1.05); q = t0+.4; i = 0
        while q < t1-4.5: lagu(q, (T2, T1)[i % 2], .68, .11); q += 8.5; i += 1
if __name__ == '__main__':
    B = sorted(SUASANA)+[[None, None]]
    for n, ((i, s), (j, _)) in enumerate(zip(B, B[1:])): main(max(.02, K(i)-.08) if i else .02, K(j)-.15 if j is not None else AKHIR-1.2, s, n)
    for i in PUKUL: jeb(K(i), (48, 60, 64, 67, 72), .85)
    efek(); MZ.simpan()
