# outdoor backdrop: garden + low-rise estate, path traced to an equirect centred on the unit
import os,bpy,math,numpy as np
from mathutils import Vector
s=bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
s.render.engine='CYCLES'; s.cycles.samples=24; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.max_bounces=4
def mt(n,c,c2=None,sc=4,tr=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); d=nt.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(*c,1)
    if c2:
        x=nt.nodes.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=sc; x.inputs['Detail'].default_value=6; g=nt.nodes.new('ShaderNodeNewGeometry'); nt.links.new(g.outputs['Position'],x.inputs['Vector']); r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(*c,1); r.color_ramp.elements[1].color=(*c2,1); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.65; nt.links.new(x.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],d.inputs[0])
    if tr:
        t=nt.nodes.new('ShaderNodeBsdfTranslucent'); t.inputs[0].default_value=(*[min(1,v*1.6) for v in c],1); mx=nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=tr; nt.links.new(d.outputs[0],mx.inputs[1]); nt.links.new(t.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0])
    else: nt.links.new(d.outputs[0],o.inputs[0])
    return m
lawn=mt('lawn',(.10,.19,.035),(.20,.30,.07),1.2); leaf=mt('leaf',(.07,.14,.03),(.15,.24,.06),3,.35); hedge=mt('hedge',(.05,.11,.025),(.10,.17,.04),3,.3); bark=mt('bark',(.16,.12,.09)); wall=mt('wall',(.75,.73,.69)); roof=mt('roof',(.42,.25,.18)); path=mt('path',(.55,.52,.47)); palm=mt('palm',(.09,.20,.04),(.16,.30,.07),4,.4); win=mt('win',(.1,.13,.16)); blk=mt('blk',(.8,.8,.79))
def mesh(n,V,F,m):
    me=bpy.data.meshes.new(n); me.from_pydata([tuple(map(float,v)) for v in V],[],[tuple(map(int,f)) for f in F]); me.materials.append(m); o=bpy.data.objects.new(n,me); s.collection.objects.link(o); return o
def box(x0,y0,z0,x1,y1,z1,m): V=[(x,y,z) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)]; mesh('b',V,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],m)
R=np.random.default_rng(7); cx,cy=6.2,5.5
mesh('g',[(-90,-90,-.15),(100,-90,-.15),(100,100,-.15),(-90,100,-.15)],[(0,1,2,3)],lawn); box(-40,18.2,-.15,50,19.8,-.11,path)
def leafcloud(c,rad,n,sz,m,nm='l'):
    d=R.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; p=np.array(c)+d*np.array(rad)*(R.random(n)**.4)[:,None]; t=R.normal(size=(n,3)); t[:,2]-=.3; t/=np.linalg.norm(t,axis=1)[:,None]; b=np.cross(t,R.normal(size=(n,3))); b/=np.linalg.norm(b,axis=1)[:,None]; l=sz*R.uniform(.6,1.3,n)[:,None]; V=np.stack([p,p+t*l*.5+b*l*.22,p+t*l,p+t*l*.5-b*l*.22],1).reshape(-1,3); return V
def add(Vs,m): V=np.vstack(Vs); mesh('lv',V,np.arange(len(V)).reshape(-1,4),m)
def limb(a,b,r0,r1):
    a,b=np.array(a),np.array(b); t=(b-a)/np.linalg.norm(b-a); u=np.cross(t,[.3,1,.2]); u/=np.linalg.norm(u); v=np.cross(t,u); th=np.linspace(0,6.283,7)[:-1]; V=[a+r0*(u*np.cos(x)+v*np.sin(x)) for x in th]+[b+r1*(u*np.cos(x)+v*np.sin(x)) for x in th]; return V
def tree(x,y,h,sc=1.):
    top=np.array([x+R.uniform(-.2,.2),y,h*.45]); L=[limb((x,y,-.2),top,.09*sc,.06*sc)]; lv=[]
    for i in range(11):
        a=R.uniform(0,6.28); st=np.array([x,y,h*R.uniform(.3,.5)])+[0,0,0]; e=st+np.array([np.cos(a)*R.uniform(.6,1.7),np.sin(a)*R.uniform(.6,1.7),R.uniform(.5,h*.5)])*sc; L.append(limb(st,e,.035*sc,.012*sc))
        for k in range(4): lv.append(leafcloud(e+R.normal(size=3)*.28*sc,(.45*sc,.45*sc,.28*sc),70,.2*sc,leaf))
    V=np.vstack(L); F=[]; 
    for i in range(len(L)): 
        for j in range(6): F.append((i*12+j,i*12+(j+1)%6,i*12+6+(j+1)%6,i*12+6+j))
    mesh('tr',V,F,bark); add(lv,leaf)
