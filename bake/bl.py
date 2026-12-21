import bpy, numpy as np, sys, math, cv2, os, pickle
from scene import *
from mathutils import Vector, Matrix
lin=lambda c:np.where(np.asarray(c)<=.04045,np.asarray(c)/12.92,((np.asarray(c)+.055)/1.055)**2.4)
def hx(s): return lin([int(s[i:i+2],16)/255 for i in(1,3,5)])
def albedo(n):
    m=M[n]; c=hx(m['col'])
    if m['tex']:
        im=cv2.imread('tex/'+m['tex']+'.png')[...,::-1]/255.; c=c*lin(im).reshape(-1,3).mean(0)
    if m.get('flute'): c=c*.45
    if m.get('mirror'): c=np.array([.35]*3)
    return np.clip(c,0,.9)
SKIP=lambda n:('glass' in M[n] and not n.startswith('p_')) or 'sheer' in M[n] or 'emis' in M[n]
def mesh(name,ps,atlas=None,tex=False):
    V=[];F=[];U=[];MI=[];N=[];o=0; mats=[]; L=[]
    for p in ps:
        m,n=p['P'].shape[:2]; i=np.arange(m*n).reshape(m,n); q=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4)
        P=p['P']; g=np.cross(P[1:,1:]-P[:-1,:-1],P[:-1,1:]-P[1:,:-1]).reshape(-1,3); nn=p['N'][:-1,:-1].reshape(-1,3)
        if (g*nn).sum()<0: q=q[:,::-1]
        if p['mat'] not in mats: mats.append(p['mat'])
        V.append(P.reshape(-1,3)); F.append(q+o); MI.append(np.full(len(q),mats.index(p['mat']))); U.append(p['uv'].reshape(-1,2)); N.append(p['N'].reshape(-1,3)); L.append(p['auv'].reshape(-1,2) if atlas else p['uv'].reshape(-1,2)*0); o+=m*n
    V=np.vstack(V);F=np.vstack(F);U=np.vstack(U);L=np.vstack(L);N=np.vstack(N);MI=np.concatenate(MI)
    me=bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel().astype('f')); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel().astype('i')); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype='i'))
    me.update(calc_edges=True); me.polygons.foreach_set('material_index',MI.astype('i')); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
    for nm,u in(('UV0',U),('LM',L)):
        l=me.uv_layers.new(name=nm); u=u[F.ravel()].copy(); u[:,1]=1-u[:,1]; l.data.foreach_set('uv',u.ravel().astype('f'))
    me.validate(); me.normals_split_custom_set_from_vertices(N.tolist())
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob)
    for n in mats:
        mt=bpy.data.materials.get(n)
        if not mt:
            mt=bpy.data.materials.new(n); mt.use_nodes=True; nt=mt.node_tree; nt.nodes.clear(); d=nt.nodes.new('ShaderNodeBsdfDiffuse'); out=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(d.outputs[0],out.inputs[0]); d.inputs[0].default_value=(*albedo(n),1)
            if tex and M[n]['tex']: t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(os.path.abspath('tex/'+M[n]['tex']+'.png'),check_existing=True); nt.links.new(t.outputs[0],d.inputs[0])
            elif 'emis' in M[n]: e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*hx(M[n]['col']),1); e.inputs[1].default_value=M[n]['emis']; nt.links.new(e.outputs[0],out.inputs[0])
        me.materials.append(mt)
    return ob
KS,KA,KD=float(os.environ.get('KS',26)),float(os.environ.get('KA',5)),float(os.environ.get('KD',3.4))
def lights():
    for i,l in enumerate(LIGHTS):
        if l['t']=='spot': d=bpy.data.lights.new('s%d'%i,'SPOT'); d.energy=l['w']*KS; d.spot_size=math.radians(l['a']+18); d.spot_blend=.75; d.shadow_soft_size=.03; M4=Matrix.Identity(4)
        elif l['t']=='pt': d=bpy.data.lights.new('p%d'%i,'POINT'); d.energy=l['w']*4; d.shadow_soft_size=.05; M4=Matrix.Identity(4)
        else:
            d=bpy.data.lights.new('a%d'%i,'AREA'); d.shape='RECTANGLE'; d.size=l['su']; d.size_y=l['sv']; d.energy=l['w']*(KD*math.pi*l['su']*l['sv'] if l['day'] else KA); z=-Vector(l['n']).normalized(); u=Vector(l['u']).normalized(); u=(u-z*u.dot(z)).normalized(); v=z.cross(u); M4=Matrix((u,v,z)).transposed().to_4x4()
        d.color=l['c']; o=bpy.data.objects.new(d.name,d); o.matrix_world=Matrix.Translation(l['p'])@M4; bpy.context.scene.collection.objects.link(o); o.visible_camera=False
