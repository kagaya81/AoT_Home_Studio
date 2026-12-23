# Type C3S, 86 sqm: three bedrooms and a study. Room sizes follow the owners' studio model scaled from Annex B3.
# No showflat, so it mixes: the C4S master (mirrored), D1's bedroom 4 (turned to face north) as bedroom 2,
# C2P's panelled bedroom as bedroom 3, the C2P banquette with the C1 marble TV wall, D1's dining for six,
# the D3F balcony armchairs, D1 bathrooms and WC, and a C2P style oak and greige kitchen.
import geo
geo.OY[0]=490
from rooms import *
from library import *
pillow.__defaults__=(12,True,.001,2.6)
FX=np.diag([-1.,1,1,1]); FY=np.diag([1.,-1,1,1])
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
# helpers from scene_c4s.py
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
c('out',300,-20,324,520,-1,3.2); c('out',300,-20,446,129,-1,3.2); c('out',446,-20,668,102,-1,3.2); c('out',664,-20,900,29,-1,3.2)
c('out',790,29,900,306,-1,3.2); c('out',813,306,900,382,-1,3.2); c('out',753,382,900,476,-1,3.2); c('out',625,476,900,520,-1,3.2); c('out',500,483,625,520,-1,3.2)
c('out',480,408,559,483,-1,3.2); c('out',446,378,515,408,-1,3.2); c('out',300,371,446,520,-1,3.2)
c('master',328,133,441.5,291,0,2.7); c('master',441.5,162,446,291,0,2.7); c('bed4',450,106,552,242,0,2.7); c('bed4',552,162,555,242,0,2.7); c('bed3',559,106,664,242,0,2.7)
c('corridor',475,246,668,291,0,HC); c('master',446,246,471,291,0,HC); c('living',668,123,786,378,0,H); c('living',786,310,809,378,0,HC)
c('balcony',668,31,786,94,0,H); c('balcony',686.5,94,786,119,0,H); c('balcony',686.5,119,786,123,0,2.42); c('balcony',668,29,786,31,0,H)
# solid pipe box in the inner corner by bedroom 3 (the balcony steps round it); the front is open to the floor for the glass railing
c('mbath',328,295,440,345,0,HC); c('mbath',368,345,440,367,0,HC); c('study',450,295,515,374,0,HC); c('bath2',519,295,583,366,0,HC); c('bath2',519,366,558,404,0,HC); c('hs',596,295,655,378,0,2.6)
c('kitchen',587,382,749,441,0,HC); c('out',559,404,583,441,-1,3.2); c('kitchen',583,404,587,439,.95,2.2); c('kitchen',625,441,749,472,0,HC); c('wc',563,445,621,479,0,HC)
c('corridor',471,248.5,475,288.5,0,DH); c('corridor',512,242,553,246,0,DH); c('corridor',561,242,601,246,0,DH); c('master',398,291,438,295,0,DH)
c('corridor',477,291,511,295,0,DH); c('corridor',523,291,559,295,0,DH); c('hs',607,378,636,382,0,DH); c('kitchen',678,378,717,382,0,DH); c('wc',590,441,616,445,0,DH)
c('master',328,129,441.5,133,.06,2.5); c('bed4',450,102,552,106,.06,2.5); c('bed3',559,102,664,106,.06,2.5)
c('mbath',370,367,396,371,1.15,2.15); c('study',462,374,510,378,.95,2.25); c('wc',559,451,563,471,1.6,2.2)
def smat(r,ax,s,p):
    x,y=px(p[0]),py(p[1])
    if ax==2 and s>0:
        if p[2]>.02: return {'master':'winf','bed4':'winf','bed3':'winf'}.get(r,'quartz_top')
        if r=='living': return 'rug_c2p' if 692<x<774 and 133<y<228 else 'oakl'
        return dict(balcony='tile_beige',corridor='oakl',master='rug_c4m',bed4='oakY',bed3='oakl',study='oakl',mbath='floor_tile',bath2='floor_tile',wc='floor_tile',kitchen='floor_tile',hs='floor_tile')[r]
    if ax==2: return 'ceil'
    if r in('mbath','bath2'): return 'stone'
    if r=='kitchen': return 'kstone' if .88<p[2]<1.55 else 'paint'
    if r=='wc': return 'tile_beige'
    if r in('hs','balcony'): return 'paint'
    if r=='master': return 'fab'
    if r in('bed4','study'): return 'linen'
    return 'wallc'
