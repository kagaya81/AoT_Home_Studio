# Type E1, 126 sqm: five bedrooms (master and junior master), living and dining along the balcony, dry and wet kitchens.
# Walls follow the owners' studio model (Annex B3): its west half matches the D4P dimensioned plan (living 5.5 x 3.8 m,
# bedrooms 2.5 x 3.2 m, dry kitchen 3.2 x 2.3 m, wet kitchen and yard), with the junior master and master to the east. No showflat, so it mixes: the D1 marble TV wall and sofa (both turned round),
# the C2P glass dining set, the library's Rivelle dry kitchen, C4S greige wet kitchen and balcony, the D1 master (mirrored),
# the C2P mural and panelled bedrooms, D1's bedroom 3, the D2F brick-wall bedroom as the junior master, and D1 bathrooms.
import geo
geo.OY[0]=510
from rooms import *
from library import *
pillow.__defaults__=(12,True,.001,2.6)
FX=np.diag([-1.,1,1,1])
mat('screen',col='#0c0d10',rough=.07,lm=False)
# ---- finishes borrowed from scene_c2p.py and scene_c4s.py ----
mat('wallc','weavewall',rough=.85,tile=1.6,spec=.3); mat('rug_c2p','rug_c2p',rough=.95,spec=.15); mat('rug_c2m','rug_c2m',rough=.95,spec=.15)
mat('mural','mural',rough=.8,spec=.3); mat('quilt','quilt',rough=.8,tile=.6,spec=.3); mat('knit','knit',rough=.95,tile=.35,spec=.1)
mat('oakl','oak',col='#f4ece2',rough=.42,tile=(1.75,1.3)); mat('oakk','oak',col='#d9c4ab',rough=.45,tile=(1.2,.5),grain='z'); mat('oakkH','oak',col='#e7c9a6',rough=.45,tile=(1.2,.5))
mat('kcab',col='#b3aaa1',rough=.4); mat('kstone','stone',col='#d8d2ca',rough=.35,tile=1.2); mat('wbuilt',col='#f1efeb',rough=.38); mat('wgloss',col='#f4f3f0',rough=.2)
mat('panel','linen',col='#e9e6e1',rough=.8,tile=.6,spec=.3); mat('panelc','linen',col='#ece3d6',rough=.8,tile=.6,spec=.3); mat('greyup','weave',col='#a9a7a4',rough=.9,tile=.3,spec=.2)
mat('mirt2',col='#8a8682',rough=.03,metal=1,lm=False,mirror=1); mat('wchair',col='#f2f0ec',rough=.5); mat('ochre','weave',col='#d3ac55',rough=.9,tile=.3,spec=.2)
mat('glasst',col='#eef2f0',rough=.05,lm=False,glass=1); mat('marbleW','marble',rough=.25,tile=1.); mat('bronzeO',col='#5b4836',rough=.35,metal=1,lm=False); mat('taupec','linen',col='#9b8e83',rough=.9,tile=.5,dbl=1)
mat('cush_geo','cush_geo',rough=.9,spec=.2); mat('cush_leaf','cush_leaf',rough=.9,spec=.2)
mat('p_shell',col='#efe8da',rough=.55,lm=False)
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
mat('bronze',col='#62513f',rough=.34,metal=1,lm=False); mat('frame','greyoak',col='#bdb3a9',rough=.42,tile=(1.2,.4),grain='z'); mat('frameH','greyoak',col='#bdb3a9',rough=.42,tile=(1.2,.4))
mat('wicker','weave',col='#c4ab88',rough=.8,tile=.05); mat('p_brz',col='#80613f',rough=.16,metal=.35,lm=False); mat('blindr',col='#d6cabd',rough=1,lm=False,sheer=.66)
C=[]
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
S_=.19; LZ=1.87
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
def rframe(x,yc,w,z0,z1,R,m='bronzeO',r=.008):
    y0,y1=Y(yc)-w/2,Y(yc)+w/2; P=[]
    for cx,cz,a0 in ((y1-R,z1-R,0),(y0+R,z1-R,90),(y0+R,z0+R,180),(y1-R,z0+R,270)):
        for a in np.linspace(a0,a0+90,8): P.append((X(x),cx+R*np.cos(np.radians(a)),cz+R*np.sin(np.radians(a))))
    tube(m,P,r,8,closed=True,col=False)
