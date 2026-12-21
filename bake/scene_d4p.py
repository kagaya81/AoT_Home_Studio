# Type D4P, 112 sqm: four bedrooms, living and dining along the balcony, a dry kitchen by the entrance and a wet kitchen
# whose sink looks through a glass window onto the dining area (after the Rivelle E1 showflat).
# Same shell as D2F (its sibling plan) with the dry kitchen opened up. No showflat, so it mixes: the C1 marble TV wall,
# a C2P boucle banquette, the library's Rivelle dining set and dry kitchen pieces, the C2P master (mirrored),
# D1 bedrooms 2, 3 and 4, D1 bathrooms, the D1 balcony planter and the D3F armchairs.
import geo
geo.OY[0]=510
from rooms import *
from library import *
pillow.__defaults__=(12,True,.001,2.6)
FX=np.diag([-1.,1,1,1])
mat('screen',col='#0c0d10',rough=.07,lm=False)
# ---- finishes borrowed from scene_c4s.py and scene_c2p.py ----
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
mat('wallc','weavewall',rough=.85,tile=1.6,spec=.3); mat('rug_c2p','rug_c2p',rough=.95,spec=.15); mat('rug_c2m','rug_c2m',rough=.95,spec=.15)
mat('mural','mural',rough=.8,spec=.3); mat('quilt','quilt',rough=.8,tile=.6,spec=.3); mat('knit','knit',rough=.95,tile=.35,spec=.1)
mat('oakl','oak',col='#f4ece2',rough=.42,tile=(1.75,1.3)); mat('oakk','oak',col='#d9c4ab',rough=.45,tile=(1.2,.5),grain='z'); mat('oakkH','oak',col='#e7c9a6',rough=.45,tile=(1.2,.5))
mat('kcab',col='#b3aaa1',rough=.4); mat('kstone','stone',col='#d8d2ca',rough=.35,tile=1.2); mat('wbuilt',col='#f1efeb',rough=.38); mat('wgloss',col='#f4f3f0',rough=.2)
mat('panel','linen',col='#e9e6e1',rough=.8,tile=.6,spec=.3); mat('panelc','linen',col='#ece3d6',rough=.8,tile=.6,spec=.3); mat('greyup','weave',col='#a9a7a4',rough=.9,tile=.3,spec=.2)
mat('mirt2',col='#8a8682',rough=.03,metal=1,lm=False,mirror=1); mat('wchair',col='#f2f0ec',rough=.5); mat('ochre','weave',col='#d3ac55',rough=.9,tile=.3,spec=.2)
mat('glasst',col='#eef2f0',rough=.05,lm=False,glass=1); mat('marbleW','marble',rough=.25,tile=1.); mat('bronzeO',col='#5b4836',rough=.35,metal=1,lm=False); mat('taupec','linen',col='#9b8e83',rough=.9,tile=.5,dbl=1)
mat('cush_geo','cush_geo',rough=.9,spec=.2); mat('cush_leaf','cush_leaf',rough=.9,spec=.2)
mat('p_shell',col='#efe8da',rough=.55,lm=False)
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
C=[]
c=lambda r,*a:C.append((r,)+a)
c('out',300,-20,980,38,-1,3.2); c('out',606,38,620,74,-1,3.2); c('out',617,38,718,101,-1,3.2); c('out',718,38,729,74,-1,3.2); c('out',729,38,832,101,-1,3.2); c('out',832,38,841,74,-1,3.2); c('out',841,38,970,114,-1,3.2)
c('out',300,100,386,320,-1,3.2); c('out',617,371,716,420,-1,3.2); c('out',716,412,970,520,-1,3.2); c('out',841,371,970,412,-1,3.2); c('out',568,409,616,500,-1,3.2)
HN=2.6
c('balcony',392,43,606,103,0,H); c('balcony',392,103,587,128,0,H); c('balcony',392,128,587,133,0,2.42); c('balcony',392,38,606,43,1.05,H)
c('living',392,133,612,284,0,H); c('dry',392,284,504,326,0,HN); c('dry',333,326,504,390,0,HN); c('dry',453,390,504,404,0,HN)
c('corridor',612,241,836,284,0,HC); c('corridor',677,237,717,241,0,DH); c('corridor',731,237,771,241,0,DH); c('corridor',836,245,841,281,0,DH); c('corridor',656,284,690,288,0,DH); c('corridor',731,284,771,288,0,DH)
c('bed2',617,105,718,237,0,2.7); c('bed3',729,105,832,237,0,2.7); c('master',841,118,957,284,0,2.7); c('bed4',729,288,831,408,0,2.7)
c('bed2',617,101,718,105,.06,2.5); c('bed3',729,101,832,105,.06,2.5); c('master',841,114,957,118,.06,2.5); c('bed4',729,408,831,412,.06,2.5)
c('master',847,284,887,288,0,DH); c('mbath',841,288,957,341,0,HC); c('mbath',841,341,916,367,0,HC); c('mbath',850,367,905,371,1.15,2.15)
c('bath2',654,288,714,367,0,HC); c('bath2',617,318,654,367,0,HC); c('bath2',652,367,682,371,1.15,2.15)
c('kitchen',509,289,608,408,0,HC); c('kitchen',453,408,565,449,0,HC); c('kitchen',470,449,508,487,0,HC); c('kitchen',504,310,509,346,0,DH); c('kitchen',509,284,562,289,.95,2.3); c('kitchen',565,412,568,447,.95,2.2)
c('wc',509,453,565,487,0,HC); c('kitchen',512,449,538,453,0,DH); c('hs',386,400,442,487,0,HC); c('kitchen',442,416,453,445,0,DH)
def smat(r,ax,s,p):
    x,y=px(p[0]),py(p[1])
    if ax==2 and s>0:
        if p[2]>.02: return 'quartz_top' if r in('kitchen','dry') else ('winf' if r in('master','bed2','bed3','bed4') else 'white')
        if r=='living': return 'rug_living' if 400<x<500 and 140<y<236 else 'oakl'
        return dict(balcony='tile_beige',dry='travH',corridor='oakl',master='rug_c2m',bed2='oakY',bed3='oakY',bed4='oakY',mbath='floor_tile',bath2='floor_tile',wc='floor_tile',kitchen='floor_tile',hs='floor_tile')[r]
    if ax==2: return 'ceil'
    if r in('mbath','bath2','wc'): return 'stone'
    if r=='kitchen': return 'kstone' if .88<p[2]<1.55 else 'paint'
    if r in('hs','balcony'): return 'paint'
    if r=='dry': return 'limew'
    if r in('bed2','bed3','bed4'): return 'linen'
    return 'wallc'