# the thin partitions between the bedrooms and the study's front wall, marked yellow on a marked-up sales plan
HACKW[:]=[('a',('living','bed3')),('b',('bed3','corridor')),('c',('bed4','bed3')),('d',('bed4','corridor')),('e',('bed4','master')),('f',('study','corridor'))]
hack('a','bed3',664,123,668,242,2.7); hack('b','corridor',559,242,664,246,HC); hack('c','bed4',555,162,559,242,2.7); hack('d','corridor',450,242,555,246,HC); hack('e','bed4',446,162,450,242,2.7); hack('f','corridor',450,291,515,295,HC)
hack('ab','corridor',664,242,668,246,HC); hack('bcd','corridor',555,242,559,246,HC); hack('de','corridor',446,242,450,246,HC); hack('df','corridor',471,246,475,291,HC)   # corners go once every wall that meets there has gone; the master's door hangs between d and f
shell(C,smat,{('living','rug_c2p'):lambda x,y:np.stack([(x-692)/82,(y-133)/95],-1),('master','rug_c4m'):lambda x,y:np.stack([(x-328)/118,(y-133)/158],-1)})
# ---------------- doors, entrance
door('corridor',471,248.5,475,288.5); door('corridor',512,242,553,246); door('corridor',561,242,601,246); door('master',398,291,438,295)
door('corridor',477,291,511,295); door('corridor',523,291,559,295); door('hs',607,378,636,382,m=('white','white')); door('kitchen',678,378,717,382); door('wc',590,441,616,445,w=1.5)
with room('living'): # front door on the east wall of the foyer
    main_door('living',809,345.5,-1,'walnut','lever',hi=False)
# ---------------- windows and curtains
window('master',328,441.5,131,.06,2.5,[370,406],fin='R'); window('bed4',450,552,104,.06,2.5,[481,520],fin='R'); window('bed3',559,664,104,.06,2.5,[611.5],fin='L'); window('study',450,515,376,.95,2.25,[486],None,-1)
pel('master',328,441.5,133,139.5); pel('bed4',450,552,106,112.5); pel('bed3',559,664,106,112.5)
cur('master',329,445.5,136,sd=1); cur('bed4',451,554.5,109,sd=2); cur('bed3',560,663.5,109,'sheer',sd=3)
for r,a,b,y,m in (('master',364,378,137,'sheer'),('bed4',509,522,110,'sheer'),('bed3',560,572,111,'taupec'),('bed3',651,663,111,'taupec')):
    with room(r): curtain(X(a),Y(y),X(b),Y(y),.015,2.6,m,pl=.055,amp=.03,seed=a,col=False)
with room('mbath'):
    for x in(370,396): B('winf',x-1,365.8,x+1,371,1.13,2.17,.003)
    for z in(1.15,2.15): B('winf',370,365.8,396,371,z-.025,z+.025,.003)
    B('frost',370,368.8,396,369.2,1.15,2.15,0,skip='-x+x-z+z-y',col=False)
with off(-40,80): wc_window()
with room('kitchen'):   # yard window to the air-con ledge
    for y in(404,421.5,439): B('white',582.6,y-.8,586.4,y+.8,.95,2.2,.003)
    for z in(.95,2.2): B('white',582.6,404,586.4,439,z-.02,z+.02,.003)
    B('glass',584.3,404,584.7,439,.95,2.2,0,skip='-y+y-z+z+x',col=False)
