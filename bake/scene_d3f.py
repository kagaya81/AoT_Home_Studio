# Type D3F, 111 sqm. Plan pixels are shifted by (+62,+29) so the bedroom wing lands exactly on D1's modules.
# No showflat exists for this unit: it mixes the C2P showflat (living, dining, master, bedrooms 2 and 3, finishes)
# with D1 pieces (bedroom 4, bathrooms, kitchen layout, balcony set).
import geo
geo.OY[0]=514
geo.S=40.   # 40 plan pixels per metre (not 42): matches the developer's dimensioned plan - master 2.8 x 4.0 m, bedrooms 2.5 x 3.2 m, living 5.28 x 6.5 m, balcony 2.2 m deep
from rooms import *
pillow.__defaults__=(12,True,.001,2.6)
FX=np.diag([-1.,1,1,1])
# ---- finishes borrowed from scene_c2p.py ----
mat('wallc','weavewall',rough=.85,tile=1.6,spec=.3); mat('rug_c2p','rug_c2p',rough=.95,spec=.15); mat('rug_c2m','rug_c2m',rough=.95,spec=.15)
mat('mural','mural',rough=.8,spec=.3); mat('quilt','quilt',rough=.8,tile=.6,spec=.3); mat('knit','knit',rough=.95,tile=.35,spec=.1)
mat('oakl','oak',col='#f4ece2',rough=.42,tile=(1.75,1.3)); mat('oakk','oak',col='#d9c4ab',rough=.45,tile=(1.2,.5),grain='z'); mat('oakkH','oak',col='#e7c9a6',rough=.45,tile=(1.2,.5))
mat('kcab',col='#b3aaa1',rough=.4); mat('kstone','stone',col='#d8d2ca',rough=.35,tile=1.2); mat('wbuilt',col='#f1efeb',rough=.38); mat('wgloss',col='#f4f3f0',rough=.2)
mat('panel','linen',col='#e9e6e1',rough=.8,tile=.6,spec=.3); mat('panelc','linen',col='#ece3d6',rough=.8,tile=.6,spec=.3); mat('greyup','weave',col='#a9a7a4',rough=.9,tile=.3,spec=.2)
mat('mirt2',col='#8a8682',rough=.03,metal=1,lm=False,mirror=1); mat('wchair',col='#f2f0ec',rough=.5); mat('ochre','weave',col='#d3ac55',rough=.9,tile=.3,spec=.2)
mat('glasst',col='#eef2f0',rough=.05,lm=False,glass=1); mat('marbleW','marble',rough=.25,tile=1.); mat('bronzeO',col='#5b4836',rough=.35,metal=1,lm=False); mat('taupec','linen',col='#9b8e83',rough=.9,tile=.5,dbl=1)
mat('cush_geo','cush_geo',rough=.9,spec=.2); mat('cush_leaf','cush_leaf',rough=.9,spec=.2)
mat('p_shell',col='#efe8da',rough=.55,lm=False)
mat('cab',col='#b3aaa1',rough=.4); mat('cabup','oak',col='#d9c4ab',rough=.45,tile=(1.2,.5),grain='z')   # C2P greige base and oak uppers
def rframe(x,yc,w,z0,z1,R,m='bronzeO',r=.008): # rounded rectangle outline in a wall plane x (from C2P)
    y0,y1=Y(yc)-w/2,Y(yc)+w/2; P=[]
    for cx,cz,a0 in ((y1-R,z1-R,0),(y0+R,z1-R,90),(y0+R,z0+R,180),(y1-R,z0+R,270)):
        for a in np.linspace(a0,a0+90,8): P.append((X(x),cx+R*np.cos(np.radians(a)),cz+R*np.sin(np.radians(a))))
    tube(m,P,r,8,closed=True,col=False)
def chair(x,y,rz): # C2P dining chair, faces local +y
    with xf(T(X(x),Y(y))@Rz(rz)):
        blob('wchair',(-.22,-.22,.40),(.22,.22,.48),.04,n=8); blob('wchair',(-.21,-.27,.48),(.21,-.20,.98),.07,n=10)
        for a,b in((-.18,-.17),(.18,-.17),(.18,.18),(-.18,.18)): tube('p_black',[(a,b,.4),(a*1.12,b*1.12,0)],.009,8)