C=[]
c=lambda r,*a:C.append((r,)+a)
# plan pixels at 42 px/m: x = 392 from the living room's west wall, y = 133 at the balcony door line
c('out',300,-20,1200,38,-1,3.2); c('out',606,38,627,74,-1,3.2); c('out',627,38,732,104,-1,3.2); c('out',732,38,740.6,74,-1,3.2); c('out',740.6,38,845.6,104,-1,3.2); c('out',849.6,38,1200,116,-1,3.2)
c('out',300,38,388,326,-1,3.2); c('out',300,330,366,520,-1,3.2); c('out',366,395,474,520,-1,3.2); c('out',474,496,545,520,-1,3.2); c('out',541,494,1200,520,-1,3.2)
c('out',625,374,736.6,494,-1,3.2); c('out',736.6,376,850,520,-1,3.2); c('out',850,431,1200,520,-1,3.2); c('out',962,373,1200,520,-1,3.2); c('out',1047,347,1200,373,-1,3.2); c('out',1088,38,1200,520,-1,3.2)
HN=2.6
c('balcony',392,43,606,103,0,H); c('balcony',392,103,587,128,0,H); c('balcony',392,128,587,133,0,2.42); c('balcony',392,38,606,43,0,H)   # open to the floor: a glass railing, not a parapet
c('living',392,133,623,294,0,H); c('dry',392,294,527,391,0,HN); c('dry',370,330,392,391,0,HN)
c('corridor',623,246,925,290,0,HC); c('master',929,246,967,290,0,HC); c('corridor',689,242,730,246,0,DH); c('corridor',746.6,242,786.6,246,0,DH); c('corridor',858,242,898,246,0,DH); c('corridor',925,248,929,288,0,DH)
c('corridor',670,290,704,294,0,DH); c('corridor',858,290,898,294,0,DH); c('master',972,289,1012,294,0,DH); c('jmaster',845.6,298,854,331,0,DH)
c('bed5',627,108,732,242,0,2.7); c('bed3',740.6,108,845.6,242,0,2.7); c('bed4',854,120,958,242,0,2.7); c('master',967,120,1084,289,0,2.7); c('master',962,162.5,967,246,0,2.7); c('bed5',732,162.5,736.4,242,0,2.7); c('bed4',849.8,162.5,854,242,0,2.7)   # past the columns the partitions are 100 mm
c('bed5',627,104,732,108,.06,2.5); c('bed3',740.6,104,845.6,108,.06,2.5); c('bed4',854,116,958,120,.06,2.5); c('master',967,116,1084,120,.06,2.5)
c('jmaster',854,294,958,427,0,2.7); c('jmaster',854,427,958,431,.06,2.5); c('jbath',740.6,294,845.6,368,0,HC); c('jbath',807,368,833,372,1.15,2.15)
c('mbath',967,294,1084,343,0,HC); c('mbath',967,343,1043,365,0,HC); c('mbath',1014,365,1040,369,1.15,2.15)
c('bath2',627,294,732,366,0,HC); c('bath2',697,366,725,370,1.15,2.15)
c('kitchen',530.6,298,623,391,0,HC); c('kitchen',545,391,620.6,450,0,HC); c('kitchen',545,450,584,490,0,HC); c('kitchen',530.6,294,585,298,.95,2.3); c('kitchen',527,294,530.6,321,.95,2.3); c('kitchen',527,322,530.6,360,0,DH)
c('wc',588,454,620.6,490,0,HC); c('wc',592,450,615,454,0,DH); c('hs',478,393,535,492,0,2.6); c('kitchen',535,405,545,440,0,DH); c('kitchen',620.6,400,624.6,440,.95,2.2)
def smat(r,ax,s,p):
    x,y=px(p[0]),py(p[1])
    if ax==2 and s>0:
        if p[2]>.02: return 'quartz_top' if r in('kitchen','dry') else ('winf' if r in('master','bed3','bed4','bed5','jmaster') else 'white')
        if r=='living': return 'rug_c4l' if 400<x<500 and 145<y<241 else 'goak'
        return dict(balcony='tile_beige',dry='floor_tile',corridor='goak',master='rug_master',bed5='oakl',bed3='oakY',bed4='oakl',jmaster='oakl',jbath='floor_tile',mbath='floor_tile',bath2='floor_tile',wc='floor_tile',kitchen='floor_tile',hs='floor_tile')[r]
    if ax==2: return 'ceil'
    if r in('mbath','bath2','wc','jbath'): return 'stone'
    if r=='kitchen': return 'kstone' if .88<p[2]<1.55 else 'paint'
    if r in('hs','balcony'): return 'paint'
    if r in('dry','living','corridor'): return 'limew'
    if r=='jmaster': return 'ribw'
    if r in('bed3','master'): return 'linen'
    return 'wallc'
