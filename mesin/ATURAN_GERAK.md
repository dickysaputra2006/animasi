# Aturan duduk dan memegang benda (mesin tokoh kotak)

Urutan di setiap adegan: atur posisi dan pose tokoh, panggil fungsi di bawah, `build(sc)`, lalu gambar bendanya.

## Duduk
- `tokoh.duduk_di(tinggi, depan, geser=0., berdiri=None)`; `s.pos` = tengah kursi. `tinggi` = permukaan dudukan, `depan` = jarak tengah kursi ke tepi depan.
- Ukuran siap pakai: kursi kelas `KURSI_T, KURSI_D` (.25, .20); bangku `BANGKU_T, BANGKU_D` (.215, .19); `bangku_panjang` (.47, .18). Kursi baru: pakai ukuran kursinya sendiri, dan gambar di antara `sc.own = 'kursi'` dan `sc.own = 'latar'`.
- `tokoh.kduduk`: 1 duduk, 0 berdiri di depan kursi, di antaranya sedang bangun atau duduk.
- Jangan mengatur `p.duduk` (tinggi pinggul) dengan angka tebakan. Itulah sebab kaki lurus menembus kursi.
- Melompat ke kursi: naikkan `pos[1]` dulu, isi `kduduk` 0 ke 1 saat masih di udara, dan set `tokoh.melompat = True` selama melayang.

## Memegang benda
- Wadah dua tangan: `m = tokoh.pegang_dua(r, h)`; satu tangan: `m = tokoh.pegang_satu(r, h)`. r = jari-jari, h = tinggi termasuk isinya. Gambar benda tepat di `m`. Mangkuk: `MANGKUK_R, MANGKUK_H`.
- Benda yang berpindah atau di atas meja: `m = tokoh.jaga(m, r, h, sela=.03)` menggesernya menjauh dari kepala dan badan, lalu `tokoh.raih(kanan=..., kiri=..., maks=1.6)` membawa tangan ke sana dengan memanjangkan lengan.
- Menunjuk, atau benda yang ikut tangan: `raih(..., lentur=True)` dan pakai titik yang dikembalikan.
- Selalu gambar di dalam `with tokoh.memegang(sc):`, supaya bendanya ikut diperiksa. `makan=True` hanya untuk sendok atau makanan yang memang masuk mulut.
- Borgol otomatis berada di depan perut (`tokoh.borgol`).

## Batas yang diperiksa
| Tanda | Batas |
|---|---|
| kaki atau badan masuk kursi | .02 m |
| pantat melayang di atas dudukan | .03 m |
| paha saat duduk | miring minimal 45 derajat dari tegak |
| benda masuk kepala atau badan | .02 m |
| tangan tidak sampai ke titiknya | .04 m |
| dua tokoh saling masuk (ANTAR) | .06 m |

Perintah (4 bagian sekaligus, kira-kira setengah menit): `for k in 0 1 2 3; do python periksa.py $k 4 > periksa$k.log & done; wait`
DUDUK dan BENDA harus 0; kode keluar 1 kalau tidak. Memeriksa versi kode lain: `KODE=/folder/kode python periksa.py 0 4`.
Pemeriksaan ini memakai kotak pembungkus, jadi tetap lihat bingkai dari dekat.
