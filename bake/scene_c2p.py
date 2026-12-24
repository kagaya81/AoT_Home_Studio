# Type C2P, 81 sqm: three bedrooms, living and dining in one long room with the entrance at its south-east corner.
# Layout from the developer's plan (scaled at about 41 plan pixels to the metre); finishes and furniture follow the C2P showflat.
import geo
geo.OY[0]=460; geo.S=41.   # 41 px per metre (not 42): matches the developer's dimensioned plan (master 2.7 x 3.7 m, bedrooms 2.5 x 3.2 m, living 2.8 x 5.7 m)
from rooms import *
pillow.__defaults__=(12,True,.001,2.6)
mat('wallc','weavewall',rough=.85,tile=1.6,spec=.3); mat('rug_c2p','rug_c2p',rough=.95,spec=.15); mat('rug_c2m','rug_c2m',rough=.95,spec=.15)
mat('mural','mural',rough=.8,spec=.3); mat('quilt','quilt',rough=.8,tile=.6,spec=.3); mat('knit','knit',rough=.95,tile=.35,spec=.1)
mat('oakl','oak',col='#f4ece2',rough=.42,tile=(1.75,1.3)); mat('oakk','oak',col='#d9c4ab',rough=.45,tile=(1.2,.5),grain='z'); mat('oakkH','oak',col='#e7c9a6',rough=.45,tile=(1.2,.5))
mat('kcab',col='#b3aaa1',rough=.4); mat('kstone','stone',col='#d8d2ca',rough=.35,tile=1.2); mat('wbuilt',col='#f1efeb',rough=.38); mat('wgloss',col='#f4f3f0',rough=.2)
mat('panel','linen',col='#e9e6e1',rough=.8,tile=.6,spec=.3); mat('panelc','linen',col='#ece3d6',rough=.8,tile=.6,spec=.3); mat('greyup','weave',col='#a9a7a4',rough=.9,tile=.3,spec=.2)
mat('mirt2',col='#8a8682',rough=.03,metal=1,lm=False,mirror=1); mat('wchair',col='#f2f0ec',rough=.5); mat('ochre','weave',col='#d3ac55',rough=.9,tile=.3,spec=.2)
mat('glasst',col='#eef2f0',rough=.05,lm=False,glass=1); mat('marbleW','marble',rough=.25,tile=1.); mat('bronzeO',col='#5b4836',rough=.35,metal=1,lm=False); mat('taupec','linen',col='#9b8e83',rough=.9,tile=.5,dbl=1)
mat('cush_geo','cush_geo',rough=.9,spec=.2); mat('cush_leaf','cush_leaf',rough=.9,spec=.2)
mat('p_shell',col='#efe8da',rough=.55,lm=False)
C=[]
c=lambda r,*a:C.append((r,)+a)
# outdoors beyond the windows
c('out',340,-20,692.5,61,-1,3.2); c('out',345,-20,463,115,-1,3.2); c('out',471,-20,574,87,-1,3.2); c('out',582,-20,684,87,-1,3.2)
c('out',692,-20,830,32,-1,3.2); c('out',811,-20,860,112,-1,3.2); c('out',340,352,575,460,-1,3.2)
HN=2.6
c('living',691,112,803,347,0,H); c('living',688,112,691,227,0,H); c('living',803,287,828,347,0,HN)
c('balcony',697,32,811,74.3,0,H); c('balcony',697,74.3,803,83,0,H); c('balcony',714,83,803,108,0,H); c('balcony',714,108,803,112,0,2.42);   # as on the plan, 1.95 m deep: solid wall and pipe box on bedroom 3's side; the outer side is a glass railing for the first metre, then wall
c('master',351,119,463,271,0,2.7); c('bed2',471,91,574,223,0,2.7); c('bed3',582,91,684,223,0,2.7); c('master',463,144,467,271,0,2.7); c('bed2',574,144,578,223,0,2.7)   # past the columns the partitions are 100 mm
c('corridor',498.5,227,691,271,0,HC); c('master',467,227,494.5,271,0,HC); c('corridor',494.5,229,498.5,269,0,DH); c('corridor',531,223,571,227,0,DH); c('corridor',584,223,624,227,0,DH)
c('corridor',501,271,532,275,0,DH); c('corridor',614,271,652,275,0,DH); c('master',418,271,458,275,0,DH)
c('mbath',351,275,463,348,0,HC); c('bath2',471,275,535,348,0,HC); c('bath2',535,307,575,348,0,HC)
c('kitchen',582,275,680,347,0,HC); c('kitchen',582,347,657,407,0,HC); c('kitchen',680,277,691,316,1.05,2.2)
c('wc',586,410,657,443,0,HC); c('kitchen',621,407,652,410,0,DH); c('hs',669,359,724,455,0,HC); c('kitchen',657,364,669,394,0,DH)
c('master',351,115,463,119,.06,2.5); c('bed2',471,87,574,91,.06,2.5); c('bed3',582,87,684,91,.06,2.5)
c('bath2',498,348,528,352,1.15,2.15); c('mbath',425,348,460,352,2.12,2.36); c('kitchen',575,383,582,405,.95,2.2)
def smat(r,ax,s,p):
    x,y=px(p[0]),py(p[1])
    if ax==2 and s>0:
        if p[2]>.02: return 'quartz_top' if r=='kitchen' else ('winf' if r in('master','bed2','bed3') else 'white')
        if r=='living': return 'rug_c2p' if 693<x<801 and 114<y<345 else 'oakl'
        return dict(balcony='tile_beige',corridor='oakl',master='rug_c2m',bed2='oakl',bed3='oakl',mbath='floor_tile',bath2='floor_tile',wc='floor_tile',kitchen='floor_tile',hs='floor_tile')[r]
    if ax==2: return 'ceil'
    if r in('mbath','bath2','wc'): return 'stone'
    if r=='kitchen': return 'kstone' if p[2]>.88 and p[2]<1.55 else 'paint'
    if r in('hs','balcony'): return 'paint'
    return 'wallc'
