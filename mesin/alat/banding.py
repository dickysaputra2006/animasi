"""Bandingkan kata.json (keluaran qa.py) dengan naskah asli.
Pakai: python banding.py kata.json naskah.txt [detik_akhir_cuplikan]
WER = (salah + hilang + tambahan) / jumlah kata naskah. Angka, huruf besar dan tanda baca diabaikan;
"orang-orang" dihitung dua kata. CER tanpa spasi mengabaikan beda penulisan seperti "di ujung" dan "diujung"."""
import json, re, sys


def norm(t):
    return re.findall(r"[a-z0-9]+", t.lower())


kata = json.load(open(sys.argv[1], encoding="utf8"))
hyp, waktu = [], []
for k in kata:
    for w in norm(k["word"]):
        hyp.append(w)
        waktu.append((k["start"], k["end"], k["probability"]))
ref = norm(open(sys.argv[2], encoding="utf8").read())

n, m = len(ref), len(hyp)
cuplikan = len(sys.argv) > 3
D = [[0] * (m + 1) for _ in range(n + 1)]
for i in range(n + 1):
    D[i][0] = i
for j in range(m + 1):
    D[0][j] = j
for i in range(1, n + 1):
    for j in range(1, m + 1):
        D[i][j] = min(D[i-1][j-1] + (ref[i-1] != hyp[j-1]), D[i-1][j] + 1, D[i][j-1] + 1)
# Cuplikan: naskah boleh berhenti di tengah, jadi ambil awalan naskah yang paling cocok.
i = min(range(n + 1), key=lambda x: D[x][m]) if cuplikan else n
dipakai, j, beda = i, m, []
s = h = t = 0
while i or j:
    if i and j and D[i][j] == D[i-1][j-1] + (ref[i-1] != hyp[j-1]):
        if ref[i-1] != hyp[j-1]:
            s += 1
            beda.append((waktu[j-1][0], f"salah    {ref[i-1]!r} -> {hyp[j-1]!r}  p={waktu[j-1][2]:.2f}"))
        i, j = i - 1, j - 1
    elif i and D[i][j] == D[i-1][j] + 1:
        h += 1
        beda.append((waktu[j-1][1] if j else 0, f"hilang   {ref[i-1]!r}"))
        i -= 1
    else:
        t += 1
        beda.append((waktu[j-1][0], f"tambahan {hyp[j-1]!r}  p={waktu[j-1][2]:.2f}"))
        j -= 1
print(f"kata naskah {dipakai} | kata terdeteksi {m} | salah {s} | hilang {h} | tambahan {t} | WER {100*(s+h+t)/max(1,dipakai):.2f}%")
a, b = "".join(ref[:dipakai]), "".join(hyp)
baris = list(range(len(b) + 1))
for x, ca in enumerate(a, 1):
    lama, baris[0] = baris[0], x
    for y, cb in enumerate(b, 1):
        lama, baris[y] = baris[y], min(lama + (ca != cb), baris[y] + 1, baris[y-1] + 1)
print(f"beda huruf tanpa spasi {baris[-1]} dari {len(a)} | CER {100*baris[-1]/max(1,len(a)):.2f}%")
if m:
    print(f"kata pertama {hyp[0]!r} {waktu[0][0]:.2f}s | kata terakhir {hyp[-1]!r} selesai {waktu[-1][1]:.2f}s")
mundur = sum(b[0] < a[0] for a, b in zip(waktu, waktu[1:]))
print(f"timestamp mundur {mundur} | durasi nol {sum(b <= a for a, b, _ in waktu)} | probabilitas < 0.5: {sum(p < .5 for *_, p in waktu)}")
for w, b in reversed(beda):
    print(f"{w:7.2f}s {b}")
