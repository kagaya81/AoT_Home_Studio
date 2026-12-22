# Type D2F, 112 sqm: four bedrooms, no showflat of its own.
# Layout from the developer's plan; the living room, bedroom wing and bathrooms use the D4P dimensioned plan (same stack), the rest the owners' studio model;
# furnished by mixing pieces from the C4S and C2P showflat models and the D1 bathrooms.
import geo
geo.OY[0]=510; geo.CUT[:]=[612,9.24]   # living room 5.28 m wide (D4P's is 5.50): the living room, entrance, kitchen and shelter move east
from rooms import *
pillow.__defaults__=(12,True,.001,2.6)
# ---- borrowed from scene_c4s.py and scene_c2p.py: copied, then placed with offsets ----
loose_begin()   # showflat furniture up to the shell; built-ins inside survive
mat('limew','limewash',rough=.78,tile=2.2,spec=.35); mat('trav','travertine',rough=.4,tile=1.5,grain='z'); mat('travH','travertine',rough=.34,tile=1.5); mat('travY','travertine',rough=.34,tile=1.5,grain='y')
mat('rug_c4l','rug_c4l',rough=.95,spec=.15); mat('rug_c4m','rug_c4m',rough=.95,spec=.15)
mat('oakl','oak',col='#f4ece2',rough=.42,tile=(1.75,1.3)); mat('goak','greyoak',rough=.45,tile=(1.2,.5)); mat('goakV','greyoak',rough=.45,tile=(1.2,.5),grain='z'); mat('goakY','greyoak',rough=.45,tile=(1.2,.5),grain='y')
mat('nook','greyoak',col='#cbbdb1',rough=.42,tile=(1.2,.5),grain='z'); mat('nookc','greyoak',col='#cbbdb1',rough=.42,tile=(1.2,.5)); mat('peg','greyoak',col='#f1e8dd',rough=.5,tile=(1.2,.5),grain='z')
mat('cream','creamwood',rough=.48,tile=(1.2,.5),grain='z'); mat('ledge',col='#e3dbcf',rough=.4); mat('ribw','linen',col='#f3f1ee',rough=.8,tile=.5,spec=.3); mat('fab','linen',col='#eee6dd',rough=.85,tile=.5,spec=.3)
mat('kcab',col='#a59a94',rough=.4); mat('kup',col='#a0948f',rough=.38); mat('kstone','stone',col='#f2efec',rough=.4,tile=1.2); mat('splash',col='#b5ada5',rough=.12)
mat('bwhite',col='#ebe6db',rough=.38); mat('bteal',col='#2d6173',rough=.36); mat('tealt',col='#4f7f88',rough=.4); mat('navyf','weave',col='#5a6169',rough=.85,tile=.3,spec=.3); mat('greyf','weave',col='#b9b5b0',rough=.9,tile=.3,spec=.2)
mat('art3','art3',rough=.6); mat('cush_geo','cush_geo',rough=.9,spec=.2); mat('cush_ink','cush_ink',rough=.9,spec=.2); mat('zebra','zebra',rough=.95,tile=.5,spec=.1); mat('throw','throw',rough=.95,tile=.4,spec=.15)
mat('smoke',col='#6a625c',rough=.03,metal=1,lm=False,mirror=1); mat('seat',col='#c98a2b',rough=.45); mat('cone',col='#6f6259',rough=.35)
mat('brassw',col='#a8926c',rough=.46,metal=1,lm=False); mat('p_shell',col='#efe8da',rough=.55,lm=False); mat('p_clay',col='#7f8b93',rough=.7,lm=False); mat('p_gbox',col='#8c8c8e',rough=.8,lm=False)
mat('bronze',col='#62513f',rough=.34,metal=1,lm=False); 
mat('wicker','weave',col='#c4ab88',rough=.8,tile=.05); mat('p_brz',col='#80613f',rough=.16,metal=.35,lm=False); mat('blindr',col='#d6cabd',rough=1,lm=False,sheer=.66)
mat('wallc','weavewall',rough=.85,tile=1.6,spec=.3); mat('rug_c2p','rug_c2p',rough=.95,spec=.15); mat('rug_c2m','rug_c2m',rough=.95,spec=.15)
mat('mural','mural',rough=.8,spec=.3); mat('quilt','quilt',rough=.8,tile=.6,spec=.3); mat('knit','knit',rough=.95,tile=.35,spec=.1)
mat('oakl','oak',col='#f4ece2',rough=.42,tile=(1.75,1.3)); mat('oakk','oak',col='#d9c4ab',rough=.45,tile=(1.2,.5),grain='z'); mat('oakkH','oak',col='#e7c9a6',rough=.45,tile=(1.2,.5))
mat('kcab',col='#b3aaa1',rough=.4); mat('kstone','stone',col='#d8d2ca',rough=.35,tile=1.2); mat('wbuilt',col='#f1efeb',rough=.38); mat('wgloss',col='#f4f3f0',rough=.2)
mat('panel','linen',col='#e9e6e1',rough=.8,tile=.6,spec=.3); mat('panelc','linen',col='#ece3d6',rough=.8,tile=.6,spec=.3); mat('greyup','weave',col='#a9a7a4',rough=.9,tile=.3,spec=.2)
mat('mirt2',col='#8a8682',rough=.03,metal=1,lm=False,mirror=1); mat('wchair',col='#f2f0ec',rough=.5); mat('ochre','weave',col='#d3ac55',rough=.9,tile=.3,spec=.2)
mat('glasst',col='#eef2f0',rough=.05,lm=False,glass=1); mat('marbleW','marble',rough=.25,tile=1.); mat('bronzeO',col='#5b4836',rough=.35,metal=1,lm=False); mat('taupec','linen',col='#9b8e83',rough=.9,tile=.5,dbl=1)
mat('cush_geo','cush_geo',rough=.9,spec=.2); mat('cush_leaf','cush_leaf',rough=.9,spec=.2)
mat('p_shell',col='#efe8da',rough=.55,lm=False)
# ---------------- helpers
def glowv(x,y0,z0,z1,n,w=.6): # upright light strip
    area((X(x),Y(y0),(z0+z1)/2),n,(0,0,1),z1-z0,.04,w)
def face(x,y,rz,z=0): return xf(T(X(x),Y(y),z)@Rz(rz))   # local x along the wall, local -y into the room
def lampk(x,y,z): # small cordless lamp with a carry loop
    cyl('p_white',X(x),Y(y),z,z+.02,.05,20,col=False); lathe('lamp',[(.052*np.sin(a),z+.075-.05*np.cos(a)) for a in np.linspace(0,np.pi,11)],18,(X(x),Y(y),0),crease=200,col=False); tube('p_wood',[(X(x)+.06*np.cos(a),Y(y),z+.07+.17*np.sin(a)) for a in np.linspace(0,np.pi,14)],.005,6,col=False)
