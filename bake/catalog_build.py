# Step 2 of the furniture catalogue: pick and name pieces, turn them to face front, and write them for the viewer.
# Run catalog_extract.py for every unit first, then: python catalog_build.py [sheet.png]
# Writes ../viewer/pub/cat/<id>.bin (geometry) and cat/pieces.pkl (for catalog_ao.py, which bakes contact shading).
import pickle, collections, json, os, sys, numpy as np, cv2
UNITS = 'd1 c1 c2p c3s c4s d2f d3f d4p e1'.split()
raw = {u: pickle.load(open(f'cat/raw_{u}.pkl', 'rb')) for u in UNITS}; MM = {}
for d in raw.values(): MM.update(d['M'])
def sig(o):
    (c, (w, h), a) = o['rect']; s = sorted([round(w / .03), round(h / .03)]); m = collections.Counter(p['mat'] for p in o['patches'])
    return (o['kind'], *s, round((o['hi'][2] - o['lo'][2]) / .03), len(o['patches']), tuple(sorted(m.items())))
uniq = {}
for u in UNITS:
    for o in raw[u]['pieces']: uniq.setdefault(sig(o), o)
P = sorted(uniq.values(), key=lambda o: (o['kind'], -(o['hi'] - o['lo']).prod()))
# chosen pieces: index in P -> id, name, group, and optionally quarter turns to correct the guessed front
PICK = {
    35: ('sofa-cream', 'Sofa, cream with red cushions', 'Living'), 40: ('sofa-tufted', 'Sofa, ivory tufted', 'Living'),
    63: ('sofa-boucle', 'Sofa, white bouclé', 'Living'), 15: ('sofa-set', 'Sofa with side table and plant', 'Living', 1),
    62: ('banquette', 'Banquette with slatted back', 'Living'), 88: ('tub-chair', 'Tub chair, white', 'Living'),
    50: ('lounge-plant', 'Lounge chair with plant', 'Living'), 34: ('armchair-pair', 'Two armchairs with side table', 'Living'),
    83: ('coffee-oval', 'Coffee table, oval', 'Living'), 75: ('coffee-round', 'Coffee table, round', 'Living'),
    111: ('side-white', 'Side table, white pedestal', 'Living'), 113: ('side-drum', 'Side table, grey drum', 'Living'),
    114: ('pouf-rust', 'Pouf, rust', 'Living'), 112: ('pouf-white', 'Pouf, white bouclé', 'Living'), 110: ('pouf-grey', 'Pouf, grey', 'Living'),
    39: ('sideboard', 'Sideboard with pegboard', 'Storage'), 56: ('cabinet-low', 'Low cabinet with baskets', 'Storage'),
    97: ('shelf-low', 'Low shelf with decor', 'Storage'), 70: ('tall-cabinet', 'Tall cabinet', 'Storage'),
    85: ('plant-medium', 'Plant, medium', 'Plants'), 78: ('plant-pot', 'Plant in grey pot', 'Plants'), 65: ('tree', 'Indoor tree', 'Plants'), 48: ('planter', 'Planter box', 'Plants'),
    41: ('dining-marble', 'Dining table, marble', 'Dining', 1), 42: ('dining-cone', 'Dining table, cone legs', 'Dining', 1),
    45: ('dining-glass', 'Dining table, glass', 'Dining'), 54: ('dining-glass6', 'Dining table, glass, long', 'Dining', 1),
    33: ('dining-green', 'Dining table, green marble', 'Dining', 1), 57: ('dining-round', 'Dining table, rounded, cone base', 'Dining'),
    66: ('bar-counter', 'Bar counter, narrow', 'Dining', 1),
    95: ('chair-white', 'Dining chair, white', 'Dining'), 99: ('chair-grey', 'Dining chair, grey', 'Dining'), 102: ('chair-walnut', 'Dining chair, cognac', 'Dining'),
    104: ('chair-mustard', 'Chair, mustard', 'Dining'), 98: ('chair-curve', 'Dining chair, curved bouclé', 'Dining'),
    90: ('stool-red', 'Bar stool, red', 'Dining'), 107: ('stool-black', 'Bar stool, black', 'Dining'), 68: ('stools-red3', 'Three bar stools, red', 'Dining'),
    94: ('bench-rust', 'Bench, rust leather', 'Dining'), 103: ('bench-pad', 'Bench, upholstered', 'Bedroom'),
    8: ('bed-king', 'King bed, upholstered', 'Bedroom'), 7: ('bed-queen-bench', 'Queen bed with bench', 'Bedroom'),
    23: ('bed-queen', 'Queen bed, low headboard', 'Bedroom'), 12: ('bed-panel', 'Queen bed, panel headboard', 'Bedroom'),
    18: ('bed-grey', 'Queen bed, grey headboard', 'Bedroom'), 25: ('bed-walnut', 'Queen bed, walnut panel', 'Bedroom'),
    28: ('bed-double', 'Double bed', 'Bedroom'), 37: ('bed-platform', 'Platform bed, low', 'Bedroom'),
    4: ('loft-desk', 'Loft bed with desk', 'Bedroom'), 5: ('loft', 'Loft bed', 'Bedroom'), 89: ('night-white', 'Writing table, white', 'Work'),
    73: ('console-lamp', 'Console table with lamp', 'Work'), 69: ('desk-walnut', 'Console desk, oak', 'Work'), 77: ('desk-teal', 'Desk, teal', 'Work', 1),
    71: ('foosball', 'Foosball table', 'Play'), 59: ('bistro', 'Bistro set, grey', 'Balcony'),
}
def faces(o):
    """fitted rectangle, its centre and axes; and which side is the back (tall side, else the side against a wall)"""
    (cx, cy), (rw, rh), ang = o['rect']; a = np.radians(ang); ux = np.array([np.cos(a), np.sin(a)]); uy = np.array([-np.sin(a), np.cos(a)])
    V = np.vstack([p['P'].reshape(-1, 3) for p in o['patches']]); d = V[:, :2] - (cx, cy); s = d @ ux, d @ uy
    top = []   # tallest point near each side: -y, +x, +y, -x
    for k, (t, e) in enumerate([(s[1], -rh / 2), (s[0], rw / 2), (s[1], rh / 2), (s[0], -rw / 2)]):
        band = np.abs(t - e) < max(.12, abs(e) * .3); top.append(V[band, 2].max() if band.any() else 0)
    top = np.array(top); inside = raw[o['unit']]['inside']; CS = .05; wall = []
    for k, n in enumerate([-uy, ux, uy, -ux]):
        e = (rh if k % 2 == 0 else rw) / 2; dist = 9
        for t in np.arange(0, .6, .025):
            p = np.array([cx, cy]) + n * (e + t); i, j = int(p[0] / CS), int(p[1] / CS)
            if not (0 <= j < inside.shape[0] and 0 <= i < inside.shape[1]) or not inside[j, i]: dist = t; break
        wall.append(dist)
    k = int(np.argmax(top))
    if top[k] - top[(k + 2) % 4] < .15: k = int(np.argmin(wall)) if min(wall) < .4 else (0 if rw >= rh else 1)
    return (cx, cy), ux, uy, k, (rw, rh)
