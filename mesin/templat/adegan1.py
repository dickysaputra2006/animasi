"""Bagian 1. @ad(i) = adegan mulai .10 detik sebelum kata ke-i. t = detik sejak adegan mulai, g = detik global, d = lama adegan.
GANTI contoh ini. Cari bidikan serupa di contoh/bimo-eps1/PETA_ADEGAN.md, lalu buka fungsi itu saja."""
from alat5 import *
@ad(0, -.3)
def s001(t, g, d):
    s = kios(); juru(s, g, MB); tamu(s, g, by=.3); return bidik(s, 'B', t/d, g, (1., 1.10), fokus=MB)
