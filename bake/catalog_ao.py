# Step 3 of the furniture catalogue: bake contact shading (ambient occlusion) for every piece standing on a floor,
# and write the pieces for the viewer: ../viewer/pub/cat/index.json, <id>.bin and ao.webp.
# python catalog_ao.py [samples]   (after catalog_build.py; BAKE_DEVICE=OPTIX works here too)
import sys, json, pickle, time
import pack as pk
from bl import *
SPP = int(sys.argv[1]) if len(sys.argv) > 1 else 96; SZ = 2048
pieces = pickle.load(open('cat/pieces.pkl', 'rb'))
for u in 'd1 c1 c2p c3s c4s d2f d3f d4p e1'.split():   # materials defined by each unit's scene
    for n, m in pickle.load(open(f'cat/raw_{u}.pkl', 'rb'))['M'].items():
        M.setdefault(n, m)
        if not m.get('lm', True): NOLM.add(n)
# stand the pieces in a row of shelves on one big floor, far enough apart not to shade each other
x = 0.; ALL = []
for pc in pieces:
    pc['at'] = (x + pc['w'] / 2 + .6, 0.)
    for p in pc['patches']:
        q = dict(p, P=p['P'] + (pc['at'][0], 0, 0), room='cat', col=True); p['ref'] = q; ALL.append(q)
    x += pc['w'] + 1.2
PATCH[:] = ALL
for dens in (110, 95, 80, 68, 56, 46):
    if pk.pack(dens, SZ, pad=2): break
print('density', dens, 'px/m')
s = setup(SPP, 4); s.world.light_settings.distance = .5
lmp = [p for p in PATCH if p['mat'] not in NOLM]; oc = [p for p in PATCH if p['mat'] in NOLM]
a = mesh('lm', lmp, atlas=True)
if oc: mesh('occ', oc)
fl = bpy.data.meshes.new('floor'); fl.from_pydata([(-5, -6, 0), (x + 5, -6, 0), (x + 5, 6, 0), (-5, 6, 0)], [], [(0, 1, 2, 3)]); fo = bpy.data.objects.new('floor', fl); s.collection.objects.link(fo)
im = bpy.data.images.new('AO', SZ, SZ, alpha=True, float_buffer=True); im.colorspace_settings.name = 'Non-Color'
for mt in a.data.materials:
    n = mt.node_tree.nodes.new('ShaderNodeTexImage'); n.image = im; mt.node_tree.nodes.active = n
a.data.uv_layers.active = a.data.uv_layers['LM']
bpy.context.view_layer.objects.active = a; a.select_set(True)
for o in s.collection.objects:
    if o is not a: o.select_set(False)
s.render.bake.margin = 0; t = time.time(); bpy.ops.object.bake(type='AO', margin=0); print('bake s', round(time.time() - t))
px = np.empty(SZ * SZ * 4, 'f'); im.pixels.foreach_get(px); px = np.flipud(px.reshape(SZ, SZ, 4)); ao = px[..., 0]; cov = px[..., 3] > 0
ao = cv2.bilateralFilter(ao.astype('f'), 5, .08, 2)
for _ in range(6):   # spread into the gaps so filtering never pulls in black
    k = np.ones((3, 3), 'f'); w = cv2.filter2D(cov.astype('f'), -1, k); s_ = cv2.filter2D(ao * cov, -1, k); m = (~cov) & (w > 0); ao[m] = s_[m] / w[m]; cov = cov | m
ao[~cov] = 1
OUT = '../viewer/pub/cat/'; os.makedirs(OUT, exist_ok=True)
cv2.imwrite(OUT + 'ao.webp', np.repeat((np.clip(ao, 0, 1) * 255).round().astype(np.uint8)[..., None], 3, 2), [cv2.IMWRITE_WEBP_QUALITY, 90])
# geometry: one file per piece, one part per material; positions as 16-bit steps over the piece's box
index = []; mats = set()
for pc in pieces:
    lov = np.array([-pc['w'] / 2 - .02, -.01, -pc['d'] / 2 - .02]); span = max(pc['w'], pc['d'], pc['h']) + .05; out = bytearray(); parts = []
    groups = {}
    for p in pc['patches']: groups.setdefault(p['mat'], []).append(p)
    for m, ps in sorted(groups.items()):
        V = []; N = []; U = []; L = []; I = []; o = 0
        for p in ps:
            P = p['P']; r, c = P.shape[:2]; i = np.arange(r * c).reshape(r, c); f = np.c_[i[:-1, :-1].ravel(), i[1:, :-1].ravel(), i[1:, 1:].ravel(), i[:-1, :-1].ravel(), i[1:, 1:].ravel(), i[:-1, 1:].ravel()].reshape(-1, 3)
            Q = P.reshape(-1, 3); g = np.cross(Q[f[:, 1]] - Q[f[:, 0]], Q[f[:, 2]] - Q[f[:, 0]]); nv = p['N'].reshape(-1, 3)
            if (g * nv[f[:, 0]]).sum() < 0: f = f[:, ::-1]
            f = f[np.linalg.norm(g, axis=1) > 1e-10]
            V.append(Q); N.append(nv); U.append(p['uv'].reshape(-1, 2)); L.append(p['ref']['auv'].reshape(-1, 2) if 'auv' in p['ref'] else np.full((len(Q), 2), -1.)); I.append(f + o); o += len(Q)
        V = np.vstack(V); N = np.vstack(N); U = np.vstack(U); L = np.vstack(L); I = np.vstack(I).ravel()
        # viewer axes: x across, y up, z towards the front (local y points to the back)
        q = np.round((np.c_[V[:, 0], V[:, 2], -V[:, 1]] - lov) / span * 65535).clip(0, 65535).astype('<u2')
        q = np.c_[q, np.zeros(len(q), '<u2')]; n = np.c_[np.round(np.c_[N[:, 0], N[:, 2], -N[:, 1]] * 127), np.zeros(len(N))].astype('i1')
        l = np.where(L < 0, 65535, np.round(np.clip(L, 0, 1) * 65534)).astype('<u2'); small = len(V) < 65536; ix = I.astype('<u2' if small else '<u4')
        while len(out) % 4: out.append(0)
        parts.append(dict(m=m, o=len(out), v=len(V), i=int(ix.size), w=2 if small else 4, ao=bool((L >= 0).all())))
        out += q.tobytes() + n.tobytes() + U.astype('<f4').tobytes() + l.tobytes() + ix.tobytes(); mats.add(m)
    open(OUT + pc['id'] + '.bin', 'wb').write(out)
    index.append(dict(id=pc['id'], name=pc['name'], group=pc['group'], w=pc['w'], d=pc['d'], h=pc['h'], from_=pc['unit'], lo=[round(float(v), 4) for v in lov], span=round(float(span), 4), parts=parts, bytes=len(out)))
mt = {n: {k: v for k, v in M[n].items() if v is not None} for n in sorted(mats)}
json.dump(dict(pieces=[{('from' if k == 'from_' else k): v for k, v in e.items()} for e in index], mats=mt), open(OUT + 'index.json', 'w'), separators=(',', ':'))
print(len(index), 'pieces', round(sum(e['bytes'] for e in index) / 1e6, 2), 'MB geometry', round(os.path.getsize(OUT + 'ao.webp') / 1e6, 2), 'MB shading')
