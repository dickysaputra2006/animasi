"""Mesin render 3D (CPU, numba) versi 3 untuk cerita Pidro.
Mesh bersudut bulat dengan normal halus, tekstur + mipmap, bayangan lembut, SSAO, langit prosedural,
sprite lembut (uap, debu), bloom, tone map. Raster 2x2 subsampel, shading adaptif (tepi dihitung per permukaan)."""
import math, os
import numpy as np
from numba import njit

def _cari_huruf():
    """Folder font Inter: variabel FONT_INTER, lalu mesin/font di folder paket ini, lalu font sistem."""
    d = os.path.dirname(os.path.abspath(__file__)); L = [os.environ.get('FONT_INTER', '')]
    while d != os.path.dirname(d): L += [d+'/font', d+'/mesin/font']; d = os.path.dirname(d)
    for q in L+['/usr/share/fonts/opentype/inter']:
        if q and os.path.exists(q+'/Inter-ExtraBold.otf'): return q+'/'
    raise SystemExit('Font Inter tidak ditemukan (mesin/font)')
HURUF = _cari_huruf()

F_CAST, F_NOFOG, F_EMIT, F_NOAO = 1, 2, 4, 8


# ---------------------------------------------------------------- matriks
def T(x, y, z):
    m = np.eye(4); m[0, 3] = x; m[1, 3] = y; m[2, 3] = z; return m
def RX(a):
    c, s = math.cos(a), math.sin(a); m = np.eye(4); m[1, 1] = c; m[1, 2] = -s; m[2, 1] = s; m[2, 2] = c; return m
def RY(a):
    c, s = math.cos(a), math.sin(a); m = np.eye(4); m[0, 0] = c; m[0, 2] = s; m[2, 0] = -s; m[2, 2] = c; return m
def RZ(a):
    c, s = math.cos(a), math.sin(a); m = np.eye(4); m[0, 0] = c; m[0, 1] = -s; m[1, 0] = s; m[1, 1] = c; return m
def S(x, y=None, z=None):
    m = np.eye(4); m[0, 0] = x; m[1, 1] = x if y is None else y; m[2, 2] = x if z is None else z; return m
def H(h):
    h = h.lstrip('#'); return np.array([int(h[i:i+2], 16)/255 for i in (0, 2, 4)])


# ---------------------------------------------------------------- pustaka mesh
class Lib:
    P, N, UV, FR, V0, V1, T0, T1, F = [], [], [], [], [], [], [], [], []
    nv = nt = 0; cache = {}; pack = None; ext = []

    @classmethod
    def add(cls, P, N, UV, F, front):
        cls.P.append(P); cls.N.append(N); cls.UV.append(UV); cls.F.append(F+cls.nv); cls.FR.append(front)
        cls.ext.append((P.min(0), P.max(0)))
        cls.V0.append(cls.nv); cls.nv += len(P); cls.V1.append(cls.nv)
        cls.T0.append(cls.nt); cls.nt += len(F); cls.T1.append(cls.nt); cls.pack = None
        return len(cls.V0)-1

    @classmethod
    def arrays(cls):
        if cls.pack is None:
            cls.pack = (np.concatenate(cls.P).astype(np.float32), np.concatenate(cls.N).astype(np.float32),
                        np.concatenate(cls.UV).astype(np.float32), np.concatenate(cls.F).astype(np.int32),
                        np.concatenate(cls.FR).astype(np.uint8), np.array(cls.V0, np.int32), np.array(cls.V1, np.int32),
                        np.array(cls.T0, np.int32), np.array(cls.T1, np.int32))
        return cls.pack


def rbox(w, h, d, b=.04, k=1, taper=1.0, taperz=None):
    """Kotak bersudut bulat. taper = skala lebar sisi atas."""
    key = ('b', round(w, 3), round(h, 3), round(d, 3), round(b, 3), k, round(taper, 2), taperz and round(taperz, 2))
    if key in Lib.cache: return Lib.cache[key]
    hs = np.array([w, h, d])/2; b = min(b, hs.min()*.98)
    Ps, Ns, Fs = [], [], []; nv = 0
    for ax in range(3):
        for sg in (-1, 1):
            u, v = (ax+1) % 3, (ax+2) % 3
            def lines(H_):
                r = [-H_ + b*(1-math.cos(q*math.pi/4/k)/math.cos(0)) if False else -H_ + b*(1-math.tan((k-q)*math.pi/4/k)) for q in range(k+1)]
                return np.array(r + [-x for x in r[::-1]])
            lu, lv = lines(hs[u]), lines(hs[v])
            G = np.zeros((len(lu), len(lv), 3)); G[..., ax] = sg*hs[ax]; G[..., u] = lu[:, None]; G[..., v] = lv[None, :]
            c = np.clip(G, -(hs-b), hs-b); n = G-c; n /= np.linalg.norm(n, axis=-1, keepdims=True)
            P = c+n*b; Ps.append(P.reshape(-1, 3)); Ns.append(n.reshape(-1, 3))
            a, bb = len(lu), len(lv); I = np.arange(a*bb).reshape(a, bb)+nv; nv += a*bb
            q = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4)
            if sg < 0: q = q[:, ::-1]
            Fs += [q[:, [0, 1, 2]], q[:, [0, 2, 3]]]
    P, N, F = np.concatenate(Ps), np.concatenate(Ns), np.concatenate(Fs)
    UV = np.stack([P[:, 0]/w+.5, .5-P[:, 1]/h], 1)
    if taper != 1 or taperz:
        tz = taper if taperz is None else taperz
        q = P[:, 1]/h+.5; fx = 1+(taper-1)*q; fz = 1+(tz-1)*q
        N = N/np.stack([fx, np.ones_like(fx), fz], 1)
        N[:, 1] -= (N[:, 0]*P[:, 0]*(taper-1) + N[:, 2]*P[:, 2]*(tz-1))/h
        N /= np.linalg.norm(N, axis=1, keepdims=True); P = P*np.stack([fx, np.ones_like(fx), fz], 1)
    fr = (N[F].mean(1)[:, 2] > .35)
    Lib.cache[key] = Lib.add(P, N, UV, F, fr); return Lib.cache[key]