# the thin partitions between the bedrooms and the junior master's front wall, marked yellow on a marked-up sales plan
HACKW[:]=[('a',('living','bed5')),('b',('bed5','corridor')),('c',('bed5','bed3')),('d',('bed3','corridor')),('e',('bed3','bed4')),('f',('bed4','corridor')),('g',('bed4','master')),('h',('jmaster','corridor'))]
hack('a','bed5',623,133,627,242,2.7); hack('b','corridor',627,242,736.4,246,HC); hack('c','bed5',736.4,162.5,740.6,242,2.7); hack('d','corridor',740.6,242,845.6,246,HC); hack('e','bed3',845.6,162.5,849.8,242,2.7); hack('f','corridor',849.8,242,958,246,HC); hack('g','bed4',958,162.5,962,242,2.7); hack('h','corridor',854,290,958,294,HC)
hack('ab','corridor',623,242,627,246,HC); hack('bcd','corridor',736.4,242,740.6,246,HC); hack('def','corridor',845.6,242,849.8,246,HC); hack('fg','corridor',958,242,962,246,HC); hack('fh','corridor',925,246,929,290,HC)   # corners go once every wall that meets there has gone; the master's door hangs between f and h
shell(C,smat,{('living','rug_c4l'):lambda x,y:np.stack([(x-400)/100,(y-145)/96],-1),('master','rug_master'):lambda x,y:np.stack([(1084-x)/117,(y-116)/173],-1)})
# ---------------- doors, entrance
door('corridor',689,242,730,246); door('corridor',746.6,242,786.6,246); door('corridor',858,242,898,246); door('corridor',925,248,929,288); door('corridor',670,290,704,294); door('corridor',858,290,898,294)
door('master',972,289,1012,294); door('jmaster',845.6,298,854,331); door('kitchen',535,405,545,440,m=('white','white')); door('wc',592,450,615,454,w=1.5)
with room('dry'):  # front door on the west wall of the entrance nook
    main_door('dry',370,361,1,'dark','pull',hi=True)
# ---------------- windows and curtains
window('bed5',627,732,106,.06,2.5,[679],fin='R'); window('bed3',740.6,845.6,106,.06,2.5,[793],fin='L'); window('bed4',854,958,118,.06,2.5,[906],fin='L'); window('master',967,1084,118,.06,2.5,[1006,1045],fin='L'); window('jmaster',854,958,429,.06,2.5,[906],s=-1)
pel('bed5',627,732,108,114.5); pel('bed3',740.6,845.6,108,114.5); pel('bed4',854,958,120,126.5); pel('master',967,1084,120,126.5); pel('jmaster',854,958,420.5,427)
cur('bed5',628,731,111,'sheer',sd=2); cur('bed3',741.6,844.6,111,sd=3); cur('bed4',855,957,123.5,'sheer',sd=5); cur('master',968,1083,123.5,sd=1); cur('jmaster',855,957,423.5,'sheer',sd=4)
for r,a,b,y,m in (('bed5',628,640,113,'taupec'),('bed5',719,731,113,'taupec'),('bed3',797,809,113,'sheer'),('bed4',855,867,125,'taupec'),('bed4',945,957,125,'taupec'),('master',1013,1027,125,'sheer'),('jmaster',855,867,422,'taupec'),('jmaster',945,957,422,'taupec')):
    with room(r): curtain(X(a),Y(y),X(b),Y(y),.015,2.6,m,pl=.06,amp=.03,seed=int(a),col=False)
for r,x0,x1,y in (('bath2',697,725,366),('jbath',807,833,368),('mbath',1014,1040,365)):
    with room(r):
        for x in(x0,x1): B('blackm',x-1,y-.2,x+1,y+4,1.13,2.17,.003)
        for z in(1.15,2.15): B('blackm',x0,y-.2,x1,y+4,z-.025,z+.025,.003)
        B('frost',x0,y+1.8,x1,y+2.2,1.15,2.15,0,skip='-x+x-z+z+y',col=False)
with room('kitchen'):
    for y in(400,420,440): B('white',620.2,y-.8,624.6,y+.8,.95,2.2,.003)
    for z in(.95,2.2): B('white',620.2,400,624.6,440,z-.02,z+.02,.003)
    B('glass',622.4,400,622.8,440,.95,2.2,0,skip='-y+y-z+z+x',col=False)
with room('balcony'):
    for x in(392.5,586.5): B('winf',x-1,127.6,x+1,133.4,0,2.42,.003)
    B('winf',392,127.6,587,133.4,2.34,2.42,.003); B('blackm',392,127.8,587,133.2,0,.012,.002,col=False); slider(393.5,585.5,127.6,133.4,6)
    B('railg',392,39.8,606,40.2,.08,1.0,0,skip='-x+x-z+z-y'); B('railk',392,39.2,606,40.8,1.0,1.045,.004); B('white',392,37.5,606,42,0,.09,.003)
    side_rail(606,40.2,74,-1)   # east side open down to the wall above the pipe box; west side is solid wall