shell(C,smat,{('living','rug_living'):lambda x,y:np.stack([(x-400)/100,(y-140)/96],-1),('master','rug_c2m'):lambda x,y:np.stack([(x-845)/100,(y-118)/100],-1)})
# ---------------- doors, entrance
door('corridor',677,237,717,241); door('corridor',731,237,771,241); door('corridor',836,245,841,281); door('corridor',656,284,690,288); door('corridor',731,284,771,288); door('master',847,284,887,288)
door('kitchen',512,449,538,453,m=('white','white')); door('kitchen',442,416,453,445,m=('white','white'))
with room('dry'):
    B('frame',333,333,334.4,383,0,2.24,.003,skip='-z'); B('dark',334.2,336,335.2,380,0,2.18,.003); tube('steel',[(X(335.8),Y(372),.9),(X(336.4),Y(372),.9),(X(336.4),Y(372),1.25),(X(335.8),Y(372),1.25)],.011)
# ---------------- windows and curtains
# ---------------- windows and curtains
window('bed2',617,718,103,.06,2.5,[667]); window('bed3',729,832,103,.06,2.5,[780]); window('master',841,957,116,.06,2.5,[899]); window('bed4',729,831,410,.06,2.5,[780],s=-1)
pel('master',841,957,118,124.5); pel('bed4',729,831,401.5,408); pel('bed2',617,718,105,111.5); pel('bed3',729,832,105,111.5)
cur('bed2',618,717,108.5,'sheer',sd=2); cur('bed3',730,831,108.5,'sheer',sd=3)
cur('master',842,956,121.5,'sheer',sd=1); cur('bed4',730,830,404.5,'sheer',sd=4)
for r,a,b,y in (('bed2',618,630,110),('bed2',705,717,110),('bed3',730,742,110),('bed3',819,831,110),('master',842,856,123),('master',944,956,123),('bed4',730,742,403),('bed4',818,830,403)):
    with room(r): curtain(X(a),Y(y),X(b),Y(y),.015,2.6,'taupec',pl=.06,amp=.03,seed=a,col=False)
