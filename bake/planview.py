# top-down check of what a unit contains between Z0 and Z1 metres, coloured by material: UNIT=d1 python planview.py out.png
import sys, os, numpy as np, cv2
from scene import *
Z0, Z1 = float(os.environ.get('Z0', .03)), float(os.environ.get('Z1', 2.3))
k = 40  # px per metre
W, H = int(GRID[0] * k) + 20, int(GRID[1] * k) + 20
img = np.full((H, W, 3), 255, np.uint8)
def bgr(c): return tuple(int(c[i:i + 2], 16) for i in (5, 3, 1))
for p in sorted(PATCH, key=lambda p: p['P'][..., 2].max()):
    P = p['P']
    if P[..., 2].max() < Z0 or P[..., 2].min() > Z1: continue
    d = M[p['mat']]; col = (120, 150, 200) if d.get('tex') else bgr(d['col'])
    if p['mat'] in ('wallw', 'paint', 'linen', 'frameH', 'frame', 'ceil'): col = (200, 200, 200)
    a, b = P.shape[:2]
    for i in range(a - 1):
        for j in range(b - 1):
            q = P[[i, i + 1, i + 1, i], [j, j, j + 1, j + 1]]
            cv2.fillPoly(img, [np.round(np.c_[q[:, 0] * k + 10, H - (q[:, 1] * k + 10)] * 16).astype(np.int32)], col, shift=4)
from collections import Counter
print(len(PATCH), 'patches', len(LIGHTS), 'lights', sorted(Counter(p['mat'] for p in PATCH).items()))
cv2.imwrite(sys.argv[1], img)
