"""Lembar tokoh dari kode: depan, serong, kaget, senang. python lembar_tokoh.py KELUAR.jpg"""
import sys
from alat5 import *
from mesin import render, finish
from PIL import Image, ImageDraw, ImageFont
L = [('Bimo sekolah', bimo, ()), ('Bimo rumah', bimo, ('rumah',)), ('Bimo Minggu', bimo, ('minggu',)), ('Laras Sabtu', laras, ()), ('Laras rumah', laras, ('rumah',)), ('Laras Minggu', laras, ('minggu',)), ('Bapak', bapak5, ()), ('Ibu Rini', ibu_rini, ()), ('Mbak pengetik', pengetik, ())]
B = [('datar', dict(mouth='senyum'), 0.), ('serong', dict(mouth='datar'), .75), ('samping', dict(mouth='datar'), PI/2), ('kaget', dict(mouth='o', mo=.5, by=.9, open=1.2), .2), ('sedih', dict(mouth='sedih', ba=.6), -.2), ('senang', dict(mouth='tawa', mo=.6, eyes='senang'), .2)]
S_ = Set(); S_.flo(0, 0, 0, 30, 30, 'ubinkantor', .4); S_.box(0, 3, -3, 30, 6, .2, '#e9dcc4', .02, cast=False); w, h = 230, 400; im = Image.new('RGB', (w*len(L), h*(1+len(B)-3)+30), '#ffffff'); d = ImageDraw.Draw(im); F_ = ImageFont.truetype(HURUF+'Inter-Bold.otf', 20)
def foto(f, a, yaw, muka, dekat):
    s = Shot(); s.sc.static_from(S_.sc); c = di(tk(f, *a), 0, 0, yaw); c.face(**muka); c.build(s.sc); m = c.titik('mata')
    if dekat: s.cam((0, m[1]+.05, 3.2), (0, m[1]-.08, 0), 26)
    else: s.cam((0, 1.15, 6.2), (0, 1.02, 0), 23)
    g, _ = render(s.sc, s.eye, s.tgt, s.fov, w*2, h*2, 0., 0.); return Image.fromarray(finish(g, s.sc)).resize((w, h), Image.LANCZOS)
for i, (n, f, a) in enumerate(L):
    d.text((i*w+w/2, 15), n, font=F_, fill='#222222', anchor='mm'); im.paste(foto(f, a, 0., B[0][1], False), (i*w, 30))
    for j, (_, mk, yw) in enumerate((B[1], B[3], B[5])): im.paste(foto(f, a, yw, mk, True), (i*w, 30+h*(j+1)))
im.save(sys.argv[1], quality=90); print('Buka hasil-uji/tokoh.jpg')