mat('screen',col='#0c0d10',rough=.07,lm=False)
BD=14; MD=6      # bedroom 4 is 33 cm longer, the master 14 cm longer than in D1
C=[]
c=lambda r,*a:C.append((r,)+a)
# Walls measured off the developer's Annex B3 plan: rooms across are 2.8, 2.5, 2.5 and 5.28 m, the balcony 2.2 m deep, the living side 6.5 m
c('out',250,-20,900,48,-1,3.2); c('out',250,-20,660,79,-1,3.2); c('out',250,-20,655,102,-1,3.2); c('out',250,-20,440,116,-1,3.2); c('out',250,361,440,620,-1,3.2); c('out',440,416,548,620,-1,3.2); c('out',552,361,655,620,-1,3.2); c('out',548,414,683,620,-1,3.2); c('out',683,457,699,620,-1,3.2); c('out',250,-20,320,620,-1,3.2)
c('master',328,121,440,281,0,2.7); c('corridor',479.5,240,660,281,0,HC); c('master',444,240,475.5,281,0,HC); c('master',440,158,444,281,0,2.7); c('bed2',448,106,548,235,0,2.7); c('bed3',556,106,656,235,0,2.7); c('bed3',552,158,556,235,0,2.7); c('bed4',448,285,548,412,0,2.7)
c('corridor',624,281,655.5,290.6,0,2.35)   # DB/ST cupboard; the services shaft is the solid block behind it
c('mbath',328,285,440,335,0,HC); c('mbath',368,335,440,357,0,HC); c('bath2',556,285,620,357,0,HC); c('bath2',620,317.5,656,357,0,HC)
c('living',660,136,871.2,281,0,H); c('living',762,281,871.2,396,0,H)   # the front door is in the east wall itself
c('balcony',667,55,871.2,108,0,H); c('balcony',683,108,871.2,132,0,H)
c('kitchen',664,287,757.2,409.5,0,HC); c('kitchen',687,400,763.3,453.5,0,HC); c('wc',704,458,759,489.5,0,HC); c('hs',774,406.2,828,489.5,0,2.6)
c('corridor',475.5,241,479.5,280,0,DH); c('corridor',506,235,546,240,0,DH); c('corridor',559,235,599,240,0,DH); c('corridor',506,281,546,285,0,DH); c('corridor',398,281,438,285,0,DH); c('corridor',585,281,619,285,0,DH)
c('kitchen',696.5,281,733.5,287,0,DH); c('kitchen',740,281,762,287,1.0,DH); c('kitchen',757.2,287,762,339,1.0,DH); c('kitchen',729,453.5,759,458,0,DH); c('kitchen',763.3,416,774,445,0,DH)
c('balcony',683,132,871.2,136,0,2.42); c('balcony',667,48,871.2,55,0,2.6); c('balcony',660,48,667,79,0,2.6)
c('master',328,116,440,121,.06,2.5); c('bed2',448,102,548,106,.06,2.5); c('bed3',556,102,656,106,.06,2.5); c('bed4',448,412,548,416,.92,2.5)
c('mbath',370,357,396,361,1.15,2.15); c('bath2',564,357,592,361,1.15,2.15); c('wc',699,467,704,487,1.6,2.2); c('kitchen',683,416,687,451,.95,2.2)
def smat(r,ax,s,p):
    x,y=px(p[0]),py(p[1])
    if ax==2 and s>0: # floor
        if p[2]>.02: return {'master':'winf','bed2':'winf','bed3':'winf'}.get(r,'quartz_top')
        if r=='living': return 'rug_c2p' if 752<x<866 and 140<y<266 else 'oakl'
        return dict(balcony='tile_beige',corridor='oakl',master='rug_c2m',bed2='oakl',bed3='oakl',bed4='oakY',mbath='floor_tile',bath2='floor_tile',wc='tile_beige',kitchen='floor_tile',hs='floor_tile')[r]
    if ax==2: return 'ceil'
    if r in('mbath','bath2'): return 'stone'
    if r=='wc': return 'tile_beige'
    if r in('hs','balcony','kitchen'): return 'paint'
    if r=='bed4' and ax==0 and s>0: return 'striated'
    return 'linen' if r=='bed4' else 'wallc'
# the thin partitions between the bedrooms and bedroom 4's front wall: not black ("not to be hacked") on the developer's plan
HACKW[:]=[('a',('living','bed3')),('b',('bed3','corridor')),('c',('bed2','bed3')),('d',('bed2','corridor')),('e',('bed2','master')),('f',('bed4','corridor'))]
hack('a','bed3',656,136,660,235,2.7); hack('b','corridor',552,235,656,240,HC); hack('c','bed2',548,158,552,235,2.7); hack('d','corridor',448,235,548,240,HC); hack('e','bed2',444,158,448,235,2.7); hack('f','corridor',448,281,548,285,HC)
hack('ab','corridor',656,235,660,240,HC); hack('bcd','corridor',548,235,552,240,HC); hack('de','corridor',444,235,448,240,HC); hack('df','corridor',475.5,240,479.5,281,HC)   # corners go once every wall that meets there has gone; the master's door hangs between d and f
shell(C,smat,{('living','rug_c2p'):lambda x,y:np.stack([(x-752)/114,(y-140)/126],-1),('master','rug_c2m'):lambda x,y:np.stack([(x-328)/100,(y-121)/100],-1)})
# ---------------- doors
door('corridor',475.5,240.5,479.5,280.5); door('corridor',506,235,546,240); door('corridor',559,235,599,240); door('corridor',506,281,546,285); door('corridor',398,281,438,285); door('corridor',585,281,619,285)
door('kitchen',696.5,281,733.5,287); door('kitchen',729,453.5,759,458,w=1.5); door('kitchen',763.3,416,774,445)
with room('living'):   # front door on the east wall, hinged on the shelter side
    main_door('living',871.2,374,-1,'frame','lever',hi=False); B('p_grey',840,395.2,845,396,1.2,1.32,.003,col=False)