def plantlet(x,y,z,s,seed,pot='p_white',n=46):
    lathe(pot,[(0,z),(.045*s,z),(.055*s,z+.02),(.055*s,z+.10*s),(.05*s,z+.10*s),(0,z+.09*s)],20,(X(x),Y(y),0),col=False); leaves('leaf',(X(x),Y(y),z+.17*s),n,.10*s,.07*s,seed,.8)
def ribv(m,x,y,z,s=1.): # ribbed glass vase
    n=40; prof=[(r*s,z+h*s) for r,h in ((0,0),(.055,0),(.066,.02),(.06,.06),(.07,.09),(.063,.13),(.072,.16),(.064,.2),(.068,.22),(.06,.22))]; lathe(m,prof,26,(X(x),Y(y),0),crease=200,col=False)
def shellf(x,y,z,s,ry=0): # fan shaped shell ornament facing east or west
    th=np.linspace(-1.45,1.45,57); r_=np.linspace(.10,1,8); 
    for sd in(1,-1): patch(np.array([[(X(x)+sd*s*.24*(1-q**2.4)+sd*.010*np.cos(t*28)*q,Y(y)+s*.62*q*np.sin(t)*(1.08-.1*abs(t)),z+s*.22+s*(.9*q*np.cos(t*.95)-.10*q)) for q in r_] for t in th]),'p_shell',flip=sd>0,col=False)
    cyl('p_black',X(x),Y(y),z,z+s*.2,.03,14,col=False)
def blockbox(m,x0,y0,z,w,d,h,col=False): box(m,X(x0),Y(y0),z,X(x0)+w,Y(y0)+d,z+h,.004,col=col)
def bricks(x,y,rz,nx,z0,nz,seed,s=.19,t=.03,sz=.19):
    """wall of square toy bricks, four studs each; local x runs along the wall, faces local -y"""
    r=np.random.default_rng(seed)
    with face(x,y,rz,z0):
        for i in range(nx):
            for j in range(nz):
                m='bteal' if r.random()<.2 else 'bwhite'; box(m,i*s+.0015,-t,j*sz+.0015,(i+1)*s-.0015,0,(j+1)*sz-.0015,.004,k=1,skip='+y',dens=1.1)
                for a in(.25,.75):
                    for b in(.25,.75):
                        with xf(T((i+a)*s,-t,(j+b)*sz)@Rx(90)): lathe(m,[(.036,0),(.036,.018),(.032,.022),(0,.022)],12,crease=60,col=False,dens=1.25)
def rframe(x,yc,w,z0,z1,R,m='bronzeO',r=.008): # rounded rectangle outline in a wall plane x
    y0,y1=Y(yc)-w/2,Y(yc)+w/2; P=[]
    for cx,cz,a0 in ((y1-R,z1-R,0),(y0+R,z1-R,90),(y0+R,z0+R,180),(y1-R,z0+R,270)):
        for a in np.linspace(a0,a0+90,8): P.append((X(x),cx+R*np.cos(np.radians(a)),cz+R*np.sin(np.radians(a))))
    tube(m,P,r,8,closed=True,col=False)

# dining chair from C2P, kids' chair from C4S
def chair(x,y,rz):
    with xf(T(X(x),Y(y))@Rz(rz)): # faces +y local
        blob('wchair',(-.22,-.22,.40),(.22,.22,.48),.04,n=8); blob('wchair',(-.21,-.27,.48),(.21,-.20,.98),.07,n=10)
        for a,b in((-.18,-.17),(.18,-.17),(.18,.18),(-.18,.18)): tube('p_black',[(a,b,.4),(a*1.12,b*1.12,0)],.009,8)
def kidchair(x,y,rz):
    with xf(T(X(x),Y(y))@Rz(rz)): # faces +y
        slab('seat',rrect(-.20,-.19,.20,.20,.10,6),.43,.46,.008)
        with xf(T(0,-.20,.60)@Rx(8)): 
            q=rrect(-.21,0,.21,.19,.09,6); slab_=[(a,b) for a,b in q]
            with xf(Rx(90)): slab('seat',slab_,-.012,.012,.005)
        for a,b in((-.16,-.16),(.16,-.16),(.16,.16),(-.16,.16)): tube('blackm',[(a,b,.43),(a*1.2,b*1.2,0)],.010,8)
        for a in(-.10,.10): tube('blackm',[(a,-.15,.43),(a,-.20,.50),(a,-.21,.68)],.009,8)
# living: C4S open display with bronze rods and glass shelves, on the west wall south of the window
with room('living'):
    with off(1,-25):
        for y in(240,252,265,278,291): cyl('bronze',X(409.5),Y(y),0,2.8,.0085,8); cyl('bronze',X(394),Y(y),.46,2.8,.0085,8)
        for z,a,b in((.92,240,291),(1.36,252,291),(1.80,240,278),(2.22,240,291)): B('glassd',392,a,410,b,z,z+.012,0,col=False); B('bronze',409,a,410.2,b,z-.004,z+.016,.001,col=False)
        shellf(402,247,.46,.0001) if 0 else None
        shellf(402,272,.932,.24); shellf(400,258,.932,.21); ribv('p_smoke',402,284,.46,1.15); ribv('p_brz',403,273.5,.46,1.2); blobs('p_shell',(X(401),Y(256),.46),[(0,0,.06,.06,1),(.02,-.07,.05,.05,1),(0,.08,.07,.07,.9),(.01,.02,.13,.05,1)])
        frame('p_cream','art1',399,258,1.372,.2,.26,90,10); frame('p_black','art2',400,270,1.372,.2,.26,96,10); books(401,284,1.372,[('p_cream',.03),('p_grey',.025)],.2,.15,90)
        books(401,247,1.812,[('p_white',.04),('p_cream',.035)],.24,.17,90); blobs('p_gold',(X(401),Y(264),1.812),[(0,0,.055,.055,1)]); vase('p_smoke',401,272,1.812,.9,1); ribv('p_brz',401,250,2.232,.8); vase('p_black',401,284,2.232,.8,0)

# living: C4S cream sofa, standing free and facing the west wall
with room('living'):
    with off(11,-2):
        # sofa on the east wall
        s0,s1=150,231
        blob('sofa',(X(479),Y(s1-3),.17),(X(508),Y(s0+3),.31),.03,n=8)
        for k in(0,1): ya=s0+4+k*(s1-s0-8)/2; yb=ya+(s1-s0-8)/2; blob('sofa',(X(477.5),Y(yb)+.004,.30),(X(502),Y(ya)-.004,.445),.05,n=12,puff=.016,wr=.002); blob('sofa',(X(498),Y(yb)+.005,.40),(X(505),Y(ya)-.005,.76),.06,n=10)
        blob('sofa',(X(503.5),Y(s1-3),.2),(X(508.4),Y(s0+3),.70),.04,n=8)
        for a in(s0,s1-4): blob('sofa',(X(478.5),Y(a+4),.17),(X(507),Y(a),.60),.04,n=9)
        for x in(480.5,506):
            for y in(s0+2,s1-2): cyl('blackm',X(x),Y(y),0,.18,.009,10)
        for y,m,w,rz in((158,'greyf',.48,-84),(171,'cush_ink',.44,-100),(214,'greyf',.46,-96),(221,'sofa',.46,-88),(205,'cush_ink',.36,-80)): cush(m,X({'cush_ink':494,'greyf':497,'sofa':498.5}[m]),Y(y),.45+w*.47,w,w,.16,rz,-18,col=False)

