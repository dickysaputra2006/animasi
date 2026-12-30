# Daftar fungsi mesin

Baca ini, jangan membaca berkas kodenya utuh. Butuh rincian satu fungsi: `grep -n 'def NAMA' -A12 mesin/kode/BERKAS.py`. `sc` = scene, `M` = letak benda `T(x,y,z)@RY(sudut)`, satuan meter, y = tinggi.

**Wajah** `c.face(...)`: `mouth` = senyum, datar, miring, sedih, gugup, gigi, tawa, o, bicara, teriak, kunyah; `mo` bukaan mulut 0-1; `eyes` = biasa, senang, tutup; `open` bukaan mata; `ba` miring alis (minus = usil atau marah, plus = sedih); `by` angkat alis; `gx`, `gy` arah pupil; `keringat` 0-1. Mulut bicara mengikuti suara lewat `ngomong(c, g, kata_awal, kata_akhir)`.

## alat5.py: Alat adegan: Shot, kamera, kios

- `K(i)`
- `E(i)`
- `suara(g)`
- `Shot.__init__(dasar=None, *a, **k)`
- `s.cam(e, q, fov=40, e2=None, q2=None, fov2=None, k=0.0, g=0.0, goyang=1.0, seed=0.0)` Kamera bergerak dari (e, q, fov) ke (e2, q2, fov2) sejalan k 0..1, ditambah goyang halus.
- `s.fokus(p, rentang=2.6, mx=9)`
- `tk(f, *a, res=512, **k)`
- `ptk()`
- `di(c, x, z, yaw=0.0, y=0.0)`
- `ngomong(c, g, i, j)`
- `mix(p, q, k)`
- `key(sc, x, y, z)`
- `ad(i, dt=-0.1, akhir=False)` Adegan mulai dt detik dari awal kata ke-i (akhir=True: dari akhir kata itu). fn(t, g, d): waktu lokal, waktu global, lama adegan.
- `urutan()`
- `luar(s, g, naik=True)` Motor di luar jendela; Bapak menunggu di atasnya sejak awal hari Jumat.
- `benda_meja(s, nama, g=0.0)`
- `kios(hari='jumat', tanpa='', jauh=True)`
- `juru(s, g, lihat=None, k=1.0, ng=None, ketik=0.0, kertas_=None, naik=0.16, henti=0.035, geser=0.0, laju=6.5, **muka)` Juru ketik di meja. ketik 1 = mengetik.
- `tamu(s, g, f=bimo, arg=(), lihat=MA, k=1.0, ng=None, ayun=0.0, build=True, tangan=True, ph=1.0, **muka)`
- `bapak_duduk(s, g, lihat=None, ng=None, build=True, k=1.0, **muka)`
- `bidik(s, nama, k=0.0, g=0.0, z=(1.0, 1.0), geser=(0, 0, 0), geser2=None, fokus=None)` Kamera siap pakai dengan zum pelan z = (awal, akhir).
- `pelanggan(i)`
- `laras_sma()`
- `laras_basah()`
- `seragam(sc, M)`
- `ikon_ikuti(g)`
- `rehab()`
- `proyek()`
- `helm(sc, M)`
- `keranjang(sc, x, z)`
- `bola_kertas(sc, p, s=1.0)`
- `pov(s, g, ketik=0.0, baris=0, naik=0.2, laju=7.0, tangan=None, mesin=(-0.2, -2.24), kertas_=None)` Sudut pandang juru ketik: hanya kedua lengannya yang terlihat. tangan = (kanan, kiri) titik dunia bila tidak mengetik.
- `hapus(s, siapa, i0=0, bag=('kepala', 'rambut', 'badan', 'kaki'))`

## pose5.py: Pose dan aksi