# ---------------- windows
window('master',328,440,118,.06,2.5,[368,404],fin='R'); window('bed2',448,548,103.5,.06,2.5,[478,514],fin='R'); window('bed3',556,656,103.5,.06,2.5,[591,625],fin='L'); window('bed4',448,548,414.5,.92,2.5,[482,516],None,-1)
pel('master',328,440,121,127.5); pel('bed2',448,548,106,112.5); pel('bed3',556,656,106,112.5); pel('bed4',448,548,391.5+BD,412)
cur('master',329,439.5,124,sd=1); cur('bed2',449,547.5,109,sd=2); cur('bed3',557,655.5,108.5,sd=3); cur('bed4',449,547.5,395+BD,'sheerp',sd=4)
for r,a,b,y in (('master',380,396,125),('bed2',505,518,110),('bed3',582,592,109.5)):
    with room(r): curtain(X(a),Y(y),X(b),Y(y),.015,2.6,'taupec',pl=.055,amp=.03,seed=a,col=False)
with room('bed4'), loose():
    for a,b,sd in((449,463,5),(537,548.5,6)): curtain(X(a),Y(393.5+BD),X(b),Y(393.5+BD),.015,2.6,'sheerp',pl=.05,amp=.03,seed=sd,col=False)
for r,x0,x1,y in (('mbath',370,396,359),('bath2',564,592,359)):
    with room(r):
        for x in(x0,x1): B('winf',x-1,y-2.2,x+1,y+2,1.13,2.17,.003)
        for z in(1.15,2.15): B('winf',x0,y-2.2,x1,y+2,z-.025,z+.025,.003)
        B('frost',x0,y-.2,x1,y+.2,1.15,2.15,0,skip='-x+x-z+z-y',col=False)
with off(100,96): wc_window()
with off(84,10): yard_window()
# ---------------- balcony
with room('balcony'):
    for x in(683.8,870.4): B('winf',x-1,131.6,x+1,136.6,0,2.42,.003)
    B('winf',683,131.6,871.2,136.6,2.34,2.42,.003); slider(684.8,869.4,131.6,136.6,6)
    B('blackm',683,131.8,871.2,136.4,0,.012,.002,col=False)
    B('railg',660,50.4,871.2,50.7,.08,1.0,0,skip='-x+x-z+z-y',col=True); B('railk',660,49.7,871.2,51.3,1.0,1.045,.004); B('railg',661.6,50,661.9,79,.08,1.0,0,skip='-y+y-z+z-x'); B('railk',660.9,50,662.5,79,1.0,1.045,.004); B('white',660,48.5,871.2,53,0,.09,.003); B('white',660,50,664,79,0,.09,.003)
    curtain(X(663),Y(57),X(868),Y(57),.1,2.72,'sheer',seed=9); curtain(X(662.5),Y(57.5),X(662.5),Y(78.5),.1,2.72,'sheer',seed=10)
with off(-1,-9): balcony_set()
with off(84.5,-11): balcony_shelves()
with room('balcony'), loose(): # lounge end: two armchairs and a side table
    def lounge(x,y,rz,m='boucle'):
        with xf(T(X(x),Y(y))@Rz(rz)): # faces -y
            blob(m,(-.36,-.36,.14),(.36,.30,.30),.04,n=7); blob(m,(-.27,-.38,.28),(.27,.22,.43),.05,n=10,puff=.015); blob(m,(-.36,.18,.2),(.36,.36,.74),.07,n=9)
            for s in(-1,1): blob(m,(s*.31-.06,-.34,.2),(s*.31+.06,.30,.58),.05,n=7)
            for a in(-.28,.28):
                for b in(-.28,.28): cyl('blackm',a,b,0,.15,.012,10)
            with xf(T(0,.10,.63)@Rx(-16)): pillow('burg',.42,.42,.14,col=False)
    globals()['lounge']=lounge
    lounge(797,96,160); lounge(851,96,200)   # both look out at the view, turned slightly towards the side table
    cyl('umber',X(824),Y(94),0,.03,.16,30); cyl('umber',X(824),Y(94),.03,.43,.035,18); cyl('marble2',X(824),Y(94),.43,.455,.25,40)
    vase('p_amber',822,90,.455,.9,0); books(827,98,.455,[('p_cream',.025),('p_teal',.02)],.2,.14,30)
    for x in(695,740,785,835):
        for y in(70,108): spot(x,y,H,.6)