# ---------------- balcony: C4S oak shelves, bar table, stool, lantern and timber planter
with room('balcony'), loose():
    with off(1,-4):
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
        # timber planter along the east side
        B('paleoak',484.2,56,508.6,106.6,0,.42,.004); B('soil',485.5,57.5,507.5,105.5,.40,.425,0)
        for i,(x,y,r_,n,m,sz) in enumerate(((492,64,.26,170,'leafd',.12),(501,74,.28,190,'leaf',.13),(492,86,.22,160,'leafd',.10),(500,97,.25,180,'leaf',.12),(491,100,.18,130,'leafd',.09))): leaves(m,(X(x),Y(y),.60),n,r_,sz,50+i,.85,-.25)
        for x,y,r_ in((488,76,.09),(497,90,.11),(489,94,.07),(505,86,.08)): blobs('p_grey',(X(x),Y(y),.42),[(0,0,.05,r_,.7)])
        B('umber',405,112,470,131,.001,.012,.003,skip='-z',col=False)
        for x,y in((425,75),(465,75),(440,115)): spot(x,y,H,.6)
    for x,y,s in((560,55,1.2),(595,60,1.0),(575,115,.9)): lathe('p_grey',[(0,0),(.16*s,0),(.18*s,.42*s),(.17*s,.42*s),(0,.40*s)],24,(X(x),Y(y),0)); leaves('leafd' if s>1 else 'leaf',(X(x),Y(y),.65*s),150,.26*s,.11,int(x),.85,-.2)
    for x,y in((540,75),(580,95)): spot(x,y,H,.6)
# ---------------- living: D1 marble TV wall and D1 sofa, both turned round; C2P coffee table and glass dining
with xf(T(620.6/S,0)@FX), loose():
    with room('living'):
        with off(0,-4):
            # TV wall: marble slab between two lit niches
            xb=868.6; dp=9.5
            for a,b in((138,141),(164,168),(226,230),(262,267)): pil(xb,a,b)
            niche(xb,141,164,[.45,.95,1.45]); niche(xb,230,262,[.45,.98,1.62])
            B('marble',xb-3,168,xb,226,0,2.45,.002,skip='+x-y+y-z+z'); B('plaster',xb-dp-.5,137.5,xb+.4,267.5,2.39,2.80,.003,skip='+z')
            B('led',xb-4.2,169,xb-3.6,225,2.39,2.396,0,col=False); area((X(xb-5),Y(197),2.38),(.12,0,-1),(0,1,0),1.2,.05,1.)
            B('screen',xb-4.6,170.5,xb-3.2,223.5,.92,1.63,.004,col=False); B('p_black',xb-4.2,170.2,xb-3,223.8,.915,1.635,.004,col=False)
            B('walnut',xb-dp,168.3,xb-3,225.7,.30,.52,.004); B('bronze',xb-dp-.3,168.3,xb-dp+.2,225.7,.40,.412,.001,col=False); B('led',xb-dp+1.5,170,xb-dp+2,224,.293,.298,0,col=False); area((X(xb-6),Y(197),.29),(0,0,-1),(0,1,0),1.2,.05,.5)
            xo=864.5
            vase('p_gold',xo,152,1.48,.9,1); vase('p_teal',xo,158,1.48,.8,0); leaves('p_gold',(X(xo),Y(153),1.04),50,.075,.055,31); vase('p_black',xo,152,.48,1.2,2)
            blobs('p_white',(X(xo),Y(246),1.01),[(0,-.09,.08,.075,1.1),(0,.07,.09,.07,1.3),(0,-.02,.19,.065,1.5),(0,-.07,.27,.055,1.1),(0,.06,.24,.045,1.3)])
            for i in range(16): a=np.pi*(i+.5)/16; tube('p_white',[(X(xo),Y(246)+.15*np.cos(a),1.70),(X(xo)+.02,Y(246)+.17*np.cos(a),1.68+.2*np.sin(a))],.006,5,col=False)
            for i,(h,mm) in enumerate(((.2,'p_cream'),(.23,'p_teal'),(.18,'p_red'),(.22,'p_grey'),(.2,'p_navy'))): B(mm,862,236+i*1.4,868,237.2+i*1.4,.48,.48+h,.002,col=False)
            blobs('p_gold',(X(xo),Y(254),.48),[(0,0,.06,.06,1)]); vase('p_smoke',xo-.5,178,.52,.9,2)
with xf(T(516.5/S,0)@FX):
    with off(0,1.5): sofa()