- `campur(a, b, k)`
- `sumbu(p, x, y, z)`
- `arah(c, a=0.0)`
- `mengetik(c, sc, g, aktif=1.0, kertas_=None, naik=0.16, geser=None, laju=6.5, henti=None)` Juru ketik duduk di mejanya. aktif 0 = tangan diam sedikit di atas tombol (henti = tinggi melayang, meter).
- `duduk_tamu(c, sc, ayun=0.0, k=1.0, geser=0.0)`
- `pegang_kertas(c, sc, tx, w=0.3, h=0.41, maju=0.5, tinggi=None, miring=0.55, balik=None, kusut=0.0, getar=0.0, satu=False, x=0.0, gambar=None)` Kertas dipegang di depan dada, sisi bergambar menghadap wajahnya. miring = rebah ke belakang (radian). gambar(sc, M) menggantikan kertas biasa.
- `pakai_tongkat(c, sc, build=True, h=0.74, dx=0.4, dz=0.16)` Tongkat di tangan kanan, ujungnya di lantai.
- `ke_mata(c, sc, k=1.0, dua=False, usap=0.0, s_meja=False)` Tangan ke mata: satu (mengusap) atau dua (menutup wajah). k 0..1.
- `duduk_motor(c, sc, x, z, ry)` Bapak duduk menyamping di jok motor; M motor = T(x,0,z)@RY(ry); ia menghadap sisi +z lokal motor.
- `es_dua(c, sc, g, gA=0, gB=0, mulut=None, k=0.0, maju=0.34, bA=None, bB=None)` Dua es batang: cokelat di tangan KANAN (gA gigitan), stroberi di kiri (gB). mulut = 'A'/'B' yang dibawa ke mulut, k 0..1.
- `hujan5(sc, g, mata, x=(-6, 6), z=(0.4, 7), y=5.5, n=260, kepala=(), pay=(), v=8.0, seed=0)` Hujan luas; tetes berhenti di payung (pay = keluaran payung) dan kepala tokoh, dan tidak digambar di dekat kamera.

## pemain5.py: Tokoh seri Bimo

- `pengetik(**k)`
- `bimo(baju='sekolah', kecil=False, **k)`
- `laras(baju='sabtu', **k)`
- `bapak5(**k)`
- `ibu_rini(**k)`

## tokoh.py: Gerak tokoh (kelas Tokoh, dipakai juga oleh Bulat)

- `Tokoh.__init__(nama='BRAM', skala=1.0, kulit='#f0c08e', baju='#4d8fe0', celana='#39465f', sepatu='#3a3338', rambut='#5a3a26', gaya='pendek', lebar=1.0, tebal=1.0, perut=0.0, lengan='pendek', topi=None, topi_w='#d8483c', rok=False, dada=None, kep)`
- `c.reset()`
- `c.face(**k)`
- `c.napas(t, ph=0.0, amp=1.0)`
- `c.jalan(jarak, k=1.0, ayun=1.0, langkah=0.62)` Kaki menapak tanpa selip: jarak = meter dunia yang sudah ditempuh; k = besar langkah (0 berhenti).
- `c.hadap(p, k=1.0, badan=0.0, maxh=1.1)` Kepala menoleh ke titik dunia p.
- `c.ukur_kaki()`
- `c.duduk_di(tinggi, depan, geser=0.0, berdiri=None)` Duduk di kursi. tinggi = permukaan dudukan di atas s.pos (meter); depan = jarak s.pos (tengah kursi) ke tepi depan dudukan.
- `c.jaga(m, r, h, sela=0.03)` Geser benda (alas di m, jari-jari r, tinggi h, meter) mendatar menjauhi kepala dan badan sampai ada sela.
- `c.raih(kanan=None, kiri=None, maks=1.6, lentur=False)` Tangan menuju titik dunia; lengan dipanjangkan secukupnya (ulur sampai maks) supaya tangan benar-benar sampai.
- `c.serong(m, maks=0.6)` Putar dada ke arah benda m (kepala tetap di arahnya) supaya lengan tidak perlu menyeberangi badan. Panggil sebelum raih.
- `c.pegang_dua(r, h, sela=0.03, y=None, atur=True)` Wadah dipegang dua tangan di depan perut, di bawah dagu. Kembalikan titik alasnya; gambar bendanya di situ. Panggil setelah semua pose diatur.
- `c.pegang_satu(r, h, x=0.6, y=-0.13, z=0.46, sela=0.03, atur=True)` Wadah di atas telapak kanan. x, z = samping dan depan; y = tinggi alas dari bahu (satuan tokoh). Otomatis digeser kalau kena kepala.
- `c.memegang(sc, makan=False)` with tokoh.memegang(sc): mangkuk(...)  -> benda tercatat milik tokoh ini, jadi ikut diperiksa. makan=True untuk benda yang memang masuk mulut.
- `c.frames()`
- `c.titik(bag='mulut')`
- `c.build(sc, lod=1)`

## bulat.py: Pembuat tokoh bulat