# ---------------- living
def glow(x,y0,y1):
    B('led',x-1.2,y0,x-.4,y1,2.452,2.458,0,col=False); area((X(x-.8),(Y(y0)+Y(y1))/2,2.47),(.15,0,1),(0,1,0),(y1-y0)/S,.03,1.)
with room('living'), loose():
    for y in(239.4,281.8): B('bronze',660.6,y-.8,665.4,y+.8,0,2.42,.003)
    B('bronze',737.6,136.6,738.4,281,0,.007,.001,col=False)
with off(95,47): bar_shelves()
with room('living'), loose():
    # TV wall after the C2P display wall: white built-in, rounded bronze outlines, glossy shelves
    B('wbuilt',862.5,145,869,257,0,.55,.004); B('wgloss',861.7,145,869,257,.55,.58,.004); B('dark',862,146,862.6,256,0,.05,0)
    for y in(173,201,229): B('dark',862.3,y-.12,862.6,y+.12,.06,.54,0,col=False)
    B('wbuilt',866.5,145,869,257,.58,2.8,.002,skip='-z+z')
    for yc,w,z0,z1 in ((201,1.62,.82,2.25),(155,.46,.82,2.3),(247,.46,.82,2.3)):
        rframe(865.8,yc,w,z0,z1,.22 if w>1 else .2); area((X(866),Y(yc),(z0+z1)/2),(-1,0,0),(0,1,0),w*.8,(z1-z0)*.8,.55,(1,.84,.66))
    B('screen',865.2,171,866.4,231,1.0,1.8,.004,col=False); B('p_black',865.6,170.6,866.5,231.4,.995,1.805,.004,col=False)
    for z in(1.25,1.75):
        for y0_,y1_ in((151,159),(243,251)): B('wgloss',860.5,y0_,866.5,y1_,z,z+.03,.004,col=False)
    vase('p_cream',863.5,155,1.28,.9,0); vase('p_smoke',863.5,155,1.78,.9,2); blobs('p_shell',(X(863.5),Y(247),1.28),[(0,0,.05,.05,1),(0,.06,.04,.04,1)]); vase('p_amber',863.5,247,1.78,.6,1)
    vase('p_brown',864,184,.58,.8,1); books(864,218,.58,[('p_cream',.03),('p_grey',.03)],.18,.13,90)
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
    # dining for six: C2P glass top on twin marble pedestals with white chairs, under the bronze bar light
    slab('glass',rrect(X(801),Y(321),X(866),Y(294),.14,9),.73,.75,.006,col=False)
    for x in(817,850): lathe('marbleW',[(0,0),(.22,0),(.23,.03),(.12,.07),(.09,.70),(.14,.725),(0,.725)],32,(X(x),Y(307.5),0))
    for x in(813,833.5,854): chair(x,286,180); chair(x,329,0)
    lathe('p_wood',[(0,.751),(.14,.752),(.2,.79),(.205,.81),(.19,.81),(0,.78)],30,(X(833.5),Y(307.5),0),col=False); blobs('p_red',(X(833.5),Y(307.5),.79),[(.05,0,.04,.04,1),(-.04,.03,.04,.04,1),(0,-.05,.04,.04,1)])
    vase('glass',853,304,.751,.8,1); leaves('leaf',(X(853),Y(304),1.0),26,.09,.06,6,.6)
    B('bronze',808,306.6,859,308.4,1.80,1.835,.004,col=False); B('led',809,306.9,858,308.1,1.793,1.7995,0,col=False); area((X(833.5),Y(307.5),1.785),(0,0,-1),(1,0,0),1.15,.04,2.2)
    for x in(814,853): tube('bronze',[(X(x),Y(307.5),1.83),(X(x),Y(307.5),H)],.004,6,col=False)
    # flexi space: C2P display wall with rounded bronze outlines over a slim writing desk, grey chair
    for y0_,y1_ in((140,160),(216,236)): B('wbuilt',661,y0_,667.5,y1_,0,.55,.004); B('wgloss',661,y0_,668.3,y1_,.55,.58,.004); B('dark',667,y0_+1,667.6,y1_-1,0,.05,0)
    B('wbuilt',661,140,663.5,236,.58,2.8,.002,skip='-z+z'); B('wbuilt',661,160,663.5,216,0,.58,.002)
    for yc,w,z0,z1 in ((188,1.0,.95,2.4),(150,.42,.82,2.3),(226,.42,.82,2.3)):
        rframe(664.2,yc,w,z0,z1,.2); area((X(664),Y(yc),(z0+z1)/2),(1,0,0),(0,1,0),w*.8,(z1-z0)*.8,.5,(1,.84,.66))
    for z,y0_,y1_ in ((1.30,172,204),(1.70,172,204),(2.05,172,204),(1.25,146,154),(1.75,146,154),(1.25,222,230),(1.75,222,230)): B('wgloss',663.5,y0_,669.5,y1_,z,z+.03,.004,col=False)
    vase('p_cream',666.5,180,1.33,.9,0); books(666.5,196,1.33,[('p_teal',.03),('p_cream',.025),('p_red',.02)],.18,.13,90); vase('p_green',666.5,188,1.73,.7,0); frame('p_white','art2',665.5,198,1.73,.2,.26,90,10)
    blobs('p_shell',(X(666.5),Y(184),2.08),[(0,0,.05,.05,1),(0,.06,.04,.04,1)]); vase('p_smoke',666.5,150,1.28,.9,2); vase('p_brown',666.5,226,1.28,.8,1); vase('p_amber',666.5,150,1.78,.6,1); lathe('p_wood',[(0,1.78),(.07,1.78),(.1,1.82),(.095,1.83),(0,1.81)],22,(X(666.5),Y(226),0),col=False)
    slab('wgloss',rrect(X(663.5),Y(206),X(674),Y(170),.05,4),.74,.765,.004)
    for x,y in((665,172),(672.5,172),(665,204),(672.5,204)): cyl('bronzeO',X(x),Y(y),0,.74,.009,8)
    with xf(T(X(683),Y(188))@Rz(-90)):
        slab('greyup',rrect(-.22,-.2,.22,.22,.08,5),.44,.50,.02)
        with xf(T(0,.2,.5)@Rx(-12)): box('greyup',-.22,-.03,0,.22,.03,.38,.025,k=3)
        for a,b in((-.18,-.16),(.18,-.16),(.18,.17),(-.18,.17)): tube('bronzeO',[(a,b,.44),(a*1.1,b*1.1,0)],.009,8)
    table_lamp(667,200,.765,1); books(669,176,.765,[('p_cream',.03),('p_navy',.02)],.24,.17,90)
    # smoked mirror over a white panelled base on the dining wall, behind the bar shelves
    B('mirt2',760,341,760.6,396,.88,2.4,0,skip='-x-y+y-z+z'); B('bronzeO',760,340.4,761.2,341.2,.86,2.42,.001,col=False); B('bronzeO',760,395.8,761.2,396.6,.86,2.42,.001,col=False)
    for i in range(3): a=341+i*55/3; B('wbuilt',760,a+.15,762.4,a+55/3-.15,0,.88,.004)
    def plant(x,y,h,seed,n=15):
        lathe('p_pot',[(0,0),(.13,0),(.17,.05),(.18,.34),(.165,.34),(.16,.3),(0,.3)],28,(X(x),Y(y),0)); r=np.random.default_rng(seed); b=np.array([X(x),Y(y),.3]); tube('p_wood',spline([b,b+[.03,.02,h*.35],b+[-.02,.04,h*.7]]),.014,col=False)
        for j in range(n):
            t=r.uniform(.3,.72); s0=b+np.array([0,.02,h*t]); d=nrm(r.normal(size=3)*[1,1,.5]+[0,0,.75]); e=s0+d*r.uniform(.2,.42); tube('p_wood',[s0,(s0+e)/2+[0,0,.03],e],.004,5,col=False)
            for q in range(11): w=s0+(e-s0)*r.uniform(.35,1.05); leaves('leaf',tuple(w),2,.035,.10,int(r.integers(1e6)))
    plant(724,149,1.7,5); plant(769,331,1.5,8)
    frame('bronze','art2',678,280.6,1.15,.5,.75,180,0,.02,.02); frame('bronze','art1',805,396.6,1.1,1.0,.75,180,0,.02,.02)
    for x in(700,768,828):
        for y in(162,208,252): spot(x,y,H,1.05 if x<720 else .85)
    for x,y in((790,352),(842,335),(782,300)): spot(x,y,H,1.)
    spot(845,374,H,1.); spot(678,262,H,.8)