def gpu(s):
    """Render on the GPU when BAKE_DEVICE names a backend (OPTIX, CUDA, HIP, ONEAPI, METAL); otherwise, or if none is found, on the CPU."""
    want=os.environ.get('BAKE_DEVICE','CPU').upper()
    if want=='CPU': print('device CPU'); return
    try:
        pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type=want
        (pr.refresh_devices if hasattr(pr,'refresh_devices') else pr.get_devices)()
        on=[d for d in pr.devices if d.type==want]
        for d in pr.devices: d.use=d in on
        if on: s.cycles.device='GPU'; print('device',want,', '.join(d.name for d in on)); return
        print(f'device: no {want} GPU found, using the CPU')
    except Exception as e: print(f'device: {want} not available ({e}), using the CPU')
def setup(spp,b=4):
    s=bpy.context.scene
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=spp; s.cycles.use_adaptive_sampling=False; s.cycles.max_bounces=b; s.cycles.diffuse_bounces=b; s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False; s.cycles.sample_clamp_indirect=6; s.cycles.use_light_tree=True; s.render.threads_mode='AUTO'; s.world=bpy.data.worlds.new('w'); s.world.color=(0,0,0)
    gpu(s); return s
def sign():
    cu=bpy.data.curves.new('t','FONT'); cu.body='GOOD\n  VIBES'; cu.size=.115; cu.extrude=.009; cu.bevel_depth=.0; cu.space_line=.85; cu.resolution_u=3
    o=bpy.data.objects.new('t',cu); bpy.context.scene.collection.objects.link(o); dx,dy={'d1':(5,3)}.get(__import__('os').environ.get('UNIT'),(0,0)); o.matrix_world=Matrix.Translation((X(449.2+dx),Y(135+dy),1.55))@Matrix(((0,0,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1)))
    bpy.context.view_layer.update(); me=o.to_mesh(); me.calc_loop_triangles(); w=np.array(o.matrix_world); v=np.array([x.co[:] for x in me.vertices])@w[:3,:3].T+w[:3,3]; t=np.array([x.vertices[:] for x in me.loop_triangles]); bpy.data.objects.remove(o); return v,t
VIEWS=dict(living=((745,330,1.5),(690,130,1.15)),living2=((735,170,1.5),(700,330,1.1)),balcony=((760,180,1.5),(710,80,1.1)),master=((425,262,1.55),(360,150,1.0)),master2=((340,135,1.55),(440,255,1.0)),bed2=((535,222,1.55),(460,130,.95)),bed3=((566,225,1.55),(640,130,1.)),bed4=((536,295,1.55),(465,375,.9)),kitchen=((752,384,1.55),(640,455,1.0)),mbath=((415,292,1.5),(395,350,1.0)),bath2=((612,292,1.5),(570,345,1.0)),hs=((772,400,1.5),(820,460,1.)),corridor=((655,260,1.5),(440,262,1.3)),entry=((832,345,1.5),(690,250,1.2)),bed2b=((462,126,1.5),(545,225,1.1)),wc=((618,397,1.5),(655,372,.8)))
def cam(v,fov=78):
    (a,b,c_),(d,e,f)=VIEWS[v]; p=Vector((X(a),Y(b),c_)); q=Vector((X(d),Y(e),f)); ca=bpy.data.cameras.new('c'); ca.angle=math.radians(fov); ca.clip_start=.03; o=bpy.data.objects.new('c',ca); o.matrix_world=Matrix.Translation(p)@(q-p).to_track_quat('-Z','Y').to_matrix().to_4x4(); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o
if __name__=='__main__':
    s=setup(20,4); ob=mesh('all',[p for p in PATCH if not('glass' in M[p['mat']] and not p['mat'].startswith('p_')) and 'sheer' not in M[p['mat']]],tex=True); lights(); s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'
    s.render.resolution_x=560; s.render.resolution_y=400; s.view_settings.view_transform='AgX'; s.view_settings.exposure=float(os.environ.get('EX',0)); s.render.image_settings.file_format='JPEG'
    os.makedirs('r',exist_ok=True); fs=[]
    for v in sys.argv[1:]: cam(v); s.render.filepath=os.path.abspath('r/%s.jpg'%v); bpy.ops.render.render(write_still=True); fs.append(cv2.imread('r/%s.jpg'%v))
    while len(fs)%3: fs.append(fs[0]*0)
    cv2.imwrite('r/sheet.jpg',np.vstack([np.hstack(fs[i:i+3]) for i in range(0,len(fs),3)]))