with room('living'), loose():
    lathe('p_black',[(0,0),(.2,0),(.22,.02),(.17,.36),(0,.36)],32,(X(425),Y(193),0)); lathe('marbleW',[(0,.36),(.40,.36),(.42,.375),(.42,.40),(.40,.415),(0,.415)],48,(X(425),Y(193),0),crease=60)
    lathe('wicker',[(0,.416),(.14,.416),(.16,.45),(.15,.455),(0,.43)],24,(X(421),Y(195),0),col=False); vase('p_black',431,188,.416,.7,2)
    with xf(T(X(556),Y(193))@Rz(90)@T(-X(833.5),-Y(307.5))):
        # dining for six: C2P glass top on twin marble pedestals with white chairs, under the bronze bar light
        slab('glass',rrect(X(801),Y(321),X(866),Y(294),.14,9),.73,.75,.006,col=False)
        for x in(817,850): lathe('marbleW',[(0,0),(.22,0),(.23,.03),(.12,.07),(.09,.70),(.14,.725),(0,.725)],32,(X(x),Y(307.5),0))
        for x in(813,833.5,854): chair(x,286,180); chair(x,329,0)
        lathe('p_wood',[(0,.751),(.14,.752),(.2,.79),(.205,.81),(.19,.81),(0,.78)],30,(X(833.5),Y(307.5),0),col=False); blobs('p_red',(X(833.5),Y(307.5),.79),[(.05,0,.04,.04,1),(-.04,.03,.04,.04,1),(0,-.05,.04,.04,1)])
        vase('glass',853,304,.751,.8,1); leaves('leaf',(X(853),Y(304),1.0),26,.09,.06,6,.6)
        B('bronze',808,306.6,859,308.4,1.80,1.835,.004,col=False); B('led',809,306.9,858,308.1,1.793,1.7995,0,col=False); area((X(833.5),Y(307.5),1.785),(0,0,-1),(1,0,0),1.15,.04,2.2)
        for x in(814,853): tube('bronze',[(X(x),Y(307.5),1.83),(X(x),Y(307.5),H)],.004,6,col=False)
    lathe('p_grey',[(0,0),(.16,0),(.18,.46),(.17,.46),(0,.44)],24,(X(614),Y(142),0)); leaves('leafd',(X(614),Y(142),1.0),160,.30,.12,54,.85,-.2)
    frame('bronze','art1',622.4,205,1.4,.9,.65,-90,0,.02,.02)
    for x,y in((420,155),(420,235),(470,270),(520,155),(520,235),(595,155),(595,235),(560,275)): spot(x,y,H,.95)
