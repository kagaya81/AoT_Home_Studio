# Type D4P, 112 sqm: four bedrooms, living and dining along the balcony, a dry kitchen by the entrance and a wet kitchen
# whose sink looks through a glass window onto the dining area (after the Rivelle E1 showflat).
# Walls measured off the developer's Annex B3 plan (living 5.5 x 6.15 m, bedrooms 2.5 x 3.2 m, master 2.8 x 4.0 m, HS 1.35 x 2.35 m, yard 1.8 m). No showflat, so it mixes: the C1 marble TV wall,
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
# plan pixels at 42 px/m from the dimensioned plan: x = 392 + mm*.042 from the living room's west wall, y = 133 + mm*.042 from the balcony door line
c('out',300,-20,1000,40.6,-1,3.2); c('out',623,40.6,1000,78.1,-1,3.2); c('out',627,78.1,1000,104,-1,3.2); c('out',849.6,38,1000,118.5,-1,3.2); c('out',975.6,38,1000,520,-1,3.2)
c('out',300,38,384,520,-1,3.2); c('out',366,396,470,520,-1,3.2); c('out',470,494,1000,520,-1,3.2)
c('out',622.4,374,736.6,452.4,-1,3.2); c('out',643.6,452.4,736.6,494,-1,3.2); c('out',736.6,433.5,1000,520,-1,3.2); c('out',850,374,1000,435,-1,3.2)
c('balcony',392,45.6,623,78.1,0,H); c('balcony',392,78.1,613.7,103.2,0,H); c('balcony',392,103.2,598,128,0,H); c('balcony',392,128,598,133,0,2.42); c('balcony',392,40.6,623,45.6,0,H)   # open to the floor: a glass railing, not a parapet; column and pipe box in the inner corner
HN=2.6
c('living',392,133,623,290.5,0,H); c('dry',392,290.5,521.5,391,0,HN)   # the front door opens straight into the dry kitchen
c('corridor',623,246,811.5,290,0,HC); c('master',815.5,246,849.8,290,0,HC)   # the master's own door stands in the corridor, 0.8 m before the room
c('corridor',627,290,659.8,300.3,0,2.35)   # DB/ST cupboard; the services shaft is the solid block behind it
c('corridor',689,242,730,246,0,DH); c('corridor',744.6,242,784,246,0,DH); c('corridor',811.5,248,815.5,288,0,DH)
c('corridor',669.3,290,702,294.5,0,DH); c('corridor',744.6,290,784,294.5,0,DH); c('master',857,290,896,294.5,0,DH)
c('bed2',627,108,732,242,0,2.7); c('bed3',740.6,108,845.6,242,0,2.7); c('master',854,122.5,971.6,290,0,2.7); c('bed2',732,162.5,736.4,242,0,2.7); c('master',849.8,162.5,854,290,0,2.7); c('bed4',740.6,294.5,845.6,429.5,0,2.7)
c('bed2',627,104,732,108,.06,2.5); c('bed3',740.6,104,845.6,108,.06,2.5); c('master',854,118.5,971.6,122.5,.06,2.5); c('bed4',740.6,429.5,845.6,433.5,.06,2.5)
c('mbath',854,294.5,971.6,346.7,0,HC); c('mbath',854,346.7,928.4,369.5,0,HC); c('mbath',899,369.5,926,374,1.15,2.15)
c('bath2',664.9,294.5,732,369.5,0,HC); c('bath2',627,328.5,664.9,369.5,0,HC); c('bath2',694.5,369.5,725,374,1.15,2.15)   # shower beside the shaft
c('kitchen',528,294.5,618.2,391,0,HC); c('kitchen',543,391,618.2,452.4,0,HC); c('kitchen',543,452.4,575.8,489.6,0,HC); c('kitchen',528,290.5,582.5,294.5,.95,2.3); c('kitchen',521.5,290.5,528,321.7,.95,2.3); c('kitchen',521.5,321.7,528,357.5,0,DH)
c('wc',580.9,457.4,639.3,490.2,0,HC); c('wc',585.5,452.4,609.5,457.4,0,DH); c('wc',639.3,470,643.6,488,1.6,2.2); c('hs',476,402,532,489.4,0,2.6); c('kitchen',532,415,543,450,0,DH); c('kitchen',618.2,411,622.4,450,.95,2.2)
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
# the thin partitions between the bedrooms, and bedroom 4's front wall: not black ("not to be hacked") on the developer's plan
HACKW[:]=[('a',('living','bed2')),('b',('bed2','corridor')),('c',('bed2','bed3')),('d',('bed3','corridor')),('e',('bed3','master')),('f',('bed4','corridor'))]
hack('a','bed2',623,133,627,242,2.7); hack('b','corridor',627,242,736.4,246,HC); hack('c','bed2',736.4,162.5,740.6,242,2.7); hack('d','corridor',740.6,242,845.6,246,HC); hack('e','bed3',845.6,162.5,849.8,242,2.7); hack('f','corridor',740.6,290,845.6,294.5,HC)
hack('ab','corridor',623,242,627,246,HC); hack('bcd','corridor',736.4,242,740.6,246,HC); hack('de','corridor',845.6,242,849.8,246,HC); hack('df','corridor',811.5,246,815.5,290,HC)   # corners go once every wall that meets there has gone; the master's door hangs between d and f
shell(C,smat,{('living','rug_living'):lambda x,y:np.stack([(x-400)/100,(y-140)/96],-1),('master','rug_c2m'):lambda x,y:np.stack([(x-858)/100,(y-119)/100],-1)})
# ---------------- doors, entrance
door('corridor',689,242,730,246); door('corridor',744.6,242,784,246); door('corridor',811.5,248,815.5,288); door('corridor',669.3,290,702,294.5); door('corridor',744.6,290,784,294.5); door('master',857,290,896,294.5)
door('kitchen',532,415,543,450,m=('white','white')); door('wc',585.5,452.4,609.5,457.4,w=1.5)
with room('corridor'):   # DB/ST: a pair of flush cupboard doors in the corridor wall
    B('white',627.2,290.3,659.6,291.3,.02,2.33,.003); B('dark',643.25,290.1,643.55,291.3,.03,2.32,0,col=False)
    for x in(640.9,645.9): B('steel',x-.25,289.7,x+.25,290.3,1.0,1.25,.001,col=False)