# master bedroom: C4S travertine bed wall, lit shelves on bronze rods, tub chair
with room('master'):
    with off(115.6,-1):
        ya,yb=131,216
        B('trav',853.2,ya,856,yb,0,2.7,.003,skip='-z+z'); 
        for y in(159.3,187.6): B('p_brown',853.0,y-.12,853.4,y+.12,0,2.7,0,col=False)
        lathe('trav',[(.026+.010*np.cos(z_*2*np.pi/.17),z_) for z_ in np.linspace(0,2.7,220)],14,(X(854.8),Y(216.2),0),crease=200,col=False)
        blob('bed',(X(848.5),Y(215),.06),(X(853.3),Y(133),1.08),.03,n=10); B('led',851.4,134,852.2,214,1.082,1.088,0,col=False); area((X(851),Y(174),1.11),(-.12,0,1),(0,1,0),1.8,.04,1.3)
        bedset(772,138,850,214,h=.50,head=-1,base='umber'); pillows([('pil',842,157,.72,.68,.44,.18,-90,-24),('pil',842,195,.72,.68,.44,.18,-90,-24),('pil',836,159,.70,.64,.42,.17,-92,-30),('pil',836,193,.70,.64,.42,.17,-87,-30),('greyf',828,164,.71,.5,.5,.15,-84,-30),('cush_geo',823,178,.71,.46,.46,.15,-96,-32)])
        blob('throw',(X(770.8),Y(214.9),.25),(X(793),Y(137.1),.566),.05,n=20,puff=.016,wr=.004)
        B('mirt',855.2,219.5,855.8,252,.04,2.5,0,skip='+x-y+y-z+z'); B('bronze',854.8,218.8,856,219.5,0,2.52,.001); B('limew' if 0 else 'fab',853,252,856,254.5,0,2.7,.002,skip='-z+z')
        # west wall: travertine with a ledge and lit shelves, brass return, oak panels
        B('goakV',742,222,754,234.6,0,2.7,.003,skip='-z+z'); B('trav',742,150,746.5,222,0,2.7,.002,skip='-z+z'); B('goakV',742,129.8,748.5,143.5,0,2.7,.003,skip='-z+z')
        P=[]; N=[]
        for a in np.linspace(0,np.pi/2,9): P.append([(X(748.5)-.10+.10*np.cos(a),Y(143.5)-.15*np.sin(a),z) for z in(0,2.7)]); N.append([(np.cos(a),-np.sin(a),0)]*2)
        P=np.array(P); N=np.array(N); patch(P,'brassw',N)
        B('led',746.6,220.6,747.2,221.4,.02,2.66,0,col=False); B('led',746.6,150.8,747.2,151.6,.02,2.66,0,col=False); area((X(748.6),Y(219.4),1.35),(1,.6,0),(0,0,1),2.5,.04,.8); area((X(748.6),Y(153),1.35),(1,-.6,0),(0,0,1),2.5,.04,.8)
        B('travY',746.2,152,752.5,221,.72,.77,.003); B('led',747,153,747.6,220,.708,.715,0,col=False); area((X(750),Y(186),.70),(.2,0,-1),(0,1,0),1.5,.04,.5)
        frame('p_black','art3',750,212,.772,.36,.46,90,9,.02,.03); frame('p_black','art2',750.5,201,.772,.26,.36,90,9,.02,.025)
        for y in(155,176): cyl('bronze',X(751.5),Y(y),.77,2.45,.007,8); cyl('bronze',X(747.4),Y(y),.77,2.45,.007,8)
        for z in(1.16,1.56,1.96): 
            B('goakY',746.6,153.6,752.6,177.4,z,z+.035,.003); tube('bronze',[(X(747.4),Y(154),z+.075),(X(752.4),Y(154),z+.075),(X(752.4),Y(177),z+.075),(X(747.4),Y(177),z+.075)],.005,6,col=False); B('led',747,154.6,747.5,176.4,z-.006,z-.0005,0,col=False); area((X(749),Y(165.5),z-.012),(.15,0,-1),(0,1,0),.5,.03,.3)
        blobs('p_gold',(X(749.6),Y(163),1.995),[(0,0,.07,.07,1.1)]); books(749.6,171,1.195,[('p_cream',.03),('p_black',.05)],.16,.12,90); lathe('p_gold',[(0,1.195),(.04,1.195),(.02,1.3),(.035,1.32)],18,(X(749.6),Y(161),0),col=False)
        tube('p_clay',spline([(X(749.6),Y(173),1.82),(X(749.6),Y(173),1.66),(X(749.6),Y(170),1.625),(X(749.6),Y(167.6),1.66),(X(749.6),Y(167.6),1.74)],6),.02,10,col=False); lathe('p_clay',[(0,1.595),(.045,1.595),(.022,1.72),(0,1.73)],18,(X(749.6),Y(160),0),col=False); tube('p_clay',[(X(749.6),Y(160)+.075*np.cos(a),1.81+.085*np.sin(a)) for a in np.linspace(np.pi,2*np.pi,16)],.018,10,col=False)
        # boucle tub chair with a walnut hoop
        cx,cy=X(761),Y(140); lathe('boucle',[(0,.12),(.17,.12),(.21,.16),(.22,.32),(.205,.42),(.15,.46),(0,.465)],32,(cx,cy,0),crease=200)
        with xf(T(cx,cy)@Rz(40)): tube('p_wood',[(.245*np.cos(a),.02+.10*max(0,np.sin(a)),.31+.30*np.sin(a)) for a in np.linspace(0,2*np.pi,44)],.018,10,col=False)
        for x,y in((762,166),(762,205),(815,150),(815,205),(775,258)): spot(x,y,2.7,.85)