ac('living',660,243,668.5,278,2.47); ac('living',698,272.5,731,281,2.45,'-y')
with room('corridor'):   # lights, and DB/ST: a pair of flush cupboard doors in the corridor wall
    for x in(495,527,580,636): spot(x,260,HC,1.5)
    B('white',624.2,281.3,655.3,282.3,.02,2.33,.003); B('dark',639.6,281.1,639.9,282.3,.03,2.32,0,col=False)
    for x in(637.2,642.3): B('steel',x-.25,280.7,x+.25,281.3,1.0,1.25,.001,col=False)
    B('p_white',549.5,280.4,553,281,1.32,1.42,.003,col=False); B('p_blue',550.2,280.2,552.3,280.5,1.35,1.4,.001,col=False); B('p_white',603,239.8,606,240.5,1.15,1.24,.003,col=False)
with room('master'): spot(460,260,HC,1.5)
# ---------------- kitchen: long hob run on the west wall, sink run on the east wall under the glass
with room('kitchen'):
    W=(1,.86,.7)
    with xf(T(X(664),Y(287))@Rz(-90)): # local x runs south along the wall, y out into the room
        D=.585; box('cab',0,0,0,.04,D+.02,2.38,.002); box('cab',.70,0,0,.74,D+.02,2.38,.002)
        box('cabup',.042,0,2.0,.37,D,2.38,.002); box('cabup',.373,0,2.0,.698,D,2.38,.002)
        with loose(): box('dark',.04,0,0,.70,D-.02,.08,0); box('p_black',.042,0,.08,.698,D-.01,1.99,.003); box('mirt',.06,D-.01,.1,.68,D,1.97,0,skip='-y-x+x-z+z'); box('steel',.042,D-.02,.08,.06,D+.004,1.99,.001); box('steel',.68,D-.02,.08,.698,D+.004,1.99,.001)
        box('dark',.74,0,0,3.055,D-.05,.10,0)
        for a,b in((.742,1.149),(1.153,1.561),(2.309,2.68),(2.684,3.055)): box('cab',a,0,.10,b,D-.01,.86,.002)
        box('p_black',1.565,0,.27,2.305,D-.004,.84,.004); box('glassd',1.605,D-.003,.32,2.265,D+.002,.68,0,col=False); tube('steel',[(1.615,D+.02,.74),(2.255,D+.02,.74)],.008); box('cab',1.565,0,.1,2.305,D-.01,.262,.002)
        box('quartz_top',.74,0,.865,3.06,D+.015,.90,.004); box('quartz',.74,.004,.9,3.06,.018,1.62,0,skip='-y-x+x-z+z')
        box('p_black',1.575,.12,.90,2.295,.48,.908,.003)
        for x,y,rr in((1.755,.30,.085),(2.115,.30,.1)):
            cyl('steel',x,y,.908,.922,rr*.55,20)
            for a in range(4): an=a*np.pi/2+.4; tube('blackm',[(x+.03*np.cos(an),y+.03*np.sin(an),.945),(x+rr*1.25*np.cos(an),y+rr*1.25*np.sin(an),.945),(x+rr*1.25*np.cos(an),y+rr*1.25*np.sin(an),.91)],.006,6)
        with loose(): lathe('p_green',[(0,.952),(.095,.952),(.105,.965),(.11,1.05),(.113,1.052),(.09,1.07),(.02,1.085),(.018,1.1),(0,1.102)],30,(2.115,.30,0),col=False)
        for a,b in((.742,1.149),(1.153,1.561),(2.309,2.68),(2.684,3.055)): box('cabup',a,0,1.5,b,.34,2.38,.002)
        box('cabup',1.565,0,1.62,2.305,.34,2.38,.002); box('steel',1.565,0,1.555,2.305,.47,1.615,.004); box('p_black',1.57,.465,1.565,2.30,.476,1.605,.002,col=False)
        for a,b in((.76,1.54),(2.33,3.03)): box('ledw',a,.15,1.494,b,.175,1.4995,0,col=False); area(((a+b)/2,.17,1.49),(0,.15,-1),(1,0,0),b-a,.03,.7,(1,.85,.68))
        with loose(): box('p_wood',2.35,.16,.9,2.7,.40,.918,.006,col=False); lathe('p_black',[(0,.9),(.065,.9),(.07,1.0),(.05,1.06),(0,1.08)],22,(.95,.2,0),col=False); lathe('p_white',[(0,.9),(.04,.9),(.045,.98),(.02,1.02),(0,1.03)],18,(1.16,.2,0),col=False); lathe('glass',[(0,.919),(.03,.919),(.033,1.0)],18,(2.6,.3,0),col=False)
    with loose(): bottle(670,393,.918,s=.85,cap='p_white'); bottle(670,397,.918,s=.85,cap='p_white')
    with xf(T(X(757.2),Y(400))@Rz(90)): # local x runs north, y out towards the hob run
        D=.575; L=2.82; box('cab',0,0,.1,L,D,.86,.002); box('dark',0,0,0,L,D-.05,.1,0)
        for a in(.70,1.40,2.11): box('dark',a-.002,D-.001,.1,a+.002,D+.001,.86,0,col=False)
        sx,sy,ex,ey=1.86,.12,2.48,.46
        for a,b,c_,d in((0,0,L,sy),(0,ey,L,D+.015),(0,sy,sx,ey),(ex,sy,L,ey)): box('quartz_top',a,b,.865,c_,d,.9,.0)
        for a,b,c_,d in((sx,sy,sx+.012,ey),(ex-.012,sy,ex,ey),(sx,sy,ex,sy+.012),(sx,ey-.012,ex,ey)): box('steel',a,b,.70,c_,d,.895,0)
        box('steel',sx,sy,.695,ex,ey,.70,0); tube('chrome',spline([(2.17,.06,.9),(2.17,.06,1.16),(2.17,.12,1.23),(2.17,.22,1.22),(2.17,.24,1.16)],6),.012,10); cyl('chrome',2.17,.06,.9,.95,.022,16)
        box('quartz',0,.004,.9,1.5,.018,1.5,0,skip='-y-x+x-z+z')
        for a,b in((0,.7),(.704,1.40)): box('cabup',a,0,1.5,b,.34,2.38,.002)
        box('ledw',.03,.15,1.494,1.38,.175,1.4995,0,col=False); area((.7,.17,1.49),(0,.15,-1),(1,0,0),1.3,.03,.9,(1,.85,.68))
        with loose():
         for k_ in range(3): lathe('p_navy',[(0,.9),(.03,.9),(.06,.94),(.062,.945),(.03,.91),(0,.91)],22,(1.5,.3,.018*k_),col=False)
         box('wicker',.15,.12,.9,.5,.40,1.03,.012,col=False)
    # corner glass to the dining room
    B('glass',740,282.6,760.9,282.9,1.0,DH,0,skip='-x+x-z+z-y',col=False); B('glass',759.5,283,759.8,339,1.0,DH,0,skip='-y+y-z+z-x',col=False)
    for x,y in((740.8,282.8),(759.6,282.8),(759.6,338.2)): B('frame',x-1,y-1.2,x+1,y+1.2,1.0,DH,.002)
    B('quartz_top',739.6,280.6,762.4,287.3,.965,1.014,.003); B('quartz_top',756.9,287,762.4,339.5,.965,1.014,.003)
    B('frameH',740,281.6,760.8,284,DH-.05,DH,.002); B('frameH',758.4,283,760.8,339,DH-.05,DH,.002)
    # yard
    with off(83,-16): washer()
    B('cab',687.3,428.6,689,453,0,.865,.002); B('cab',712.4,428.6,714,453,0,.865,.002); B('quartz_top',687.2,426.6,714.5,453,.865,.90,.004); B('cabup',687.2,439,700.5,453,1.5,2.38,.002); B('cabup',700.7,439,714,453,1.5,2.38,.002)
    with loose(): B('wicker',690,438,702,450,.9,1.03,.012,col=False); bottle(707,447,.9,s=.85,cap='p_white'); bottle(710.5,446,.9,s=.8,m='p_lime',cap='p_white')
    for y in(418,423): tube('steel',[(X(687),Y(y),2.12),(X(763),Y(y),2.12)],.011,10,col=False)
    for x,y in((709,305),(709,345),(709,385),(740,425),(708,420)): spot(x,y,HC,.75,col=W)
