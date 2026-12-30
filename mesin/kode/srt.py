"""SRT dari potongan subtitle yang sama dengan yang tampil di gambar. python srt.py GESER KELUAR.srt"""
import sys
from video import *
def w(t): m = max(0, round(t*1000)); return f'{m//3600000:02d}:{m//60000%60:02d}:{m//1000%60:02d},{m%1000:03d}'
if __name__ == '__main__':
    g = float(sys.argv[1]); fr = frasa(); bt = batas_adegan(urutan()); o = []
    for i, c in enumerate(fr, 1): o.append(f"{i}\n{w(c['a']+g)} --> {w(bt(c)+g)}\n{' '.join(x[0] for x in c['kata'])}\n")
    open(sys.argv[2], 'w', encoding='utf8').write('\n'.join(o)); assert ' '.join(x[0] for c in fr for x in c['kata']).split() == [k[0] for k in KATA]; print(len(o), 'potongan')