# balcony: C4S shelves on rods, bar table and stool, and the timber planter at the east end
with room('balcony'):
    with off(1,-5):
        for i,(a,b,z) in enumerate(((62,90,2.05),(88,122,1.82),(62,96,1.50),(84,112,1.20),(62,122,.86),(98,126,.48))): # staggered oak shelves on rods
            B('paleoak',391.6,a,402,b,z,z+.03,.003)
        for y in(66,86,106,120): cyl('bronze',X(400.5),Y(y),0,2.8,.006,8)
        for y,h_,s in((114,.18,1.),(108,.12,.8),(102,.1,.8)): lathe('leafd',[(0,1.85),(.035*s,1.86),(.045*s,1.85+h_*.6),(.02,1.85+h_),(0,1.85+h_)],14,(X(396.5),Y(y),0),crease=200,col=False)
        frame('p_white','art2',397,90,1.53,.2,.26,90,10); blobs('p_shell',(X(397),Y(80),1.53),[(0,0,.06,.06,1),(0,.1,.07,.07,1)]); blobs('p_grey',(X(397),Y(70),1.53),[(0,0,.07,.07,1)])
        plantlet(397,70,2.08,.9,3,'p_grey'); vase('p_grey',397,78,2.08,.8,1); plantlet(397,104,1.23,.8,4,'p_smoke'); books(397,92,1.23,[('p_navy',.03),('p_grey',.03)],.2,.14,90)
        vase('p_navy',397,115,.89,1.5,0); plantlet(397,104,.89,1.4,5); plantlet(397,74,.89,1.1,6,'p_grey'); books(397,88,.89,[('p_cream',.03),('p_teal',.03)],.24,.17,90); frame('p_white','art1',397,113,.51,.3,.22,90,12)
        # bar table at the railing, stool, lantern
        slab('paleoak',rrect(X(414),Y(70),X(467),Y(57),.15,8),1.02,1.045,.004); cyl('paleoak',X(462),Y(62),1.26,1.285,.10,30,col=False); cyl('bronze',X(462),Y(62),0,1.26,.009,8)
        for x,y in((419,60),(419,67),(462,67.5),(462,59)): cyl('bronze',X(x),Y(y),0,1.02,.009,8)
        for x in(436,441): lathe('p_black',[(0,1.046),(.02,1.046),(.026,1.10),(.023,1.10)],14,(X(x),Y(63),0),col=False)
        B('p_lime',427,61,434,66,1.046,1.055,.002,col=False)
        with xf(T(X(440),Y(80))): 
            slab('p_black',rrect(-.19,-.16,.19,.16,.07,5),.66,.69,.008)
            for a,b in((-.15,-.12),(.15,-.12),(.15,.12),(-.15,.12)): tube('p_black',[(a,b,.67),(a*1.25,b*1.3,0)],.013,8)
            tube('p_black',[(-.17,-.135,.24),(.17,-.135,.24),(.17,.135,.24),(-.17,.135,.24)],.009,6,closed=True)
        with xf(T(X(407),Y(62))): box('p_black',-.07,-.07,0,.07,.07,.02,.002); box('p_black',-.07,-.07,.24,.07,.07,.26,.002); cyl('p_cream',0,0,.02,.12,.025,14); tube('p_black',[(-.03,0,.26),(-.03,0,.33),(.03,0,.33),(.03,0,.26)],.004,5); [cyl('p_black',a,b,.02,.24,.005,6) for a in(-.065,.065) for b in(-.065,.065)]

with room('balcony'):
    with off(100,-4):
        # timber planter along the east side
        B('paleoak',484.2,56,508.6,106.6,0,.42,.004); B('soil',485.5,57.5,507.5,105.5,.40,.425,0)
        for i,(x,y,r_,n,m,sz) in enumerate(((492,64,.26,170,'leafd',.12),(501,74,.28,190,'leaf',.13),(492,86,.22,160,'leafd',.10),(500,97,.25,180,'leaf',.12),(491,100,.18,130,'leafd',.09))): leaves(m,(X(x),Y(y),.60),n,r_,sz,50+i,.85,-.25)
        for x,y,r_ in((488,76,.09),(497,90,.11),(489,94,.07),(505,86,.08)): blobs('p_grey',(X(x),Y(y),.42),[(0,0,.05,r_,.7)])

# bedroom 3: the C2P leaf and giraffe mural room
with room('bed3'):
    with off(156,18):
        box('mural',X(470.9),Y(222),0,X(471.3),Y(92),2.7,0,skip='-x-y+y-z+z',fit='+x',uvf=lambda u,v:np.stack([1-u,1-v],-1)); 
        B('greyup',471.2,104,474.4,168,.28,1.0,.02); bedset(474,104,555,168,h=.48,head=1,base='dark')
        pillows([('pil',480,121,.70,.62,.42,.17,90,-22),('pil',480,151,.70,.62,.42,.17,90,-22),('cush_leaf',487,136,.68,.42,.38,.15,90,-30)])
        blob('greyup',(X(536),Y(169),.22),(X(556),Y(103),.53),.05,n=12,puff=.01)
        B('oakl',557,110,567,162,0,.42,.004)
        with xf(T(X(562),Y(150),.42)@Rz(90)):
            for a in(-.14,.14):
                for b in(-.10,.10): box('paleoak',a-.012,b-.012,0,a+.012,b+.012,.20,.002,col=False)
            for s_ in(-1,1):
                with xf(T(0,0,.33)@Rx(s_*42)): box('paleoak',-.16,min(0,s_*.17),-.01,.16,max(0,s_*.17),0,.002,col=False)
            blobs('p_brown',(0,0,.0),[(0,0,.06,.05,1),(.06,0,.09,.035,1)])
        ball(562,124,.42,.09,'p_teal'); blobs('p_yel',(X(560),Y(134),.42),[(0,0,.06,.06,1),(0,0,.14,.04,1)])
        slab('rug_bed2' if 0 else 'greyup',rrect(X(500),Y(195),X(556),Y(172),.06,4),.003,.012,.003,under=False,col=False)
        ward(471,198,528,223,n=2)
        for a,b in((471.6,499),(500,527.4)): B('mirror',a,197.2,b,197.6,.06,2.36,0,skip='-y-x+x-z+z',col=False)
        ac('bed3',533,216,568,223,2.28,'-y')
        for x,y in((500,140),(545,140),(520,200)): spot(x,y,2.7,.85)

# bedroom 2: the C2P panelled room with the lit niche
with room('bed2'):
    with off(161.6,19):
        for i in range(5): a=93+i*26; B('panelc',681,a+.12,684,a+25.9,0,2.7,.003,skip='-z+z')
        B('panelc',679.5,93,684,221,1.22,1.27,.003); B('led',679.4,94,680,220,1.215,1.22,0,col=False); area((X(679),Y(157),1.21),(-.3,0,-1),(0,1,0),2.8,.04,.9)
        bedset(602,106,679.5,166,h=.5,head=-1,base='umber'); pillows([('pil',672,121,.72,.62,.42,.17,-90,-22),('pil',672,151,.72,.62,.42,.17,-90,-22),('greyup',665,128,.70,.46,.42,.15,-86,-30),('greyup',665,145,.70,.46,.42,.15,-94,-30)])
        blob('throw' if 0 else 'panel',(X(600),Y(167),.3),(X(618),Y(105),.535),.05,n=14,puff=.012)
        for y in(99,173): slab('marbleW',rrect(X(667),Y(y+5),X(679.5),Y(y-5),.04,3),.46,.52,.004); B('wgloss',668,y-4,679.5,y+4,.38,.46,.003); bottle(674,y,.52,'p_smoke',.5,'p_black',None)
        B('wbuilt',582,174,589,200,0,2.4,.003); 
        for z in(.5,.95,1.4,1.85): B('wgloss',582,174.4,589.4,199.6,z,z+.03,.003,col=False); area((X(584),Y(187),z+.2),(1,0,0),(0,1,0),.55,.35,.35,(1,.86,.7))
        vase('p_red',586,187,.98,.9,2); blobs('p_white',(X(586),Y(187),1.43),[(0,0,.05,.05,1),(0,.05,.05,.05,1),(0,-.05,.05,.05,1),(0,0,.1,.05,1)]); books(586,187,1.88,[('p_cream',.03),('p_grey',.03)],.16,.12,90)
        ward(631,198,684,223,n=2); B('mirror',658,197.2,683.4,197.6,.06,2.36,0,skip='-y-x+x-z+z',col=False)
        slab('greyup',rrect(X(605),Y(192),X(640),Y(172),.06,4),.003,.012,.003,under=False,col=False)
        ac('bed2',587,216,622,223,2.28,'-y')
        for x,y in((615,140),(655,140),(640,200)): spot(x,y,2.7,.85)

