"""Daftar pemain."""
from tokoh import *
import random

def ayin(**k): return Tokoh('AYIN', id='ayin', **{**dict(skala=.78, kepala=1.10, kulit='#f3c39a', baju='#ff5fa2', celana='#3f6fd6', rok=True, sepatu='#ffd21f', rambut='#7d452a', gaya='bob', bulu=True, dada=('awan', '#ffffff', '#bfe6ff'), es=1.14, browc='#5f3420'), **k})
def bapak(**k): return Tokoh('BAPAK', id='bapak', **{**dict(skala=1.0, lebar=1.10, tebal=1.10, perut=.05, kulit='#d9a273', baju='#7a4fc0', celana='#5a4a3c', sepatu='#6b3f24', rambut='#6a4632', gaya='belah', dada=('motif', '#ffd36b', '#f29b38'), kumis='#6a4632', bth=.040), **k})
def wali(**k): return Tokoh('PAK WALI', id='wali', **{**dict(skala=1.0, lebar=1.42, tebal=1.5, perut=.14, kulit='#e8b384', baju='#f3ead6', celana='#e4d8bd', sepatu='#4a342a', rambut='#6b6570', gaya='tepi', topi='peci', lengan='panjang', dasi='#d43d3a', selempang=('#1f8a5b',), kumis='#6b6570', kepala=1.08, es=.95), **k})
def bakso(**k): return Tokoh('TUKANG BAKSO', id='bakso', **{**dict(skala=.98, lebar=1.2, tebal=1.2, perut=.05, kulit='#d99b6a', baju='#e8573c', celana='#3a4a63', sepatu='#5a4a3a', rambut='#5a3d2c', gaya='cepak', topi='topi', topi_w='#ffffff', celemek=('#fff6e6', 'BAKSO'), handuk='#8fd0ea', kumis='#2f2320', bth=.036), **k})
def polisi(nama='POLISI', **k): return Tokoh(nama, id='polisi', **{**dict(skala=1.08, lebar=1.16, tinggi=1.10, kulit='#d9a273', baju='#c9a26b', celana='#5b4030', sepatu='#1f1a1a', rambut='#2a1f1c', gaya='cepak', topi='polisi', lengan='pendek', dada=('polisi',), sabuk='#2a201c', lencana=nama, bth=.044, kumis=None), **k})