for r,x0,x1 in (('bath2',652,682),('mbath',850,905)):
    with room(r):
        for x in(x0,x1): B('blackm',x-1,366.8,x+1,371,1.13,2.17,.003)
        for z in(1.15,2.15): B('blackm',x0,366.8,x1,371,z-.025,z+.025,.003)
        B('frost',x0,368.8,x1,369.2,1.15,2.15,0,skip='-x+x-z+z+y',col=False)
with room('kitchen'):
    for y in(412,429.5,447): B('white',564.6,y-.8,568.4,y+.8,.95,2.2,.003)
    for z in(.95,2.2): B('white',564.6,412,568.4,447,z-.02,z+.02,.003)
    B('glass',566.3,412,566.7,447,.95,2.2,0,skip='-y+y-z+z+x',col=False)
with room('balcony'):
    for x in(392.5,489.5,586.5): B('winf',x-1,127.6,x+1,133.4,0,2.42,.003)
    B('winf',392,127.6,587,133.4,2.34,2.42,.003); B('blackm',392,127.8,587,133.2,0,.012,.002,col=False)
    B('glass',392,130.2,489.5,130.6,.02,2.34,0,skip='-x+x-z+z',col=False)
    B('glass',392,39.8,606,40.2,.08,1.0,0,skip='-x+x-z+z-y'); B('blackm',392,39.2,606,40.8,1.0,1.045,.004); B('white',392,37.5,606,42,0,.09,.003)
# ---------------- balcony: D1 planter and bench at the west end, D3F armchairs at the east end
with off(-269,-15): balcony_set()
with room('balcony'):
    def lounge(x,y,rz,m='boucle'):
        with xf(T(X(x),Y(y))@Rz(rz)): # faces -y
            blob(m,(-.36,-.36,.14),(.36,.30,.30),.04,n=7); blob(m,(-.27,-.38,.28),(.27,.22,.43),.05,n=10,puff=.015); blob(m,(-.36,.18,.2),(.36,.36,.74),.07,n=9)
            for s in(-1,1): blob(m,(s*.31-.06,-.34,.2),(s*.31+.06,.30,.58),.05,n=7)
            for a in(-.28,.28):
                for b in(-.28,.28): cyl('blackm',a,b,0,.15,.012,10)
            with xf(T(0,.10,.63)@Rx(-16)): pillow('burg',.42,.42,.14,col=False)
    globals()['lounge']=lounge
    lounge(540,72,160); lounge(589,72,200)
    cyl('umber',X(564.5),Y(72),0,.03,.16,30); cyl('umber',X(564.5),Y(72),.03,.43,.035,18); cyl('marble2',X(564.5),Y(72),.43,.455,.25,40)
    vase('p_amber',562.5,68,.455,.9,0); books(567,76,.455,[('p_cream',.025),('p_teal',.02)],.2,.14,30)
    for x,y in((430,75),(480,75),(440,115),(545,95),(570,115)): spot(x,y,H,.6)
# ---------------- living: C1 marble TV wall (turned to face east), C2P banquette facing it, Rivelle dining set
with xf(T(236.6/S,0)@FX):
    with room('living'):
        with off(0,19):
            xb=484.6
            B('marble',481.6,140,xb,198,0,2.45,.002,skip='+x-y+y-z+z'); B('led',480.6,141,481.2,197,2.43,2.436,0,col=False); area((X(480),Y(169),2.42),(-.12,0,-1),(0,1,0),1.2,.05,1.)
            B('screen',480.2,142,481.6,196,.95,1.62,.004,col=False); B('p_black',480.6,141.6,481.8,196.4,.945,1.625,.004,col=False)
            B('walnut',474.5,137,481.6,201,.30,.52,.004); B('bronze',474.2,137,474.8,201,.40,.412,.001,col=False); B('led',476,138,476.5,200,.293,.298,0,col=False); area((X(477),Y(169),.29),(0,0,-1),(0,1,0),1.4,.05,.5)
            for a,b in((121,136),(202,218)):
                for z in(.62,1.08,1.54,1.98): B('bronze',478.5,a,xb,b,z,z+.016,.002); B('led',483.6,a+.5,484.1,b-.5,z-.006,z-.001,0,col=False)
                area((X(481),Y((a+b)/2),1.3),(-1,0,0),(0,0,1),1.4,.3,.25,(1,.86,.7))
            vase('p_gold',481.5,128,.636,.9,1); books(481.5,130,1.096,[('p_cream',.03),('p_teal',.025),('p_grey',.03)],.2,.14,90); vase('p_smoke',481.5,128,1.556,.9,2); blobs('p_white',(X(481.5),Y(129),1.996),[(0,0,.06,.06,1),(0,.05,.14,.04,1)])
            vase('p_black',481.5,210,.636,1.1,2); ribv('p_brz',481.5,209,1.096,1.); frame('p_white','art2',481,212,1.556,.18,.24,-90,10); vase('p_amber',481.5,206,1.996,.8,0)
            vase('p_cream',477.5,145,.52,.8,0); books(477.5,192,.52,[('p_grey',.03),('p_cream',.03)],.18,.13,90)