# ---------------- balcony: D3F armchairs looking out, marble side table, plants
with room('balcony'):
    for x in(687.3,785.2): B('winf',x-1,118.6,x+1,123.6,0,2.42,.003)
    B('winf',686.5,118.6,786,123.6,2.34,2.42,.003); B('blackm',686.5,118.8,786,123.4,0,.012,.002,col=False); slider(688.3,784.2,118.6,123.6,3)
    B('railg',668,29.4,786,29.7,.08,1.0,0,skip='-x+x-z+z-y',col=True); B('railk',668,28.7,786,30.3,1.0,1.045,.004); B('white',668,27.5,786,32,0,.09,.003)
    side_rail(668,29.7,94,1)   # west side open down to the pipe box; east side is solid wall
    loose_begin()
    def lounge(x,y,rz,m='boucle'):
        with xf(T(X(x),Y(y))@Rz(rz)): # faces -y
            blob(m,(-.36,-.36,.14),(.36,.30,.30),.04,n=7); blob(m,(-.27,-.38,.28),(.27,.22,.43),.05,n=10,puff=.015); blob(m,(-.36,.18,.2),(.36,.36,.74),.07,n=9)
            for s in(-1,1): blob(m,(s*.31-.06,-.34,.2),(s*.31+.06,.30,.58),.05,n=7)
            for a in(-.28,.28):
                for b in(-.28,.28): cyl('blackm',a,b,0,.15,.012,10)
            with xf(T(0,.10,.63)@Rx(-16)): pillow('burg',.42,.42,.14,col=False)
    globals()['lounge']=lounge
    lounge(703,75,160); lounge(752,75,200)
    cyl('umber',X(727.5),Y(75),0,.03,.16,30); cyl('umber',X(727.5),Y(75),.03,.43,.035,18); cyl('marble2',X(727.5),Y(75),.43,.455,.25,40)
    vase('p_amber',725.5,71,.455,.9,0); books(730,79,.455,[('p_cream',.025),('p_teal',.02)],.2,.14,30)
    for x,y,s in((676,40,1.1),(778,40,.9)): lathe('p_grey',[(0,0),(.16*s,0),(.18*s,.42*s),(.17*s,.42*s),(0,.40*s)],24,(X(x),Y(y),0)); leaves('leafd',(X(x),Y(y),.65*s),150,.26*s,.11,int(x),.85,-.2)
    loose_end()
    for x in(695,727,770):
        for y in(52,98): spot(x,y,H,.6)