# the thin partitions between the bedrooms, marked yellow on a marked-up sales plan
HACKW[:]=[('a',('living','bed3')),('b',('bed3','corridor')),('c',('bed2','bed3')),('d',('bed2','corridor')),('e',('bed2','master'))]
hack('a','bed3',684,112,688,223,2.7); hack('b','corridor',582,223,684,227,HC); hack('c','bed2',578,144,582,223,2.7); hack('d','corridor',471,223,578,227,HC); hack('e','bed2',467,144,471,223,2.7)
hack('ab','corridor',684,223,688,227,HC); hack('bcd','corridor',578,223,582,227,HC); hack('de','corridor',467,223,471,227,HC); hack('de','corridor',494.5,227,498.5,271,HC)   # corners go once every wall that meets there has gone
shell(C,smat,{('living','rug_c2p'):lambda x,y:np.stack([(x-693)/108,(y-114)/231],-1),('master','rug_c2m'):lambda x,y:np.stack([(x-351)/100,(y-119)/100],-1)})
# ---------------- doors, entrance
door('corridor',494.5,229,498.5,269); door('corridor',531,223,571,227); door('corridor',584,223,624,227); door('corridor',501,271,532,275); door('master',418,271,458,275)
door('corridor',614,271,652,275); door('kitchen',621,407,652,410,m=('white','white')); door('kitchen',657,364,669,394,m=('white','white'))
with room('living'):
    main_door('living',828,318.5,-1,'dark','pull',hi=True)
    with loose(): B('white',812,343.5,826,347,.88,.92,.004); vase('p_green',818,345,.92,1.1,0); leaves('leafd',(X(818),Y(345),1.15),40,.12,.07,4,.7)
# ---------------- windows and curtains
window('master',351,463,117,.06,2.5,[407],fin='R'); window('bed2',471,574,89,.06,2.5,[522],fin='R'); window('bed3',582,684,89,.06,2.5,[633],fin='L')
pel('master',351,463,119,125.5); pel('bed2',471,574,91,97.5); pel('bed3',582,684,91,97.5)
cur('master',352,462,122.5,'sheer',sd=1); cur('bed2',472,573,94.5,'sheer',sd=2); cur('bed3',583,683,94.5,'sheer',sd=3)
for r,a,b,y in (('master',352,366,124),('master',448,462,124),('bed2',472,484,96),('bed2',561,573,96),('bed3',583,595,96),('bed3',671,683,96)):
    with room(r): curtain(X(a),Y(y),X(b),Y(y),.015,2.6,'taupec',pl=.06,amp=.03,seed=a,col=False)
for r,x0,x1 in (('bath2',498,528),):
    with room(r):
        for x in(x0,x1): B('blackm',x-1,347.8,x+1,352,1.13,2.17,.003)
        for z in(1.15,2.15): B('blackm',x0,347.8,x1,352,z-.025,z+.025,.003)
        B('frost',x0,349.8,x1,350.2,1.15,2.15,0,skip='-x+x-z+z+y',col=False)
