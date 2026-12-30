"""python cek_loncatan.py FOLDER_KLIP : loncatan gerak per klip: rasio beda antar bingkai terhadap median tetangga"""
import sys,subprocess as S,numpy as np,json
from concurrent.futures import ThreadPoolExecutor as P
D=sys.argv[1]; NN=len(__import__('glob').glob(D+'/a???.mp4'))
def f(n):
    g=np.frombuffer(S.check_output(['ffmpeg','-v','error','-threads','1','-i',f'{D}/a{n:03d}.mp4','-vf','scale=135:240,format=gray','-f','rawvideo','-']),np.uint8).reshape(-1,240,135).astype(int)
    m=np.abs(np.diff(g,axis=0)).mean((1,2)); r=[]
    for i in range(len(m)):
        nb=np.r_[m[max(0,i-3):i],m[i+1:i+4]]
        q=m[i]/(np.median(nb)+.6)
        r.append((round(q,1),round(m[i],1),i))
    return n,max(r),len(m)
with P(4) as p: R=list(p.map(f,range(1,NN+1)))
for n,(q,m,i),l in sorted(R,key=lambda x:-x[1][0])[:28]: print(n,'rasio',q,'beda',m,'bingkai',i,'dari',l)