loose_end()
# ---------------- shell
C=[]
c=lambda r,*a:C.append((r,)+a)
c('out',300,-20,1000,38,-1,3.2); c('out',606,38,627,74,-1,3.2); c('out',627,38,732,104,-1,3.2); c('out',732,38,740.6,74,-1,3.2); c('out',740.6,38,845.6,104,-1,3.2); c('out',849.6,38,1000,115,-1,3.2); c('out',975.6,38,1000,520,-1,3.2)
c('out',300,100,386,320,-1,3.2); c('out',625,374,736.6,494,-1,3.2); c('out',736.6,420,1000,520,-1,3.2); c('out',850,367,1000,420,-1,3.2); c('out',568,421,623,505,-1,3.2)
HN=2.6
c('balcony',392,43,606,103,0,H); c('balcony',392,103,587,128,0,H); c('balcony',392,128,587,133,0,2.42); c('balcony',392,38,606,43,0,H)   # open to the floor: a glass railing, not a parapet
c('living',392,133,623,294,0,H); c('living',392,294,504,326,0,H); c('living',333,326,504,390,0,HN); c('living',453,390,504,404,0,HN); c('living',533,294,570,298,0,DH)
c('corridor',623,246,811.5,290,0,HC); c('master',815.5,246,849.8,290,0,HC)   # the master's own door stands in the corridor, 0.8 m before the room
c('corridor',689,242,730,246,0,DH); c('corridor',746.6,242,786.6,246,0,DH); c('corridor',811.5,248,815.5,288,0,DH); c('corridor',670,290,704,294,0,DH); c('corridor',746.6,290,787.6,296,0,DH)
c('bed3',627,108,732,242,0,2.7); c('bed2',740.6,108,845.6,242,0,2.7); c('master',854,119,971.6,287,0,2.7); c('bed3',732,162.5,736.4,242,0,2.7); c('master',849.8,162.5,854,287,0,2.7); c('bed4',740.6,296,845.6,414,0,2.7)
c('bed3',627,104,732,108,.06,2.5); c('bed2',740.6,104,845.6,108,.06,2.5); c('master',854,115,971.6,119,.06,2.5); c('bed4',740.6,414,845.6,418,.06,2.5)
c('master',861.6,287,901.6,291,0,DH); c('mbath',854,291,971.6,341,0,HC); c('mbath',854,341,931.6,363,0,HC); c('mbath',903.6,363,929.6,367,1.15,2.15)
c('bath2',627,294,732,366,0,HC); c('bath2',697,366,725,370,1.15,2.15)
c('kitchen',509,298,608,417,0,HC); c('kitchen',453,417,565,458,0,HC); c('kitchen',470,458,508,496,0,HC); c('kitchen',504,301,509,354,1.05,2.2); c('kitchen',504,294,532,298,1.05,2.2); c('kitchen',504,298,509,301,1.05,2.2); c('kitchen',565,421,568,456,.95,2.2)
c('wc',509,462,565,496,0,HC); c('kitchen',512,458,538,462,0,DH); c('hs',386,397,442,496,0,HC); c('kitchen',442,425,453,454,0,DH)
def smat(r,ax,s,p):
    x,y=px(p[0]),py(p[1])
    if ax==2 and s>0:
        if p[2]>.02: return 'quartz_top' if r=='kitchen' else ('winf' if r in('master','bed2','bed3','bed4') else 'white')
        if r=='living':
            if 412<x<536 and 140<y<234: return 'rug_c4l'
            if 392<x<504 and 262<y<330: return 'rug_c2p'
            return 'oakl' if y<326 else 'travH'
        return dict(balcony='tile_beige',corridor='oakl',master='rug_c4m',bed2='oakl',bed3='oakl',bed4='oakl',mbath='floor_tile',bath2='floor_tile',wc='floor_tile',kitchen='floor_tile',hs='floor_tile')[r]
    if ax==2: return 'ceil'
    if r in('mbath','bath2','wc'): return 'stone'
    if r=='kitchen': return 'kstone' if .88<p[2]<1.55 else 'paint'
    if r in('hs','balcony'): return 'paint'
    if r=='living' and y>326: return 'limew'
    if r=='master': return 'fab'
    if r=='bed4': return 'ribw'
    return 'wallc'
# the thin partitions between the bedrooms, and bedroom 4's front wall: not black ("not to be hacked") on the developer's plan
HACKW[:]=[('a',('living','bed3')),('b',('bed3','corridor')),('c',('bed3','bed2')),('d',('bed2','corridor')),('e',('bed2','master')),('f',('bed4','corridor'))]
hack('a','bed3',623,133,627,242,2.7); hack('b','corridor',627,242,736.4,246,HC); hack('c','bed3',736.4,162.5,740.6,242,2.7); hack('d','corridor',740.6,242,845.6,246,HC); hack('e','bed2',845.6,162.5,849.8,242,2.7); hack('f','corridor',740.6,290,845.6,296,HC)
hack('ab','corridor',623,242,627,246,HC); hack('bcd','corridor',736.4,242,740.6,246,HC); hack('de','corridor',845.6,242,849.8,246,HC); hack('df','corridor',811.5,246,815.5,290,HC)   # corners go once every wall that meets there has gone; the master's door hangs between d and f
shell(C,smat,{('living','rug_c4l'):lambda x,y:np.stack([(x-412)/124,(y-140)/248],-1),('living','rug_c2p'):lambda x,y:np.stack([(x-392)/112,(y-262)/224],-1),('master','rug_c4m'):lambda x,y:np.stack([(x-854)/118,(y-119)/158],-1)})
# ---------------- doors, entrance
door('corridor',689,242,730,246); door('corridor',746.6,242,786.6,246); door('corridor',811.5,248,815.5,288); door('corridor',670,290,704,294); door('corridor',746.6,290,787.6,296); door('master',861.6,287,901.6,291)
door('kitchen',512,458,538,462,m=('white','white')); door('kitchen',442,425,453,454,m=('white','white'))
with room('living'):
    main_door('living',333,390-(MDW/2+MDF)*S,1,'dark','pull',hi=False)   # against the south wall of the entrance passage
    for x in(533,570): B('frame',x-1,293.4,x+1,298.6,0,DH,.003,skip='-z')
    B('frameH',532,293.4,571,298.6,DH-.05,DH+.012,.003)
