"""Cek kelancaran 30 fps. python cek_fps.py VIDEO.mp4
FAIL: jarak frame bukan 1/30 dtk. Selebihnya daftar detik untuk DILIHAT: frame kembar, gerak cepat (px/frame pada 1080p), sentakan latar."""
import sys, subprocess as S, numpy as np, cv2
from concurrent.futures import ThreadPoolExecutor as P
f=sys.argv[1]; cv2.setNumThreads(1)
t=np.array(sorted(float(x.strip(',')) for x in S.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts_time','-of','csv=p=0',f],text=True).split()))
d=np.diff(t); print('jarak frame', 'PASS' if abs(d-1/30).max()<.001 else 'FAIL', round(d.min()*1e3,2), round(d.max()*1e3,2), 'ms;', len(t), 'frame')
g=np.frombuffer(S.check_output(['ffmpeg','-v','error','-i',f,'-vf','scale=270:480,format=gray','-f','rawvideo','-']),np.uint8).reshape(-1,480,270)
def h(i):
    a,b=g[i],g[i+1]; m=np.abs(b.astype(int)-a).mean()
    if m>20: return m,0,0
    v=cv2.calcOpticalFlowFarneback(a,b,None,.5,3,21,2,5,1.1,0); v=np.hypot(v[...,0],v[...,1])*4
    return m,np.percentile(v,95),np.median(v)
with P(4) as p: m,F,G=map(np.array,zip(*p.map(h,range(len(g)-1))))
ok=m<=20
print('frame kembar', int((m<.02).sum()), [round(i/30,2) for i in np.where(m<.02)[0][:30]])
print('gerak px/frame p50 %.1f p90 %.1f p99 %.1f'%tuple(np.percentile(F[ok],[50,90,99])))
print('tercepat (px, detik)', sorted(((round(float(F[k:k+15].mean()),1),k/30) for k in range(0,len(F)-14,15)),reverse=True)[:15])
j=[(round(float(abs(G[i+1]-2*G[i]+G[i-1])),1),round(i/30,2)) for i in range(1,len(G)-1) if ok[i-1:i+2].all()]
print('sentakan latar', sorted(j,reverse=True)[:12])