# ---------------- living: C2P banquette on the west wall, C1 marble TV wall on the east wall, D1 dining
with room('living'), loose():
    with off(-83,-17):
        # long boucle banquette sofa from C2P, turned to face the TV wall
        s0,s1=152,242
        blob('boucle',(X(752.2),Y(s1),.16),(X(771.6),Y(s0),.43),.05,n=14,puff=.012); blob('boucle',(X(752),Y(s1),.40),(X(757.1),Y(s0),.84),.06,n=14)
        for k in range(5): a=s0+7+k*(s1-s0-14)/5; blob('boucle',(X(756.6),Y(a+(s1-s0-14)/5)+.005,.40),(X(771.2),Y(a)-.005,.50),.05,n=8,puff=.012,wr=.002)
        for a in(s0,s1-7): blob('boucle',(X(752.2),Y(a+7),.16),(X(771.6),Y(a),.70),.05,n=8)
        for x in(754.6,769.6):
            for y in(s0+2,s1-2): cyl('p_black',X(x),Y(y),0,.16,.01,8)
        for y,m,w,rz in((167,'cush_geo',.44,82),(175,'panelc',.48,96),(219,'ochre',.40,88),(227,'panelc',.46,92),(197,'cush_leaf',.42,90)): cush(m,X(761.6),Y(y),.5+w*.45,w,w,.15,rz,-16,col=False)
        # round marble coffee table from C2P
        lathe('p_black',[(0,0),(.2,0),(.22,.02),(.17,.36),(0,.36)],32,(X(808),Y(197),0)); lathe('marbleW',[(0,.36),(.40,.36),(.42,.375),(.42,.40),(.40,.415),(0,.415)],48,(X(808),Y(197),0),crease=60)
        lathe('wicker',[(0,.416),(.14,.416),(.16,.45),(.15,.455),(0,.43)],24,(X(804),Y(199),0),col=False); vase('p_black',814,192,.416,.7,2)
    with off(301.4,11):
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
    with off(-79,-15):
        # dining for six under a bronze bar light
        slab('marble2',rrect(X(800),Y(321),X(867),Y(294),.14,8),.715,.745,.008); slab('umber',rrect(X(806),Y(317),X(862),Y(298),.1,6),.69,.715,.003)
        for x in(814,853): slab('umber',rrect(X(x-4),Y(315),X(x+4),Y(300),.09,7),0,.69,.004)
        for x in(813,833.5,854): stool(x,286.5,0,h=.46); stool(x,328.5,180,h=.46)
        for x in(813,833.5,854):
            for y in(299,316): lathe('p_pot',[(0,.747),(.1,.747),(.135,.757),(.137,.761),(.1,.753),(0,.752)],28,(X(x),Y(y),0),col=False); lathe('p_navy',[(0,.758),(.06,.758),(.098,.768),(.1,.771),(.06,.763),(0,.762)],28,(X(x),Y(y),0),col=False)
        lathe('p_pot',[(0,.746),(.05,.746),(.1,.80),(.105,.85),(.075,.905),(.06,.91),(.055,.9)],28,(X(843.5),Y(307.5),0),col=False); leaves('leafo',(X(843.5),Y(307.5),1.0),110,.14,.065,21,.8); leaves('p_yel',(X(843.5),Y(307.5),1.01),24,.14,.045,22,.8)
        B('bronze',808,306.6,859,308.4,1.80,1.835,.004,col=False); B('led',809,306.9,858,308.1,1.793,1.7995,0,col=False); area((X(833.5),Y(307.5),1.785),(0,0,-1),(1,0,0),1.15,.04,2.2)
        for x in(814,853): tube('bronze',[(X(x),Y(307.5),1.83),(X(x),Y(307.5),H)],.004,6,col=False)
    lathe('p_grey',[(0,0),(.16,0),(.18,.46),(.17,.46),(0,.44)],24,(X(776),Y(133),0)); leaves('leafd',(X(776),Y(133),1.0),160,.30,.12,52,.85,-.2)
    # foyer: smoked mirror over a floating ledge beside the kitchen door
    B('smoke',719,377.5,785,378,.02,2.56,0,skip='-y-x+x-z+z'); B('ledge',720,367,784,377.6,.44,.54,.004); B('led',721,367.6,783,368.2,.432,.438,0,col=False); area((X(752),Y(370),.42),(0,-.2,-1),(1,0,0),1.4,.05,.4)
    ribv('p_brown',729,373,.54,1.1); ribv('p_brown',734,374.5,.54,.95); lathe('p_cream',[(0,.54),(.07,.54),(.12,.57),(.125,.58),(0,.555)],24,(X(774),Y(373),0),col=False)
    for x,y in((695,153),(695,213),(745,153),(745,213),(705,258),(755,258),(705,330),(760,345),(797,344)): spot(x,y,H if x<786 else HC,.95)
ac('living',704,123,739,131.5,2.5,'+y')
# ---------------- corridor
with room('corridor'):
    for x in(486,530,584,640): spot(x,268,HC,1.3)
    with loose(): frame('bronze','art1',626,290.6,1.15,.6,.45,180,0,.02,.02)
# ---------------- study: desk on the west wall under lit shelves
with room('study'), off(1,8), loose():
    B('paleoak',449.4,296,463,354,.725,.755,.004); B('umber',450.5,298,461.5,352,.64,.725,.003)
    for y in(299,351): tube('bronze',[(X(461.5),Y(y),0),(X(461.5),Y(y),.66)],.011)
    for z in(1.34,1.70): B('paleoak',449.2,300,458.5,350,z,z+.026,.003); B('led',449.4,301,449.9,349,z-.006,z-.001,0,col=False); area((X(455),Y(325),z-.01),(.1,0,-1),(0,1,0),1.1,.03,.35)
    with xf(T(X(472),Y(325))@Rz(-90)):
        slab('greyup',rrect(-.22,-.2,.22,.22,.08,5),.44,.50,.02)
        with xf(T(0,.2,.5)@Rx(-12)): box('greyup',-.22,-.03,0,.22,.03,.38,.025,k=3)
        for a,b in((-.18,-.16),(.18,-.16),(.18,.17),(-.18,.17)): tube('bronzeO',[(a,b,.44),(a*1.1,b*1.1,0)],.009,8)
    table_lamp(455,345,.755,1); books(455,305,.755,[('p_teal',.03),('p_cream',.025),('p_red',.02)],.24,.17,90)
    for i,(h,mm) in enumerate(((.22,'p_cream'),(.24,'p_navy'),(.2,'p_orange'),(.23,'p_grey'),(.21,'p_teal'))): B(mm,451,306+i*1.5,457,307.3+i*1.5,1.366,1.366+h,.002,col=False)
    vase('p_amber',454,330,1.366,.9,0); vase('p_black',454,312,1.726,1.,1); books(454,340,1.726,[('p_yel',.03),('p_grey',.03)],.2,.14,90)
    for x,y in((485,310),(485,350)): spot(x,y,HC,.9)
