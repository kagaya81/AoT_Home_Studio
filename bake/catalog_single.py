# Furniture catalogue extra: a single bed made from the double bed (bed-double), after catalog_ao.py.
# Drops the bedside table and lamp, keeps one pillow and one cushion centred, and resizes the bed to a
# standard single (0.92 x 1.90 m). Reuses the double bed's contact shading, so nothing is baked.
# python catalog_single.py   -> ../viewer/pub/cat/bed-single.bin and an entry in index.json
import json, numpy as np
OUT = '../viewer/pub/cat/'; SRC, ID, NAME = 'bed-double', 'bed-single', 'Single bed'
W, D = .92, 1.90                                      # bed body size wanted, metres
DROP = {'p_white', 'p_cream', 'p_black', 'p_blue', 'lamp', 'p_brown'}   # bedside table, lamp, second cushion
idx = json.load(open(OUT + 'index.json')); src = next(e for e in idx['pieces'] if e['id'] == SRC)
buf = open(OUT + SRC + '.bin', 'rb').read(); k = src['span'] / 65535; lo = np.array(src['lo'])

def parts():
    for p in src['parts']:
        o = p['o']; v = p['v']
        Q = np.frombuffer(buf, '<u2', v * 4, o).reshape(-1, 4)[:, :3]; o += v * 8
        N = np.frombuffer(buf, 'i1', v * 4, o).reshape(-1, 4)[:, :3] / 127; o += v * 4
        U = np.frombuffer(buf, '<f4', v * 2, o).reshape(-1, 2); o += v * 8
        L = np.frombuffer(buf, '<u2', v * 2, o).reshape(-1, 2); o += v * 4
        I = np.frombuffer(buf, '<u2' if p['w'] == 2 else '<u4', p['i'], o).reshape(-1, 3).astype(np.int64)
        yield p, lo + Q * k, N, U.copy(), L.copy(), I

def comps(n, I):   # connected pieces of a mesh (each pillow is its own)
    par = np.arange(n)
    def f(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for a, b, c in I:
        ra, rb, rc = f(a), f(b), f(c); par[rb] = ra; par[f(rc)] = ra
    return np.array([f(i) for i in range(n)])

kept = []
for p, V, N, U, L, I in parts():
    if p['m'] in DROP: continue
    if p['m'] in ('pil', 'cush_spot'):          # keep the right-hand pillow pair (one pillow, two surfaces) and centre it
        c = comps(len(V), I); keep = np.zeros(len(V), bool)
        for r in np.unique(c):
            if V[c == r, 0].mean() > .1: keep |= c == r
        ix = np.cumsum(keep) - 1; I = I[keep[I].all(1)]; I = ix[I]; V, N, U, L = V[keep], N[keep], U[keep], L[keep]
        V = V.copy(); V[:, 0] -= V[:, 0].mean() - .15   # .15: the bed body's centre in the source
    kept.append([p['m'], V, N, U, L, I])
body = np.vstack([V for m, V, *_ in kept if m in ('bed', 'dark')])
cx, cz = (body[:, 0].min() + body[:, 0].max()) / 2, (body[:, 2].min() + body[:, 2].max()) / 2
sx = W / (body[:, 0].max() - body[:, 0].min()); sz = D / (body[:, 2].max() - body[:, 2].min())
for q in kept:
    V = q[1].copy(); V[:, 0] = (V[:, 0] - cx) * sx; V[:, 2] = (V[:, 2] - cz) * sz; q[1] = V
    n = q[2] * (1 / sx, 1, 1 / sz); q[2] = n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
A = np.vstack([q[1] for q in kept]); mn, mx = A.min(0), A.max(0)
w, h, d = float(mx[0] - mn[0]), float(mx[1]), float(mx[2] - mn[2])
lov = np.array([-w / 2 - .02, -.01, -d / 2 - .02]); span = max(w, d, h) + .05
out = bytearray(); P = []
for m, V, N, U, L, I in kept:
    q = np.round((V - lov) / span * 65535).clip(0, 65535).astype('<u2'); q = np.c_[q, np.zeros(len(q), '<u2')]
    n = np.c_[np.round(N * 127), np.zeros(len(N))].astype('i1'); small = len(V) < 65536; ix = I.ravel().astype('<u2' if small else '<u4')
    while len(out) % 4: out.append(0)
    P.append(dict(m=m, o=len(out), v=len(V), i=int(ix.size), w=2 if small else 4, ao=bool((L != 65535).all())))
    out += q.tobytes() + n.tobytes() + U.astype('<f4').tobytes() + L.astype('<u2').tobytes() + ix.tobytes()
open(OUT + ID + '.bin', 'wb').write(out)
e = dict(id=ID, name=NAME, group=src['group'], w=round(w, 3), d=round(d, 3), h=round(h, 3), **{'from': src.get('from')}, lo=[round(float(v), 4) for v in lov], span=round(span, 4), parts=P, bytes=len(out))
L_ = [x for x in idx['pieces'] if x['id'] != ID]; L_.insert(next(i for i, x in enumerate(L_) if x['id'] == SRC) + 1, e); idx['pieces'] = L_
json.dump(idx, open(OUT + 'index.json', 'w'), separators=(',', ':'))
print(ID, e['w'], e['d'], e['h'], len(out), 'bytes')
# picture for the furniture panel, drawn like catalog_build.py's (front, slightly above, flat shaded)
import cv2
def pic(S=320):
    img = np.full((S, S, 3), 255, np.uint8); ext = max(w, d, h); th, ph = np.radians(20), np.radians(22)
    R = np.array([[np.cos(th), np.sin(th), 0], [-np.sin(th) * np.sin(ph), np.cos(th) * np.sin(ph), np.cos(ph)], [-np.sin(th) * np.cos(ph), np.cos(th) * np.cos(ph), -np.sin(ph)]])
    Lg = np.array([.3, -.7, .6]); Lg /= np.linalg.norm(Lg); it = []
    for m, V, N, U, L, I in kept:
        c = idx['mats'][m]['col']; col = np.array([int(c[i:i + 2], 16) for i in (5, 3, 1)], float)
        loc = np.c_[V[:, 0], -V[:, 2], V[:, 1] - h / 2]; nl = np.c_[N[:, 0], -N[:, 2], N[:, 1]]
        for t in I:
            r = loc[t] @ R.T; n = nl[t].mean(0); it.append((-r[:, 2].mean(), r, n, col))
    it.sort(key=lambda t: t[0]); kk = S * .8 / ext
    for z, r, n, col in it:
        sh = .5 + .5 * max(0, float(n @ Lg)); cv2.fillPoly(img, [np.round(np.c_[r[:, 0] * kk + S / 2, S / 2 - r[:, 1] * kk] * 16).astype(np.int32)], tuple(int(x) for x in np.clip(col * sh, 0, 255)), shift=4, lineType=cv2.LINE_AA)
    return img
cv2.imwrite(OUT + ID + '.webp', cv2.resize(pic(), (128, 128), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 82])