with room('living'):
    s0,s1=148,228
    blob('boucle',(X(470.4),Y(s1),.16),(X(489.8),Y(s0),.43),.05,n=14,puff=.012); blob('boucle',(X(484.9),Y(s1),.40),(X(490),Y(s0),.84),.06,n=14)
    for k in range(5): a=s0+7+k*(s1-s0-14)/5; blob('boucle',(X(470.8),Y(a+(s1-s0-14)/5)+.005,.40),(X(485.4),Y(a)-.005,.50),.05,n=8,puff=.012,wr=.002)
    for a in(s0,s1-7): blob('boucle',(X(470.4),Y(a+7),.16),(X(489.8),Y(a),.70),.05,n=8)
    for x in(472.4,487.4):
        for y in(s0+2,s1-2): cyl('p_black',X(x),Y(y),0,.16,.01,8)
    for y,m,w,rz in((163,'cush_geo',.44,-82),(171,'panelc',.48,-96),(205,'ochre',.40,-88),(213,'panelc',.46,-92),(188,'cush_leaf',.42,-90)): cush(m,X(480.4),Y(y),.5+w*.45,w,w,.15,rz,-16,col=False)
    slab('marble2',rrect(X(420),Y(209),X(444),Y(167),.26,9),.36,.39,.008); slab('umber',rrect(X(425),Y(201),X(439),Y(175),.16,8),0,.36,.004)
    books(430,180,.39,[('p_cream',.03),('p_orange',.025)],.26,.19,80); lathe('p_pot',[(0,.39),(.09,.39),(.15,.43),(.155,.44),(.1,.41),(0,.405)],28,(X(433),Y(198),0),col=False)
    with xf(T(X(556),Y(188))@Rz(90)@T(-X(556),-Y(188))): dining_table(516,173,596,203)
    for y in(158,178,198,218): leather_chair(533,y,-90); leather_chair(579,y,90)
    for y in(163,188,213): globe_pendants((556,),y,1.72,ceiling=H)
    lathe('p_wood',[(0,.751),(.14,.752),(.2,.79),(.205,.81),(.19,.81),(0,.78)],30,(X(556),Y(178),0),col=False); blobs('p_orange',(X(556),Y(178),.79),[(.05,0,.04,.04,1),(-.04,.03,.04,.04,1),(0,-.05,.04,.04,1)])
    ribv('glass',556,203,.751,1.2); leaves('leaf',(X(556),Y(203),1.02),26,.09,.06,6,.6)
    lathe('p_grey',[(0,0),(.16,0),(.18,.46),(.17,.46),(0,.44)],24,(X(603),Y(142),0)); leaves('leafd',(X(603),Y(142),1.0),160,.30,.12,53,.85,-.2)
    frame('bronze','art3',611.4,200,1.5,1.0,.7,-90,0,.02,.02)
    for x,y in((420,150),(420,230),(470,260),(520,150),(520,230),(590,150),(590,230),(560,265)): spot(x,y,H,.95)