# ---------------- bath 2: vanity on the west wall, toilet on the east wall, shower at the south end
with room('bath2'), off(-8,3):
    vanity(527.2,292,546,326,'W','bath2'); B('cabup',527.2,292,535.4,326,1.3,2.15,.002); B('mirror',535.5,292,535.8,326,1.3,2.15,0,skip='-x-y+y-z+z',col=False)
    B('stone',582,330,590,362,0,1.02,.002); B('quartz_top',581.4,330,590,362,1.02,1.04,.003); toilet(582,346,90)
    B('glass',527,367.8,566,368.1,.02,2.1,0,skip='-x+x-z+z',col=False); B('chrome',526.6,367.4,527.4,368.5,0,2.1,.001); shower(546,400.8,0)   # shower in the west recess, services shaft on its east, as on the sales plan
    for x,y in((555,310),(555,345),(546,385)): spot(x,y,HC,1.3)
# ---------------- kitchen: south counter with hob and sink, oak uppers, fridge and washer on the east wall
with room('kitchen'):
    W=(1,.86,.7)
    B('kcab',625,448,749,472,.1,.86,.002); B('dark',625.5,448.5,749,472,0,.1,.002)
    for x in(646,672,698,724): B('dark',x-.1,447.6,x+.1,448.2,.1,.86,0,col=False)
    for a,b,c_,d in((625,446,749,452),(625,467,749,472),(625,452,705,467),(735,452,749,467)): B('quartz_top',a,b,c_,d,.86,.9,.003)
    for a,b,c_,d in((705,452,705.5,467),(734.5,452,735,467),(705,452,735,452.5),(705,466.5,735,467)): B('steel',a,b,c_,d,.70,.895,0)
    B('steel',705,452,735,467,.695,.70,0); tube('chrome',spline([(X(720),Y(470),.9),(X(720),Y(470),1.18),(X(720),Y(467),1.24),(X(720),Y(462),1.2),(X(720),Y(461),1.14)],6),.011,10); cyl('chrome',X(720),Y(470),.9,.95,.022,16)
    B('p_black',643,451,671,469,.9,.907,.003)
    for x,rr in((651,.085),(663,.1)):
        cyl('steel',X(x),Y(460),.907,.92,rr*.55,20)
        for a in range(4): an=a*np.pi/2+.4; tube('blackm',[(X(x)+.03*np.cos(an),Y(460)+.03*np.sin(an),.945),(X(x)+rr*1.25*np.cos(an),Y(460)+rr*1.25*np.sin(an),.945),(X(x)+rr*1.25*np.cos(an),Y(460)+rr*1.25*np.sin(an),.91)],.006,6)
    B('p_black',643.5,447.4,670.5,448,.12,.72,.002,col=False); B('steel',644,446.6,670,447.4,.68,.70,.002,col=False)
    for a,b in((625,643),(643,671),(671,697),(697,723),(723,749)): B('oakk',a+.15,458,b-.15,472,1.55,2.38,.002)
    B('steel',643,454,671,472,1.5,1.55,.003); B('ledw',626,463,748,464,1.542,1.548,0,col=False); area((X(687),Y(465),1.53),(0,-.2,-1),(1,0,0),2.8,.03,1.,W)
    B('oakk',720,385,749,414,2.0,2.38,.003)   # cabinet over the fridge space (fridge not supplied)
    with loose():
        B('oakk',720,385,749,414,0,2.0,.003); B('wbuilt',719.4,386,720,413,.08,2.3,.002)
        for y in(398.5,401): B('steel',718.6,y-.3,719.4,y+.3,.9,1.6,.002,col=False)
    with xf(T(X(726),Y(428))@Rz(90)@T(-X(617.5),-Y(444.5))): washer()
    B('quartz_top',722,414,749,443,.86,.9,.003); B('oakk',733,414,749,443,1.55,2.38,.002)
    loose_begin(); bottle(745,420,.9,s=.85,cap='p_white'); B('wicker',738,430,747,440,.9,1.02,.012,col=False)
    bottle(630,455,.9,'p_green',.8,'p_black'); lathe('p_wood',[(0,.901),(.1,.902),(.12,.93),(0,.92)],24,(X(690),Y(462),0),col=False)
    for y in(398,404): tube('steel',[(X(596),Y(y),2.12),(X(660),Y(y),2.12)],.011,10,col=False)
    B('wicker',598,428,612,440,0,.3,.012,col=False); loose_end()
    for x,y in((610,410),(650,420),(690,420),(690,455),(730,455),(735,400)): spot(x,y,HC,.85,col=W)