with room('dry'):  # front door on the west wall
    main_door('dry',392,366,1,'dark','pull',hi=False)
# ---------------- windows and curtains
window('bed2',627,732,106,.06,2.5,[679],fin='R'); window('bed3',740.6,845.6,106,.06,2.5,[793],fin='L'); window('master',854,971.6,120.5,.06,2.5,[893,932],fin='L'); window('bed4',740.6,845.6,431.5,.06,2.5,[793],s=-1)
pel('bed2',627,732,108,114.5); pel('bed3',740.6,845.6,108,114.5); pel('master',854,971.6,122.5,129); pel('bed4',740.6,845.6,423,429.5)
cur('bed2',628,731,111,sd=2); cur('bed3',741.6,844.6,111,sd=3); cur('master',855,970.6,125.5,sd=1); cur('bed4',741.6,844.6,426,'sheer',sd=4)
for r,a,b,y,m in (('master',900,914,124,'taupec'),('bed2',680,693,113,'sheer'),('bed3',794,806,113,'sheer')):
    with room(r): curtain(X(a),Y(y),X(b),Y(y),.015,2.6,m,pl=.06,amp=.03,seed=a,col=False)
for r,x0,x1,y in (('bath2',694.5,725,369.7),('mbath',899,926,369.7)):
    with room(r):
        for x in(x0,x1): B('winf',x-1,y-.2,x+1,y+4,1.13,2.17,.003)
        for z in(1.15,2.15): B('winf',x0,y-.2,x1,y+4,z-.025,z+.025,.003)
        B('frost',x0,y+1.8,x1,y+2.2,1.15,2.15,0,skip='-x+x-z+z+y',col=False)
