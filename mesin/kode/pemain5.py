"""Pemain A05 'Saya Mau Memecat Ibu Saya' (style 2)."""
from bulat import *
KEL = '#ffe8d2'                      # kulit sekeluarga
def pengetik(**k): return Bulat('PENGETIK', id='pengetik', **{**dict(kulit='#fff0de', rambut='#4a2f2a', gaya='bob', baju='#2f6b4a', celana='#5b4636', sepatu='#3a2f2c', lengan='panjang', dada=('cardigan', '#fff3dc'), kacamata='#7a4a22', bulu=True, tinggi=1.06), **k})
def bimo(baju='sekolah', kecil=False, **k):
    d = dict(sekolah=dict(baju='#fbfaf5', celana='#c8413b', dada=('kerah', '#c8413b'), ransel=('#3f78c9', '#2c5796')), rumah=dict(baju='#ffc23d', celana='#3b6ea8', dada=('garis', '#fff3d6', 2)), minggu=dict(baju='#58b7e8', celana='#3d4a66', dada=('bintang', '#ffe066')))[baju]
    d.update(skala=.74 if not kecil else .60, kepala=1.05, kulit=KEL, rambut='#33242c', gaya='mencuat', celana_pendek=True, sepatu='#f7f4ee', tali='#e0322f'); return Bulat('BIMO', id='bimo', **{**d, **k})
def laras(baju='sabtu', **k):
    d = dict(sabtu=dict(baju='#e9a0a8', celana='#e9a0a8', rok=True, lengan='panjang'), rumah=dict(baju='#9a86d6', celana='#5a5f86', celemek=('#fff3d6', None)), minggu=dict(baju='#ffffff', celana='#2b2b38', nomor='217'), lama=dict(baju='#e3b23c', celana='#5a5f86'))[baju]
    d.update(kulit=KEL, rambut='#33242c', gaya='cepol', sepatu='#8d6b5a', kacamata='#2f3b66', kc_miring=-.13, bulu=True, tinggi=1.12, skala=.97); k['baju'] = k.pop('warna', d['baju']); return Bulat('LARAS', id='laras', **{**d, **k})
def bapak5(**k): return Bulat('BAPAK', id='bapak', **{**dict(kulit=KEL, rambut='#4a3f45', gaya='belah', baju='#c9d8e6', kain=('kotak', '#3d6ea5', '#b5483c'), dada=('kerah', None), celana='#4b4238', sepatu='#2f2926', kumis='#4a3f45', kacamata='#3a2a2a', kc_r=.108, tinggi=1.10, skala=1.03, lebar=1.08, tebal=1.08), **k})
def ibu_rini(**k): return Bulat('IBU RINI', id='rini', **{**dict(kulit=KEL, rambut='#33242c', gaya='panjang', baju='#c98bd0', celana='#c98bd0', rok=True, bulu=True, lengan='panjang'), **k})
