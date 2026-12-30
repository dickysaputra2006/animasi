# Serah terima seri Bimo

Dari Claude untuk Codex, 30 Desember 2026. Pemilik: Dicky. Kamu memegang seri ini **sementara**, sampai Dicky melanjutkannya di Claude Duet. Ukuran keberhasilan: penonton tidak melihat bahwa pembuatnya berganti.

Baca berkas ini sekali sampai habis, lalu buka keenam gambar di `gambar/`. Sumber angka: **[kode]** isi paket ini, **[ukur]** diukur dari video eps 1, **[Dicky]** ucapan Dicky, **[usulan]** belum disetujui, **UNKNOWN** belum diketahui.

## 1. Batas

1. **Kerja hanya di Codex cloud.** Jangan menjalankan, memasang, menguji, atau merender apa pun di PC Dicky. [Dicky: "gaboleh uji di pc, cuma di cloud codex"]
2. **Eps 1 adalah hukum.** Kalau ragu, tiru eps 1. Poster GPT (`gambar/06_poster_bukan_acuan.jpg`) bukan acuan animasi: Bapak di sana tanpa kumis dan bajunya lain.
3. Jangan membuat mesin, gaya, atau alat gambar baru. Jangan mengubah `mesin/`, `contoh/`, `gambar/`. Pekerjaanmu ada di `cerita/NAMA/`.
4. Jangan menebak atau mengarang. Yang tidak diketahui ditulis UNKNOWN dan ditanyakan sekaligus dalam satu pesan.
5. Jangan mengerjakan yang tidak diminta. Sarankan dengan alasan, lalu tunggu.
6. Jangan mengunggah ke YouTube atau TikTok. Itu bagian Dicky.
7. Balas dalam bahasa Indonesia, singkat.

## 2. Seri ini

- Cerita panjang tentang Bimo, 9 tahun, sebagai identitas akun PREMIERA. Konfliknya sesuai anak seusianya. Antar episode sedikit bersambung. [Dicky]
- Dipertimbangkan per season, sekitar 12 episode, tiap season berlatar setahun. [Dicky]
- Eps 1 = "Saya Mau Memecat Ibu Saya". Berikutnya **Eps 2** (pembacaan Claude, sudah disampaikan ke Dicky; belum dijawab tegas).
- Naskahnya dibuat GPT. Dicky membuat WAV-nya.

**Fakta eps 1, jangan bertentangan** (naskah lengkap: `contoh/bimo-eps1/naskah.txt`)
- Ibu, namanya Ibu Rini, meninggal tiga tahun sebelumnya. Fotonya di atas televisi. Sejak itu Laras mengurus Bimo seperti ibu.
- Bapak kecelakaan kerja, lama di rehabilitasi, baru sebulan pulang untuk seterusnya. Memakai tongkat, bisa memasak sambil duduk, sekarang mengurus sarapan.
- Laras kakak Bimo, menari 12 tahun, ikut penerimaan sanggar tari di kota sebelah dengan nomor peserta 217. **Hasilnya belum diketahui.**
- Bimo bisa mengikat tali sepatu sejak kelas dua. Ia mengusili Laras dengan menggigit kedua es krim, lalu lari ke gang sebelah.
- "Mbak" pemilik kios jasa pengetikan di samping kantor pos adalah narator eps 1. Namanya tidak disebut.

**Belum diputuskan, tanyakan sekaligus:**

| Hal | Status |
|---|---|
| Jalu dan Nisa: hanya ada di poster. Muncul di episode berapa, ciri tetapnya apa | UNKNOWN, belum punya model |
| Narator eps 2 dan seterusnya: tetap Mbak pengetik atau lain | UNKNOWN |
| Laras diterima di sanggar atau tidak | UNKNOWN |
| Label di judul dan sampul ("Berkisah Eps N", "Bimo dan Orang Rumah Eps N", atau lain) | UNKNOWN |
| Panjang tiap episode. Eps 1: 6 menit 54 detik | UNKNOWN |

## 3. Gaya gambar

Mainan plastik 3D yang empuk dan cerah. Kepala bulat besar, badan kecil, **tangan bola** tanpa jari dan tanpa telapak, tanpa garis tepi, matahari hangat, bayangan lembut. Bukan 2D, bukan realistis, bukan gambar AI: semuanya dirender dari kode.