with room('mbath'):
    for x in(425,442.5,460): B('blackm',x-.8,347.8,x+.8,352,2.1,2.38,.003)
    for z in(2.12,2.36): B('blackm',425,347.8,460,352,z-.02,z+.02,.003)
    B('glass',425,349.8,460,350.2,2.12,2.36,0,skip='-x+x-z+z+y',col=False)
with room('kitchen'):
    for y in(383,394,405): B('white',575.4,y-.8,581.6,y+.8,.95,2.2,.003)
    for z in(.95,2.2): B('white',575.4,383,581.6,405,z-.02,z+.02,.003)
    B('glass',577.8,383,578.2,405,.95,2.2,0,skip='-y+y-z+z-x',col=False); B('blind',582.6,382,583,406,1.55,2.22,0,col=False)
    B('glass',685.3,277,685.7,316,1.05,2.2,0,skip='-y+y-z+z',col=False)
    for y in(277,316): B('bronzeO',684.5,y-.6,686.5,y+.6,1.05,2.2,.002,col=False)
    B('bronzeO',684.5,277,686.5,316,2.18,2.21,.002,col=False)
# ---------------- living: display wall with rounded bronze outlines, mirrored east wall, long banquette sofa
def rframe(x,yc,w,z0,z1,R,m='bronzeO',r=.008): # rounded rectangle outline in a wall plane x
    y0,y1=Y(yc)-w/2,Y(yc)+w/2; P=[]
    for cx,cz,a0 in ((y1-R,z1-R,0),(y0+R,z1-R,90),(y0+R,z0+R,180),(y1-R,z0+R,270)):
        for a in np.linspace(a0,a0+90,8): P.append((X(x),cx+R*np.cos(np.radians(a)),cz+R*np.sin(np.radians(a))))
    tube(m,P,r,8,closed=True,col=False)