# ---------------- WC
with room('wc'):
    toilet(704,473,-90); box('ceramic',X(742),Y(489.5),.78,X(756),Y(480.5),.90,.02,k=3); tube('chrome',spline([(X(749),Y(487.6),.9),(X(749),Y(487.6),.98),(X(749),Y(484.5),.99)],5),.011,8); B('mirror',741.5,489.1,757,489.4,1.2,1.9,0,skip='-y-x+x-z+z',col=False)
    tube('chrome',[(X(717),Y(458.8),1.2),(X(717),Y(458.8),1.8)],.009,8,col=False); tube('steel',spline([(X(715.5),Y(459.5),1.0),(X(716),Y(461),.72),(X(718.5),Y(461),1.1),(X(717),Y(460.6),1.68)],10),.007,7,col=False)
    with xf(T(X(717),Y(460.5),1.72)@Rx(60)): cyl('chrome',0,0,0,.03,.05,18,col=False)
    spot(733,474,HC,1.5)
with off(2,21): hs()
bed4(BD); mbath()
with off(-1,0): bath2(ya=317.5)
# ---------------- bedrooms from the C2P showflat model: master as in C2P, bedrooms 2 and 3 mirrored left to right
with off(-23,2), loose():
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
        ward(351,253,413,279,n=3); ac('master',418,272.5,456,279,2.28,'-y')
        for x,y in((370,170),(415,150),(415,195),(400,240),(440,250)): spot(x,y,2.7,.85)