| Hal | Nilai |
|---|---|
| Format | 1080x1920, 30 fps, H.264, AAC 48 kHz [kode] |
| Kepala dewasa | .93 x .92 x .88 m, separuh tinggi badan (sekitar 1,85 m) [kode] |
| Badan, lengan | badan .42 lebar, .44 tinggi; lengan dua ruas .235, tebal .125 [kode] |
| Wajah | mata titik lonjong hitam dengan satu kilau, letak rendah; alis tipis; pipi merona selalu ada [kode] |
| Matahari luar ruang | arah (.5, .85, .55), warna (1, .92, .78) x 1,75 [kode] |
| Ruang dalam, sore | warna (1, .86, .64) x 1,72; hujan: (.80, .88, 1) x .80, saturasi 1,12 [kode] |
| Saturasi, vinyet | 1,28 dan .10 [kode] |

**Tokoh** [kode, `mesin/kode/pemain5.py`; lihat `gambar/01_tokoh.jpg`]. Panggil fungsinya, jangan membuat ulang.

| Tokoh | Ciri yang tidak boleh berubah |
|---|---|
| `bimo('sekolah')` | rambut mencuat `#33242c`, skala .74, kemeja putih berkerah merah, celana pendek merah, ransel biru, sepatu putih **bertali merah** |
| `bimo('rumah')` / `('minggu')` | kaus kuning bergaris / kaus biru berbintang |
| `laras('sabtu')` / `('rumah')` / `('minggu')` | cepol, **kacamata bundar biru tua agak miring**; gamis merah muda / kaus ungu dan celemek / kaus putih nomor 217 |
| `bapak5()` | rambut belah, **kumis**, kacamata bundar, kemeja kotak biru-merah, celana cokelat, tongkat |
| `ibu_rini()` | rambut panjang, gamis ungu; hanya foto atau kenangan |
| `pengetik()` | rambut bob cokelat, kacamata cokelat, cardigan hijau |

Kulit keluarga `#ffe8d2`. Baju baru boleh bila ceritanya menuntut; rambut, kacamata, kumis, dan ukuran tubuh tidak. Tokoh baru: buat dengan `Bulat(...)` di `pemain5.py` milik cerita itu, kirim lembar tokohnya ke Dicky, tunggu ya.

**Tempat yang sudah ada:** kios dan jalan depannya `dunia(hari)`, rumah `rumah5(waktu)`, tangga depan `teras()`, halte dan bus.

## 4. Kamera dan irama

[ukur, 178 adegan eps 1]

- Satu adegan satu gagasan: rata-rata **2,33 detik**, kebanyakan 1,3-3,6, paling lama 5,5. Potong langsung, .10 detik sebelum katanya.
- FOV vertikal 27-42 derajat, jarak kamera sekitar 3,1 m, setinggi mata. Kebanyakan bidikan dekat: wajah atau tangan memenuhi separuh gambar.
- Kamera selalu merayap pelan (zum 5-15% selama adegan). Laju di bawah sekitar 25 px per bingkai. **Tanpa motion blur.** [Dicky: 30 fps stabil, gerak halus]
- Bergantian: bidikan luas, wajah, tangan atau benda, reaksi. Benda kecil menceritakan perasaan: pinggiran roti, nasi yang rata, noda kecap.
- Mata bergerak dulu, lalu kepala. Mulut hanya bergerak saat tokoh itu yang bicara. Tokoh menoleh hanya kalau ada alasannya.
- Bagian sedih tenang: gerak sedikit, musik tipis atau berhenti.

**Subtitle:** Inter ExtraBold 82 px putih bertepi gelap, kata aktif kuning rgb(255, 214, 54), di 71,5% tinggi, paling banyak 2 baris. Sudah otomatis. Jangan menaruh wajah di sana. **Tanda air** "premiera" kecil di kiri atas juga otomatis. **Label nama** di atas kepala hampir tidak dipakai; "BIMO" sekali saat diperkenalkan.
**Hook, sampul:** 3 detik cuplikan dengan tulisan besar miring, lalu geser ke awal cerita; sampul satu keanehan, paling banyak 4 kata. Lihat `gambar/04_hook_eps1.jpg` dan `gambar/05_sampul_eps1.jpg`, isinya `contoh/bimo-eps1/paket/`. [Dicky: "Pakai gaya ini"]

## 5. Suara

- **WAV Dicky dipakai apa adanya**: tanpa percepatan, tanpa memotong jeda, tanpa mengubah nada. Eps 1 dulu diolah dan Dicky menilainya "robotic banget", padahal "WAV aslinya bagus". Jangan meniru suara eps 1. Mesin di paket ini sudah tidak mengolahnya.
- Naskah untuk Dicky: teks polos, angka ditulis dengan huruf. Bila panjang, bagi 5 bagian dan ulangi arahan gaya yang sama di tiap bagian. Arahan gaya yang dipakai (Google AI Studio, suara Lumi), ganti bagian ACTING menurut tokohnya:

```text
Read aloud only the text under TRANSCRIPT. Never read these directions.

VOICE: One warm Indonesian storyteller, telling this to a close friend, never like reading a book.
PACE: Natural everyday conversation speed, lively and flowing, about 150 words per minute. Join short sentences smoothly. Keep pauses between sentences brief. Never drawl, never drag the ends of words, never rush or swallow syllables.
ACTING: [tiap tokoh satu kalimat pendek]. Never laugh.
Keep the same voice, pitch, volume and speed from the first line to the last.

TRANSCRIPT:
```
- Musik petikan gubahan sendiri dari kode, di bawah suara narator. Jangan memakai lagu orang.
- Kamu hanya bisa mengukur suara, tidak mendengarnya. "Enak didengar" selalu UNTESTED sampai Dicky menilai.

## 6. Kesalahan yang sudah pernah ditegur

| Kesalahan | Pencegahan |
|---|---|
| Tangan kiri dan kanan bersilang (Eps 2 Berkisah, 78 dari 207 bidikan) | sudah dibetulkan di `raih()`; tetap jalankan `periksa` dan **lihat** gambarnya |
| Telapak gepeng pada tokoh bulat | tangan bola saja |
| Duduk menembus kursi, benda menembus dagu | `duduk_di`, `pegang_*`, `periksa` harus 0 |
| Gerak terasa berat | kamera di bawah 25 px per bingkai |
| Bawah gamis menggembung | pakai gamis yang ada |
| Suara robotic | WAV apa adanya |
| Semua orang menoleh tanpa alasan, semua orang bernama sama | uji logika tiap reaksi |

Kode eps 1 ditulis sebelum perbaikan tangan. Adegan s001, s003, s014, s020, s037, s038, s045, s109, s115, s120, s127, s144, s221, s226, dan s236 masih memuat lengan yang menyeberangi badan: jangan tiru letak tangannya. `periksa` pada eps 1 juga menemukan 25 adegan dengan tangan sedikit menembus kacamata; di episode baru jauhkan tangannya.

## 7. Hemat token

Dicky ingin tokenmu habis hanya untuk naskah dan menerima WAV; sisanya mesin. **Yang masih harus kamu tulis: adegan** (eps 1: 178 fungsi pendek) dan daftar suasana musik. Selebihnya satu perintah.

- Jangan membaca `mesin/kode/` utuh. Pakai `mesin/DAFTAR_FUNGSI.md`.
- Jangan membaca `adegan1-3.py` eps 1 utuh. Cari di `contoh/bimo-eps1/PETA_ADEGAN.md`, lalu buka fungsi itu saja.
- Jangan mencetak `kata.json`. Pakai `audio/kalimat.txt`: satu baris per kalimat dengan nomor kata.
- Tulis adegan per bagian (`adegan1.py`, `adegan2.py`, ...), 30-40 fungsi sekali tulis, lalu periksa bagian itu.
- Render selalu `--latar`. Tunggu dengan satu `sleep` panjang, lalu `status`. Jangan memantau tiap menit.
- Gambar juga memakan token. `lihat` memuat 20 adegan per lembar; ulangi hanya adegan yang diubah.
- Jangan memakai pembuat gambar AI. Dokumentasi resmi menyebut giliran bergambar memakai jatah 3-5 kali lebih banyak.