with room('kitchen'):
    for y in(411,430.5,450): B('white',618,y-.8,622.4,y+.8,.95,2.2,.003)
    for z in(.95,2.2): B('white',618,411,622.4,450,z-.02,z+.02,.003)
    B('glass',620.2,411,620.6,450,.95,2.2,0,skip='-y+y-z+z+x',col=False)
with room('wc'):   # louvred window over the AC ledge
    for y in(470,488): B('winf',639.1,y-.8,643.6,y+.8,1.58,2.22,.003)
    for z in(1.6,2.2): B('winf',639.1,470,643.6,488,z-.02,z+.02,.003)
    B('frost',641.2,470,641.6,488,1.6,2.2,0,skip='+x-z+z-y+y',col=False)
with room('balcony'):
    for x in(392.8,597.2): B('winf',x-1,127.6,x+1,133.4,0,2.42,.003)
    B('winf',392,127.6,598,133.4,2.34,2.42,.003); B('blackm',392,127.8,598,133.2,0,.012,.002,col=False); slider(393.8,596.2,127.6,133.4,6)
    B('railg',392,41,623,41.3,.08,1.0,0,skip='-x+x-z+z-y',col=True); B('railk',392,40.3,623,41.9,1.0,1.045,.004); B('white',392,39.1,623,43.6,0,.09,.003)
    side_rail(623,41.3,78.1,-1)   # east side open down to the pipe box; west side is solid wall
# ---------------- balcony: D1 planter and bench at the west end, D3F armchairs at the east end
with off(-269,-15): balcony_set()
with room('balcony'), loose():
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
with xf(T(236.6/S,0)@FX), loose():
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
with room('living'), loose():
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
    loose_begin()
    for y in(158,178,198,218): leather_chair(533,y,-90); leather_chair(579,y,90)
    for y in(163,188,213): globe_pendants((556,),y,1.72,ceiling=H)
    lathe('p_wood',[(0,.751),(.14,.752),(.2,.79),(.205,.81),(.19,.81),(0,.78)],30,(X(556),Y(178),0),col=False); blobs('p_orange',(X(556),Y(178),.79),[(.05,0,.04,.04,1),(-.04,.03,.04,.04,1),(0,-.05,.04,.04,1)])
    ribv('glass',556,203,.751,1.2); leaves('leaf',(X(556),Y(203),1.02),26,.09,.06,6,.6)
    lathe('p_grey',[(0,0),(.16,0),(.18,.46),(.17,.46),(0,.44)],24,(X(614),Y(142),0)); leaves('leafd',(X(614),Y(142),1.0),160,.30,.12,53,.85,-.2)
    frame('bronze','art3',622.4,200,1.5,1.0,.7,-90,0,.02,.02); loose_end()
    for x,y in((420,150),(420,230),(470,260),(520,150),(520,230),(590,150),(590,230),(560,265)): spot(x,y,H,.95)
