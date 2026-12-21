# Step 1 of the furniture catalogue: pull the showflat's loose furniture out of one unit as separate pieces.
# SHOWFLAT=1 UNIT=d1 python catalog_extract.py  ->  cat/raw_d1.pkl
# A piece is a group of loose shapes that touch each other (a sofa with its cushions, a bed with its bedding).
# Rugs, wall panels, curtains and things hung on walls or from the ceiling are left out.
import os, pickle, numpy as np, cv2
assert os.environ.get('SHOWFLAT') == '1', 'run with SHOWFLAT=1'
from scene import *
SKIP = {'sheer', 'sign'}
ps = [p for p in PATCH if p.get('loose') and p['mat'] not in SKIP and not M[p['mat']].get('sheer')]
lo = np.array([p['P'].reshape(-1, 3).min(0) for p in ps]); hi = np.array([p['P'].reshape(-1, 3).max(0) for p in ps])
ext = hi - lo   # leave out wall panels (tall and thin), anything up near the ceiling, and wall-hung pieces
keep = ~(((ext[:, 2] > 1.3) & (ext[:, :2].min(1) < .12) & (ext[:, :2].max(1) > .5)) | (lo[:, 2] > 1.95) | ((ext[:, 2] > 2.0)))
ps = [p for p, k in zip(ps, keep) if k]; lo, hi = lo[keep], hi[keep]
rug = (hi[:, 2] < .045) & ((hi - lo)[:, :2].min(1) > .3)
par = list(range(len(ps)))
def find(i):
    while par[i] != i: par[i] = par[par[i]]; i = par[i]
    return i
T = .012
order = np.argsort(lo[:, 0])
for a in range(len(ps)):           # sweep along x, join boxes that touch in 3D
    i = order[a]
    if rug[i]: continue
    for b in range(a + 1, len(ps)):
        j = order[b]
        if lo[j, 0] > hi[i, 0] + T: break
        if rug[j]: continue
        if (lo[i] <= hi[j] + T).all() and (lo[j] <= hi[i] + T).all(): par[find(i)] = find(j)
groups = {}
for i in range(len(ps)): groups.setdefault(find(i), []).append(i)
# walls of the unit, to tell which side of a piece faced the wall
CS = .05; W_, H_ = int(GRID[0] / CS), int(GRID[1] / CS); inside = np.zeros((H_, W_), np.uint8)
for q in C:
    if q[0] != 'out' and q[5] <= .06 and q[6] > 1.8: cv2.rectangle(inside, (int(round(X(q[1]) / CS)), int(round(Y(q[4]) / CS))), (int(round(X(q[3]) / CS)) - 1, int(round(Y(q[2]) / CS)) - 1), 1, -1)
out = []
for k, ix in groups.items():
    L, Hh = lo[ix].min(0), hi[ix].max(0); s = Hh - L
    kind = 'rug' if all(rug[i] for i in ix) else 'piece'
    if kind == 'piece' and (L[2] > .2 or s[2] < .12 or max(s[:2]) > 3.6 or min(s[:2]) < .06 or (s[2] > 2.0 and min(s[:2]) < .25)): continue
    if kind == 'rug' and min(s[:2]) < .9: continue
    pts = np.vstack([ps[i]['P'].reshape(-1, 3)[:, :2] for i in ix]).astype(np.float32)
    (cx, cy), (rw, rh), ang = cv2.minAreaRect(pts)
    out.append(dict(unit=UNIT, room=ps[ix[0]]['room'], kind=kind, lo=L, hi=Hh, rect=((cx, cy), (rw, rh), ang),
                    patches=[{k_: ps[i][k_] for k_ in ('P', 'N', 'uv', 'lm', 'mat')} for i in ix]))
os.makedirs('cat', exist_ok=True)
pickle.dump(dict(pieces=out, inside=inside, M={n: M[n] for n in {p['mat'] for o in out for p in o['patches']}}), open(f'cat/raw_{UNIT}.pkl', 'wb'))
print(UNIT, len(ps), 'loose shapes ->', len(out), 'pieces', sum(o['kind'] == 'rug' for o in out), 'rugs')