with room('living'), loose():
    B('wbuilt',691,114,697.5,226,0,.55,.004); B('wgloss',691,114,698.3,226,.55,.58,.004); B('dark',697,115,697.6,225,0,.05,0)
    for y in(142,170,198): B('dark',697.4,y-.12,697.7,y+.12,.06,.54,0,col=False)
    B('wbuilt',691,114,693.5,226,.58,2.8,.002,skip='-z+z')
    for yc,w,z0,z1 in ((172,1.55,.82,2.5),(127,.46,.82,2.3)):
        rframe(694.2,yc,w,z0,z1,.22 if w>1 else .2); area((X(694),Y(yc),(z0+z1)/2),(1,0,0),(0,1,0),w*.8,(z1-z0)*.8,.55,(1,.84,.66))
    for z,y0_,y1_ in ((1.10,141,169),(1.45,175,203),(1.80,141,169),(2.15,175,203),(1.25,123,131),(1.75,123,131)):
        B('wgloss',693.5,y0_,699.5,y1_,z,z+.03,.004,col=False)
    for f_,y,z in ((0,148,1.13),(1,160,1.13),(2,183,1.48),(3,195,1.48),(4,150,1.83),(5,162,1.83),(6,182,2.18),(7,195,2.18),(8,127,1.28),(9,127,1.78)):
        [lambda:vase('p_cream',696.5,y,z,.9,0),lambda:lathe('p_wood',[(0,z),(.07,z),(.1,z+.04),(.095,z+.05),(0,z+.03)],22,(X(696.5),Y(y),0),col=False),lambda:vase('p_brown',696.5,y,z,.8,1),lambda:books(696.5,y,z,[('p_cream',.03),('p_grey',.03)],.18,.13,90),
         lambda:vase('p_smoke',696.5,y,z,.9,2),lambda:blobs('p_shell',(X(696.5),Y(y),z),[(0,0,.05,.05,1),(0,.06,.04,.04,1)]),lambda:frame('p_white','art2',695.5,y,z,.2,.26,90,10),lambda:vase('p_green',696.5,y,z,.7,0),lambda:vase('p_amber',696.5,y,z,.6,1),lambda:blobs('p_white',(X(696.5),Y(y),z),[(0,0,.045,.045,1)])][f_]()
    # east wall: smoked mirror over a white panelled base, long banquette sofa
    B('mirt2',802.4,116,803,286,.88,2.76,0,skip='+x-y+y-z+z'); B('bronzeO',801.8,115.4,803,116.2,.86,2.78,.001,col=False); B('bronzeO',801.8,285.8,803,286.6,.86,2.78,.001,col=False)
    for i in range(6): a=116+i*170/6; B('wbuilt',800.6,a+.15,803,a+170/6-.15,0,.88,.004)
    s0,s1=162,330
    blob('boucle',(X(781),Y(s1),.16),(X(800.4),Y(s0),.43),.05,n=14,puff=.012); blob('boucle',(X(795.5),Y(s1),.40),(X(800.6),Y(s0),.84),.06,n=14)
    for k in range(5): a=s0+k*(s1-s0)/5; blob('boucle',(X(781.4),Y(a+(s1-s0)/5)+.005,.40),(X(796),Y(a)-.005,.50),.05,n=8,puff=.012,wr=.002)
    with xf(T(X(790.5),Y(s0+1.5),.62)@Ry(0)): pass
    cyl('boucle',X(790),Y(s0+3),.42,.66,.10,18) if 0 else None
    blob('boucle',(X(781),Y(s0+7),.16),(X(800.4),Y(s0),.70),.05,n=8)
    for x in(783,798):
        for y in(s0+2,s1-2): cyl('p_black',X(x),Y(y),0,.16,.01,8)
    for y,m,w,rz in((150,'cush_geo',.44,-82),(158,'panelc',.48,-96),(214,'cush_knit' if 0 else 'ochre',.40,-88),(222,'panelc',.46,-92)): cush(m,X(791),Y(y),.5+w*.45,w,w,.15,rz,-16,col=False)
    # round marble coffee table
    lathe('p_black',[(0,0),(.2,0),(.22,.02),(.17,.36),(0,.36)],32,(X(752),Y(188),0)); lathe('marbleW',[(0,.36),(.40,.36),(.42,.375),(.42,.40),(.40,.415),(0,.415)],48,(X(752),Y(188),0),crease=60)
    lathe('wicker',[(0,.416),(.14,.416),(.16,.45),(.15,.455),(0,.43)],24,(X(748),Y(190),0),col=False); vase('p_black',758,183,.416,.7,2)
    # writing desk at the window with a grey chair
    slab('wgloss',rrect(X(716),Y(124),X(752),Y(114.5),.05,4),.74,.765,.004)
    for x,y in((718,116),(750,116),(718,122.5),(750,122.5)): cyl('bronzeO',X(x),Y(y),0,.74,.009,8)
    with xf(T(X(734),Y(131))@Rz(180)): 
        slab('greyup',rrect(-.22,-.2,.22,.22,.08,5),.44,.50,.02)
        with xf(T(0,.2,.5)@Rx(-12)): box('greyup',-.22,-.03,0,.22,.03,.38,.025,k=3)
        for a,b in((-.18,-.16),(.18,-.16),(.18,.17),(-.18,.17)): tube('bronzeO',[(a,b,.44),(a*1.1,b*1.1,0)],.009,8)
    table_lamp(722,119,.765,1); books(744,119,.765,[('p_cream',.03),('p_navy',.02)],.24,.17,10)
    # dining: glass top on twin pedestals, four white chairs, banquette as the far side
    tp=rrect(X(744),Y(331),X(777),Y(274),.18,9); slab('glass',tp,.73,.75,.006,col=False); slab('p_grey',rrect(X(745),Y(330),X(776),Y(275),.17,9),.70,.73,.003) if 0 else None
    for y in(286,319): lathe('marbleW',[(0,0),(.22,0),(.23,.03),(.12,.07),(.09,.70),(.14,.725),(0,.725)],32,(X(760.5),Y(y),0))
    def chair(x,y,rz):
        with xf(T(X(x),Y(y))@Rz(rz)): # faces +y local
            blob('wchair',(-.22,-.22,.40),(.22,.22,.48),.04,n=8); blob('wchair',(-.21,-.27,.48),(.21,-.20,.98),.07,n=10)
            for a,b in((-.18,-.17),(.18,-.17),(.18,.18),(-.18,.18)): tube('p_black',[(a,b,.4),(a*1.12,b*1.12,0)],.009,8)
    for y in(282,303,324): chair(735,y,-90)
    lathe('p_wood',[(0,.751),(.14,.752),(.2,.79),(.205,.81),(.19,.81),(0,.78)],30,(X(761),Y(303),0),col=False); blobs('p_red',(X(761),Y(303),.79),[(.05,0,.04,.04,1),(-.04,.03,.04,.04,1),(0,-.05,.04,.04,1)])
    vase('glass',768,285,.751,.8,1); leaves('leaf',(X(768),Y(285),1.0),26,.09,.06,6,.6)
    for x,y in((715,150),(760,150),(740,200),(715,240),(760,240),(745,300),(782,300),(815,315),(780,190)): spot(x,y,H if y<287 or x<803 else HN,.95)