with xf(T(488/S,0)@FX), loose():  # C2P bedroom 2 (leaf and giraffe mural) mirrored into bedroom 3
    with off(0,15):
        with room('bed3'):
            box('mural',X(470.9),Y(219.5),0,X(471.3),Y(91.5),2.7,0,skip='-x-y+y-z+z',fit='+x',uvf=lambda u,v:np.stack([1-u,1-v],-1)); 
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
            ward(471,195,528,220,n=2)
            for a,b in((471.6,499),(500,527.4)): B('mirror',a,194.2,b,194.6,.06,2.36,0,skip='-y-x+x-z+z',col=False)
            ac('bed3',533,213,568,220,2.28,'-y')
            for x,y in((500,140),(545,140),(520,200)): spot(x,y,2.7,.85)
with xf(T(492/S,0)@FX), loose():  # C2P bedroom 3 (panelled bed wall) mirrored into bedroom 2
    with off(0,15):
        with room('bed2'):
            for i in range(5): a=93+i*26; B('panelc',681,a+.12,684,a+25.9,0,2.7,.003,skip='-z+z')
            B('panelc',679.5,93,684,221,1.22,1.27,.003); B('led',679.4,94,680,220,1.215,1.22,0,col=False); area((X(679),Y(157),1.21),(-.3,0,-1),(0,1,0),2.8,.04,.9)
            bedset(602,106,679.5,166,h=.5,head=-1,base='umber'); pillows([('pil',672,121,.72,.62,.42,.17,-90,-22),('pil',672,151,.72,.62,.42,.17,-90,-22),('greyup',665,128,.70,.46,.42,.15,-86,-30),('greyup',665,145,.70,.46,.42,.15,-94,-30)])
            blob('throw' if 0 else 'panel',(X(600),Y(167),.3),(X(618),Y(105),.535),.05,n=14,puff=.012)
            for y in(99,173): slab('marbleW',rrect(X(667),Y(y+5),X(679.5),Y(y-5),.04,3),.46,.52,.004); B('wgloss',668,y-4,679.5,y+4,.38,.46,.003); bottle(674,y,.52,'p_smoke',.5,'p_black',None)
            B('wbuilt',582,174,589,200,0,2.4,.003); 
            for z in(.5,.95,1.4,1.85): B('wgloss',582,174.4,589.4,199.6,z,z+.03,.003,col=False); area((X(584),Y(187),z+.2),(1,0,0),(0,1,0),.55,.35,.35,(1,.86,.7))
            vase('p_red',586,187,.98,.9,2); blobs('p_white',(X(586),Y(187),1.43),[(0,0,.05,.05,1),(0,.05,.05,.05,1),(0,-.05,.05,.05,1),(0,0,.1,.05,1)]); books(586,187,1.88,[('p_cream',.03),('p_grey',.03)],.16,.12,90)
            ward(631,195,684,220,n=2); B('mirror',658,194.2,683.4,194.6,.06,2.36,0,skip='-y-x+x-z+z',col=False)
            slab('greyup',rrect(X(605),Y(192),X(640),Y(172),.06,4),.003,.012,.003,under=False,col=False)
            ac('bed2',587,213,622,220,2.28,'-y')
            for x,y in((615,140),(655,140),(640,200)): spot(x,y,2.7,.85)