- `kepala_bulat(w, h, d, pipi=0.05, nt=64, m=36)` Bola sedikit lebih lebar di pipi; wajah diproyeksikan datar dari depan.
- `selubung(nama, akhir, w, h, d, tebal=0.06, sumbu='y', nt=240, m=30)` Kulit luar kepala (rambut, hijab): akhir = [(sudut keliling, sudut tepi), ...] derajat; tepinya menutup rapat ke kepala.
- `kacamata(sc, hd, s, c, r=None)` Bingkai bundar mengikuti lengkung wajah; kc_miring (radian) = letaknya miring.
- `kacamata_lepas(sc, M, c, r=0.105)` Kacamata yang dilepas; M = titik jembatan, +z arah depan lensa.
- `corak(nama, dasar)`
- `Bulat.__init__(nama='WARGA', kulit='#fff0de', rambut='#3a2b3a', gaya='pendek', kepala=1.0, lebar=1.0, tebal=1.0, jepit=None, kc_miring=0.0, kc_r=0.128, kain=None, tali=None, ransel=None, nomor=None, **k)`
- `c.di_wajah(x, y, maju=0.02)` Titik dunia di permukaan wajah; x, y dalam bagian lebar/tinggi kepala dari pusat (mata x=.17 y=-.045, mulut y=-.235); maju = jarak dari kulit (satuan tokoh).
- `c.reset()`
- `c.build(sc, lod=1)`
- `kamera(sc, m, yaw, u=1.0)`

## dunia5.py: Tempat eps 1

- `kursi_p(sc, x, z, ry=0.0, c='#e86a4f', geser=0.0)` Kursi plastik tamu; menghadap +z lokal.
- `kursi_k(sc, x, z, ry=0.0)` Kursi kayu juru ketik; menghadap +z lokal.
- `meja_kerja(sc)`
- `dunia(hari='jumat', tanpa='', jauh=True)` tanpa: dinding yang dilepas untuk kamera ('kanan', 'depan', 'belakang'), boleh digabung dengan koma.
- `halte(S_, x, z)`
- `bus(sc, x, z=4.35)` Bus kota sejajar jalan, pintunya di sisi trotoar (-z).
- `rumah5(waktu='pagi', tanpa='')` Ruang TV (kiri) menyatu dengan dapur (kanan). Dinding belakang z=-2.7. waktu: pagi, sore, subuh.
- `meja5(sc, x=MJR[0], z=MJR[1])`
- `teras(pagi=True)` Muka rumah: teras di y .54, dua anak tangga turun ke halaman di +z. Teras z -1.2..0, anak tangga z 0..45 dan .45..90.

## benda5.py: Benda eps 1