# ---------------- windows and curtains
window('bed3',627,732,106,.06,2.5,[679.5],fin='R'); window('bed2',740.6,845.6,106,.06,2.5,[793],fin='L'); window('master',854,971.6,117,.06,2.5,[912.8],fin='L'); window('bed4',740.6,845.6,416,.06,2.5,[793],s=-1)
pel('master',854,971.6,119,125.5); pel('bed4',740.6,845.6,407.5,414); pel('bed3',627,732,108,114.5); pel('bed2',740.6,845.6,108,114.5)
cur('bed3',628,731,111,'sheer',sd=2); cur('bed2',741.6,844.6,111,'sheer',sd=3)
cur('master',855,970.6,122,'sheer',sd=1); cur('bed4',741.6,844.6,410.5,'sheer',sd=4)
for r,a,b,y in (('bed3',628,640,113),('bed3',719,731,113),('bed2',741.6,753.6,113),('bed2',832.6,844.6,113),('master',855,869,124),('master',957.6,970.6,124),('bed4',741.6,753.6,409),('bed4',832.6,844.6,409)):
    with room(r): curtain(X(a),Y(y),X(b),Y(y),.015,2.6,'taupec',pl=.06,amp=.03,seed=int(a),col=False)
for r,x0,x1,y in (('bath2',697,725,366),('mbath',903.6,929.6,363)):
    with room(r):
        for x in(x0,x1): B('blackm',x-1,y-.2,x+1,y+4,1.13,2.17,.003)
        for z in(1.15,2.15): B('blackm',x0,y-.2,x1,y+4,z-.025,z+.025,.003)
        B('frost',x0,y+1.8,x1,y+2.2,1.15,2.15,0,skip='-x+x-z+z+y',col=False)
with room('kitchen'):
    for y in(421,438.5,456): B('white',564.6,y-.8,568.4,y+.8,.95,2.2,.003)
    for z in(.95,2.2): B('white',564.6,421,568.4,456,z-.02,z+.02,.003)
    B('glass',566.3,421,566.7,456,.95,2.2,0,skip='-y+y-z+z+x',col=False)
    # L of glass: along the foyer side and round the corner to the kitchen door
    B('glass',506.3,296.6,506.7,354,1.05,2.2,0,skip='-y+y-z+z',col=False); B('glass',507.5,295.8,531.4,296.2,1.05,2.2,0,skip='-x+x-z+z',col=False)
    B('bronzeO',505.5,353.4,507.5,354.6,1.05,2.2,.002,col=False); B('bronzeO',505.5,295,507.5,297,1.05,2.2,.002,col=False); B('bronzeO',531.4,295,532,297,1.05,2.2,.002,col=False)
    B('bronzeO',505.5,297,507.5,354,2.18,2.21,.002,col=False); B('bronzeO',507.5,295,531.4,297,2.18,2.21,.002,col=False)
with room('balcony'):
    for x in(392.5,586.5): B('winf',x-1,127.6,x+1,133.4,0,2.42,.003)
    B('winf',392,127.6,587,133.4,2.34,2.42,.003); B('blackm',392,127.8,587,133.2,0,.012,.002,col=False); slider(393.5,585.5,127.6,133.4,6)
    B('railg',392,39.8,606,40.2,.08,1.0,0,skip='-x+x-z+z-y'); B('railk',392,39.2,606,40.8,1.0,1.045,.004); B('white',392,37.5,606,42,0,.09,.003)
    side_rail(606,40.2,74,-1)   # east side open down to the wall above the pipe box; west side is solid wall
    loose_begin()
    for x0 in(520,552):
        with xf(T(X(x0+8),Y(66))@Rz(10 if x0<540 else -10)):
            slab('greyup',rrect(-.30,-.30,.30,.28,.08,5),.30,.40,.03)
            with xf(T(0,.27,.40)@Rx(-14)): box('greyup',-.30,-.04,0,.30,.04,.42,.03,k=3)
            for a,b in((-.26,-.26),(.26,-.26),(.26,.24),(-.26,.24)): tube('blackm',[(a,b,.30),(a*1.1,b*1.1,0)],.011,8)
    cyl('p_black',X(544),Y(62),0,.45,.02,10); cyl('marbleW',X(544),Y(62),.45,.47,.2,30); loose_end()
    for x,y in((425,75),(470,75),(440,115),(545,80),(570,115)): spot(x,y,H,.6)