ac('living',430,133,465,141.5,2.5,'+y')
# ---------------- dry kitchen (library, after the Rivelle E1 showflat) and wet kitchen in C4S greige
# a framed doorway behind it into the wet kitchen, whose sink sits under a clear glass window onto the dining area,
# and tall units on the back wall: fridge, bronze-mirror cabinet, and a lit glassware niche over drawers
with room('dry'):
    with off(19,10):
        peninsula(440,285,504,307,front='-y',waterfall='-x')
        loose_begin()
        lathe('p_wood',[(0,.901),(.17,.901),(.18,.915),(.17,.92),(0,.912)],32,(X(470),Y(296),0),col=False)
        lathe('glass',[(0,.915),(.05,.915),(.065,.98),(.045,1.08),(.02,1.13),(.022,1.2),(0,1.2)],20,(X(467),Y(295),0),col=False)
        for dx in(3.2,5.2): lathe('p_smoke',[(0,.915),(.028,.915),(.03,.99),(0,.98)],14,(X(470+dx),Y(298),0),col=False)
        lathe('p_white',[(0,.901),(.06,.901),(.13,.95),(.135,.96),(0,.93)],28,(X(452),Y(298),0),col=False); blobs('p_lime',(X(452),Y(298),.95),[(.04,0,.035,.035,1),(-.03,.03,.035,.035,1),(0,-.04,.035,.035,1)])
        loose_end()
    cove(392,294,527,294,HN-.02,face='-y')
    with off(23,1):
        B('dark',440,369,503,390,0,.08,.002)
        B('greigeL',440.3,369.5,461,390,2.0,2.4,.002)   # cabinet over the fridge space (fridge not supplied)
        with loose(): B('greigeL',440.3,369.5,461,390,.08,2.0,.002); B('steel',459.4,368.6,460,369.5,.9,1.65,.002,col=False); B('dark',440.5,369.2,460.8,369.6,1.64,1.646,0,col=False)
        B('greigeL',461.3,375,482,390,.08,1.62,.002); B('mirt2',461.6,374.4,481.7,375,.1,1.6,0,skip='-y-x+x-z+z'); B('frameK',471.4,374.2,471.9,375,.1,1.6,.001,col=False)
        for x in(461.4,481.6): B('frameK',x-.3,374.2,x+.3,375,.08,1.62,.001,col=False)
        B('greigeL',461.3,369.5,503,390,1.62,2.4,.002); B('dark',471.5,369.2,471.8,369.6,1.64,2.38,0,col=False); B('dark',482,369.2,482.3,369.6,1.64,2.38,0,col=False); B('dark',492.5,369.2,492.8,369.6,1.64,2.38,0,col=False)
        B('greigeL',482.3,369.5,503,390,.08,.95,.002); B('quartzW',481.9,369,503,390,.95,.98,.003)
        for z in(.36,.65): B('dark',482.5,369.2,502.8,369.6,z-.004,z+.004,0,col=False)
        B('greigeD',482.3,388,503,390,.98,1.62,.002); B('wgloss',482.3,376,503,390,1.31,1.33,.002,col=False); B('ledw',483.3,370.5,502,389,1.614,1.619,0,col=False); area((X(492.6),Y(380),1.61),(0,0,-1),(1,0,0),.4,.4,.5,(1,.86,.7))
        loose_begin()
        for i,x in enumerate((486,490,494,498)): lathe('glass',[(0,1.33),(.03,1.33),(.006,1.34),(.005,1.45),(.035,1.49),(.036,1.57),(0,1.57)],16,(X(x),Y(382),0),col=False)
        lathe('glass',[(0,.98),(.05,.98),(.065,1.05),(.045,1.15),(.02,1.2),(.022,1.27),(0,1.27)],20,(X(488),Y(380),0),col=False); bottle(498,381,.98,'p_green',.85,'p_black')
        loose_end()
    # entrance: low shoe cabinet with a smoked mirror over it on the south wall
    loose_begin()
    B('smoke',395,390.5,460,391,.95,2.4,0,skip='-y-x+x-z+z'); B('wbuilt',395,380,460,391,.12,.92,.003); B('dark',395.5,379.6,459.5,380.2,0,.12,.002); B('wgloss',394.6,379.4,460.4,391,.92,.95,.003)
    ribv('p_brown',402,385,.95,1.1); lathe('p_cream',[(0,.95),(.07,.95),(.12,.98),(.125,.99),(0,.965)],24,(X(450),Y(385),0),col=False)
    loose_end()
    for x,y in((382,360),(420,340),(420,372),(470,340),(500,355),(505,380)): spot(x,y,HN,.95)
# ---------------- wet kitchen: sink run under the glass window onto the dining area, hob run on the east wall, yard with washer, WC and the store
with room('kitchen'):
    W=(1,.86,.7)
    for y in(323.2,358.8): B('kup',526.4,y-1,531.2,y+1,0,DH+.02,.002,skip='-z')
    B('kup',526.4,322.2,531.2,359.8,DH,DH+.04,.002)
    # L of glass: along the dining side and round the corner to the kitchen door
    B('greigeL',584.4,294,585,298,.95,2.3,.001,col=False); B('greigeL',527,320.4,530.6,321,.95,2.3,.001,col=False); B('greigeL',528.2,295.4,529.4,296.6,.95,2.3,.001,col=False)
    for z in(.95,2.3): B('greigeL',527,294,585,298,z-.015,z+.015,.001,col=False); B('greigeL',527,298,530.6,321,z-.015,z+.015,.001,col=False)
    B('glass',529.4,295.8,584.4,296.2,.95,2.3,0,skip='-x+x-z+z',col=False); B('glass',528.6,296.6,529,320.4,.95,2.3,0,skip='-y+y-z+z',col=False)
    B('kcab',530.6,299,602,322,.1,.86,.002); B('dark',530.6,299,601.4,322,0,.1,.002)
    for a,b,c_,d in((530.6,298,602,301),(530.6,317,602,322.6),(530.6,301,545,317),(572,301,602,317)): B('quartz_top',a,b,c_,d,.86,.9,.003)
    for a,b,c_,d in((545,301,545.5,317),(571.5,301,572,317),(545,301,572,301.5),(545,316.5,572,317)): B('steel',a,b,c_,d,.70,.895,0)
    B('steel',545,301,572,317,.695,.70,0); tube('chrome',spline([(X(558),Y(299.5),.9),(X(558),Y(299.5),1.18),(X(558),Y(302),1.24),(X(558),Y(307),1.2),(X(558),Y(308),1.14)],6),.011,10); cyl('chrome',X(558),Y(299.5),.9,.95,.022,16)
    B('kcab',602,298,623,391,.1,.86,.002); B('dark',602.6,322,623,391,0,.1,.002); B('quartz_top',601.4,298,623,391,.86,.9,.003)
    B('p_black',605,335,621,367,.9,.907,.003)
    for y,rr in((343,.085),(359,.1)):
        cyl('steel',X(613),Y(y),.907,.92,rr*.55,20)
        for a in range(4): an=a*np.pi/2+.4; tube('blackm',[(X(613)+.03*np.cos(an),Y(y)+.03*np.sin(an),.945),(X(613)+rr*1.25*np.cos(an),Y(y)+rr*1.25*np.sin(an),.945),(X(613)+rr*1.25*np.cos(an),Y(y)+rr*1.25*np.sin(an),.91)],.006,6)
    B('p_black',601.6,335.5,602.1,366.5,.12,.72,.002,col=False); B('steel',601.2,336,602,366,.68,.70,.002,col=False)
    for a,b in((298,322),(322,335),(335,367),(367,391)): B('kup',609,a+.15,623,b-.15,1.55,2.38,.002)
    B('steel',607,335.5,623,366.5,1.5,1.55,.003); B('ledw',613,299,614,390,1.542,1.548,0,col=False); area((X(615),Y(345),1.53),(.2,0,-1),(0,1,0),2.1,.03,.9,W)
    with loose(): bottle(618,383,.9,s=.9,cap='p_white'); vase('p_cream',617,306,.9,.7,1); bottle(534,303,.9,'p_green',.8,'p_black')
    with off(-58.8,23): washer()
    B('quartz_top',545.4,466,571,490,.86,.9,.003)
    for y in(400,406): tube('steel',[(X(548),Y(y),2.12),(X(618),Y(y),2.12)],.011,10,col=False)
    with loose(): B('wicker',570,438,583,449,0,.3,.012,col=False)
    for x,y in((550,320),(580,330),(580,360),(560,375),(565,415),(565,465)): spot(x,y,HC,.85,col=W)