ac('living',691,233,699,265,2.42,face='+x')
# ---------------- corridor: mirrored panels between the bedroom doors
with room('corridor'):
    with loose():
     for a,b in((471,529),(573,582),(626,684)): B('mirt',a,227,b,227.6,.04,2.38,0,skip='+y-x+x-z+z',col=False); B('dark',a-.3,226.8,a+.3,227.8,0,2.4,0,col=False)
     B('wbuilt',467,268.6,500,271,0,.08,0)
    for x in(485,530,580,630,675): spot(x,249,HC,1.1)
# ---------------- master bedroom
with room('master'), loose():
    for i in range(6): a=121+i*16.5; B('panel',351,a+.12,353.4,a+16.4,0,2.7,.003,skip='-z+z')
    area((X(355),Y(170),2.68),(.3,0,-1),(0,1,0),2.2,.05,.8)
    for ya,yb in((134,169.5),(170.5,205)):
        with xf(T(X(353.4),Y((ya+yb)/2))):
            w=(yb-ya)/S; R=.16; P=[(0,-w/2,.36),(0,w/2,.36)]+[(0,w/2-R+R*np.cos(a),1.36-R+R*np.sin(a)) for a in np.linspace(0,np.pi/2,6)]+[(0,-w/2+R-R*np.cos(a),1.36-R+R*np.sin(a)) for a in np.linspace(np.pi/2,0,6)]
            box('quilt',0,-w/2,.36,.06,w/2,1.36-R,.02,k=3,fit='+x'); box('quilt',0,-w/2+R,1.36-R,.06,w/2-R,1.36,.02,k=3)
            for sy in(-1,1): 
                with xf(T(0,sy*(w/2-R),1.36-R)): lathe('quilt',[(0,0),(R*.99,0)][::-1]+[(0,0)],12,crease=60,col=False) if 0 else cyl('quilt',.03,0,-.0,.0,R,16,col=False) if 0 else None
    B('led',353.5,133,354,206,1.37,1.375,0,col=False); area((X(355),Y(170),1.38),(.2,0,1),(0,1,0),1.6,.04,.7)
    bedset(357,133,440,205,h=.52,head=1,base='umber'); pillows([('pil',363,150,.74,.66,.44,.18,90,-22),('pil',363,188,.74,.66,.44,.18,90,-22),('pil',369,152,.72,.62,.42,.17,92,-28),('pil',369,186,.72,.62,.42,.17,88,-28),('cush_geo',375,170,.72,.48,.42,.15,90,-30)])
    blob('knit',(X(418),Y(206),.26),(X(441),Y(132),.585),.05,n=20,puff=.016,wr=.004)
    for y in(126,212): 
        slab('marbleW',rrect(X(354),Y(y+5.5),X(372),Y(y-5.5),.03,3),.48,.53,.004); B('wgloss',354,y-4.5,370,y+4.5,.40,.48,.003)
        lampk=None; lathe('brass',[(0,.531),(.05,.531),(.02,.56),(.015,.75),(0,.76)],16,(X(361),Y(y),0),col=False); lathe('lamp',[(.09,.70),(.05,.80)],20,(X(361),Y(y),0),col=False); LIGHTS.append(dict(t='pt',p=(X(361),Y(y),.75),w=.4,c=(1,.75,.5)))
    # two arched mirrors on the east wall, one larger than the other
    def arch(yc,w,z0,zt):
        R=w/2; q=[(Y(yc)-R,z0)]+[(Y(yc)-R*np.cos(a),zt-R+R*np.sin(a)) for a in np.linspace(0,np.pi,24)]+[(Y(yc)+R,z0)]
        P=np.array([[(X(462.7),Y(yc),z0+.0),(X(462.7),a,b)] for a,b in q]); patch(P,'mirror',np.tile([-1.,0,0],(len(q),2,1)),lm=np.zeros((len(q),2,2)),col=False)
        tube('bronzeO',[(X(462.6),a,b) for a,b in q]+[q and (X(462.6),q[0][0],q[0][1])],.008,6,col=False)
    arch(160,1.05,.72,2.12); arch(186,.72,.60,1.55)
    # dressing table at the window, yellow stool, wardrobe
    B('wgloss',446,122,462.6,147,.73,.76,.004); B('wbuilt',447,122.5,462.6,146.5,.60,.73,.003)
    for y in(123,146): B('wbuilt',447,y-.6,448.4,y+.6,0,.73,.002)
    with xf(T(X(456),Y(135),.76)@Rz(-90)): pass
    slab('ochre',rrect(X(437),Y(140),X(447),Y(129),.04,4),.40,.47,.02)
    for x,y in((438,130),(446,130),(438,139),(446,139)): cyl('p_white',X(x),Y(y),0,.40,.012,8)
    bottle(458,126,.76,'p_amber',.6,'p_gold'); vase('p_cream',458,142,.76,.6,1); blobs('p_gold',(X(456),Y(133),.76),[(0,0,.04,.04,1)])
    ward(351,245,413,271,n=3); ac('master',418,264.5,456,271,2.28,'-y')
    for x,y in((370,170),(415,150),(415,195),(400,240),(440,250)): spot(x,y,2.7,.85)