# ---------------- daylight portals
D=(.78,.9,1.0)
for x0,x1,y,s,z0,z1 in ((330,438,127,-1,.05,2.45),(450,547,112,-1,.05,2.45),(559,655,113,-1,.05,2.45),(450,547,391+BD,1,.92,2.45)):
    area(((X(x0)+X(x1))/2,Y(y),(z0+z1)/2),(0,s,0),(1,0,0),(x1-x0)/S,z1-z0,1.,D,True)
area((X(767),Y(60),1.45),(0,-1,0),(1,0,0),4.6,2.5,1.5,D,True); area((X(665),Y(68),1.6),(1,0,0),(0,1,0),.4,2.,1.0,D,True)
area((X(689.5),Y(433),1.6),(1,0,0),(0,1,0),.75,1.2,.7,D,True); area((X(383),Y(354),1.65),(0,1,0),(1,0,0),.6,1.,.6,D,True); area((X(578),Y(354),1.65),(0,1,0),(1,0,0),.65,1.,.6,D,True); area((X(704),Y(477),1.9),(1,0,0),(0,1,0),.45,.55,.5,D,True)
RC=dict(master=(328,116,440,285),corridor=(440,235,660,290.6),bed2=(448,102,548,240),bed3=(552,102,656,240),bed4=(448,281,548,416),mbath=(328,281,440,361),bath2=(556,281,656,361),wc=(699,453.5,759,489.5),living=(660,136,871.2,396),balcony=(660,48,871.2,136),kitchen=(664,281,774,453.5),hs=(774,406.2,828,489.5))
PC=dict(living=(790,252),balcony=(776,120),corridor=(552,260),master=(422,235),bed2=(515,172),bed3=(590,200),bed4=(522,305),mbath=(402,325),bath2=(600,335),wc=(733,471),kitchen=(710,350),hs=(795,446))
GRID=(15.1,12.3); SPAN=16.8; START=(740,260)
