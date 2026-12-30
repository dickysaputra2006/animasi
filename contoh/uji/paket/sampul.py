"""Sampul A05: Bimo menyodorkan surat pemecatan, juru ketik kaget di belakangnya."""
from adegan import *
def t_pecat():
    if 'pecat5' in Tex.byname: return Tex.byname['pecat5']
    im = Image.new('RGBA', (900, 640), '#fffdf4'); d = ImageDraw.Draw(im); f = ImageFont.truetype(HURUF+'Inter-ExtraBold.otf', 150)
    d.rectangle([24, 24, 876, 616], outline='#c8413b', width=10); d.text((450, 190), 'SURAT', font=f, fill='#2b2b38', anchor='mm'); f = ImageFont.truetype(HURUF+'Inter-ExtraBold.otf', 118); d.text((450, 350), 'PEMECATAN', font=f, fill='#c8413b', anchor='mm')
    for i in range(3): d.rectangle([110, 460+i*46, 790-140*(i == 2), 472+i*46], fill='#b9bcc8')
    return Tex.add(np.asarray(im), 'pecat5')
from PIL import Image, ImageDraw, ImageFont
def sampul(g, rasio):
    s = kios('jumat', 'depan,seberang'); a = ptk().napas(g); a.hadap(V3(.6, 1.0, .9), .9); a.face(mouth='o', mo=.55, by=.9, open=1.2); mengetik(a, s.sc, g, 0, t_surat(0, False), .05, 0, henti=.10)
    c = di(tk(bimo), .0, .55, .34).napas(g, 1); c.face(mouth='datar', ba=-.55, by=-.1); f, e = arah(c); m = c.pos+f*.52+V3(0, .58, 0); c.raih(kanan=m+e*.31, kiri=m-e*.31, maks=2.2); c.build(s.sc)
    with c.memegang(s.sc): s.sc.add(rbox(.64, .455, .014, .005), T(*(m-f*.02))@RX(-.12), '#fffdf4', tex=t_pecat())
    s.sc.sh_cen = V3(0, 1, -.5); return s.cam((1.30, 1.10, 3.75), (.10, .90, .2), 42)
