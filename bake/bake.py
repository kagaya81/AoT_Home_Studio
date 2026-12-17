import sys,time; SPP=int(sys.argv[1]); DENS=float(sys.argv[2]); SZ=int(sys.argv[3])
import pack as pk
from bl import *
pk.pack.__defaults__  # noqa
print('fill',pk.pack(DENS,SZ)); s=setup(SPP,4)
lmp=[p for p in PATCH if p['mat'] not in NOLM]; oc=[p for p in PATCH if p['mat'] in NOLM and not SKIP(p['mat'])]
a=mesh('lm',lmp,atlas=True); b=mesh('occ',oc); lights()
im=bpy.data.images.new('LM',SZ,SZ,alpha=True,float_buffer=True); im.colorspace_settings.name='Non-Color'
for mt in a.data.materials:
    n=mt.node_tree.nodes.new('ShaderNodeTexImage'); n.image=im; mt.node_tree.nodes.active=n
a.data.uv_layers.active=a.data.uv_layers['LM']; a.data.uv_layers['LM'].active_render=True
bpy.context.view_layer.objects.active=a; a.select_set(True); b.select_set(False)
bk=s.render.bake; bk.use_pass_direct=True; bk.use_pass_indirect=True; bk.use_pass_color=False; bk.margin=0; bk.use_clear=True
t=time.time(); bpy.ops.object.bake(type='DIFFUSE',use_clear=True,margin=0); print('bake s',time.time()-t)
px=np.empty(SZ*SZ*4,'f'); im.pixels.foreach_get(px); px=np.flipud(px.reshape(SZ,SZ,4)); np.save(f'lm_raw_{UNIT}.npy',px.astype(np.float16)); print(px[...,:3].mean(),px[...,:3].max(),(px[...,3]>0).mean())