for x,y,h in((-1.5,14.5,4.6),(2.2,15.4,5.),(5.0,14.2,4.4),(8.2,15.,5.2),(10.6,15.6,4.8),(13.8,14.8,4.9),(-5,16,5),(17,17,5.4),(0,24,6),(6,26,6),(12,25,6.2),(20,24,6),(-8,22,6)): tree(x,y,h,1.1)
add([leafcloud((x,21.5+R.uniform(-.2,.2),.75),(.9,.6,1.0),900,.16,hedge) for x in np.arange(-26,34,.8)],hedge)
add([leafcloud((x,11.9+R.uniform(-.3,.3)+(1 if x>8 else 0),.1),(.5,.4,.55),260,.22,palm) for x in np.arange(-2,13,.55)],palm)
for i,x in enumerate(range(-30,46,9)):
    box(x,38,-.2,x+7.6,46,5.2,wall); V=[(x-.4,37.4,5.2),(x+8,37.4,5.2),(x+8,46.6,5.2),(x-.4,46.6,5.2),(x-.4,42,7.2),(x+8,42,7.2)]; mesh('rf',V,[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],roof)
    for k in range(3): box(x+.8+k*2.3,37.95,2.9,x+2.2+k*2.3,38.1,4.4,win); box(x+.8+k*2.3,37.95,.5,x+2.2+k*2.3,38.1,2.0,win)
for x,y,w,h in((-55,90,16,32),(-30,105,18,38),(58,95,18,34),(84,80,16,30)):
    box(x,y,0,x+w,y+10,h,blk)
    for z in np.arange(1.5,h-1,2.9): box(x+.6,y-.05,z,x+w-.6,y,z+1.3,win)
def frond(b,a,L,lift):
    V=[];n=26
    pts=[np.array(b)+np.array([np.cos(a)*L*t,np.sin(a)*L*t,lift*t*1.4-1.5*L*.45*t*t]) for t in np.linspace(0,1,n)]
    for i in range(3,n-1):
        d=pts[i+1]-pts[i]; d/=np.linalg.norm(d); sd=np.cross(d,[0,0,1]); sd/=np.linalg.norm(sd)
        for q in(1,-1):
            ln=L*.32*np.sin(np.pi*(i/n)**.8)+.05; t=sd*q*.85+d*.5+np.array([0,0,-.25]); V+= [pts[i]-d*.02,pts[i]+t*ln*.5+d*.018,pts[i]+t*ln,pts[i]+t*ln*.5-d*.018]
    return np.array(V)
fr=[]
for x,y,z in((3.,-1.6,.5),(4.2,-2.4,1.1),(5.1,-1.5,.4),(2.0,-2.6,1.2),(6.2,-2.6,.9),(3.7,-3.8,1.8),(0.5,-2,.5)):
    for k in range(13): fr.append(frond((x,y,z),k/13*6.283+R.uniform(-.2,.2),R.uniform(1.3,2.0),R.uniform(1.2,2.2)))
add(fr,palm); add([leafcloud((x,-7,.9),(.9,.5,1.5),500,.18,hedge) for x in np.arange(-14,26,.8)],hedge)
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; nt=w.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputWorld'); bg=nt.nodes.new('ShaderNodeBackground'); tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); r=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs[2],r.inputs[0]); e=r.color_ramp.elements; e[0].position=0; e[0].color=(.86,.93,1,1); e[1].position=.6; e[1].color=(.30,.52,.88,1)
no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.2; no.inputs['Detail'].default_value=7; mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,3.2); nt.links.new(tc.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],no.inputs['Vector']); cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.5; cr.color_ramp.elements[1].position=.68; nt.links.new(no.outputs[0],cr.inputs[0]); mx=nt.nodes.new('ShaderNodeMixRGB'); nt.links.new(cr.outputs[0],mx.inputs[0]); nt.links.new(r.outputs[0],mx.inputs[1]); mx.inputs[2].default_value=(1,1,1,1); nt.links.new(mx.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1.; nt.links.new(bg.outputs[0],o.inputs[0])
su=bpy.data.lights.new('sun','SUN'); su.energy=3.2; su.angle=.02; su.color=(1,.95,.86); so=bpy.data.objects.new('sun',su); so.rotation_euler=(math.radians(42),0,math.radians(35)); s.collection.objects.link(so)
ca=bpy.data.cameras.new('c'); ca.type='PANO'; 
try: ca.panorama_type='EQUIRECTANGULAR'
except Exception: ca.cycles.panorama_type='EQUIRECTANGULAR'
co=bpy.data.objects.new('c',ca); co.location=(cx,cy+2,1.5); co.rotation_euler=(math.radians(90),0,0); s.collection.objects.link(co); s.camera=co
# hide own building footprint: nothing modelled there
s.render.resolution_x=3072; s.render.resolution_y=1536; s.view_settings.view_transform='Standard'; s.view_settings.exposure=-.35; s.render.image_settings.file_format='PNG'; s.render.filepath=os.path.abspath('outdoor.png'); bpy.ops.render.render(write_still=True)
import cv2; cv2.imwrite('../viewer/pub/outdoor.webp',cv2.imread('outdoor.png'),[cv2.IMWRITE_WEBP_QUALITY,84])