- `rgb(c, a=255)`
- `segi(w, h, uv=(0, 0, 1, 1))` Lembar tegak di bidang xy, tengah di 0; uv = (u0, v0, u1, v1) bagian gambar (v0 = atas).
- `lembar(w, h, lengkung=0.0, kusut=0.0, seed=0, gulung=0.0)` Kertas di bidang xy menghadap +z. lengkung = tepi atas/bawah maju (meter), kusut = tinggi kerut (meter), gulung = lengkung ke belakang di sisi atas.
- `ekstrusi(pts, d, nama)` Bentuk pipih dari garis tepi (berlawanan jarum jam, bentuk bintang terhadap titik tengah), tebal d di z.
- `tangan_anak(im, x, y, txt, s, c=(70, 72, 84), seed=0, th=2)` Tulisan pensil: huruf garis yang naik turun.
- `tangan_dewasa(im, x, y, txt, s, c=(38, 60, 140), seed=0, th=2)`
- `t_daftar()` Daftar kesalahan tulisan Bimo di kertas buku tulis.
- `t_formulir()`
- `t_surat(baris=99, bapak=True, basah=0.0)` Surat ketik; baris = jumlah baris yang sudah diketik, bapak = bagian tulisan tangan, basah = huruf luntur.
- `t_contoh(baris=99)` Contoh surat orang lain (untuk pelanggan biasa).
- `t_balik()` Belakang surat: hanya bekas tekanan pensil yang samar, tidak terbaca (barisnya disampaikan lewat suara).
- `t_polos(c='#fdfaf0')`
- `kertas(sc, M, tx, w=0.3, h=0.41, lengkung=0.0, kusut=0.0, gulung=0.0, balik=None, seed=0, **q)` Selembar kertas menghadap +z; balik = gambar sisi belakang.
- `kertas_lipat(sc, M, tx, k, w=0.34, h=0.46)` Kertas dibuka lipatan demi lipatan; k 0 (terlipat kecil) .. 3 (terbuka penuh). Tepi kiri bawah tetap di tempat. Kembalikan (lebar, tinggi) yang sudah terbuka.
- `mesin_tik(sc, M, geser=0.0, kertas_=None, naik=0.16, tekan=())` Mesin tik; tombol di sisi +z. geser -1..1 = kereta; kertas_ = gambar kertas; naik = panjang kertas di atas rol; tekan = nomor tombol yang turun. Tinggi .23.
- `uang(sc, M, n=2)` Lembar sepuluh ribu dan dua koin seribu di atas meja (y=0).
- `tisu(sc, M, k=1.0)`
- `pensil(sc, M, c='#ffb52e')` Pensil sepanjang y; ujung di 0.
- `pena(sc, M)`
- `amplop(sc, M, buka=0.0, w=0.34, h=0.22)` Amplop cokelat menghadap +z; buka 0..1 = tutupnya.
- `roti(sc, M, pinggir=True, s=1.0)` Roti tawar iris menghadap +z; tanpa pinggiran bila pinggir=False.
- `pinggiran(sc, M, s=1.0)`
- `roti_bapak(sc, M, s=1.0)` Roti utuh buatan Bapak: penyok di satu sisi, pinggirannya lengkap.
- `piring(sc, M, r=0.17)`
- `nasi_bungkus(sc, M, n=3)` Tiga bungkus nasi berkaret.
- `kantong(sc, M, c='#e4453a', isi=1.0)` Kantong plastik; M = titik gantungan (tangan). Tinggi .46 ke bawah.
- `penanak(sc, M, buka=1.0, rata=1.0, jempol=True, uap_=0)` Penanak nasi, terbuka ke atas; rata 0..1 = nasi rata; jempol = bekas jempol. Permukaan nasi y .20.
- `es_krim(sc, M, rasa='cokelat', gigit=0)` Es batang; M = titik genggam pada stik, +y ke ujung es, +z ke depan. gigit = 0, 1 atau 2 gigitan di ujung atas.
- `bungkus_es(sc, M, rasa='cokelat', robek=0.0)`
- `tongkat(sc, M, h=0.74)` Tongkat jalan; ujung karet di 0, pegangan di y=h mengarah +z.
- `kipas(sc, M, g=0.0, arah=0.0)` Kipas angin duduk; tinggi .62, tiupan ke +z.
- `pengering(sc, M)`
- `tas_tari(sc, M)` Tas tari dengan selendang menyembul; alas di y=0.
- `motor(sc, M, c='#d8443c')` Motor bebek menghadap +x lokal; panjang 1.75, jok di y .62 dekat x=-.25.
- `bingkai_foto(sc, M, w=0.3, h=0.38)`
- `t_foto()` Potret Ibu Rini, dirender dengan mesin yang sama (sekali, lalu disimpan).
- `buat_foto()`

## tempat.py: Tempat lain

- `jemuran(sc, g, M, isi=5, angin=0.1)` Tali jemuran di bidang x lokal, panjang 2.6; baju bergoyang.
- `rumah_roland(S_, M)` Rumah menghadap +z lokal, dinding depan di z=0. Jendela benar-benar berlubang; Ibu berdiri di dalam pada z lokal -.55.
- `MR()`
- `di_jendela(c, maju=0.0)` Taruh Ibu di balik jendela rumah Roland, menghadap keluar.
- `kota_laut(pesta=True)` Jalan lebar menuju laut. pesta=True: panggung ulang tahun kota dan umbul-umbul terpasang.
- `perahu(sc, x, z, c, s=1.6)`
- `panggung_kota(sc)`
- `umbul(sc, g, z0=4.0, n=4)` Bendera segitiga melintang jalan, bergoyang.
- `pesta()` Pesta di halaman terbuka; pelaminan di z=-1.6, langit di atasnya kosong supaya pengantin bisa naik.
- `katering(sc, x, z, ry=0.0)` Meja makanan pesta; permukaan .66.
- `kamar()`
- `daun_jendela(sc, i, k)` Daun jendela kamar ke-i; k 0 terbuka (menempel ke dinding) .. 1 tertutup.

## lokasi.py: Tempat lain dan benda umum