with room('wc'):
    B('stone',588.4,482,620.4,490,0,1.02,.002); B('quartz_top',588.2,481.4,620.4,490,1.02,1.04,.003); toilet(604,482,0)
    box('ceramic',X(588.6),Y(470),.78,X(596),Y(458),.90,.02,k=3); tube('chrome',spline([(X(589),Y(464),.9),(X(589),Y(464),.98),(X(592),Y(464),.99)],5),.011,8)
    B('mirror',588.4,458,588.8,470,1.15,1.85,0,skip='-x-y+y-z+z',col=False); spot(604,470,HC,1.4)
with off(92,-7), loose():
    with room('hs'):
        B('wbuilt',386,402,406,485,0,.86,.003); B('quartz_top',386,402,406.5,485,.86,.89,.003)
        for z in(1.25,1.65,2.05): B('walnut',386,402,402,485,z,z+.03,.003)
        B('wicker',388,410,398,424,.89,1.02,.012,col=False); vase('p_cream',394,440,1.28,.9,1); books(394,460,1.68,[('p_cream',.04),('p_white',.04)],.24,.18,90); ball(425,470,0,.1,'p_teal')
        spot(420,425,2.6,2.4,col=(1,.86,.7)); spot(420,465,2.6,2.0,col=(1,.86,.7))
# ---------------- corridor
with room('corridor'):
    with loose():
     for a,b in((627,688),(731,745.6),(788,857),(899,962)): B('mirt',a,246,b,246.6,.04,2.38,0,skip='+y-x+x-z+z',col=False); B('dark',a-.3,245.8,a+.3,246.8,0,2.4,0,col=False)
    for x in(635,680,725,770,815,860,905,950): spot(x,268,HC,1.1)
# ---------------- bathrooms
with xf(T(649/S,0)@FX):
    with off(0,9): bath2()
with xf(T(753/S,0)@FX):
    with off(-17,8): mbath()
with room('jbath'), off(12,8):
    vanity(798,340,828,360,'S','jbath'); B('mirror',798,359.5,828,359.8,1.15,2.1,0,skip='-y-x+x-z+z',col=False)
    B('stone',768,352,794,360,0,1.02,.002); B('quartz_top',768,351.4,794,360,1.02,1.04,.003); toilet(781,352,0)
    B('glass',761.8,328,762.1,360,.02,2.1,0,skip='-y+y-z+z',col=False); B('chrome',761.4,327.6,762.5,328.4,0,2.1,.001); shower(745,359.8,0)
    for x,y in((750,310),(790,310),(800,345)): spot(x,y,HC,1.3)
# ---------------- bedrooms: C2P mural bedroom (5), D1 bedroom 3 (4), C2P panelled bedroom (3), D1 master mirrored, D2F brick wall bedroom (junior master)
with off(156,18), loose():
    with room('bed5'):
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
        ac('bed5',533,216,568,223,2.28,'-y')
        for x,y in((500,140),(545,140),(520,200)): spot(x,y,2.7,.85)