def lathe(prof, seg=20, key=None):
    """Benda putar dari profil [(r,y),...] bawah ke atas (sisi luar). Sudut tajam (>40 derajat) dipisah normalnya."""
    key = ('l', tuple((round(a, 3), round(b, 3)) for a, b in prof), seg)
    if key in Lib.cache: return Lib.cache[key]
    p = np.array(prof, float); d = np.diff(p, axis=0); sn = np.stack([d[:, 1], -d[:, 0]], 1); sn /= np.linalg.norm(sn, axis=1, keepdims=True)+1e-9
    th = np.linspace(0, 2*np.pi, seg+1); Ps, Ns, Fs = [], [], []; nv = 0
    for i in range(len(d)):
        n0, n1 = sn[i].copy(), sn[i].copy()
        if i > 0 and sn[i-1] @ sn[i] > .7: n0 = sn[i-1]+sn[i]; n0 /= np.linalg.norm(n0)
        if i+1 < len(d) and sn[i+1] @ sn[i] > .7: n1 = sn[i+1]+sn[i]; n1 /= np.linalg.norm(n1)
        for (r, y), n in ((p[i], n0), (p[i+1], n1)):
            Ps.append(np.stack([r*np.sin(th), np.full_like(th, y), r*np.cos(th)], 1)); Ns.append(np.stack([n[0]*np.sin(th), np.full_like(th, n[1]), n[0]*np.cos(th)], 1))
        a = np.arange(seg)+nv; b = a+seg+1; nv += 2*(seg+1)
        Fs += [np.stack([a, a+1, b+1], 1), np.stack([a, b+1, b], 1)]
    P, N, F = np.concatenate(Ps), np.concatenate(Ns), np.concatenate(Fs)
    A = P[F]; F = F[np.linalg.norm(np.cross(A[:, 1]-A[:, 0], A[:, 2]-A[:, 0]), axis=1) > 1e-9]
    r = p[:, 0].max(); y0, y1 = p[:, 1].min(), p[:, 1].max()
    UV = np.stack([P[:, 0]/(2*r)+.5, .5-P[:, 2]/(2*r)], 1)
    Lib.cache[key] = Lib.add(P, N, UV, F, N[F].mean(1)[:, 1] > .6); return Lib.cache[key]