ac('living',430,133,465,141.5,2.5,'+y')
# ---------------- dry kitchen after the Rivelle E1 showflat: plain greige quartz counter facing the living room (no sink),
# a framed doorway behind it into the wet kitchen, whose sink sits under a clear glass window onto the dining area,
# and tall units on the back wall: fridge, bronze-mirror cabinet, and a lit glassware niche over drawers
with room('dry'):
    with off(19,10):
        peninsula(439.7,280.5,502.5,310,front='-y',waterfall='-x')
        loose_begin()
        lathe('p_wood',[(0,.901),(.17,.901),(.18,.915),(.17,.92),(0,.912)],32,(X(470),Y(296),0),col=False)
        lathe('glass',[(0,.915),(.05,.915),(.065,.98),(.045,1.08),(.02,1.13),(.022,1.2),(0,1.2)],20,(X(467),Y(295),0),col=False)
        for dx in(3.2,5.2): lathe('p_smoke',[(0,.915),(.028,.915),(.03,.99),(0,.98)],14,(X(470+dx),Y(298),0),col=False)
        lathe('p_white',[(0,.901),(.06,.901),(.13,.95),(.135,.96),(0,.93)],28,(X(452),Y(298),0),col=False); blobs('p_lime',(X(452),Y(298),.95),[(.04,0,.035,.035,1),(-.03,.03,.035,.035,1),(0,-.04,.035,.035,1)])
        loose_end()
    cove(392,290.5,521.5,290.5,HN-.02,face='-y')
    B('dark',459,370,521.3,391,0,.08,.002)
    B('greigeL',459.2,370.5,475.8,391,.08,2.4,.002); B('dark',459.4,370.2,475.6,370.6,1.3,1.306,0,col=False); B('steel',474,369.6,474.5,370.5,1.0,1.25,.001,col=False)
    B('greigeL',476.1,370.5,521.3,391,2.0,2.4,.002); B('dark',498.6,370.2,498.9,370.6,2.02,2.38,0,col=False)   # cabinet over the fridge space (fridge not supplied)
    B('greigeL',518.6,370.5,521.3,391,.08,2.0,.002)
    with loose(): B('greigeL',476.3,370.5,518.4,391,.08,2.0,.002); B('steel',514,369.6,514.6,370.5,.9,1.65,.002,col=False)
    # entrance: low shoe cabinet with a smoked mirror over it on the south wall
    loose_begin()
    B('smoke',395,390.5,460,391,.95,2.4,0,skip='-y-x+x-z+z'); B('wbuilt',395,380,460,391,.12,.92,.003); B('dark',395.5,379.6,459.5,380.2,0,.12,.002); B('wgloss',394.6,379.4,460.4,391,.92,.95,.003)
    ribv('p_brown',402,385,.95,1.1); lathe('p_cream',[(0,.95),(.07,.95),(.12,.98),(.125,.99),(0,.965)],24,(X(450),Y(385),0),col=False)
    loose_end()
    for x,y in((410,335),(410,372),(445,345),(480,345),(505,345),(440,380)): spot(x,y,HN,.95)