# ---------------- household shelter
with room('hs'), loose():
    for z in(.5,1.0,1.5,2.0): slab('walnut',rrect(X(597),Y(360),X(613),Y(300),.1,5),z,z+.035,.004)
    for y in(310,330,350): B('p_gbox',598,y-6,612,y+6,.535,.78,.01,col=False)
    B('wicker',599,305,612,316,1.035,1.2,.012,col=False); bottle(605,340,1.035,s=1.0,cap='p_white')
    spot(627,335,2.6,5,col=(1,.86,.7))
# ---------------- master bedroom: C4S master mirrored left to right
with xf(T(544/S,0)@FX), off(-3,10):
    with room('master'), loose():
        ya,yb=131,216
        B('trav',853.2,ya,856,yb,0,2.7,.003,skip='-z+z'); 
        for y in(159.3,187.6): B('p_brown',853.0,y-.12,853.4,y+.12,0,2.7,0,col=False)
        lathe('trav',[(.026+.010*np.cos(z_*2*np.pi/.17),z_) for z_ in np.linspace(0,2.7,220)],14,(X(854.8),Y(216.2),0),crease=200,col=False)
        blob('bed',(X(848.5),Y(215),.06),(X(853.3),Y(133),1.08),.03,n=10); B('led',851.4,134,852.2,214,1.082,1.088,0,col=False); area((X(851),Y(174),1.11),(-.12,0,1),(0,1,0),1.8,.04,1.3)
        bedset(772,138,850,214,h=.50,head=-1,base='umber'); pillows([('pil',842,157,.72,.68,.44,.18,-90,-24),('pil',842,195,.72,.68,.44,.18,-90,-24),('pil',836,159,.70,.64,.42,.17,-92,-30),('pil',836,193,.70,.64,.42,.17,-87,-30),('greyf',828,164,.71,.5,.5,.15,-84,-30),('cush_geo',823,178,.71,.46,.46,.15,-96,-32)])
        blob('throw',(X(770.8),Y(214.9),.25),(X(793),Y(137.1),.566),.05,n=20,puff=.016,wr=.004)
        B('mirt',855.2,219.5,855.8,252,.04,2.5,0,skip='+x-y+y-z+z'); B('bronze',854.8,218.8,856,219.5,0,2.52,.001); B('limew' if 0 else 'fab',853,252,856,254.5,0,2.7,.002,skip='-z+z')
        ward(794,254.5,856,281); B('ward',793.4,254.5,794.1,281,0,2.7,.001)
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
    ac('master',744.5,273.5,781,281,2.25,'-y')