with off(187.6,7): bed3()
with off(274,19), loose():
    with room('bed4'):
        for i in range(5): a=93+i*26; B('panelc',681,a+.12,684,a+25.9,0,2.7,.003,skip='-z+z')
        B('panelc',679.5,93,684,221,1.22,1.27,.003); B('led',679.4,94,680,220,1.215,1.22,0,col=False); area((X(679),Y(157),1.21),(-.3,0,-1),(0,1,0),2.8,.04,.9)
        bedset(602,106,679.5,166,h=.5,head=-1,base='umber'); pillows([('pil',672,121,.72,.62,.42,.17,-90,-22),('pil',672,151,.72,.62,.42,.17,-90,-22),('greyup',665,128,.70,.46,.42,.15,-86,-30),('greyup',665,145,.70,.46,.42,.15,-94,-30)])
        blob('throw' if 0 else 'panel',(X(600),Y(167),.3),(X(618),Y(105),.535),.05,n=14,puff=.012)
        for y in(108,173): slab('marbleW',rrect(X(667),Y(y+5),X(679.5),Y(y-5),.04,3),.46,.52,.004); B('wgloss',668,y-4,679.5,y+4,.38,.46,.003); bottle(674,y,.52,'p_smoke',.5,'p_black',None)
        B('wbuilt',582,174,589,200,0,2.4,.003); 
        for z in(.5,.95,1.4,1.85): B('wgloss',582,174.4,589.4,199.6,z,z+.03,.003,col=False); area((X(584),Y(187),z+.2),(1,0,0),(0,1,0),.55,.35,.35,(1,.86,.7))
        vase('p_red',586,187,.98,.9,2); blobs('p_white',(X(586),Y(187),1.43),[(0,0,.05,.05,1),(0,.05,.05,.05,1),(0,-.05,.05,.05,1),(0,0,.1,.05,1)]); books(586,187,1.88,[('p_cream',.03),('p_grey',.03)],.16,.12,90)
        ward(631,198,684,223,n=2); B('mirror',658,197.2,683.4,197.6,.06,2.36,0,skip='-y-x+x-z+z',col=False)
        slab('greyup',rrect(X(605),Y(192),X(640),Y(172),.06,4),.003,.012,.003,under=False,col=False)
        ac('bed4',587,216,622,223,2.28,'-y')
        for x,y in((615,140),(655,140),(640,200)): spot(x,y,2.7,.85)
with xf(T(753/S,0)@FX), off(-17,2): master(9)
with off(127.4,6), loose():
    with room('jmaster'):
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
    ac('jmaster',733,288,768,295,2.28,'+y')
# ---------------- daylight portals
D_=(.78,.9,1.0)
for x0,x1,y in((628,731,110),(741.6,844.6,110),(855,957,122),(968,1083,122)): area(((X(x0)+X(x1))/2,Y(y),1.25),(0,-1,0),(1,0,0),(x1-x0)/S,2.4,1.,D_,True)
area((X(906),Y(425),1.25),(0,1,0),(1,0,0),2.4,2.4,1.,D_,True); area((X(500),Y(45),1.45),(0,-1,0),(1,0,0),4.8,2.5,2.,D_,True)
area((X(711),Y(364),1.65),(0,1,0),(1,0,0),.65,1.,.6,D_,True); area((X(820),Y(366),1.65),(0,1,0),(1,0,0),.6,1.,.6,D_,True); area((X(1027),Y(363),1.65),(0,1,0),(1,0,0),.6,1.,.6,D_,True); area((X(619),Y(420),1.6),(-1,0,0),(0,1,0),.9,1.2,.6,D_,True)
RC=dict(living=(392,133,623,294),dry=(370,294,530.6,391),balcony=(392,38,606,133),corridor=(623,242,967,294),bed5=(627,104,732,246),bed3=(740.6,104,845.6,246),bed4=(854,116,958,246),master=(967,116,1084,294),jmaster=(845.6,290,958,431),jbath=(740.6,294,845.6,372),mbath=(967,289,1084,369),bath2=(627,290,732,370),kitchen=(530.6,294,624.6,490),wc=(588,450,620.6,490),hs=(474,393,545,492))
PC=dict(living=(480,255),dry=(420,330),balcony=(490,90),corridor=(800,268),bed5=(670,200),bed3=(793,200),bed4=(906,195),master=(1020,245),jmaster=(890,335),jbath=(800,330),mbath=(1020,325),bath2=(700,320),kitchen=(570,350),wc=(604,470),hs=(506,440))
GRID=(18.5,11.6); SPAN=20.; START=(510,265)