# ---------------- living: C2P rounded display frames around the window, low ledge, coffee table, study desk in the flexi corner
with room('living'), loose():
    B('ledge',392,134,399,232,.36,.46,.004); B('ledw',393,135,393.6,231,.352,.358,0,col=False); area((X(395),Y(183),.34),(.2,0,-1),(0,1,0),2.2,.05,.7)
    B('wbuilt',392,134,394,159,.46,2.8,.002,skip='-z+z'); B('wbuilt',392,210,394,232,.46,2.8,.002,skip='-z+z')
    rframe(394.2,146.5,.48,.82,2.3,.2); area((X(394.5),Y(146.5),1.56),(1,0,0),(0,1,0),.4,1.2,.4,(1,.84,.66))
    for z in(1.2,1.6,2.0): B('wgloss',394,140,399.5,153,z,z+.03,.004,col=False)
    vase('p_green',396.8,146,1.23,.7,0); blobs('p_shell',(X(396.8),Y(146),1.63),[(0,0,.05,.05,1),(0,.05,.04,.04,1)]); books(396.8,146,2.03,[('p_cream',.03),('p_grey',.03)],.16,.12,90)
    cur('living',394.5,409,214.5,'sheer',sd=7) if 0 else None
    lathe('p_black',[(0,0),(.2,0),(.22,.02),(.17,.36),(0,.36)],32,(X(452),Y(186),0)); lathe('marbleW',[(0,.36),(.40,.36),(.42,.375),(.42,.40),(.40,.415),(0,.415)],48,(X(452),Y(186),0),crease=60)
    lathe('wicker',[(0,.416),(.14,.416),(.16,.45),(.15,.455),(0,.43)],24,(X(448),Y(188),0),col=False); vase('p_black',458,181,.416,.7,2)
    # study corner where the plan shows a flexi space
    slab('wgloss',rrect(X(609),Y(206),X(622.6),Y(158),.05,4),.74,.765,.004)
    for x,y in((610.5,160),(610.5,204),(621.5,160),(621.5,204)): cyl('bronzeO',X(x),Y(y),0,.74,.009,8)
    with xf(T(X(599),Y(182))@Rz(-90)):
        slab('greyup',rrect(-.22,-.2,.22,.22,.08,5),.44,.50,.02)
        with xf(T(0,-.2,.5)@Rx(12)): box('greyup',-.22,-.03,0,.22,.03,.38,.025,k=3)
        for a,b in((-.18,-.16),(.18,-.16),(.18,.17),(-.18,.17)): tube('bronzeO',[(a,b,.44),(a*1.1,b*1.1,0)],.009,8)
    table_lamp(616,165,.765,1); books(616,196,.765,[('p_cream',.03),('p_navy',.02)],.24,.17,80); frame('p_black','art3',622.5,182,1.25,.7,.86,-90,0,.03,.035)
    plantlet(611,226,0,2.2,8,'p_grey',120)
    ac('living',615.5,250,623,284,2.45,face='-x')
    # dining: C4S travertine table on a cone base, C2P white chairs, bronze pendant bar
    tp=rrect(X(398),Y(316),X(464),Y(282),.2,9); slab('travY',tp,.715,.75,.008); slab('umber',rrect(X(401),Y(313),X(461),Y(285),.18,8),.69,.715,.003)
    for x in(414,448): lathe('cone',[(.24,0),(.245,.015),(.14,.40),(.13,.55),(.17,.69)],36,(X(x),Y(299),0))
    for x in(410,431,452): chair(x,276,180); chair(x,322,0)
    ribv('p_brz',426,293,.75,1.1); ribv('p_amber',433,296,.75,.7); lathe('p_wood',[(0,.751),(.14,.752),(.2,.79),(.205,.81),(.19,.81),(0,.78)],30,(X(445),Y(299),0),col=False); blobs('p_red',(X(445),Y(299),.79),[(.05,0,.04,.04,1),(-.04,.03,.04,.04,1),(0,-.05,.04,.04,1)])
    B('bronzeO',405,298.4,457,299.6,1.92,1.96,.003,col=False); B('led',406,298.6,456,299.4,1.915,1.92,0,col=False); area((X(431),Y(299),1.9),(0,0,-1),(1,0,0),1.2,.05,1.6,(1,.8,.6))
    for x in(410,452): tube('bronzeO',[(X(x),Y(299),1.96),(X(x),Y(299),H)],.003,5,col=False)
    # foyer: C4S smoked mirror wall with a floating ledge, store shelves
    B('smoke',338,389.4,452,389.9,.02,2.56,0,skip='-x+x-z+z-y'); B('bronze',337,389,338.4,390,0,2.58,.001); B('bronze',451.6,389,453,390,0,2.58,.001)
    B('ledge',345,376,440,389.4,.44,.54,.004); B('led',346,388.4,439,389,.432,.438,0,col=False); area((X(392),Y(386),.42),(0,.2,-1),(1,0,0),2.2,.05,.6)
    ribv('p_brown',360,382,.54,1.1); ribv('p_brown',366,383.5,.54,.95); lathe('p_cream',[(0,.54),(.07,.54),(.12,.57),(.125,.58),(0,.555)],24,(X(425),Y(382),0),col=False); plantlet(408,382,.54,1.2,11,'p_white')
    for z in(.5,1.0,1.5,2.0): B('wgloss',454,397,503,404,z,z+.025,.003,col=False)
    blockbox('p_cream',458,399,1.025,.3,.12,.22); blockbox('p_grey',480,399,1.525,.36,.12,.18); B('wicker',486,398,500,404,.525,.68,.01,col=False)
    for x,y in((440,160),(500,160),(440,215),(500,215),(560,170),(560,220),(431,286),(360,356),(420,356),(480,356),(478,398)): spot(x,y,H if y<326 else HN,.9)
ac('living',392,262,399.5,296,2.45,face='+x') if 0 else None
# ---------------- corridor: C2P mirror panels between doors
with room('corridor'):
    with loose():
     for a,b in((627,688),(731,745.6),(788,845)): B('mirt',a,246,b,246.6,.04,2.38,0,skip='+y-x+x-z+z',col=False); B('dark',a-.3,245.8,a+.3,246.8,0,2.4,0,col=False)
    for x in(635,680,725,770,815): spot(x,268,HC,1.1)
# ---------------- master: wardrobe, AC, extra light
with room('master'):
    ward(904.6,258,971.6,287,n=3); B('ward',904,258,904.7,287,0,2.7,.001)
ac('master',858,279.5,895,287,2.25,'-y')
# ---------------- bedroom 4: toy brick wall behind the bed, teal desk, zebra rug (C4S children's suite pieces)
with room('bed4'), off(15,8), loose():
    bricks(830.6,290,-90,14,0,13,21)
    bedset(758,360,829.4,405,h=.46,head=-1,base='goak'); pillows([('pil',822,372,.64,.58,.40,.16,-90,-22),('pil',822,394,.64,.58,.40,.16,-90,-22),('cush_ink',815,382,.62,.42,.38,.15,-92,-30)])
    blob('throw',(X(756),Y(406),.25),(X(772),Y(359),.50),.05,n=12,puff=.014)
    B('tealt',729.5,318,746,354,.715,.745,.004)
    for y in(320,352): tube('blackm',[(X(731),Y(y),0),(X(731),Y(y),.715)],.011); tube('blackm',[(X(744),Y(y),0),(X(744),Y(y),.715)],.011)
    table_lamp(736,324,.745); books(737,344,.745,[('p_teal',.03),('p_cream',.03),('p_orange',.025)],.22,.16,90); ball(740,334,.745,.08,'p_orange')
    kidchair(755,336,90)
    z_=[(X(788)+(.42*np.cos(a)*(1+.28*abs(np.cos(2*a))**3)),Y(335)+(.30*np.sin(a)*(1+.5*abs(np.sin(2*a))**4))) for a in np.linspace(0,2*np.pi,60,endpoint=False)]; slab('zebra',z_,.003,.014,.003,under=False,col=False)
    ward(776,288,830,314,n=2,face=1)
    blobs('p_yel',(X(810),Y(318),0),[(0,0,.09,.08,1.2),(-.04,0,.2,.025,1.5),(.04,0,.2,.025,1.5)]); blockbox('p_teal',735,398,0,.28,.18,.26)
    for x,y in((760,330),(800,330),(790,385)): spot(x,y,2.7,.85)
ac('bed4',748,296,783,303,2.28,'+y')
# ---------------- bathrooms: D1 modules mirrored left to right, WC as in C2P
FX=np.diag([-1.,1,1,1])
with xf(T(659.6/S,0)@FX):
    with off(0,6): mbath()
with xf(T(649/S,0)@FX):
    with off(0,9): bath2()
with room('mbath'):
    B('stone',954,293,959,341,0,.9,.002) if 0 else None
with room('wc'), off(0,9):
    toilet(565,470,90); box('ceramic',X(513),Y(487),.78,X(529),Y(479.5),.90,.02,k=3); tube('chrome',spline([(X(521),Y(486.4),.9),(X(521),Y(486.4),.98),(X(521),Y(483),.99)],5),.011,8)
    B('mirror',513,486.4,529,486.8,1.15,1.85,0,skip='-y-x+x-z+z',col=False); spot(537,470,HC,1.4)