ac('living',430,133,465,141.5,2.5,'+y')
# ---------------- dry kitchen after the Rivelle E1 showflat: plain greige quartz counter facing the living room (no sink),
# a framed doorway behind it into the wet kitchen, whose sink sits under a clear glass window onto the dining area,
# and tall units on the back wall: fridge, bronze-mirror cabinet, and a lit glassware niche over drawers
with room('dry'):
    peninsula(440,285,504,307,front='-y',waterfall='-x')
    lathe('p_wood',[(0,.901),(.17,.901),(.18,.915),(.17,.92),(0,.912)],32,(X(470),Y(296),0),col=False)
    lathe('glass',[(0,.915),(.05,.915),(.065,.98),(.045,1.08),(.02,1.13),(.022,1.2),(0,1.2)],20,(X(467),Y(295),0),col=False)
    for dx in(3.2,5.2): lathe('p_smoke',[(0,.915),(.028,.915),(.03,.99),(0,.98)],14,(X(470+dx),Y(298),0),col=False)
    lathe('p_white',[(0,.901),(.06,.901),(.13,.95),(.135,.96),(0,.93)],28,(X(452),Y(298),0),col=False); blobs('p_lime',(X(452),Y(298),.95),[(.04,0,.035,.035,1),(-.03,.03,.035,.035,1),(0,-.04,.035,.035,1)])
    cove(392,284,504,284,HN-.02,face='-y')
    B('dark',440,369,503,390,0,.08,.002)
    B('greigeL',440.3,369.5,461,390,.08,2.4,.002); B('steel',459.4,368.6,460,369.5,.9,1.65,.002,col=False); B('dark',440.5,369.2,460.8,369.6,1.64,1.646,0,col=False)
    B('greigeL',461.3,375,482,390,.08,1.62,.002); B('mirt2',461.6,374.4,481.7,375,.1,1.6,0,skip='-y-x+x-z+z'); B('frameK',471.4,374.2,471.9,375,.1,1.6,.001,col=False)
    for x in(461.4,481.6): B('frameK',x-.3,374.2,x+.3,375,.08,1.62,.001,col=False)
    B('greigeL',461.3,369.5,503,390,1.62,2.4,.002); B('dark',471.5,369.2,471.8,369.6,1.64,2.38,0,col=False); B('dark',482,369.2,482.3,369.6,1.64,2.38,0,col=False); B('dark',492.5,369.2,492.8,369.6,1.64,2.38,0,col=False)
    B('greigeL',482.3,369.5,503,390,.08,.95,.002); B('quartzW',481.9,369,503,390,.95,.98,.003)
    for z in(.36,.65): B('dark',482.5,369.2,502.8,369.6,z-.004,z+.004,0,col=False)
    B('greigeD',482.3,388,503,390,.98,1.62,.002); B('wgloss',482.3,376,503,390,1.31,1.33,.002,col=False); B('ledw',483.3,370.5,502,389,1.614,1.619,0,col=False); area((X(492.6),Y(380),1.61),(0,0,-1),(1,0,0),.4,.4,.5,(1,.86,.7))
    for i,x in enumerate((486,490,494,498)): lathe('glass',[(0,1.33),(.03,1.33),(.006,1.34),(.005,1.45),(.035,1.49),(.036,1.57),(0,1.57)],16,(X(x),Y(382),0),col=False)
    lathe('glass',[(0,.98),(.05,.98),(.065,1.05),(.045,1.15),(.02,1.2),(.022,1.27),(0,1.27)],20,(X(488),Y(380),0),col=False); bottle(498,381,.98,'p_green',.85,'p_black')
    # foyer: smoked mirror over a floating ledge
    B('smoke',336,326,390,326.5,.02,2.56,0,skip='+y-x+x-z+z'); B('ledge',338,326.4,388,338,.44,.54,.004); B('led',339,337.4,387,338,.432,.438,0,col=False); area((X(363),Y(335),.42),(0,.2,-1),(1,0,0),1.1,.05,.4)
    ribv('p_brown',345,331,.54,1.1); ribv('p_brown',350,329.5,.54,.95); lathe('p_cream',[(0,.54),(.07,.54),(.12,.57),(.125,.58),(0,.555)],24,(X(378),Y(331),0),col=False)
    for x,y in((360,358),(420,330),(420,360),(470,330),(475,350),(480,396)): spot(x,y,HN,.95)