# ---------------- bedroom 2: leaf and giraffe mural, mirrored wardrobe
with room('bed2'), loose():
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
    ac('bed2',533,216,568,223,2.28,'-y')
    for x,y in((500,140),(545,140),(520,200)): spot(x,y,2.7,.85)
# ---------------- bedroom 3: panelled bed wall with a lit cove, floating stone bedsides, lit niche
with room('bed3'), loose():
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
    ac('bed3',587,216,622,223,2.28,'-y')
    for x,y in((615,140),(655,140),(640,200)): spot(x,y,2.7,.85)
# ---------------- bathrooms
with room('mbath'):
    vanity(425,330,460,348,'S','mbath'); B('mirror',425.6,340.6,459.4,340.9,1.12,2.08,0,skip='-y-x+x-z+z',col=False); B('cabup',425,341,460,348,1.12,2.08,.002); B('ledw',426,345,459,346,1.112,1.119,0,col=False); area((X(442),Y(345),1.11),(0,.1,-1),(1,0,0),.8,.04,.8,(1,.85,.68))
    B('stone',396,340,418,348,0,1.0,.002); B('quartz_top',396,339.6,418,348,1.0,1.02,.003); toilet(407,340,0,tow=True)
    B('stone',386,317,389,324,0,2.4,.002); B('glass',387.4,324,387.7,348,.02,2.1,0,skip='-y+y-z+z',col=False); B('chrome',387,324,388,325,0,2.1,.001)
    shower(351,336,90); B('stone',351,276,358,316,0,.9,.002); B('quartz_top',351,276,359,316,.9,.92,.003); blob('towel',(X(352),Y(300),.92),(X(358),Y(285),1.0),.02,n=4,col=False)
    soap(455,344,.835); soap(452,344.6,.835,.8); B('fluff',405,300,430,320,.001,.03,.012,skip='-z')
    for x,y in((370,300),(410,300),(442,320),(368,336)): spot(x,y,HC,1.15)
with room('bath2'):
    vanity(471,279,490,303,'W','bath2'); B('mirror',478.4,280,478.7,302,1.3,2.15,0,skip='-x-y+y-z+z',col=False); B('cabup',471,279,478.2,303,1.3,2.15,.002); B('ledw',474,280,475,302,1.292,1.299,0,col=False); area((X(475),Y(291),1.29),(.1,0,-1),(0,1,0),.5,.04,.8,(1,.85,.68))
    B('stone',471,313,479,341,0,1.02,.002); B('quartz_top',471,313,479.4,341,1.02,1.04,.003); toilet(479,327,-90)
    B('glass',535.6,307,535.9,348,.02,2.1,0,skip='-x-y+y-z+z',col=False); B('chrome',535,307,536.5,308,0,2.1,.001); shower(575,328,-90)
    soap(476,284,.835); soap(476,288,.835,.8); B('fluff',492,295,515,318,.001,.03,.012,skip='-z')
    for x,y in((500,295),(505,330),(555,328)): spot(x,y,HC,1.25)
with room('wc'):
    toilet(586,427,-90); box('ceramic',X(636),Y(443),.78,X(652),Y(435.5),.90,.02,k=3); tube('chrome',spline([(X(644),Y(442.4),.9),(X(644),Y(442.4),.98),(X(644),Y(439),.99)],5),.011,8)
    B('mirror',636,442.4,652,442.8,1.15,1.85,0,skip='-y-x+x-z+z',col=False); spot(620,425,HC,1.4)