def ibu(**k): return Tokoh('IBU', id='ibu', **{**dict(skala=.98, kulit='#efbd92', baju='#2fa889', celana='#6b4a86', rok=True, sepatu='#a8453a', rambut='#6a3b25', gaya='sanggul', bulu=True, celemek=('#fff3d6', None), browc='#56301f', lengan='pendek'), **k})
def guru(**k): return Tokoh('BU GURU', id='guru', **{**dict(skala=1.0, kulit='#e8b384', baju='#8a62cf', celana='#4a3b7a', rok=True, sepatu='#3a3338', hijab='#f2b84b', bulu=True, kacamata='#3a2a2a', lengan='panjang', browc='#4a2f22'), **k})
def petani(**k): return Tokoh('PETANI', id='petani', **{**dict(skala=1.0, kulit='#c98d5c', baju='#4d8fe0', celana='#5a4a3c', sepatu='#6b4f38', rambut='#6b6570', gaya='cepak', topi='caping', kumis='#6b6570', handuk='#fff6e6'), **k})
KULIT = ['#f3c79b', '#e8b384', '#d99f6e', '#c78c5c', '#b57a4e', '#f0bd8c']
BAJU = ['#4d8fe0', '#e8604f', '#46b17b', '#f29b38', '#9a6bd6', '#36b0c4', '#e87aa4', '#6f7fd8', '#f2f0ea', '#b3cf4e', '#d9546e', '#4f5d75']
CEL = ['#39465f', '#5a4a3c', '#3d5a6e', '#6a6472', '#7a6248', '#2f3f58', '#8a7f6a']
RAM = ['#6a4632', '#7a4f36', '#5f4236', '#8a5a38', '#744c38', '#8f868e']
def warga(i, anak=False, **k):
    r = random.Random(i*7+3); cewek = r.random() < .5; o = dict(kulit=r.choice(KULIT), baju=r.choice(BAJU), celana=r.choice(CEL), rambut=r.choice(RAM[:5] if anak else RAM), sepatu=r.choice(['#3a3338', '#7a5a3a', '#e9e6df', '#a8453a']))
    if cewek:
        if r.random() < .45: o.update(hijab=['#8fc7c0', '#f0c27a', '#b9a3e3', '#f2a0a0', '#9cc3ee', '#e9e2d2', '#7fb98a'][(i*5+i//3) % 7])
        else: o.update(gaya=r.choice(['bob', 'panjang', 'kuncir', 'sanggul'] if not anak else ['bob', 'kuncir', 'panjang', 'kuncir']))
        o.update(rok=r.random() < .6, bulu=True)
    else:
        o.update(gaya=r.choice(['pendek', 'belah', 'jambul', 'cepak', 'pendek'] if anak or r.random() < .8 else ['botak', 'tepi']))
        if not anak and r.random() < .35: o.update(kumis=o['rambut'])
        if not anak and r.random() < .45: o.update(topi=r.choice(['topi', 'caping', 'kupluk', 'peci', 'helm']), topi_w=r.choice(BAJU))
    if r.random() < .5: o.update(dada=r.choice([('garis', '#ffffff', 2), ('logo', r.choice('AKMRS'), '#ffffff', '#1c1a22'), ('nomor', str(r.randint(1, 99)), '#ffffff'), ('garis', '#1c1a22', 1)]))
    if anak: o.update(baju='#fbfaf5', celana='#c8413b', celana_pendek=not o.get('rok'), dada=('logo', 'SD', '#c8413b', '#ffffff') if i % 2 else None, dasi=None, sepatu='#2b2b33', lengan='pendek', skala=.74+r.uniform(-.02, .03), kepala=1.10, topi=None, kumis=None)
    else: o.update(skala=r.uniform(.92, 1.05), lebar=r.choice([.9, 1., 1., 1.12, 1.3]), tinggi=r.uniform(.94, 1.1)); o['tebal'] = o['lebar']; o['perut'] = .08 if o['lebar'] > 1.2 else 0
    o.update(k); return Tokoh('WARGA', id=o.pop('id', ('anak' if anak else 'warga')+str(i)), **o)

# ================================================================ cerita Roland
def roland(anak=True, **k):
    d = dict(kulit='#f0bf92', baju='#ff8a1f', celana='#2f4d8f', sepatu='#ffffff', rambut='#5b3523', gaya='jambul', dada=('logo', 'R', '#fff6e6', '#d8561c'), es=1.10, browc='#4a2a1b')
    d.update(dict(skala=.79, kepala=1.10, celana_pendek=True) if anak else dict(skala=1.0, kepala=1.0, tinggi=1.05, lebar=.95)); return Tokoh('ROLAND', id='roland', **{**d, **k})
def pria(**k): return Tokoh('PENGANTIN PRIA', id='pria', **{**dict(skala=1.03, tinggi=1.06, kulit='#dda678', baju='#fbf6ea', celana='#fbf6ea', sepatu='#7a4a2c', rambut='#3d2a22', gaya='belah', topi='peci', lengan='panjang', dasi='#d9a520', bth=.038), **k})
def wanita(**k): return Tokoh('PENGANTIN WANITA', id='wanita', **{**dict(skala=.98, kulit='#f0c196', baju='#fffaf0', celana='#fffaf0', rok=True, sepatu='#e9c46a', rambut='#3d2a22', gaya='sanggul', bulu=True, lengan='panjang', browc='#4a2f22'), **k})
def mahkota(sc, c):
    """Hiasan kepala pengantin wanita; panggil sesudah c.build(sc)."""
    hd = c.frames()[4]; o = sc.own, sc.prt; sc.own, sc.prt = c.id, 'hiasan'; h, d = c.hh, c.hd
    for i in range(7): a = (i-3)*.30; sc.add(ball(12), hd@T(.36*math.sin(a), h*.50+.10*math.cos(a)+.02, d*.30)@S(.052 if i % 2 else .068), '#ffd24a' if i % 2 else '#ff7fa8', cast=False, spec=.4)
    for sd in (-1, 1): [sc.add(ball(10), hd@T(sd*(c.hw/2+.05), .10-.085*j, .10)@S(.034), '#ffffff', cast=False) for j in range(4)]
    sc.own, sc.prt = o
def staf(i=0, **k): return Tokoh('STAF', id=f'staf{i}', **{**dict(skala=1.0, kulit=KULIT[i % 6], baju='#c9b48a', celana='#6a5b45', sepatu='#3a3338', rambut=RAM[i % 5], gaya=['belah', 'cepak'][i % 2], lengan='pendek', lencana='STAF', kacamata='#3a2a2a' if i % 2 else None), **k})
def buket(sc, M):
    sc.add(cyl(.035, .16, 10, .05), M@T(0, .08, 0), '#5fae52')
    for i in range(7): a = i*2.4; r = .0 if i == 0 else .075; sc.add(ball(10), M@T(r*math.cos(a), .20-.02*(i > 0), r*math.sin(a))@S(.058), ['#ffffff', '#ff7fa8', '#ffd24a'][i % 3], cast=False)
def pengeras(sc, M, c='#e8362e'):
    """Pengeras suara; M = titik genggam, +z ke arah corong."""
    A = lambda m, L, q, **k: sc.add(m, M@L, q, **k); A(rbox(.055, .15, .06, .02), T(0, .0, 0), '#3a3f4a'); A(cyl(.055, .14, 18), T(0, .13, -.04)@RX(PI2), '#ffffff'); A(lathe([(.055, 0), (.075, .10), (.165, .30), (.185, .31), (.150, .29), (.05, .06)], 26), T(0, .13, .02)@RX(PI2), c, spec=.4); A(cyl(.045, .02, 16), T(0, .13, -.12)@RX(PI2), '#2b2b33')
PI2 = math.pi/2
def pegang_pengeras(c, sc, k=1., nyala=0.):
    """Pengeras suara di tangan kanan, di depan mulut (k=1) atau turun di samping (k=0). Panggil sesudah pose, sebelum build; mengembalikan fungsi gambar."""
    f = np.array([math.sin(c.yaw), 0, math.cos(c.yaw)]); e = np.array([f[2], 0, -f[0]]); u = c.skala; mul = c.titik('mulut'); naik = mul+f*.20*u+e*.02*u-np.array([0, .13*u, 0]); bahu = c.frames()[2][:3, 3]+np.array([0, .30*u, 0]); turun = bahu+e*.50*u+f*.20*u-np.array([0, .40*u, 0]); m = turun*(1-k)+naik*k+(e*.18+f*.16)*u*4*k*(1-k)*.5
    c.raih(kanan=m, maks=1.7); M = np.eye(4); M[:3, 0] = e; M[:3, 1] = (0, 1, 0); M[:3, 2] = f; M[:3, 3] = m; M = M@RX(.9*(1-k)-.08*k)@S(u)
    def gambar():
        with c.memegang(sc): pengeras(sc, M)
        if nyala > 0:
            for i in range(3): q = (nyala*2.2+i/3) % 1.; P_ = M@T(0, .13, .42+.75*q)@RX(PI2); o = sc.own; sc.own = 'latar'; sc.add(torus(.16+.26*q, .014*(1-q)+.004, 28, 6), P_, '#ffffff', cast=False, emit=True); sc.own = o
    return gambar