# ---------------- wet kitchen behind a glass wall with a sliding door
with room('kitchen'):
    W=(1,.86,.7)
    # framed doorway from the dry kitchen, and a clear glass window over the sink onto the dining area
    for y in(309.2,346.8): B('oakk',503.4,y-1,509.6,y+1,0,DH+.02,.002,skip='-z')
    B('oakk',503.4,308.2,509.6,347.8,DH,DH+.04,.002)
    for x in(509.3,561.7): B('greigeL',x-.3,284,x+.3,289,.95,2.3,.001,col=False)
    for z in(.95,2.3): B('greigeL',509,284,562,289,z-.015,z+.015,.001,col=False)
    B('glass',509,286.3,562,286.7,.95,2.3,0,skip='-x+x-z+z',col=False)
    B('kcab',509,290,562,313,.1,.86,.002); B('dark',509,290,561.4,313,0,.1,.002)
    for a,b,c_,d in((509,289,562,292),(509,308,562.6,313.6),(509,292,533,308),(560,292,562.6,308)): B('quartz_top',a,b,c_,d,.86,.9,.003)
    for a,b,c_,d in((533,292,533.5,308),(559.5,292,560,308),(533,292,560,292.5),(533,307.5,560,308)): B('steel',a,b,c_,d,.70,.895,0)
    B('steel',533,292,560,308,.695,.70,0); tube('chrome',spline([(X(546),Y(290.5),.9),(X(546),Y(290.5),1.18),(X(546),Y(293),1.24),(X(546),Y(298),1.2),(X(546),Y(299),1.14)],6),.011,10); cyl('chrome',X(546),Y(290.5),.9,.95,.022,16)
    B('kcab',584,313,608,404,.1,.86,.002); B('dark',584.6,313,608,404,0,.1,.002); B('kcab',562.6,289,608,313,.1,.86,.002); B('quartz_top',562,289,608,313.6,.86,.9,.003); B('quartz_top',583.4,313,608,404,.86,.9,.003)
    B('p_black',587,345,605,377,.9,.907,.003)
    for y,rr in((353,.085),(369,.1)):
        cyl('steel',X(596),Y(y),.907,.92,rr*.55,20)
        for a in range(4): an=a*np.pi/2+.4; tube('blackm',[(X(596)+.03*np.cos(an),Y(y)+.03*np.sin(an),.945),(X(596)+rr*1.25*np.cos(an),Y(y)+rr*1.25*np.sin(an),.945),(X(596)+rr*1.25*np.cos(an),Y(y)+rr*1.25*np.sin(an),.91)],.006,6)
    B('p_black',583.6,345.5,584.1,376.5,.12,.72,.002,col=False); B('steel',583.2,346,584,376,.68,.70,.002,col=False)
    for a,b in((289,313),(313,345),(345,377),(377,404)): B('oakk',594,a+.15,608,b-.15,1.55,2.38,.002)
    B('steel',592,345.5,608,376.5,1.5,1.55,.003); B('ledw',598,290,599,403,1.542,1.548,0,col=False); area((X(600),Y(360),1.53),(.2,0,-1),(0,1,0),2.4,.03,.9,W)
    bottle(604,395,.9,s=.9,cap='p_white'); vase('p_cream',602,320,.9,.7,1); bottle(512,295,.9,'p_green',.8,'p_black')
    with off(-128.5,11.5): washer()
    for y in(420,426): tube('steel',[(X(455),Y(y),2.12),(X(560),Y(y),2.12)],.011,10,col=False)
    B('wicker',455,435,470,447,0,.3,.012,col=False)
    for x,y in((530,330),(560,330),(560,380),(530,380),(500,430),(540,430),(489,465)): spot(x,y,HC,.85,col=W)
# ---------------- corridor, WC, store, bathrooms
# ---------------- corridor: C2P mirror panels between doors
with room('corridor'):
    for a,b in((617,676),(718,730),(772,830)): B('mirt',a,241,b,241.6,.04,2.38,0,skip='+y-x+x-z+z',col=False); B('dark',a-.3,240.8,a+.3,241.8,0,2.4,0,col=False)
    for x in(625,670,715,760,805): spot(x,262,HC,1.1)
FX=np.diag([-1.,1,1,1])
with xf(T(662/S,0)@FX):
    with off(0,10): mbath()
with xf(T(631/S,0)@FX):
    with off(0,5): bath2()
with room('mbath'):
    B('stone',841,290,846,341,0,.9,.002); B('quartz_top',841,290,847,341,.9,.92,.003); blob('towel',(X(842),Y(320),.92),(X(846),Y(305),1.0),.02,n=4,col=False)
with room('wc'):
    toilet(565,470,90); box('ceramic',X(513),Y(487),.78,X(529),Y(479.5),.90,.02,k=3); tube('chrome',spline([(X(521),Y(486.4),.9),(X(521),Y(486.4),.98),(X(521),Y(483),.99)],5),.011,8)
    B('mirror',513,486.4,529,486.8,1.15,1.85,0,skip='-y-x+x-z+z',col=False); spot(537,470,HC,1.4)