Dari [halaman harga resmi](https://learn.chatgpt.com/docs/pricing), dibaca 30 Des 2026: pemakaian dihitung dari token, dan tugas cloud "may use more of your allowance than local messages". Apakah lama render di VM ikut memotong jatah: **UNKNOWN**, tidak disebut.

## 8. Tahap 1: buktikan paham gayanya (kerjakan ini saja dulu)

```bash
bash mesin/alat/siapkan.sh
B=".venv/bin/python mesin/alat/bimo.py"
$B gaya          # 10 bingkai eps 1 dirender ulang, dibandingkan dengan video yang disetujui
$B tokoh         # lembar semua tokoh
$B contoh uji    # cerita 22 detik dari WAV asli
$B periksa uji-bimo
$B jadi uji-bimo --latar
sleep 600; $B status uji-bimo; cat cerita/uji-bimo/bukti/jadi.log
```
Buka `hasil-uji/gaya/banding.jpg` dan `hasil-uji/tokoh.jpg`, bandingkan dengan `gambar/`.

Di video uji, WER sekitar 25% itu wajar: hanya 47 kata, dan Whisper menulis angka dengan digit.

Perlu internet: daftar "Package managers", ditambah `huggingface.co` dan `us.aws.cdn.hf.co` untuk pengenal ucapan. Kalau diblokir, `gaya` dan `tokoh` tetap jalan, tetapi episode belum bisa dibuat.

Lalu kirim satu pesan ke Dicky dan **berhenti**:
1. Tabel PASS / FAIL / UNAVAILABLE / UNTESTED: gaya (angka dB), tokoh, video uji, lama render, CPU, RAM.
2. Gambar `banding.jpg` dan MP4 uji. Cara unduh MP4 dari tugas cloud tidak dijelaskan di dokumentasi; coba unduhan berkas, lalu HTTP Preview (`python3 -m http.server`), lalu commit ke branch bila di bawah 100 MiB.
3. Gaya seri ini dengan kata-katamu, paling banyak 10 baris.
4. Semua pertanyaan UNKNOWN sekaligus.

## 9. Membuat episode, sesudah Dicky bilang lanjut

1. **Naskah.** Tulis, kirim, tunggu setuju. Eps 1: 1.088 kata.
2. **WAV.** Dicky mengirimnya. Bagian naskah dipisah baris `---`, jumlahnya sama dengan WAV:
   `$B suara bimo-eps2 naskah.txt wav_1.wav wav_2.wav ...`
3. Isi `SUASANA`, `PUKUL`, dan `efek()` di `cerita/bimo-eps2/kode/musik.py`, minimal untuk 30 detik pertama, lalu `$B contoh30 bimo-eps2`. Kirim MP3-nya. **Tunggu ya dari Dicky sebelum menulis adegan.**
4. **Adegan.** Contoh pola:
```python
@ad(34)                          # mulai sedikit sebelum kata ke-34
def s006(t, g, d):               # t detik adegan, g detik video, d lama adegan
    s = kios(); juru(s, g, MB+V3(0, .1, 0), ng=(34, 37), by=.4); bimo_berdiri(s, g)
    return bidik(s, 'A', t/d, g, (1., 1.06))
```
   Aturan gerak: `mesin/ATURAN_GERAK.md`. Pose berganti bertahap dengan `ss(t, a, b)`.
5. `$B periksa bimo-eps2`, `$B lihat bimo-eps2`, betulkan, ulangi untuk nomor yang diubah saja.
6. Salin `contoh/bimo-eps1/paket/` ke `cerita/bimo-eps2/paket/`, ganti isinya, tambahkan `"loudnorm": false`. Ikon ikuti kecil: isi `"ikuti": [kata awal, kata akhir]` di `cerita.json`, sebelum penutup.
7. `$B jadi bimo-eps2 --latar`. Yang salah: `$B ulang bimo-eps2 7,12 --latar`. Render bisa dilanjutkan sesudah terputus; versi lama tidak ditimpa.

Perkiraan render episode 7 menit: sekitar 1,5 jam dengan 4 CPU, 3 jam dengan 2 CPU, dihitung dari kecepatan video uji (652 bingkai dalam 4,8 menit, 4 CPU).

## 10. Daftar cek sebelum kirim

Isi PASS, FAIL, UNAVAILABLE, atau UNTESTED beserta buktinya. FAIL yang terlihat penonton diperbaiki dulu.

| Uji | Lulus bila |
|---|---|
| Contoh suara | Dicky menjawab ya |
| `periksa` | DUDUK, BENDA, LANTAI 0; lompat, silang, kacamata 0 atau tiap sisanya dilihat dan wajar |
| Gambar | semua lembar `lihat` dibuka: tokoh sama dengan `gambar/01_tokoh.jpg`, tidak ada tembus, wajah tidak tertutup subtitle |
| 30 fps, berkas utuh, puncak suara | PASS di laporan `jadi` |
| Ucapan | WER sekitar 10% wajar; tidak ada kalimat hilang |
| Cerita | tidak bertentangan dengan bagian 2 |
| Teks unggahan | paket PASS, nomor episode benar |
| Musik enak, cerita menyentuh | UNTESTED sampai Dicky menilai |

## 11. Pulang ke Claude Duet

Perbarui `PULANG.md` setiap kali Dicky memutuskan sesuatu atau satu tahap selesai, bukan hanya di akhir. Waktu Dicky bilang mau kembali ke Claude, jalankan `$B pulang` dan serahkan ZIP yang dibuatnya. Susunan folder jangan diubah, supaya bisa langsung dilanjutkan.