def local(o, turn=0):
    """piece in its own frame: x across, y depth with the front at +y... converted to viewer axes later; floor at z=0"""
    (cx, cy), ux, uy, back, (rw, rh) = faces(o); back = (back + turn) % 4
    # basis so the back side maps to local -y (viewer: -z is the back, +z the front)
    n = [-uy, ux, uy, -ux][back]; bx = np.array([-n[1], n[0]]); w, d = (rw, rh) if back % 2 == 0 else (rh, rw)
    R = np.array([[bx[0], bx[1]], [n[0], n[1]]])   # world xy -> (across, towards back)
    out = []
    for p in o['patches']:
        Q = p['P'].reshape(-1, 3); q = (Q[:, :2] - (cx, cy)) @ R.T; N = p['N'].reshape(-1, 3); m = N[:, :2] @ R.T
        out.append(dict(p, P=np.c_[q[:, 0], q[:, 1], Q[:, 2] - o['lo'][2]].reshape(p['P'].shape), N=np.c_[m[:, 0], m[:, 1], N[:, 2]].reshape(p['N'].shape)))
    return out, w, d, o['hi'][2] - o['lo'][2]
if __name__ == '__main__':
    os.makedirs('../viewer/pub/cat', exist_ok=True); pieces = []
    for k, (pid, name, group, *t) in PICK.items():
        o = P[k]; ps, w, d, h = local(o, *t); pieces.append(dict(id=pid, name=name, group=group, w=round(float(w), 3), d=round(float(d), 3), h=round(float(h), 3), unit=o['unit'], patches=ps))
    pickle.dump(pieces, open('cat/pieces.pkl', 'wb')); print(len(pieces), 'pieces')
    def col(m): c = MM[m]['col']; return np.array([int(c[i:i + 2], 16) for i in (5, 3, 1)], float)
    def render(pc, S):   # flat-shaded picture of a piece from the front, slightly above
        img = np.full((S, S, 3), 255, np.uint8); ext = max(pc['w'], pc['d'], pc['h']); th, ph = np.radians(20), np.radians(22)
        R = np.array([[np.cos(th), np.sin(th), 0], [-np.sin(th) * np.sin(ph), np.cos(th) * np.sin(ph), np.cos(ph)], [-np.sin(th) * np.cos(ph), np.cos(th) * np.cos(ph), -np.sin(ph)]])
        it = []
        for p in pc['patches']:
            Q = p['P']; a, b = Q.shape[:2]
            for i in range(a - 1):
                for j in range(b - 1):
                    q = Q[[i, i + 1, i + 1, i], [j, j, j + 1, j + 1]] - (0, 0, pc['h'] / 2); r = q @ R.T; it.append((-r[:, 2].mean(), r, p['N'][i, j], p['mat']))
        it.sort(key=lambda t: t[0]); kk = S * .8 / ext; L = np.array([.3, -.7, .6]); L /= np.linalg.norm(L)
        for z, r, n, m in it:
            sh = .5 + .5 * max(0, float(n @ L)); cv2.fillPoly(img, [np.round(np.c_[r[:, 0] * kk + S / 2, S / 2 - r[:, 1] * kk] * 16).astype(np.int32)], tuple(int(x) for x in np.clip(col(m) * sh, 0, 255)), shift=4, lineType=cv2.LINE_AA)
        return img
    for pc in pieces: cv2.imwrite(f"../viewer/pub/cat/{pc['id']}.webp", cv2.resize(render(pc, 320), (128, 128), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 82])
    if len(sys.argv) > 1:   # check sheet of every piece
        tiles = []
        for pc in pieces:
            img = render(pc, 220); cv2.putText(img, pc['id'], (3, 14), 0, .42, (0, 0, 0), 1, cv2.LINE_AA); cv2.putText(img, f"{pc['w']:.2f}x{pc['d']:.2f}x{pc['h']:.2f}", (3, 214), 0, .42, (0, 0, 0), 1, cv2.LINE_AA); tiles.append(img)
        n = 10; rows = [np.hstack(tiles[i:i + n] + [np.full((220, 220, 3), 255, np.uint8)] * (n - len(tiles[i:i + n]))) for i in range(0, len(tiles), n)]
        cv2.imwrite(sys.argv[1], np.vstack(rows))