# ---------------- kitchen: oak uppers and tall units, greige base cabinets, sink at the window to the dining room
with room('kitchen'):
    W=(1,.86,.7)
    B('oakk',582,276,610,303,2.0,2.4,.003)   # cabinet over the fridge space (fridge not supplied)
    with loose(): B('oakk',582,276,610,303,0,2.0,.003); B('dark',609.9,289,610.3,289.5,.9,1.5,0,col=False); B('steel',610,288.5,611,289.5,.95,1.45,.003,col=False)
    B('dark',582,303,606,407,0,.1,.002); 
    for a,b in((303,318),(318,342),(342,362),(362,381)): B('kcab',582,a+.12,606.5,b-.12,.1,.86,.002)
    B('quartz_top',582,303,607.5,407,.86,.9,.004)
    B('p_black',584,322,602,341,.9,.907,.003)
    for y,rr in((327,.085),(336,.1)):
        cyl('steel',X(593),Y(y),.907,.92,rr*.55,20)
        for a in range(4): an=a*np.pi/2+.4; tube('blackm',[(X(593)+.03*np.cos(an),Y(y)+.03*np.sin(an),.945),(X(593)+rr*1.25*np.cos(an),Y(y)+rr*1.25*np.sin(an),.945),(X(593)+rr*1.25*np.cos(an),Y(y)+rr*1.25*np.sin(an),.91)],.006,6)
    B('p_black',606.4,322.5,606.9,340.5,.12,.72,.002,col=False); B('steel',606.6,323,607.4,340,.68,.70,.002,col=False)
    for a,b in((303,322),(322,341),(341,362),(362,381)): B('oakkH' if 0 else 'oakk',582,a+.12,596.5,b-.12,1.55,2.4,.002)
    B('p_black',582,322.5,597,340.5,1.5,1.55,.003); B('ledw',590,304,591,380,1.542,1.548,0,col=False); area((X(593),Y(342),1.53),(.2,0,-1),(0,1,0),1.8,.03,.9,W)
    # washer under the yard counter
    B('white',582.6,382,606,406,0,.85,.01); 
    with xf(T(X(606.1),Y(394),.42)@Ry(90)): cyl('p_grey',0,0,0,.012,.2,28,col=False); cyl('glassd' if 0 else 'p_black',0,0,.012,.02,.16,28,col=False)
    with loose(): bottle(600,384,.9,s=.9,cap='p_white'); vase('p_cream',602,371,.9,.8,1); blobs('p_navy',(X(600),Y(358),.9),[(0,0,.07,.06,1)])
    # sink run
    B('kcab',658,276,680,317,.1,.86,.002); B('dark',658.6,276,680,317,0,.1,.002)
    for y in(289.5,303): B('dark',657.8,y-.1,658.2,y+.1,.1,.86,0,col=False)
    sy0,sy1=287,306
    for a,b,c_,d in((656.5,276,680,sy0),(656.5,sy1,680,317),(656.5,sy0,662,sy1),(676,sy0,680,sy1)): B('quartz_top',a,b,c_,d,.86,.9,.0)
    for a,b,c_,d in((662,sy0,662.5,sy1),(675.5,sy0,676,sy1),(662,sy0,676,sy0+.5),(662,sy1-.5,676,sy1)): B('steel',a,b,c_,d,.70,.895,0)
    B('steel',662,sy0,676,sy1,.695,.70,0); tube('chrome',spline([(X(678),Y(296.5),.9),(X(678),Y(296.5),1.2),(X(676),Y(296.5),1.27),(X(672),Y(296.5),1.24),(X(671),Y(296.5),1.16)],6),.011,10); cyl('chrome',X(678),Y(296.5),.9,.95,.02,16)
    B('oakk',657,317,680,347,0,2.4,.003); B('dark',656.8,331.9,657.2,332.1,.05,2.35,0,col=False)
    B('oakk',672,276,680,317,2.22,2.4,.002)
    with loose(): frame('p_white','art2',676,312,.9,.24,.2,-90,10); bottle(670,281,.9,'p_green',.8,'p_black'); lathe('p_wood',[(0,.901),(.1,.902),(.12,.93),(0,.92)],24,(X(668),Y(283),0),col=False)
    for x,y in((630,290),(630,330),(620,370),(620,395)): spot(x,y,HC,.9,col=W)