def ball(seg=16):
    a = np.linspace(-np.pi/2, np.pi/2, max(5, seg//2+1)); return lathe([(max(0, math.cos(x)), math.sin(x)) for x in a], seg)
def cyl(r, h, seg=18, r2=None, b=0.0):
    r2 = r if r2 is None else r2
    if b: return lathe([(0, -h/2), (r-b, -h/2), (r-b*.3, -h/2+b*.3), (r, -h/2+b), (r2, h/2-b), (r2-b*.3, h/2-b*.3), (r2-b, h/2), (0, h/2)], seg)
    return lathe([(0, -h/2), (r, -h/2), (r2, h/2), (0, h/2)], seg)
def torus(R, r, seg=20, ns=8):
    a = np.linspace(-np.pi, np.pi, ns+1); return lathe([(R+r*math.cos(x), r*math.sin(x)) for x in a], seg)
def plane(w, d, n=1):
    """Bidang datar menghadap +y."""
    key = ('p', round(w, 3), round(d, 3))
    if key not in Lib.cache:
        P = np.array([[-w/2, 0, d/2], [w/2, 0, d/2], [w/2, 0, -d/2], [-w/2, 0, -d/2]]); N = np.tile([0, 1., 0], (4, 1))
        Lib.cache[key] = Lib.add(P, N, np.array([[0, 1], [1, 1], [1, 0], [0, 0.]]), np.array([[0, 1, 2], [0, 2, 3]]), np.ones(2, bool))
    return Lib.cache[key]
def card(w, h):
    """Bidang tegak menghadap +z (dua sisi terlihat)."""
    key = ('c', round(w, 3), round(h, 3))
    if key not in Lib.cache:
        P = np.array([[-w/2, -h/2, 0], [w/2, -h/2, 0], [w/2, h/2, 0], [-w/2, h/2, 0]]); N = np.tile([0, 0, 1.], (4, 1))
        Lib.cache[key] = Lib.add(P, N, np.array([[0, 1], [1, 1], [1, 0], [0, 0.]]), np.array([[0, 1, 2], [0, 2, 3]]), np.ones(2, bool))
    return Lib.cache[key]


# ---------------------------------------------------------------- tekstur
class Tex:
    """Penyimpanan tekstur uint8 (warna premultiplied, gamma 2). Wajah memakai slot melingkar supaya memori tetap."""
    CAP = 48_000_000; buf = None; meta = np.zeros((4096, 4), np.int64); n = 0; off = 0; byname = {}; rings = {}

    @classmethod
    def _enc(cls, a):
        a = np.asarray(a, np.float32)
        if a.max() > 1.01: a = a/255
        if a.shape[2] == 3: a = np.concatenate([a, np.ones_like(a[..., :1])], 2)
        a = a.copy(); a[..., :3] = a[..., :3]**2.2*a[..., 3:]; return a

    @classmethod
    def _write(cls, o, a):
        L = 0; cur = a
        while True:
            h, w = cur.shape[:2]; q = cur.copy(); q[..., :3] = np.sqrt(q[..., :3])
            cls.buf[o:o+h*w] = (q.reshape(-1, 4)*255+.5).astype(np.uint8); o += h*w; L += 1
            if min(h, w) < 4: return o, L
            hh, ww = h//2, w//2; cur = cur[:hh*2, :ww*2].reshape(hh, 2, ww, 2, 4).mean((1, 3))

    @classmethod
    def add(cls, img, name=None):
        if cls.buf is None: cls.buf = np.zeros((cls.CAP, 4), np.uint8)
        if name is not None and name in cls.byname: return cls.byname[name]
        a = cls._enc(img); h, w = a.shape[:2]; o0 = cls.off; cls.off, L = cls._write(o0, a)
        assert cls.off < cls.CAP; cls.meta[cls.n] = (o0, w, h, L); cls.n += 1
        if name is not None: cls.byname[name] = cls.n-1
        return cls.n-1

    @classmethod
    def ring(cls, key, res, fn, slots):
        """Tekstur sementara (wajah): dipakai ulang bila kunci sama, slot tertua ditimpa."""
        r = cls.rings.setdefault(res, dict(map={}, ids=[], order=[]))
        if key in r['map']:
            r['order'].remove(key); r['order'].append(key); return r['map'][key]
        img = fn()
        if len(r['ids']) < slots: k = cls.add(img); r['ids'].append(k)
        else:
            old = r['order'].pop(0); k = r['map'].pop(old); cls._write(int(cls.meta[k, 0]), cls._enc(img))
        r['map'][key] = k; r['order'].append(key); return k

    @classmethod
    def arrays(cls):
        if cls.n == 0: cls.add(np.ones((4, 4, 4), np.float32))
        return cls.buf, cls.meta[:cls.n]


# ---------------------------------------------------------------- scene
class Scene:
    def __init__(s):
        s.mesh, s.M, s.col, s.tex, s.tmode, s.tscale, s.flag, s.spec, s.owner, s.part = [], [], [], [], [], [], [], [], [], []
        s.sprites = []; s.points = []
        s.own = 'latar'; s.prt = ''; s.labels = []
        s.sun_dir = np.array([.5, .85, .55]); s.sun_col = np.array([1., .92, .78])*1.75
        s.sky_amb = np.array([.46, .54, .68]); s.gnd_amb = np.array([.36, .31, .27])
        s.fog = np.array([.80, .89, .98]); s.fog_den = .006
        s.sky = (H('#3f93ea'), H('#bfe2fb'), .62, 0.0)   # atas, bawah, awan, bintang
        s.sh_cen = np.array([0, 1., 0]); s.sh_ext = 9.0
        s.exposure = 1.0; s.dof = None; s.ao = 1.0; s.vig = .10; s.sat = 1.28

    def add(s, mesh, M, col, tex=-1, tmode=1, tscale=1.0, cast=True, spec=.10, emit=False, extra=0):
        """tmode 1 = tekstur di sisi depan (proyeksi datar), 2 = tekstur dunia berulang."""
        s.mesh.append(mesh); s.M.append(M); s.col.append(H(col) if isinstance(col, str) else col); s.tex.append(tex)
        s.tmode.append(tmode if tex >= 0 else 0); s.tscale.append(tscale); s.spec.append(spec)
        s.flag.append((F_CAST if cast else 0) | (F_EMIT if emit else 0) | extra); s.owner.append(s.own); s.part.append(s.prt)

    def static_from(s, o):
        for k in ('mesh', 'M', 'col', 'tex', 'tmode', 'tscale', 'flag', 'spec', 'owner', 'part', 'sprites', 'points'):
            getattr(s, k).extend(getattr(o, k))
        for k in ('sun_dir', 'sun_col', 'sky_amb', 'gnd_amb', 'fog', 'fog_den', 'sky', 'sh_cen', 'sh_ext', 'exposure', 'ao', 'vig', 'sat'):
            v = getattr(o, k); setattr(s, k, v.copy() if isinstance(v, np.ndarray) else v)

    def sprite(s, p, r, col, a, soft=1.0):
        s.sprites.append((*p, r, *(H(col) if isinstance(col, str) else col), a, soft))
    def point(s, p, col, r):
        s.points.append((*p, *(np.asarray(col, float)), r))


# ---------------------------------------------------------------- inti numba
@njit(cache=True, fastmath=True)
def _xform(inst_mesh, IM, P, N, F, V0, V1, T0, T1, FR):
    nt = 0; nv = 0
    for i in range(len(inst_mesh)):
        m = inst_mesh[i]; nt += T1[m]-T0[m]; nv += V1[m]-V0[m]
    WP = np.empty((nv, 3), np.float32); WN = np.empty((nv, 3), np.float32); LV = np.empty(nv, np.int32)
    TI = np.empty((nt, 3), np.int32); TO = np.empty(nt, np.int32); TF = np.empty(nt, np.uint8)
    a = 0; b = 0
    for i in range(len(inst_mesh)):
        m = inst_mesh[i]; M = IM[i]
        # invers-transpos lewat kofaktor
        c00 = M[1, 1]*M[2, 2]-M[1, 2]*M[2, 1]; c01 = M[1, 2]*M[2, 0]-M[1, 0]*M[2, 2]; c02 = M[1, 0]*M[2, 1]-M[1, 1]*M[2, 0]
        c10 = M[0, 2]*M[2, 1]-M[0, 1]*M[2, 2]; c11 = M[0, 0]*M[2, 2]-M[0, 2]*M[2, 0]; c12 = M[0, 1]*M[2, 0]-M[0, 0]*M[2, 1]
        c20 = M[0, 1]*M[1, 2]-M[0, 2]*M[1, 1]; c21 = M[0, 2]*M[1, 0]-M[0, 0]*M[1, 2]; c22 = M[0, 0]*M[1, 1]-M[0, 1]*M[1, 0]
        o = a-V0[m]
        for v in range(V0[m], V1[m]):
            x, y, z = P[v, 0], P[v, 1], P[v, 2]; u, w, q = N[v, 0], N[v, 1], N[v, 2]
            WP[a, 0] = M[0, 0]*x+M[0, 1]*y+M[0, 2]*z+M[0, 3]; WP[a, 1] = M[1, 0]*x+M[1, 1]*y+M[1, 2]*z+M[1, 3]; WP[a, 2] = M[2, 0]*x+M[2, 1]*y+M[2, 2]*z+M[2, 3]
            n0 = c00*u+c01*w+c02*q; n1 = c10*u+c11*w+c12*q; n2 = c20*u+c21*w+c22*q
            l = 1/math.sqrt(n0*n0+n1*n1+n2*n2+1e-20); WN[a, 0] = n0*l; WN[a, 1] = n1*l; WN[a, 2] = n2*l
            LV[a] = v; a += 1
        for t in range(T0[m], T1[m]):
            TI[b, 0] = F[t, 0]+o; TI[b, 1] = F[t, 1]+o; TI[b, 2] = F[t, 2]+o; TO[b] = i; TF[b] = FR[t]; b += 1
    return WP, WN, LV, TI, TO, TF


@njit(cache=True, fastmath=True)
def _raster(CV, TI, f, asp, near, W, Hh, depth, idb, ba, bb):
    cx = np.empty(4); cy = np.empty(4); cz = np.empty(4); b1 = np.empty(4); b2 = np.empty(4)
    for t in range(TI.shape[0]):
        i0, i1, i2 = TI[t, 0], TI[t, 1], TI[t, 2]
        z0, z1, z2 = -CV[i0, 2], -CV[i1, 2], -CV[i2, 2]
        if z0 < near and z1 < near and z2 < near: continue
        n = 0
        idx = (i0, i1, i2)
        for q in range(3):
            p = idx[q]; r = idx[(q+1) % 3]; zp = -CV[p, 2]; zr = -CV[r, 2]
            p1 = 1.0 if q == 1 else 0.0; p2 = 1.0 if q == 2 else 0.0
            r1 = 1.0 if q == 0 else 0.0; r2 = 1.0 if q == 1 else 0.0
            if zp >= near:
                cx[n] = CV[p, 0]; cy[n] = CV[p, 1]; cz[n] = zp; b1[n] = p1; b2[n] = p2; n += 1
            if (zp >= near) != (zr >= near):
                k = (near-zp)/(zr-zp)
                cx[n] = CV[p, 0]+(CV[r, 0]-CV[p, 0])*k; cy[n] = CV[p, 1]+(CV[r, 1]-CV[p, 1])*k; cz[n] = near
                b1[n] = p1+(r1-p1)*k; b2[n] = p2+(r2-p2)*k; n += 1
        for q in range(n):
            iz = 1/cz[q]; cx[q] = (cx[q]*f/asp*iz+1)*.5*W; cy[q] = (1-cy[q]*f*iz)*.5*Hh; cz[q] = iz
        for k in range(1, n-1):
            ax, ay, bx, by, dx, dy = cx[0], cy[0], cx[k], cy[k], cx[k+1], cy[k+1]
            x0 = max(int(min(ax, min(bx, dx))-.5), 0); x1 = min(int(max(ax, max(bx, dx))+.5), W-1)
            y0 = max(int(min(ay, min(by, dy))-.5), 0); y1 = min(int(max(ay, max(by, dy))+.5), Hh-1)
            if x0 > x1 or y0 > y1: continue
            ar = (bx-ax)*(dy-ay)-(dx-ax)*(by-ay)
            if abs(ar) < 1e-9: continue
            ia = 1/ar
            # e0 = ((dx-bx)*(py-by)-(dy-by)*(px-bx))*ia ; linear di px
            s0 = -(dy-by)*ia; s1 = -(ay-dy)*ia
            iz0, iz1, iz2 = cz[0], cz[k], cz[k+1]
            for y in range(y0, y1+1):
                py = y+.5
                e0b = ((dx-bx)*(py-by)+(dy-by)*bx)*ia; e1b = ((ax-dx)*(py-dy)+(ay-dy)*dx)*ia
                # rentang x yang valid: e0>=0, e1>=0, e0+e1<=1
                lo = x0+.5; hi = x1+.5; ok = True
                for (sl, c) in ((s0, e0b), (s1, e1b), (-(s0+s1), 1-e0b-e1b)):
                    if sl > 1e-12: lo = max(lo, -c/sl-1e-7)
                    elif sl < -1e-12: hi = min(hi, -c/sl+1e-7)
                    elif c < 0: ok = False
                if not ok or lo > hi: continue
                xa = max(x0, int(math.ceil(lo-.5))); xb = min(x1, int(math.floor(hi-.5)))
                for x in range(xa, xb+1):
                    px = x+.5; e0 = s0*px+e0b; e1 = s1*px+e1b; e2 = 1-e0-e1
                    iz = e0*iz0+e1*iz1+e2*iz2
                    if iz > depth[y, x]:
                        depth[y, x] = iz; idb[y, x] = t; w = 1/iz
                        a0 = e0*iz0*w; a1 = e1*iz1*w; a2 = e2*iz2*w
                        ba[y, x] = a0*b1[0]+a1*b1[k]+a2*b1[k+1]; bb[y, x] = a0*b2[0]+a1*b2[k]+a2*b2[k+1]


@njit(cache=True, fastmath=True)
def _shadow(LP, TI, TO, flag, Sz, sm):
    for t in range(TI.shape[0]):
        if not flag[TO[t]] & 1: continue
        a, b, d = TI[t, 0], TI[t, 1], TI[t, 2]
        ax, ay, bx, by, dx, dy = LP[a, 0], LP[a, 1], LP[b, 0], LP[b, 1], LP[d, 0], LP[d, 1]
        x0 = max(int(min(ax, min(bx, dx))-.5), 0); x1 = min(int(max(ax, max(bx, dx))+.5), Sz-1)
        y0 = max(int(min(ay, min(by, dy))-.5), 0); y1 = min(int(max(ay, max(by, dy))+.5), Sz-1)
        if x0 > x1 or y0 > y1: continue
        ar = (bx-ax)*(dy-ay)-(dx-ax)*(by-ay)
        if abs(ar) < 1e-9: continue
        ia = 1/ar; z0, z1, z2 = LP[a, 2], LP[b, 2], LP[d, 2]; s0 = -(dy-by)*ia; s1 = -(ay-dy)*ia
        for y in range(y0, y1+1):
            py = y+.5; e0b = ((dx-bx)*(py-by)+(dy-by)*bx)*ia; e1b = ((ax-dx)*(py-dy)+(ay-dy)*dx)*ia; lo = x0+.5; hi = x1+.5; ok = True
            for (sl, c) in ((s0, e0b), (s1, e1b), (-(s0+s1), 1-e0b-e1b)):      # rentang x yang benar-benar di dalam segitiga
                if sl > 1e-12: lo = max(lo, -c/sl-1e-7)
                elif sl < -1e-12: hi = min(hi, -c/sl+1e-7)
                elif c < 0: ok = False
            if not ok or lo > hi: continue
            for x in range(max(x0, int(math.ceil(lo-.5))), min(x1, int(math.floor(hi-.5)))+1):
                e0 = s0*(x+.5)+e0b; e1 = s1*(x+.5)+e1b; z = e0*z0+e1*z1+(1-e0-e1)*z2
                if z < sm[y, x]: sm[y, x] = z


@njit(cache=True, fastmath=True)
def _tex(TD, meta, k, u, v, lod, rep, out):
    o, w, h, L = meta[k, 0], meta[k, 1], meta[k, 2], meta[k, 3]
    l = int(min(max(lod+.15, 0), L-1))
    for _ in range(l): o += w*h; w = w//2; h = h//2
    if rep: u = u-math.floor(u); v = v-math.floor(v)
    x = u*w-.5; y = v*h-.5; x0 = int(math.floor(x)); y0 = int(math.floor(y)); fx = x-x0; fy = y-y0
    for c in range(4): out[c] = 0
    for j in range(2):
        for i in range(2):
            xx = x0+i; yy = y0+j
            if rep: xx %= w; yy %= h
            else: xx = min(max(xx, 0), w-1); yy = min(max(yy, 0), h-1)
            q = (fx if i else 1-fx)*(fy if j else 1-fy); p = o+yy*w+xx
            for c in range(3): e = TD[p, c]*.00392156862745098; out[c] += q*e*e
            out[3] += q*TD[p, 3]*.00392156862745098


@njit(cache=True, fastmath=True)
def _ao(z, nrm, W, Hh, fpx, rad, out):
    """SSAO setengah resolusi. z = jarak kamera (0 = langit), nrm = normal ruang kamera."""
    N = 14
    for y in range(Hh):
        for x in range(W):
            d = z[y, x]
            if d <= 0: out[y, x] = 1; continue
            n0, n1, n2 = nrm[y, x, 0], nrm[y, x, 1], nrm[y, x, 2]
            px = (x+.5-W/2)*d/fpx; py = -(y+.5-Hh/2)*d/fpx
            R = min(rad*fpx/d, 70.0); ph = ((x & 3)*4+(y & 3))*.3927+((x ^ y) & 1)*1.7; oc = 0.0
            for k in range(N):
                r = R*(k+.6)/N; a = ph+k*2.39996
                sx = int(x+r*math.cos(a)); sy = int(y+r*math.sin(a))
                if sx < 0 or sy < 0 or sx >= W or sy >= Hh: continue
                e = z[sy, sx]
                if e <= 0: continue
                vx = (sx+.5-W/2)*e/fpx-px; vy = -(sy+.5-Hh/2)*e/fpx-py; vz = d-e
                l2 = vx*vx+vy*vy+vz*vz; f = 1-l2/(rad*rad)
                if f <= 0: continue
                c = (n0*vx+n1*vy+n2*vz)/math.sqrt(l2+1e-8)-.12
                if c > 0: oc += c*f
            out[y, x] = max(0.0, 1-oc*2.4/N)


@njit(cache=True, fastmath=True)
def _aoblur(z, a, W, Hh, out):
    for y in range(Hh):
        for x in range(W):
            d = z[y, x]; s = 0.0; w = 0.0
            for j in range(-2, 2):
                for i in range(-2, 2):
                    yy = min(max(y+j, 0), Hh-1); xx = min(max(x+i, 0), W-1)
                    if abs(z[yy, xx]-d) < .04*d+.02: s += a[yy, xx]; w += 1
            out[y, x] = s/w if w else a[y, x]


@njit(cache=True, fastmath=True)
def _h2(x, y):
    h = math.sin(x*127.1+y*311.7)*43758.5453; return h-math.floor(h)
@njit(cache=True, fastmath=True)
def _vn(x, y):
    ix, iy = math.floor(x), math.floor(y); fx, fy = x-ix, y-iy; fx = fx*fx*(3-2*fx); fy = fy*fy*(3-2*fy)
    return (_h2(ix, iy)*(1-fx)+_h2(ix+1, iy)*fx)*(1-fy)+(_h2(ix, iy+1)*(1-fx)+_h2(ix+1, iy+1)*fx)*fy


@njit(cache=True, fastmath=True)
def _shade(W, Hh, depth, idb, ba, bb, WP, WN, LV, UV, TI, TO, TF, col, tex, tmode, tscale, flag, spec, TD, meta,
           eye, fpx, sun, sunc, samb, gamb, pts, fog, fden, sm, sR, sU, sF, sC, sE, ao, z2, img, aok):
    tc = np.zeros(4); Sz = sm.shape[0]; hw, hh = ao.shape[1], ao.shape[0]
    for y in range(Hh):
        for x in range(W):
            done0 = -2; done1 = -2; done2 = -2; ns = 0
            r = 0.0; g = 0.0; b = 0.0; cov = 0.0
            for q in range(4):
                yy = 2*y+(q >> 1); xx = 2*x+(q & 1); t = idb[yy, xx]
                if t < 0 or t == done0 or t == done1 or t == done2: continue
                if ns == 0: done0 = t
                elif ns == 1: done1 = t
                else: done2 = t
                ns += 1; c = 0; b1 = 0.0; b2 = 0.0; dz = 0.0
                for q2 in range(q, 4):
                    y3 = 2*y+(q2 >> 1); x3 = 2*x+(q2 & 1)
                    if idb[y3, x3] == t: c += 1; b1 += ba[y3, x3]; b2 += bb[y3, x3]; dz += 1/depth[y3, x3]
                b1 /= c; b2 /= c; dz /= c; b0 = 1-b1-b2
                i0, i1, i2 = TI[t, 0], TI[t, 1], TI[t, 2]; o = TO[t]
                px = b0*WP[i0, 0]+b1*WP[i1, 0]+b2*WP[i2, 0]; py = b0*WP[i0, 1]+b1*WP[i1, 1]+b2*WP[i2, 1]; pz = b0*WP[i0, 2]+b1*WP[i1, 2]+b2*WP[i2, 2]
                n0 = b0*WN[i0, 0]+b1*WN[i1, 0]+b2*WN[i2, 0]; n1 = b0*WN[i0, 1]+b1*WN[i1, 1]+b2*WN[i2, 1]; n2 = b0*WN[i0, 2]+b1*WN[i1, 2]+b2*WN[i2, 2]
                l = 1/math.sqrt(n0*n0+n1*n1+n2*n2+1e-12); n0 *= l; n1 *= l; n2 *= l
                vx, vy, vz = eye[0]-px, eye[1]-py, eye[2]-pz; ds = math.sqrt(vx*vx+vy*vy+vz*vz)+1e-6; vx /= ds; vy /= ds; vz /= ds
                ndv = n0*vx+n1*vy+n2*vz
                cr, cg, cb = col[o, 0], col[o, 1], col[o, 2]; tm = tmode[o]
                if tm == 1 and TF[t]:
                    v0, v1, v2 = LV[i0], LV[i1], LV[i2]
                    u = b0*UV[v0, 0]+b1*UV[v1, 0]+b2*UV[v2, 0]; v = b0*UV[v0, 1]+b1*UV[v1, 1]+b2*UV[v2, 1]
                    e1x, e1y, e1z = WP[i1, 0]-WP[i0, 0], WP[i1, 1]-WP[i0, 1], WP[i1, 2]-WP[i0, 2]; e2x, e2y, e2z = WP[i2, 0]-WP[i0, 0], WP[i2, 1]-WP[i0, 1], WP[i2, 2]-WP[i0, 2]
                    c0 = e1y*e2z-e1z*e2y; c1 = e1z*e2x-e1x*e2z; c2 = e1x*e2y-e1y*e2x; arw = math.sqrt(c0*c0+c1*c1+c2*c2)+1e-12
                    aru = abs((UV[v1, 0]-UV[v0, 0])*(UV[v2, 1]-UV[v0, 1])-(UV[v2, 0]-UV[v0, 0])*(UV[v1, 1]-UV[v0, 1]))
                    tpm = math.sqrt(aru*meta[tex[o], 1]*meta[tex[o], 2]/arw)
                    _tex(TD, meta, tex[o], u, v, math.log2(max(1e-6, tpm*ds/fpx/max(.45, abs(ndv)))), False, tc)
                    cr = cr*(1-tc[3])+tc[0]; cg = cg*(1-tc[3])+tc[1]; cb = cb*(1-tc[3])+tc[2]
                elif tm == 2:
                    a0, a1, a2 = abs(n0), abs(n1), abs(n2); s = tscale[o]
                    if a1 >= a0 and a1 >= a2: u, v = px, pz
                    elif a0 >= a2: u, v = pz, -py
                    else: u, v = px, -py
                    _tex(TD, meta, tex[o], u*s, v*s, math.log2(max(1e-6, s*meta[tex[o], 1]*ds/fpx/max(.2, abs(ndv)))), True, tc)
                    cr = cr*(1-tc[3])+tc[0]; cg = cg*(1-tc[3])+tc[1]; cb = cb*(1-tc[3])+tc[2]
                if flag[o] & 4:
                    lr, lg, lb = cr, cg, cb
                else:
                    if ndv < 0 : n0 = -n0; n1 = -n1; n2 = -n2; ndv = -ndv
                    # AO bilateral
                    A = 1.0
                    if not flag[o] & 8:
                        ax = (x-.5)*.5; ay = (y-.5)*.5; ix = int(math.floor(ax)); iy = int(math.floor(ay)); s_ = 0.0; w_ = 1e-4
                        for j in range(2):
                            for i in range(2):
                                xx2 = min(max(ix+i, 0), hw-1); yy2 = min(max(iy+j, 0), hh-1)
                                k = 1/(.002+abs(z2[yy2, xx2]-dz)); s_ += ao[yy2, xx2]*k; w_ += k
                        A = 1-(1-(s_+1e-4)/w_)*aok
                    hy = n1*.5+.5
                    lr = (samb[0]*hy+gamb[0]*(1-hy))*A; lg = (samb[1]*hy+gamb[1]*(1-hy))*A; lb = (samb[2]*hy+gamb[2]*(1-hy))*A
                    nl = n0*sun[0]+n1*sun[1]+n2*sun[2]; sh = 0.0; sp = 0.0
                    if nl > 0:
                        qx = px+n0*.03-sC[0]; qy = py+n1*.03-sC[1]; qz = pz+n2*.03-sC[2]
                        su = ((qx*sR[0]+qy*sR[1]+qz*sR[2])/sE+1)*.5*Sz-.5; sv = (1-(qx*sU[0]+qy*sU[1]+qz*sU[2])/sE)*.5*Sz-.5; sd = qx*sF[0]+qy*sF[1]+qz*sF[2]-.012
                        iu = int(math.floor(su)); iv = int(math.floor(sv)); fu = su-iu; fv = sv-iv
                        if iu < 3 or iv < 3 or iu > Sz-5 or iv > Sz-5: sh = 1.0
                        else:
                            for j in range(-2, 4):
                                wj = 1-fv if j == -2 else (fv if j == 3 else 1.0); rr = 0.0
                                for i in range(-2, 4):
                                    if sd <= sm[iv+j, iu+i]: rr += 1-fu if i == -2 else (fu if i == 3 else 1.0)
                                sh += wj*rr
                            sh /= 25
                        k = nl*sh*(.35+.65*A); lr += sunc[0]*k; lg += sunc[1]*k; lb += sunc[2]*k
                        if spec[o] > 0 and sh > 0:
                            hx, hy2, hz = sun[0]+vx, sun[1]+vy, sun[2]+vz; l = 1/math.sqrt(hx*hx+hy2*hy2+hz*hz+1e-9)
                            nh = max(0.0, (n0*hx+n1*hy2+n2*hz)*l); sp = spec[o]*nh**40*sh*3
                    for k_ in range(pts.shape[0]):
                        dx, dy, dz_ = pts[k_, 0]-px, pts[k_, 1]-py, pts[k_, 2]-pz; dd = math.sqrt(dx*dx+dy*dy+dz_*dz_)+1e-6
                        at = 1-dd/pts[k_, 6]
                        if at > 0:
                            nd = max(0.0, (n0*dx+n1*dy+n2*dz_)/dd*.8+.2)*at*at*(.4+.6*A); lr += pts[k_, 3]*nd; lg += pts[k_, 4]*nd; lb += pts[k_, 5]*nd
                    lr *= cr; lg *= cg; lb *= cb
                    fr = (1-min(1.0, ndv))**3*.22*A; lr += sp*sunc[0]*.4+fr*samb[0]; lg += sp*sunc[1]*.4+fr*samb[1]; lb += sp*sunc[2]*.4+fr*samb[2]
                    # pantulan warna halus supaya sisi gelap tidak mati
                if fden > 0 and not flag[o] & 2:
                    k = math.exp(-ds*fden); lr = lr*k+fog[0]*(1-k); lg = lg*k+fog[1]*(1-k); lb = lb*k+fog[2]*(1-k)
                w = c*.25; r += lr*w; g += lg*w; b += lb*w; cov += w
            if cov > 0:
                k = 1-cov
                img[y, x, 0] = img[y, x, 0]*k+r; img[y, x, 1] = img[y, x, 1]*k+g; img[y, x, 2] = img[y, x, 2]*k+b


@njit(cache=True, fastmath=True)
def _sky(img, idb, W, Hh, R, U, Fw, fpx, top, bot, cl, star, tm):
    for y in range(Hh):
        for x in range(W):
            if idb[2*y, 2*x] >= 0 and idb[2*y+1, 2*x+1] >= 0 and idb[2*y, 2*x+1] >= 0 and idb[2*y+1, 2*x] >= 0: continue
            a = (x+.5-W/2)/fpx; b = -(y+.5-Hh/2)/fpx
            d0 = Fw[0]+R[0]*a+U[0]*b; d1 = Fw[1]+R[1]*a+U[1]*b; d2 = Fw[2]+R[2]*a+U[2]*b; l = 1/math.sqrt(d0*d0+d1*d1+d2*d2); d0 *= l; d1 *= l; d2 *= l
            h = min(1.0, max(0.0, d1*1.6)); h = h**.7
            r = bot[0]*(1-h)+top[0]*h; g = bot[1]*(1-h)+top[1]*h; bl = bot[2]*(1-h)+top[2]*h
            if d1 > .02 and cl > 0:
                u = d0/(d1+.25)*2.2+tm*.02; v = d2/(d1+.25)*2.2
                n = .5*_vn(u*1.1, v*1.1)+.25*_vn(u*2.3+7, v*2.3)+.13*_vn(u*4.9, v*4.9+3)+.07*_vn(u*9.7, v*9.7)
                k = min(1.0, max(0.0, (n-(1-cl)*.98)*5.5)); k = k*k*(3-2*k)*min(1.0, (d1-.02)*7)
                sh = .86+.14*min(1.0, max(0.0, (n-.45)*4)); r = r*(1-k)+sh*k*1.02; g = g*(1-k)+sh*k*1.03; bl = bl*(1-k)+(sh*.5+.52)*k*1.05
            if star > 0 and d1 > .05:
                u = math.atan2(d0, d2)*60; v = d1*60; iu = math.floor(u); iv = math.floor(v); q = _h2(iu, iv)
                if q > .93:
                    e = (u-iu-.5)**2+(v-iv-.5)**2; k = max(0.0, 1-e*30)*star*(q-.9)*9; r += k; g += k; bl += k
            img[y, x, 0] = r; img[y, x, 1] = g; img[y, x, 2] = bl


@njit(cache=True, fastmath=True)
def _sprite(img, z, W, Hh, sx, sy, d, rp, c, a, soft):
    for y in range(max(0, int(sy-rp)), min(Hh, int(sy+rp)+2)):
        for x in range(max(0, int(sx-rp)), min(W, int(sx+rp)+2)):
            q = ((x+.5-sx)**2+(y+.5-sy)**2)/(rp*rp)
            if q >= 1: continue
            zz = z[y >> 1, x >> 1]; k = (1-q)**(1+soft) if soft > 0 else min(1.0, (1-math.sqrt(q))*rp)
            if zz > 0: k *= min(1.0, max(0.0, (zz-d)*4+.3))
            k *= a
            for i in range(3): img[y, x, i] = img[y, x, i]*(1-k)+c[i]*k


@njit(cache=True, fastmath=True)
def _gbuf(depth, idb, ba, bb, WN, TI, R, U, B, z2, n2, hw, hh):
    for y in range(hh):
        for x in range(hw):
            yy = 4*y+1; xx = 4*x+1; t = idb[yy, xx]
            if t < 0: z2[y, x] = 0; continue
            z2[y, x] = 1/depth[yy, xx]; b1 = ba[yy, xx]; b2 = bb[yy, xx]; b0 = 1-b1-b2; i0, i1, i2 = TI[t, 0], TI[t, 1], TI[t, 2]
            a = b0*WN[i0, 0]+b1*WN[i1, 0]+b2*WN[i2, 0]; b = b0*WN[i0, 1]+b1*WN[i1, 1]+b2*WN[i2, 1]; c = b0*WN[i0, 2]+b1*WN[i1, 2]+b2*WN[i2, 2]
            n0 = R[0]*a+R[1]*b+R[2]*c; n1 = U[0]*a+U[1]*b+U[2]*c; n3 = B[0]*a+B[1]*b+B[2]*c
            if n3 < 0: n0 = -n0; n1 = -n1; n3 = -n3
            n2[y, x, 0] = n0; n2[y, x, 1] = n1; n2[y, x, 2] = n3


@njit(cache=True, fastmath=True)
def _tone(img, bl, W, Hh, exp, vig, sat, out):
    for y in range(Hh):
        for x in range(W):
            r = (img[y, x, 0]+bl[y, x, 0])*exp; g = (img[y, x, 1]+bl[y, x, 1])*exp; b = (img[y, x, 2]+bl[y, x, 2])*exp
            l = .2126*r+.7152*g+.0722*b; r = max(0.0, l+(r-l)*sat); g = max(0.0, l+(g-l)*sat); b = max(0.0, l+(b-l)*sat)
            u = (x/W-.5)*2; v = (y/Hh-.5)*2; k = 1-vig*((u*u+v*v)*.5)**1.6
            for c, q in ((0, r), (1, g), (2, b)):
                q = q*.92; q = (q*(2.0*q+.12))/(q*(1.72*q+.70)+.20)     # kurva film lembut, putih tetap terang
                q = min(1.0, max(0.0, q))**(1/2.2)*k
                out[y, x, c] = int(min(255.0, q*255+.5))


def camera(eye, target, roll=0.0):
    e = np.asarray(eye, float); f = np.asarray(target, float)-e; f /= np.linalg.norm(f)
    r = np.cross(f, [0, 1, 0.]); r /= np.linalg.norm(r); u = np.cross(r, f)
    if roll: c, s = math.cos(roll), math.sin(roll); r, u = c*r+s*u, c*u-s*r
    return e, r, u, f


def project(p, cam, fov, W, Hh):
    e, r, u, f = cam; q = np.asarray(p, float)-e; z = q @ f
    if z < .15: return None
    fp = Hh/2/math.tan(math.radians(fov)/2); return W/2+(q @ r)*fp/z, Hh/2-(q @ u)*fp/z, z


_buf = {}
def render(sc, eye, target, fov=45, W=1080, Hh=1920, roll=0.0, time=0.0, sres=3072):
    if (W, Hh) not in _buf:
        _buf[(W, Hh)] = (np.empty((2*Hh, 2*W), np.float32), np.empty((2*Hh, 2*W), np.int32), np.empty((2*Hh, 2*W), np.float32), np.empty((2*Hh, 2*W), np.float32))
    depth, idb, ba, bb = _buf[(W, Hh)]; depth[:] = 0; idb[:] = -1
    P, N, UV, F, FR, V0, V1, T0, T1 = Lib.arrays(); TD, meta = Tex.arrays()
    WP, WN, LV, TI, TO, TF = _xform(np.array(sc.mesh, np.int32), np.array(sc.M, np.float32), P, N, F, V0, V1, T0, T1, FR)
    e, r, u, f = cam = camera(eye, target, roll); Rm = np.stack([r, u, -f]).astype(np.float32)
    CV = (WP-e.astype(np.float32)) @ Rm.T; ff = 1/math.tan(math.radians(fov)/2)
    _raster(CV, TI, ff, W/Hh, .06, 2*W, 2*Hh, depth, idb, ba, bb)
    sun = sc.sun_dir/np.linalg.norm(sc.sun_dir); sF = -sun; sR = np.cross(sF, [0, 1, 0.]); sR /= np.linalg.norm(sR); sU = np.cross(sR, sF)
    q = WP-sc.sh_cen.astype(np.float32)
    LP = np.stack([((q @ sR.astype(np.float32))/sc.sh_ext+1)*.5*sres, (1-(q @ sU.astype(np.float32))/sc.sh_ext)*.5*sres, q @ sF.astype(np.float32)], 1).astype(np.float32)
    sm = np.full((sres, sres), 1e9, np.float32); flag = np.array(sc.flag, np.int32); _shadow(LP, TI, TO, flag, sres, sm)
    hw, hh = W//2, Hh//2; z2 = np.zeros((hh, hw), np.float32); n2 = np.zeros((hh, hw, 3), np.float32); fpx = Hh/2*ff
    _gbuf(depth, idb, ba, bb, WN, TI, r, u, -f, z2, n2, hw, hh)
    a = np.empty((hh, hw), np.float32); a2 = np.empty_like(a); _ao(z2, n2, hw, hh, fpx/2, .45, a); _aoblur(z2, a, hw, hh, a2)
    img = np.zeros((Hh, W, 3), np.float32)
    lin = lambda c: np.asarray(c, float)**2.2
    _sky(img, idb, W, Hh, r, u, f, fpx, lin(sc.sky[0]), lin(sc.sky[1]), sc.sky[2], sc.sky[3], time)
    pts = np.array(sc.points, float).reshape(-1, 7)
    _shade(W, Hh, depth, idb, ba, bb, WP, WN, LV, UV, TI, TO, TF, np.array(sc.col, float)**2.2, np.array(sc.tex, np.int64), np.array(sc.tmode, np.int64),
           np.array(sc.tscale, float), flag, np.array(sc.spec, float), TD, meta, e, fpx, sun, sc.sun_col, sc.sky_amb, sc.gnd_amb, pts, lin(sc.fog), sc.fog_den,
           sm, sR, sU, sF, sc.sh_cen, sc.sh_ext, a2, z2, img, float(sc.ao))
    if sc.sprites:
        sp = [(project(s[:3], cam, fov, W, Hh), s) for s in sc.sprites]
        for pr, s in sorted([x for x in sp if x[0]], key=lambda x: -x[0][2]):
            _sprite(img, z2, W, Hh, pr[0], pr[1], pr[2], max(1.0, s[3]*fpx/pr[2]), lin(s[4:7]), s[7], s[8])
    if sc.dof: img = _dof(img, z2, *sc.dof)
    return img, cam


def _dof(img, z2, fokus, rentang, mx):
    """Latar di belakang bidang fokus diburamkan; warna tokoh depan tidak merembes ke latar."""
    import cv2
    Hh, W, _ = img.shape; z = np.where(z2 <= 0, 60, z2); k = np.clip((z-fokus)/rentang, 0, 1).astype(np.float32)
    small = cv2.resize(np.minimum(img, 4), (W//2, Hh//2), interpolation=cv2.INTER_AREA); w = (k > .02).astype(np.float32)*k+1e-4
    sg = mx/2; num = cv2.GaussianBlur(small*w[..., None], (0, 0), sg); den = cv2.GaussianBlur(w, (0, 0), sg)
    bl = cv2.resize(num/den[..., None], (W, Hh), interpolation=cv2.INTER_LINEAR); kk = cv2.resize(cv2.GaussianBlur(k, (0, 0), 1.2), (W, Hh), interpolation=cv2.INTER_LINEAR)[..., None]
    kk = np.clip(kk*1.6, 0, 1); return img*(1-kk)+bl*kk


def finish(img, sc):
    import cv2
    Hh, W, _ = img.shape; sm = cv2.resize(np.maximum(img-1.05, 0), (W//4, Hh//4), interpolation=cv2.INTER_AREA)
    bl = cv2.GaussianBlur(np.minimum(sm, 3), (0, 0), 7)*.35+cv2.GaussianBlur(np.minimum(sm, 3), (0, 0), 22)*.25
    bl = cv2.resize(bl, (W, Hh), interpolation=cv2.INTER_LINEAR); out = np.empty((Hh, W, 3), np.uint8)
    _tone(img, bl.reshape(Hh, W, 3), W, Hh, sc.exposure, sc.vig, sc.sat, out); return out