with room('hs'):
    B('wbuilt',386,402,406,485,0,.86,.003); B('quartz_top',386,402,406.5,485,.86,.89,.003)
    for z in(1.25,1.65,2.05): B('walnut',386,402,402,485,z,z+.03,.003)
    B('wicker',388,410,398,424,.89,1.02,.012,col=False); vase('p_cream',394,440,1.28,.9,1); books(394,460,1.68,[('p_cream',.04),('p_white',.04)],.24,.18,90); ball(425,470,0,.1,'p_teal')
    spot(420,425,HC,2.4,col=(1,.86,.7)); spot(420,465,HC,2.0,col=(1,.86,.7))
# ---------------- master: C2P master mirrored left to right
with xf(T(668/S,0)@FX):
    with off(0,-1):
        with room('master'):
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
                P=np.array([[(X(466.7),Y(yc),z0+.0),(X(466.7),a,b)] for a,b in q]); patch(P,'mirror',np.tile([-1.,0,0],(len(q),2,1)),lm=np.zeros((len(q),2,2)),col=False)
                tube('bronzeO',[(X(466.6),a,b) for a,b in q]+[q and (X(466.6),q[0][0],q[0][1])],.008,6,col=False)
            arch(160,1.05,.72,2.12); arch(186,.72,.60,1.55)
            # dressing table at the window, yellow stool, wardrobe
            B('wgloss',446,122,462.6,147,.73,.76,.004); B('wbuilt',447,122.5,462.6,146.5,.60,.73,.003)
            for y in(123,146): B('wbuilt',447,y-.6,448.4,y+.6,0,.73,.002)
            with xf(T(X(456),Y(135),.76)@Rz(-90)): pass
            slab('ochre',rrect(X(437),Y(140),X(447),Y(129),.04,4),.40,.47,.02)
            for x,y in((438,130),(446,130),(438,139),(446,139)): cyl('p_white',X(x),Y(y),0,.40,.012,8)
            bottle(458,126,.76,'p_amber',.6,'p_gold'); vase('p_cream',458,142,.76,.6,1); blobs('p_gold',(X(456),Y(133),.76),[(0,0,.04,.04,1)])
            ward(351,258,413,284,n=3); ac('master',418,277.5,456,284,2.28,'-y')
            for x,y in((370,170),(415,150),(415,195),(400,240),(440,250)): spot(x,y,2.7,.85)
# ---------------- bedrooms 3 and 2: D1 bedrooms 2 and 3; bedroom 4: D1 bedroom 4 mirrored
with off(169,-1): bed2()
with off(176,-1): bed3()
with xf(T(638/S,0)@FX):
    with off(0,3): bed4(7)
# ---------------- daylight portals
D_=(.78,.9,1.0)
for x0,x1,y in((618,717,107),(730,831,107),(842,956,120)): area(((X(x0)+X(x1))/2,Y(y),1.25),(0,-1,0),(1,0,0),(x1-x0)/S,2.4,1.,D_,True)
area((X(780),Y(406),1.25),(0,1,0),(1,0,0),2.4,2.4,1.,D_,True); area((X(500),Y(45),1.45),(0,-1,0),(1,0,0),4.8,2.5,2.,D_,True)
area((X(667),Y(365),1.65),(0,1,0),(1,0,0),.65,1.,.6,D_,True); area((X(877),Y(365),1.65),(0,1,0),(1,0,0),1.2,1.,.6,D_,True); area((X(563),Y(429.5),1.6),(-1,0,0),(0,1,0),.75,1.2,.6,D_,True)
RC=dict(living=(392,133,612,284),dry=(333,284,504,404),balcony=(392,43,606,133),corridor=(612,237,841,288),bed2=(617,105,718,237),bed3=(729,105,832,237),master=(841,118,957,288),bed4=(729,288,831,408),mbath=(841,288,957,367),bath2=(617,288,714,367),kitchen=(453,289,608,487),wc=(509,453,565,487),hs=(386,400,442,487))
PC=dict(living=(480,250),dry=(420,330),balcony=(490,90),corridor=(720,262),bed2=(660,200),bed3=(780,200),master=(870,240),bed4=(760,320),mbath=(880,320),bath2=(680,320),kitchen=(555,350),wc=(540,470),hs=(420,440))
GRID=(15.6,11.6); SPAN=17.5; START=(510,255)