# ---------------- household shelter: white walls and walnut shelves
with room('hs'), off(4,6), loose():
    B('wbuilt',700,361,720,442,0,.86,.003); B('quartz_top',699.5,361,720,442,.86,.89,.003)
    for z in(1.25,1.65,2.05):
        B('walnut',704,361,720,442,z,z+.03,.003)
    B('wicker',708,366,718,380,.89,1.02,.012,col=False); blob('towel',(X(707),Y(400),.89),(X(718),Y(386),.96),.025,n=4,col=False); vase('p_cream',712,420,1.28,.9,1); books(712,404,1.68,[('p_cream',.04),('p_white',.04)],.24,.18,90); lathe('p_white',[(0,2.08),(.09,2.08),(.1,2.18),(0,2.17)],20,(X(712),Y(380),0),col=False)
    ball(690,430,0,.1,'p_teal'); spot(690,380,HC,2.4,col=(1,.86,.7)); spot(690,425,HC,2.0,col=(1,.86,.7))
# ---------------- balcony
with room('balcony'):
    for x in(714,803): B('winf',x-1,107.6,x+1,112.4,0,2.42,.003)
    B('winf',713,107.6,803.5,112.4,2.34,2.42,.003); B('blackm',713,107.8,803.5,112.2,0,.012,.002,col=False); slider(715,802,107.6,112.4,3)
    B('railg',697,34.4,811,34.7,.08,1.0,0,skip='-x+x-z+z-y',col=True); B('railk',697,33.7,811,35.3,1.0,1.045,.004); B('white',697,32.5,811,37,0,.09,.003)
    side_rail(811,34.7,74.3,-1)
    curtain(X(715),Y(115.5),X(802),Y(115.5),.1,2.72,'sheer',seed=9) if 0 else None
    loose_begin()
    for x0 in(720,760):
        with xf(T(X(x0+8),Y(64))@Rz(10 if x0<740 else -10)):
            slab('p_cream' if 0 else 'greyup',rrect(-.30,-.30,.30,.28,.08,5),.30,.40,.03)
            with xf(T(0,.27,.40)@Rx(-14)): box('greyup',-.30,-.04,0,.30,.04,.42,.03,k=3)
            for a,b in((-.26,-.26),(.26,-.26),(.26,.24),(-.26,.24)): tube('blackm',[(a,b,.30),(a*1.1,b*1.1,0)],.011,8)
    cyl('p_black',X(748),Y(60),0,.45,.02,10); cyl('marbleW',X(748),Y(60),.45,.47,.2,30)
    for x,y,s in((790,50,1.2),(705,50,1.0),(790,95,.9)): lathe('p_grey',[(0,0),(.16*s,0),(.18*s,.42*s),(.17*s,.42*s),(0,.40*s)],24,(X(x),Y(y),0)); leaves('leafd' if s>1 else 'leaf',(X(x),Y(y),.65*s),150,.26*s,.11,int(x),.85,-.2)
    loose_end()
    for x,y in((725,60),(780,60)): spot(x,y,H,.6)
# ---------------- daylight portals
D_=(.78,.9,1.0)
for x0,x1,y in((352,462,116),(472,573,94),(583,683,94)): area(((X(x0)+X(x1))/2,Y(y),1.25),(0,-1,0),(1,0,0),(x1-x0)/S,2.4,1.,D_,True)
area((X(752),Y(42),1.45),(0,-1,0),(1,0,0),2.5,2.5,1.5,D_,True); area((X(806),Y(54),1.6),(-1,0,0),(0,1,0),.8,2.,1.0,D_,True); area((X(513),Y(346),1.65),(0,1,0),(1,0,0),.65,1.,.6,D_,True); area((X(442),Y(346),2.24),(0,1,0),(1,0,0),.8,.2,.4,D_,True); area((X(580),Y(394),1.6),(1,0,0),(0,1,0),.5,1.2,.6,D_,True)
RC=dict(living=(688,112,828,347),balcony=(697,32,811,112),corridor=(463,227,691,271),master=(351,119,463,275),bed2=(471,91,574,227),bed3=(582,91,684,227),mbath=(351,275,463,348),bath2=(471,275,575,348),kitchen=(582,271,691,410),wc=(586,410,657,443),hs=(669,359,724,455))
PC=dict(living=(745,200),balcony=(750,80),corridor=(575,249),master=(410,180),bed2=(520,190),bed3=(620,190),mbath=(410,310),bath2=(505,320),kitchen=(630,320),wc=(620,425),hs=(690,400))
GRID=(13.2,11.); SPAN=16.4; START=(745,240)