# ---------------- wet kitchen: sink run under the glass window onto the dining area, hob run on the east wall, yard with washer, WC and the store
with room('kitchen'):
    W=(1,.86,.7)
    for y in(322.7,356.5): B('oakk',521,y-1,528.5,y+1,0,DH+.02,.002,skip='-z')
    B('oakk',521,321.7,528.5,357.5,DH,DH+.04,.002)
    # L of glass: along the dining side and round the corner to the kitchen door
    B('greigeL',581.9,290.5,582.5,294.5,.95,2.3,.001,col=False); B('greigeL',521.5,321.1,528,321.7,.95,2.3,.001,col=False); B('greigeL',524.1,291.9,525.3,293.1,.95,2.3,.001,col=False)
    for z in(.95,2.3): B('greigeL',521.5,290.5,582.5,294.5,z-.015,z+.015,.001,col=False); B('greigeL',521.5,294.5,528,321.7,z-.015,z+.015,.001,col=False)
    B('glass',525.3,292.3,581.9,292.7,.95,2.3,0,skip='-x+x-z+z',col=False); B('glass',524.5,293.1,524.9,321.1,.95,2.3,0,skip='-y+y-z+z',col=False)
    with off(-2.6,-3.5):
        B('kcab',530.6,299,599.8,322,.1,.86,.002); B('dark',530.6,299,599.2,322,0,.1,.002)
        for a,b,c_,d in((530.6,298,599.8,301),(530.6,317,599.8,322.6),(530.6,301,545,317),(572,301,599.8,317)): B('quartz_top',a,b,c_,d,.86,.9,.003)
        for a,b,c_,d in((545,301,545.5,317),(571.5,301,572,317),(545,301,572,301.5),(545,316.5,572,317)): B('steel',a,b,c_,d,.70,.895,0)
        B('steel',545,301,572,317,.695,.70,0); tube('chrome',spline([(X(558),Y(299.5),.9),(X(558),Y(299.5),1.18),(X(558),Y(302),1.24),(X(558),Y(307),1.2),(X(558),Y(308),1.14)],6),.011,10); cyl('chrome',X(558),Y(299.5),.9,.95,.022,16)
    B('kcab',597.2,294.5,618.2,410.8,.1,.86,.002); B('dark',597.8,318.5,618.2,410.8,0,.1,.002); B('quartz_top',596.6,294.5,618.2,411,.86,.9,.003)
    B('kcab',528.3,364,543,390.8,.1,.86,.002); B('dark',528.3,364.5,542.5,390.8,0,.1,.002); B('quartz_top',528.1,363.6,543.4,391,.86,.9,.003)   # low cabinet behind the sliding door
    with off(-4.8,0):
        B('p_black',605,335,621,367,.9,.907,.003)
        for y,rr in((343,.085),(359,.1)):
            cyl('steel',X(613),Y(y),.907,.92,rr*.55,20)
            for a in range(4): an=a*np.pi/2+.4; tube('blackm',[(X(613)+.03*np.cos(an),Y(y)+.03*np.sin(an),.945),(X(613)+rr*1.25*np.cos(an),Y(y)+rr*1.25*np.sin(an),.945),(X(613)+rr*1.25*np.cos(an),Y(y)+rr*1.25*np.sin(an),.91)],.006,6)
        B('p_black',601.6,335.5,602.1,366.5,.12,.72,.002,col=False); B('steel',601.2,336,602,366,.68,.70,.002,col=False)
        for a,b in((294.5,320),(320,335),(335,367),(367,391)): B('oakk',609,a+.15,623,b-.15,1.55,2.38,.002)
        B('steel',607,335.5,623,366.5,1.5,1.55,.003); B('ledw',613,296,614,390,1.542,1.548,0,col=False); area((X(615),Y(343),1.53),(.2,0,-1),(0,1,0),2.1,.03,.9,W)
    with loose(): bottle(618,383,.9,s=.9,cap='p_white'); vase('p_cream',617,306,.9,.7,1); bottle(534,303,.9,'p_green',.8,'p_black')
    with off(-58.1,22.4): washer()
    B('quartz_top',543.2,466,575.6,489.6,.86,.9,.003)
    for y in(424,430): tube('steel',[(X(546),Y(y),2.12),(X(616),Y(y),2.12)],.011,10,col=False)
    with loose(): B('wicker',547,453,560,464,0,.3,.012,col=False)
    for x,y in((550,335),(575,320),(575,355),(560,380),(580,420),(560,460)): spot(x,y,HC,.85,col=W)
with room('wc'):   # WC under the window on the east wall, corner basin by the door
    B('stone',631.3,457.6,639.1,490,0,1.02,.002); B('quartz_top',630.7,457.6,639.2,490,1.02,1.04,.003); toilet(631.3,473.8,90)
    box('ceramic',X(584),Y(490),.78,X(598.4),Y(481.5),.90,.02,k=3); tube('chrome',spline([(X(591.2),Y(489.5),.9),(X(591.2),Y(489.5),.98),(X(591.2),Y(486),.99)],5),.011,8)
    B('mirror',583,489.6,599.4,490,1.15,1.85,0,skip='-y-x+x-z+z',col=False); spot(608,473,HC,1.4)
with off(90,-7), loose():
    with room('hs'):
        B('wbuilt',386,402,406,485,0,.86,.003); B('quartz_top',386,402,406.5,485,.86,.89,.003)
        for z in(1.25,1.65,2.05): B('walnut',386,402,402,485,z,z+.03,.003)
        B('wicker',388,410,398,424,.89,1.02,.012,col=False); vase('p_cream',394,440,1.28,.9,1); books(394,460,1.68,[('p_cream',.04),('p_white',.04)],.24,.18,90); ball(425,470,0,.1,'p_teal')
        spot(420,425,2.6,2.4,col=(1,.86,.7)); spot(420,465,2.6,2.0,col=(1,.86,.7))