# ---------------- bedroom 2: D1 bedroom 4 turned to face its north window; bedroom 3: C2P panelled bedroom
with xf(T(0,(2*490-520)/S)@FY), off(4,-7): bed4(16)
with off(-22,15):
    with room('bed3'), loose():
        for i in range(5): a=93+i*26; B('panelc',681,a+.12,684,a+25.9,0,2.7,.003,skip='-z+z')
        B('panelc',679.5,93,684,221,1.22,1.27,.003); B('led',679.4,94,680,220,1.215,1.22,0,col=False); area((X(679),Y(157),1.21),(-.3,0,-1),(0,1,0),2.8,.04,.9)
        bedset(602,106,679.5,166,h=.5,head=-1,base='umber'); pillows([('pil',672,121,.72,.62,.42,.17,-90,-22),('pil',672,151,.72,.62,.42,.17,-90,-22),('greyup',665,128,.70,.46,.42,.15,-86,-30),('greyup',665,145,.70,.46,.42,.15,-94,-30)])
        blob('throw' if 0 else 'panel',(X(600),Y(167),.3),(X(618),Y(105),.535),.05,n=14,puff=.012)
        for y in(99,173): slab('marbleW',rrect(X(667),Y(y+5),X(679.5),Y(y-5),.04,3),.46,.52,.004); B('wgloss',668,y-4,679.5,y+4,.38,.46,.003); bottle(674,y,.52,'p_smoke',.5,'p_black',None)
        B('wbuilt',582,174,589,200,0,2.4,.003); 
        for z in(.5,.95,1.4,1.85): B('wgloss',582,174.4,589.4,199.6,z,z+.03,.003,col=False); area((X(584),Y(187),z+.2),(1,0,0),(0,1,0),.55,.35,.35,(1,.86,.7))
        vase('p_red',586,187,.98,.9,2); blobs('p_white',(X(586),Y(187),1.43),[(0,0,.05,.05,1),(0,.05,.05,.05,1),(0,-.05,.05,.05,1),(0,0,.1,.05,1)]); books(586,187,1.88,[('p_cream',.03),('p_grey',.03)],.16,.12,90)
        ward(631,202,684,227,n=2); B('mirror',658,201.2,683.4,201.6,.06,2.36,0,skip='-y-x+x-z+z',col=False)
        slab('greyup',rrect(X(605),Y(192),X(640),Y(172),.06,4),.003,.012,.003,under=False,col=False)
        ac('bed3',587,220,622,227,2.28,'-y')
        for x,y in((615,140),(655,140),(640,200)): spot(x,y,2.7,.85)
# ---------------- bathrooms and WC: D1 modules
with off(0,10): mbath()
with off(-40,80): wc()
# ---------------- daylight portals
D=(.78,.9,1.0)
for x0,x1,y,s,z0,z1 in ((330,444,139,-1,.05,2.45),(452,553,112,-1,.05,2.45),(561,662,112,-1,.05,2.45)):
    area(((X(x0)+X(x1))/2,Y(y),(z0+z1)/2),(0,s,0),(1,0,0),(x1-x0)/S,z1-z0,1.,D,True)
area((X(727),Y(33),1.45),(0,-1,0),(1,0,0),2.8,2.5,1.5,D,True); area((X(383),Y(364),1.65),(0,1,0),(1,0,0),.6,1.,.6,D,True); area((X(482),Y(372),1.6),(0,1,0),(1,0,0),1.2,1.2,.7,D,True); area((X(565),Y(461),1.9),(1,0,0),(0,1,0),.45,.55,.5,D,True)
RC=dict(master=(328,133,446,291),bed4=(450,106,555,242),bed3=(559,106,664,242),corridor=(446,246,668,291),living=(668,123,809,378),balcony=(668,29,786,123),mbath=(328,295,440,367),study=(450,295,515,374),bath2=(519,295,583,404),hs=(596,295,655,378),kitchen=(587,382,749,472),wc=(563,445,621,479))
PC=dict(master=(400,210),bed4=(502,170),bed3=(610,170),corridor=(560,268),living=(730,240),balcony=(727,90),mbath=(400,330),study=(486,338),bath2=(550,335),hs=(625,340),kitchen=(680,420),wc=(590,460))
GRID=(12.5,11.5); SPAN=16.; START=(735,240)