# ---------------- kitchen: C2P oak uppers and greige base, sink under a glass window to the foyer
with room('kitchen'), off(0,9):
    W=(1,.86,.7)
    B('kcab',509,291,533,404,.1,.86,.002); B('dark',509,291,532.4,404,0,.1,.002)
    for y in(310,326,345,364,384): B('dark',532.8,y-.1,533.2,y+.1,.1,.86,0,col=False)
    sy0,sy1=303,331
    for a,b,c_,d in((509,291,534.5,sy0),(509,sy1,534.5,404),(509,sy0,512.5,sy1),(529,sy0,534.5,sy1)): B('quartz_top',a,b,c_,d,.86,.9,.0)
    for a,b,c_,d in((512.5,sy0,513,sy1),(528.5,sy0,529,sy1),(512.5,sy0,529,sy0+.5),(512.5,sy1-.5,529,sy1)): B('steel',a,b,c_,d,.70,.895,0)
    B('steel',512.5,sy0,529,sy1,.695,.70,0); tube('chrome',spline([(X(510.5),Y(317),.9),(X(510.5),Y(317),1.2),(X(512.5),Y(317),1.27),(X(516.5),Y(317),1.24),(X(517.5),Y(317),1.16)],6),.011,10); cyl('chrome',X(510.5),Y(317),.9,.95,.02,16)
    for a,b in((345,374),(374,404)): B('oakk',509,a+.12,523,b-.12,1.55,2.4,.002)
    B('ledw',518,346,519,403,1.542,1.548,0,col=False); area((X(515),Y(375),1.53),(-.2,0,-1),(0,1,0),1.3,.03,.7,W)
    with loose(): bottle(513,295,.9,'p_green',.8,'p_black'); lathe('p_wood',[(0,.901),(.1,.902),(.12,.93),(0,.92)],24,(X(516),Y(390),0),col=False)
    B('oakk',575,290,607,322,2.0,2.4,.003)   # cabinet over the fridge space (fridge not supplied)
    with loose(): B('oakk',575,290,607,322,0,2.0,.003); B('dark',574.6,306,575,306.2,.05,2.35,0,col=False); B('steel',574,303,574.8,309,.95,1.45,.003,col=False)
    B('dark',583.5,322,608,404,0,.1,.002)
    for a,b in((322,346),(346,382),(382,404)): B('kcab',583,a+.12,608,b-.12,.1,.86,.002)
    B('quartz_top',582,322,608,404,.86,.9,.004); B('p_black',586,348,604,381,.9,.907,.003)
    for y,rr in((356,.085),(372,.1)):
        cyl('steel',X(595),Y(y),.907,.92,rr*.55,20)
        for a in range(4): an=a*np.pi/2+.4; tube('blackm',[(X(595)+.03*np.cos(an),Y(y)+.03*np.sin(an),.945),(X(595)+rr*1.25*np.cos(an),Y(y)+rr*1.25*np.sin(an),.945),(X(595)+rr*1.25*np.cos(an),Y(y)+rr*1.25*np.sin(an),.91)],.006,6)
    B('p_black',582.6,348.5,583.1,380.5,.12,.72,.002,col=False); B('steel',582.2,349,583,380,.68,.70,.002,col=False)
    for a,b in((322,348),(348,381),(381,404)): B('oakk',593.5,a+.12,608,b-.12,1.55,2.4,.002)
    B('p_black',592.5,348.5,608,380.5,1.5,1.55,.003); B('ledw',598,323,599,403,1.542,1.548,0,col=False); area((X(600),Y(362),1.53),(.2,0,-1),(0,1,0),1.8,.03,.9,W)
    with loose(): vase('p_cream',600,330,.9,.8,1); bottle(602,395,.9,s=.9,cap='p_white')
    B('white',471,456,507,486,0,.85,.01)
    with xf(T(X(489),Y(455.8),.42)@Rx(90)): cyl('p_grey',0,0,0,.012,.2,28,col=False); cyl('p_black',0,0,.012,.02,.16,28,col=False)
    B('quartz_top',470,455,508,487,.86,.89,.003)
    with loose(): blob('towel',(X(475),Y(484),.89),(X(490),Y(470),.97),.025,n=4,col=False)
    for y in(418,424): tube('steel',[(X(455),Y(y),2.16),(X(563),Y(y),2.16)],.010,10,col=False)
    for x,y in((545,310),(545,365),(520,425),(490,470)): spot(x,y,HC,.9,col=W)
# ---------------- household shelter: C2P walnut shelves
with room('hs'), off(0,11), loose():
    B('wbuilt',386,402,406,485,0,.86,.003); B('quartz_top',386,402,406.5,485,.86,.89,.003)
    for z in(1.25,1.65,2.05): B('walnut',386,402,402,485,z,z+.03,.003)
    B('wicker',388,410,398,424,.89,1.02,.012,col=False); vase('p_cream',394,440,1.28,.9,1); books(394,460,1.68,[('p_cream',.04),('p_white',.04)],.24,.18,90); ball(425,470,0,.1,'p_teal')
    spot(420,425,HC,2.4,col=(1,.86,.7)); spot(420,465,HC,2.0,col=(1,.86,.7))
# ---------------- daylight portals
D_=(.78,.9,1.0)
for x0,x1,y in((628,731,110),(741.6,844.6,110),(855,970.6,121)): area(((X(x0)+X(x1))/2,Y(y),1.25),(0,-1,0),(1,0,0),(x1-x0)/S,2.4,1.,D_,True)
area((X(793),Y(412),1.25),(0,1,0),(1,0,0),2.4,2.4,1.,D_,True); area((X(500),Y(45),1.45),(0,-1,0),(1,0,0),4.8,2.5,2.,D_,True); area((X(394),Y(184.5),1.55),(1,0,0),(0,1,0),1.1,1.8,.7,D_,True)
area((X(711),Y(364),1.65),(0,1,0),(1,0,0),.65,1.,.6,D_,True); area((X(916.6),Y(361),1.65),(0,1,0),(1,0,0),.6,1.,.6,D_,True); area((X(563),Y(438.5),1.6),(-1,0,0),(0,1,0),.75,1.2,.6,D_,True)
RC=dict(living=(333,133,623,404),balcony=(392,38,606,133),corridor=(623,242,854,296),bed3=(627,104,732,246),bed2=(740.6,104,845.6,246),master=(854,115,971.6,291),bed4=(740.6,290,845.6,418),mbath=(854,287,971.6,367),bath2=(627,290,732,370),kitchen=(453,294,608,496),wc=(509,458,565,496),hs=(386,393,453,496))
PC=dict(living=(480,250),balcony=(490,90),corridor=(735,268),bed3=(675,200),bed2=(793,200),master=(890,245),bed4=(775,330),mbath=(900,320),bath2=(700,320),kitchen=(555,360),wc=(540,479),hs=(420,450))
GRID=(16.,11.6); SPAN=17.5; START=(480,250)