# ---------------- corridor: smoked mirror panels between the bedroom doors
with room('corridor'):
    with loose():
     for a,b in((627,688),(791,845)): B('mirt',a,246,b,246.6,.04,2.38,0,skip='+y-x+x-z+z',col=False); B('dark',a-.3,245.8,a+.3,246.8,0,2.4,0,col=False); B('dark',b-.3,245.8,b+.3,246.8,0,2.4,0,col=False)
    for x in(640,680,720,760,800,835): spot(x,268,HC,1.1)
# ---------------- master: C2P master mirrored left to right
with xf(T(682.6/S,0)@FX), loose():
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
        ward(351,261,413,287,n=3); ac('master',418,280.5,456,287,2.28,'-y')
        for x,y in((370,170),(415,150),(415,195),(400,240),(440,250)): spot(x,y,2.7,.85)
# ---------------- bedrooms 3 and 2: D1 bedrooms 2 and 3; bedroom 4: D1 bedroom 4 mirrored; D1 bathrooms (mirrored)
with off(183,7): bed2()
with off(187.6,7): bed3()
with xf(T(653.6/S,0)@FX):
    with off(0,10.3): bed4(21)
with xf(T(649/S,0)@FX):
    with off(0,7.5): bath2(5.2,362,342.5)
with xf(T(655/S,0)@FX):
    with off(0,12): mbath(282.5,334.6)
with room('mbath'):   # close the slits beside the module: at the shaft and in the vanity corner
    B('stone',926,361,928.4,369.5,0,1.02,0); B('quartz_top',926,360.6,928.4,369.5,1.02,1.04,0); B('cabup',854,347.5,855.4,369.5,.42,.80,0); B('quartz_top',854,347.2,855.4,369.5,.80,.835,0)
# ---------------- daylight portals
D_=(.78,.9,1.0)
for x0,x1,y in((628,731,110),(741.6,844.6,110),(855,970.6,124.5)): area(((X(x0)+X(x1))/2,Y(y),1.25),(0,-1,0),(1,0,0),(x1-x0)/S,2.4,1.,D_,True)
area((X(793),Y(427.5),1.25),(0,1,0),(1,0,0),2.4,2.4,1.,D_,True); area((X(507),Y(44),1.45),(0,-1,0),(1,0,0),5.3,2.5,2.,D_,True)
area((X(709.7),Y(367.5),1.65),(0,1,0),(1,0,0),.65,1.,.6,D_,True); area((X(912.5),Y(367.5),1.65),(0,1,0),(1,0,0),.6,1.,.6,D_,True); area((X(616.7),Y(430.5),1.6),(-1,0,0),(0,1,0),.9,1.2,.6,D_,True); area((X(638),Y(479),1.9),(-1,0,0),(0,1,0),.4,.55,.4,D_,True)
RC=dict(living=(392,133,623,290.5),dry=(392,290.5,528,391),balcony=(392,40.6,623,133),corridor=(623,242,854,296),bed2=(627,104,732,246),bed3=(740.6,104,845.6,246),master=(854,118.5,971.6,294.5),bed4=(740.6,290,845.6,433.5),mbath=(854,290,971.6,374),bath2=(627,290,732,374),kitchen=(521.5,290.5,622.4,490),wc=(580.9,452.4,643.6,490.2),hs=(476,402,543,489.4))
PC=dict(living=(480,250),dry=(430,345),balcony=(490,90),corridor=(740,268),bed2=(680,200),bed3=(793,200),master=(900,240),bed4=(793,330),mbath=(900,320),bath2=(700,320),kitchen=(570,350),wc=(608,472),hs=(504,445))
GRID=(16.,11.6); SPAN=17.5; START=(510,265)