- `tile_tex(name)`
- `tint(c)`
- `pohon(S_, x, z, s=1.0, seed=0)`
- `lampu(S_, x, z)`
- `pot(S_, x, z, s=1.0)`
- `jendela(S_, x, y, z, w, h, ry=0.0, rangka='#ffffff', kaca='#9fd4f2')`
- `ruko(S_, x, z, w, h, c, nama, bg, ry=0.0, seed=0, tenda='tenda', d=3.0)` Rumah toko: M menghadap +z lokal.
- `kelas(tulis='absen')`
- `lepas_bayang(sc)` Dinding dan langit-langit tidak melempar bayangan (cahaya studio).
- `meja(sc, x, z, buku=None, geser=0.0)` Meja kelas: permukaan .55, bagian bawah laci .42 supaya paha muat.
- `kursi(sc, x, z, c='#e8604f')` Kursi kelas menghadap z negatif (papan tulis), sandaran di belakang punggung.
- `warung()`
- `gerobak(sc, x, z, ry=0.0, tutup=0.0)`
- `mangkuk(sc, M, isi=1, s=1.0, n=1)` Mangkuk bakso dengan n butir.
- `bangku(sc, x, z, c='#4d8fe0', t=BANGKU_T)`
- `bangku_panjang(sc, x, z)` Bangku taman menghadap z positif: dudukan .47, tepi depan .26 dari tengah, sandaran di belakang.
- `meja_panjang(sc, x, z, L=4.1, w=0.62)`
- `kursi_bakso()` 40 tempat duduk di 6 meja: (x, z, arah).
- `kota(dinding=True, tanpa=0, z0=2.6, n=15)` Jalan buntu: tembok kosong menghadap +z di z=0, jalan memanjang ke +z. dinding=False untuk kamera dari sisi tembok.
- `sawah(hijau=False)` Sawah terbuka, latar bukit di -z. Tanaman hidup digambar terpisah lewat padi().
- `padi(sc, g=0.0, k=1.0, i0=-2, i1=2, j0=-4, j1=1)` Padi hidup di petak selain (0, 0); k 0..1 = tumbuh. Bergoyang pelan.
- `sumur(sc, x, z, air=1.0, s=1.0, ember=None)` Sumur bata beratap; air 0 kering .. 1 hampir penuh. Jari-jari luar .62*s, bibir .74*s.
- `rumah(malam=False)` Ruang makan. Dinding belakang z=-2.4, kamera dari +z.
- `meja_makan(sc, x=0.0, z=MJ_Z, w=1.7, d=0.7)`
- `kursi_depan(sc, x, z, c='#e8604f')` Kursi menghadap +z, sandaran di belakang punggung.
- `sayur(sc, x, z, y=0.56, n=0)` Mangkuk sayur; n = tinggi tumpukan (lapis).
- `buku_pr(sc, x, z, y=0.56, ry=0.15)`
- `panggung(sc, tulis='PESTA HUJAN')` Panggung di tanah lapang sawah, jalan naik miring di sisi -x.
- `medali(sc, M, s=1.0)` M = tengah kalung; kepingnya menghadap +z.

## cuaca.py: Hujan dan payung

- `awan(sc, p, s=1.0, gelap=0.5, g=0.0, mekar=1.0, muka=None)` Awan gemuk; p = tengah alas awan. gelap 0 putih .. 1 badai; mekar 0..1 = tumbuh dari titik. Lebar kira-kira 1.15*s.
- `percik(sc, p, u, k=1.0, n=3, seed=0)` Mahkota kecil saat tetes pecah; u = umur 0..1.
- `hujan(sc, g, a, b, p, r=0.36, deras=1.0, tokoh=(), payung=(), lantai=0.0, v=5.5, seed=0)` Kolom hujan dari awan p (tengah alas) antara detik a dan b. Tetes pertama berangkat di a, yang terakhir di b, lalu tetap jatuh sampai pecah.
- `genangan(sc, p, r, k=1.0, seed=0)` Genangan di lantai, k 0..1 = melebar.
- `hujan_luas(sc, g, a, b, x=(-6, 6), z=(-6, 3.4), y=6.0, n=420, deras=1.0, tokoh=(), lantai=0.0, v=8.0, miring=0.0, seed=0)` Hujan satu lapangan. Tetes makin rapat dengan deras; berhenti di kepala dan bahu tokoh.
- `tetes(sc, g, c, k=1.0, n=7, seed=0)` Air menetes dari ujung baju, tangan dan rambut tokoh yang basah. Panggil setelah c.build(sc).
- `mendung(s, k)` Langit seluruh adegan menggelap, k 0..1. s = Scene.
- `petir(sc, t, p, h=9.0, seed=0, tebal=0.1)` Kilat t detik sejak menyambar (0..0.45) dari langit ke p; layar ikut terang dua kali.
- `payung(sc, M, r=0.8, buka=1.0, c=('#e84d3d', '#fff6e6'), gagang=1.0)` Payung; M = titik genggaman, +y ke pucuk. buka 0 kuncup .. 1 terbuka. Kembalikan (x, y pinggir, z, r) untuk hujan().
- `pakai_payung(c, sc, buka=1.0, r=0.82, x=0.46, z=0.34, **k)` Tokoh memegang payung di tangan kanan, tudungnya di atas kepala. Panggil setelah pose diatur; build di dalamnya.
