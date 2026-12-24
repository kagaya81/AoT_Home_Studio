# Type C1, 78 sqm: three bedrooms, living and dining in one room with the balcony at its north end.
# Layout from the developer's plan, sized to the owners' studio model and the listed areas (bedrooms 2.5 x 3.2 m, balcony 2.7 x 1.85 m);
# no showflat, so it mixes:
# C4S master bedroom and finishes, D1 bedrooms 2 and 3, bathrooms and sofa, the C2P balcony (mirrored),
# and the Rivelle-inspired library pieces (quartz peninsula, green marble dining with cognac chairs).
import geo
geo.OY[0]=470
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
c('out',300,-20,900,38.3,-1,3.2); c('out',486,36,717,88,-1,3.2); c('out',717,36,900,111,-1,3.2); c('out',835,111,900,480,-1,3.2)
c('out',300,36,357.8,287,-1,3.2); c('out',300,291,335,480,-1,3.2); c('out',335,361,443,480,-1,3.2); c('out',539,385,606,480,-1,3.2); c('out',606,358,835,480,-1,3.2)
c('living',366,116,485,232,0,H); c('living',366,232,490,291,0,H); c('living',339,291,497,357,0,H); c('living',447,357,497,385,0,HC)
# balcony from the Annex B3 plan, 1.85 m deep: solid wall and pipe box on bedroom 3's side; the outer side is a glass railing for the first metre, then wall
c('balcony',357.8,38.3,475.8,80.6,0,H); c('balcony',366,80.6,475.8,87,0,H); c('balcony',366,87,460,112,0,H); c('balcony',366,112,460,116,0,2.42); c('out',480.6,36,486,58,-1,3.2)
with room('balcony'):
    B('railg',357.8,40.7,475.8,41,.08,1.0,0,skip='-x+x-z+z-y',col=True); B('railk',357.8,40,475.8,41.6,1.0,1.045,.004); B('white',357.8,38.8,475.8,43.3,0,.09,.003); side_rail(357.8,41,80.6,1)
c('corridor',490,232,682,273,0,HC); c('master',686,232,713,273,0,HC)   # the master's own door stands in the corridor, 0.7 m before the room

c('bed2',490,92,595,227,0,2.7); c('bed3',604,92,709,227,0,2.7); c('bed3',600,150,604,227,0,2.7); c('master',717,115,831,273,0,2.7); c('master',713,150,717,273,0,2.7)   # bedroom walls are 200 mm columns for the first 1.4 m from the window, then 100 mm partitions
c('kitchen',497,277,597,347,0,HC); c('kitchen',502,347,597,381,0,HC); c('kitchen',497,273,545,277,0,HC)
c('living',490,273,497,291,0,HC)   # open floor in front of the kitchen's glass corner, so the L of glass stands free
c('bath2',644,277,710,354,0,HC); c('bath2',606,313,644,354,0,HC); c('mbath',718,278,831,328,0,HC); c('mbath',718,328,791,354,0,HC);   # per the Annex B3 plan: bath 2 with its shower under the services void, master bath in line with the master bedroom
c('corridor',606,273,638,288,0,2.35); c('hs',452,395,535,458,0,2.6)   # DB/ST cupboard off the corridor; household shelter
c('corridor',550,227,591,232,0,DH); c('corridor',606,227,646,232,0,DH); c('corridor',682,232,686,273,0,DH); c('master',725,273,761,278,0,DH); c('corridor',645,273,679,277,0,DH); c('hs',457,385,488,395,0,DH)
c('bed2',490,88,595,92,.06,2.5); c('bed3',604,88,709,92,.06,2.5); c('master',717,111,831,115,.06,2.5)
c('bath2',672,354,702,358,1.15,2.15); c('mbath',766,354,792,358,1.15,2.15); c('kitchen',545,381,581,385,.95,2.2)
def smat(r,ax,s,p):
    x,y=px(p[0]),py(p[1])
    if ax==2 and s>0:
        if p[2]>.02: return {'master':'winf','bed2':'winf','bed3':'winf'}.get(r,'quartz_top')
        if r=='living': return 'rug_c4l' if 380<x<478 and 121<y<214 else 'goak'
        return dict(balcony='tile_beige',corridor='goak',master='rug_c4m',bed2='oakY',bed3='oakY',mbath='floor_tile',bath2='floor_tile',kitchen='floor_tile',hs='floor_tile')[r]
    if ax==2: return 'ceil'
    if r in('mbath','bath2'): return 'stone'
    if r=='kitchen': return 'kstone' if .88<p[2]<1.55 else 'paint'
    if r in('hs','balcony'): return 'paint'
    if r=='master': return 'fab'
    if r in('bed2','bed3'): return 'linen'
    return 'limew'
# the thin partitions the plan does not mark black ("wall not allowed to be hacked or altered" is solid black in its legend)
HACKW[:]=[('a',('living','bed2')),('b',('bed2','corridor')),('c',('bed2','bed3')),('d',('bed3','corridor')),('e',('bed3','master'))]
hack('a','bed2',485,116,490,227,2.7); hack('b','corridor',490,227,595,232,HC); hack('c','bed2',595,150,600,227,2.7); hack('d','corridor',600,227,709,232,HC); hack('e','bed3',709,150,713,227,2.7)
hack('ab','corridor',485,227,490,232,HC); hack('bcd','corridor',595,227,600,232,HC); hack('de','corridor',709,227,713,232,HC); hack('de','corridor',682,232,686,273,HC)   # corners go once every wall that meets there has gone
shell(C,smat,{('living','rug_c4l'):lambda x,y:np.stack([(x-380)/98,(y-121)/93],-1),('master','rug_c4m'):lambda x,y:np.stack([(x-713)/114,(y-115)/158],-1)})
# ---------------- doors, entrance
door('corridor',550,227,591,232); door('corridor',606,227,646,232); door('corridor',682,232.5,686,272.5); door('master',725,273,761,278); door('corridor',645,273,679,277)
with room('corridor'):   # DB/ST: a pair of flush cupboard doors in the corridor wall
    B('white',606.3,273.3,637.7,274.3,.02,2.33,.003); B('dark',621.85,273.1,622.15,274.3,.03,2.32,0,col=False)
    for x in(619.5,624.5): B('steel',x-.25,272.7,x+.25,273.3,1.0,1.25,.001,col=False)
door('hs',457,385,488,395,m=('white','white'))
with room('living'): # front door on the west wall of the foyer
    main_door('living',339,322.5,1,'walnut','lever',hi=True)
# ---------------- windows and curtains
window('bed2',490,595,89.5,.06,2.5,[525,560],fin='R'); window('bed3',604,709,89.5,.06,2.5,[639,674],fin='L'); window('master',717,831,112.5,.06,2.5,[755,793],fin='L')
pel('master',717,831,115,121.5); pel('bed2',490,595,92,98.5); pel('bed3',604,709,92,98.5)
cur('master',718,830.5,118,sd=1); cur('bed2',491,594.5,95,sd=2); cur('bed3',605,708.5,94.5,sd=3)
for r,a,b,y in (('master',747,761,119),('bed2',549,562,96),('bed3',631,641,95.5)):
    with room(r): curtain(X(a),Y(y),X(b),Y(y),.015,2.6,'sheer',pl=.055,amp=.03,seed=a,col=False)
for r,x0,x1 in (('bath2',672,702),('mbath',766,792)):
    with room(r):
        for x in(x0,x1): B('winf',x-1,353.8,x+1,358,1.13,2.17,.003)
        for z in(1.15,2.15): B('winf',x0,353.8,x1,358,z-.025,z+.025,.003)
        B('frost',x0,355.8,x1,356.2,1.15,2.15,0,skip='-x+x-z+z-y',col=False)
with room('kitchen'):
    for x in(545,563,581): B('white',x-.8,380.4,x+.8,383.5,.95,2.2,.003)
    for z in(.95,2.2): B('white',545,380.4,581,383.5,z-.02,z+.02,.003)
    B('glass',545,381.8,581,382.2,.95,2.2,0,skip='-x+x-z+z-y',col=False); B('blind',544,380,582,380.4,1.55,2.28,0,col=False)
# ---------------- balcony: C2P balcony mirrored left to right (lounge chairs, marble side table, potted plants)
with xf(T(534/S,0)@FX):
    with off(0,4):
        with room('balcony'):
            for x in(714,807.2): B('winf',x-1,107.6,x+1,112.4,0,2.42,.003)
            B('winf',713,107.6,808,112.4,2.34,2.42,.003); B('blackm',713,107.8,808,112.2,0,.012,.002,col=False); slider(715,806.2,107.6,112.4,3)
            curtain(X(715),Y(115.5),X(802),Y(115.5),.1,2.72,'sheer',seed=9) if 0 else None
            loose_begin()
            for x0 in(720,760):
                with xf(T(X(x0+8),Y(60))@Rz(10 if x0<740 else -10)):
                    slab('p_cream' if 0 else 'greyup',rrect(-.30,-.30,.30,.28,.08,5),.30,.40,.03)
                    with xf(T(0,.27,.40)@Rx(-14)): box('greyup',-.30,-.04,0,.30,.04,.42,.03,k=3)
                    for a,b in((-.26,-.26),(.26,-.26),(.26,.24),(-.26,.24)): tube('blackm',[(a,b,.30),(a*1.1,b*1.1,0)],.011,8)
            cyl('p_black',X(748),Y(57),0,.45,.02,10); cyl('marbleW',X(748),Y(57),.45,.47,.2,30)
            for x,y,s in((790,45,1.2),(703,45,1.0),(790,95,.9)): lathe('p_grey',[(0,0),(.16*s,0),(.18*s,.42*s),(.17*s,.42*s),(0,.40*s)],24,(X(x),Y(y),0)); leaves('leafd' if s>1 else 'leaf',(X(x),Y(y),.65*s),150,.26*s,.11,int(x),.85,-.2)
            loose_end()
            for x,y in((725,55),(780,55)): spot(x,y,H,.6)
# ---------------- living: D1 sofa against the west wall, marble TV wall on the east wall, C4S rug
with off(-298,-24): sofa()
with room('living'):
    xb=484.6
    loose_begin()
    B('marble',481.6,140,xb,198,0,2.45,.002,skip='+x-y+y-z+z'); B('led',480.6,141,481.2,197,2.43,2.436,0,col=False); area((X(480),Y(169),2.42),(-.12,0,-1),(0,1,0),1.2,.05,1.)
    B('screen',480.2,142,481.6,196,.95,1.62,.004,col=False); B('p_black',480.6,141.6,481.8,196.4,.945,1.625,.004,col=False)
    B('walnut',474.5,137,481.6,201,.30,.52,.004); B('bronze',474.2,137,474.8,201,.40,.412,.001,col=False); B('led',476,138,476.5,200,.293,.298,0,col=False); area((X(477),Y(169),.29),(0,0,-1),(0,1,0),1.4,.05,.5)
    for a,b in((121,136),(202,218)):
        for z in(.62,1.08,1.54,1.98): B('bronze',478.5,a,xb,b,z,z+.016,.002); B('led',483.6,a+.5,484.1,b-.5,z-.006,z-.001,0,col=False)
        area((X(481),Y((a+b)/2),1.3),(-1,0,0),(0,0,1),1.4,.3,.25,(1,.86,.7))
    vase('p_gold',481.5,128,.636,.9,1); books(481.5,130,1.096,[('p_cream',.03),('p_teal',.025),('p_grey',.03)],.2,.14,90); vase('p_smoke',481.5,128,1.556,.9,2); blobs('p_white',(X(481.5),Y(129),1.996),[(0,0,.06,.06,1),(0,.05,.14,.04,1)])
    vase('p_black',481.5,210,.636,1.1,2); ribv('p_brz',481.5,209,1.096,1.); frame('p_white','art2',481,212,1.556,.18,.24,-90,10); vase('p_amber',481.5,206,1.996,.8,0)
    vase('p_cream',477.5,145,.52,.8,0); books(477.5,192,.52,[('p_grey',.03),('p_cream',.03)],.18,.13,90)
    # coffee table
    slab('marble2',rrect(X(418),Y(188),X(442),Y(146),.26,9),.36,.39,.008); slab('umber',rrect(X(423),Y(180),X(437),Y(154),.16,8),0,.36,.004)
    books(428,160,.39,[('p_cream',.03),('p_orange',.025)],.26,.19,80); lathe('p_pot',[(0,.39),(.09,.39),(.15,.43),(.155,.44),(.1,.41),(0,.405)],28,(X(431),Y(175),0),col=False); blobs('p_gold',(X(431),Y(175),.41),[(0,0,.035,.035,1),(.05,.02,.03,.03,1)])
    # tall plant in the corner by the balcony door, side table by the sofa
    lathe('p_grey',[(0,0),(.16,0),(.18,.46),(.17,.46),(0,.44)],24,(X(378),Y(122),0)); leaves('leafd',(X(378),Y(122),1.0),160,.30,.12,51,.85,-.2)
    cyl('umber',X(379),Y(215),0,.03,.14,26); cyl('umber',X(379),Y(215),.03,.52,.025,14); cyl('marble2',X(379),Y(215),.52,.545,.2,30); table_lamp(379,215,.545,1)
    # dining: Rivelle style green marble table against the west wall, cognac leather chairs, opal globes
    dining_table(367,253,441,287)
    for x in(383,404,425): leather_chair(x,245,180); leather_chair(x,295,0)
    globe_pendants((385,404,423),270,1.72,ceiling=H)
    lathe('p_wood',[(0,.751),(.14,.752),(.2,.79),(.205,.81),(.19,.81),(0,.78)],30,(X(395),Y(270),0),col=False); blobs('p_orange',(X(395),Y(270),.79),[(.05,0,.04,.04,1),(-.04,.03,.04,.04,1),(0,-.05,.04,.04,1)])
    ribv('glass',423,268,.751,1.2); leaves('leaf',(X(423),Y(268),1.02),26,.09,.06,6,.6)
    frame('bronze','art3',366.6,270,1.5,.9,.6,90,0,.02,.02)
    # foyer: smoked mirror over a floating ledge on the south wall
    B('smoke',345,356.5,443,357,.02,2.56,0,skip='-y-x+x-z+z'); B('bronze',442.7,356,443.3,357,0,2.58,.001)
    B('ledge',350,345,438,356.6,.44,.54,.004); B('led',351,345.6,437,346.2,.432,.438,0,col=False); area((X(394),Y(348),.42),(0,-.2,-1),(1,0,0),1.8,.05,.45)
    ribv('p_brown',360,351,.54,1.1); ribv('p_brown',366,352.5,.54,.95); lathe('p_cream',[(0,.54),(.07,.54),(.12,.57),(.125,.58),(0,.555)],24,(X(425),Y(351),0),col=False)
    loose_end()
    for x,y in((385,140),(385,195),(440,140),(440,195),(460,250),(420,320),(360,320),(470,370)): spot(x,y,H if y<360 else HC,.95)
ac('living',380,116,415,124.5,2.5,'+y')
# ---------------- corridor
with room('corridor'):
    for x in(515,565,615,665): spot(x,252,HC,1.3)
    with loose(): frame('bronze','art1',560,272.6,1.15,.6,.45,180,0,.02,.02)
# ---------------- kitchen: library quartz peninsula open to the dining side, C4S greige cabinets
with room('kitchen'):
    W=(1,.86,.7)
    peninsula(500.5,278,597,302,sink=(512,535),front='-y',waterfall='-x',base='kcab')
    # low wall with fixed glass above, along the corridor side and round the corner to a post at the living side, as the plan shows
    for x0,y0,x1,y1 in((497,273.5,545,277),(497,277,500.5,302)): B('wallw',x0,y0,x1,y1,0,1.05,.003)
    B('wallw',497,302,501,306,0,HC,.003)
    for x0,y0,x1,y1 in((497,274.6,545,275.9),(497.6,275.9,498.9,302)):
        B('winf',x0,y0,x1,y1,1.05,1.09,.002); B('winf',x0,y0,x1,y1,HC-.04,HC,.002)
    B('winf',497,274.4,498.9,276.1,1.05,HC,.002)
    B('glass',498.9,275.1,545,275.4,1.09,HC-.04,0,skip='-x+x-z+z',col=False); B('glass',498.1,276.1,498.4,302,1.09,HC-.04,0,skip='-y+y-z+z',col=False)
    B('kcab',572.5,302,597,347,.1,.86,.002); B('dark',573,302,597,346.5,0,.1,.002); B('quartzW',571.5,302,597,347.5,.86,.9,.003)
    B('p_black',575,309,594,338,.9,.907,.003)
    for y,rr in((316,.085),(331,.1)):
        cyl('steel',X(584.5),Y(y),.907,.92,rr*.55,20)
        for a in range(4): an=a*np.pi/2+.4; tube('blackm',[(X(584.5)+.03*np.cos(an),Y(y)+.03*np.sin(an),.945),(X(584.5)+rr*1.25*np.cos(an),Y(y)+rr*1.25*np.sin(an),.945),(X(584.5)+rr*1.25*np.cos(an),Y(y)+rr*1.25*np.sin(an),.91)],.006,6)
    B('p_black',572,309.5,572.6,337.5,.12,.72,.002,col=False); B('steel',571.6,310,572.4,337,.68,.70,.002,col=False)
    for a,b in((278,302),(302,309),(309,338),(338,347)): B('kup',586,a+.15,597,b-.15,1.55,2.4,.002)
    B('steel',583,309.5,597,337.5,1.5,1.55,.003); B('ledw',588,279,589,346,1.542,1.548,0,col=False); area((X(590),Y(313),1.53),(.2,0,-1),(0,1,0),1.4,.03,.9,W)
    # fridge column on the west, washer under a counter beside the window
    B('kup',503,348,535,381,2.0,2.4,.003)   # cabinet over the fridge space (fridge not supplied)
    with loose():
        B('kup',503,348,535,381,0,2.0,.003); B('kcab',503.5,347.4,519,349,.08,2.38,.002); B('kcab',519.4,347.4,534.6,349,.08,2.38,.002)
        for x in(518,520.5): B('steel',x-.3,346.6,x+.3,347.4,.9,1.6,.002,col=False)
    with xf(T(X(570),Y(366))@Rz(90)@T(-X(617.5),-Y(444.5))): washer()   # door faces west into the kitchen
    B('quartzW',568,351,597,381,.86,.9,.003); B('kup',581,352,597,381,1.55,2.4,.002)
    loose_begin(); bottle(590,360,.9,s=.85,cap='p_white'); B('wicker',584,368,595,378,.9,1.02,.012,col=False)
    bottle(503,285,.9,'p_green',.8,'p_black'); lathe('p_wood',[(0,.901),(.1,.902),(.12,.93),(0,.92)],24,(X(560),Y(292),0),col=False)
    lathe('p_white',[(0,.901),(.06,.901),(.13,.95),(.135,.96),(0,.93)],28,(X(546),Y(290),0),col=False); blobs('p_lime',(X(546),Y(290),.95),[(.04,0,.035,.035,1),(-.03,.03,.035,.035,1),(0,-.04,.035,.035,1)])
    loose_end()
    for x,y in((520,320),(555,320),(555,360),(530,300)): spot(x,y,HC,.9,col=W)
# ---------------- household shelter
with room('hs'), loose():
    for z in(.5,1.0,1.5,2.0): slab('walnut',rrect(X(456),Y(457),X(531),Y(441),.1,5),z,z+.035,.004)
    for x in(470,500,520): B('p_gbox',x-5,442,x+5,455,.535,.78,.01,col=False)
    B('wicker',462,442,476,455,1.035,1.2,.012,col=False); bottle(490,449,1.035,s=1.0,cap='p_white'); bottle(495,449,1.035,s=1.0,cap='p_white')
    spot(493,420,2.6,5,col=(1,.86,.7))
# ---------------- master bedroom from C4S (travertine bed wall, lit shelves on bronze rods, tub chair)
with off(-29,-8):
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
# ---------------- bedrooms 2 and 3 (D1 modules), bathrooms (D1 modules, master bath mirrored as in C4S)
with off(44,-10): bed2()
with off(49,-10): bed3()
with xf(T(627/S,0)@FX):   # D1's bath 2 mirrored: vanity and WC on the east wall, shower under the void
    with off(0,-3): bath2()
with xf(T(519/S,0)@FX):
    with off(0,-3): mbath()
# ---------------- daylight portals
D=(.78,.9,1.0)
for x0,x1,y,s,z0,z1 in ((492,593,98,-1,.05,2.45),(606,707,98,-1,.05,2.45),(719,829,121,-1,.05,2.45)):
    area(((X(x0)+X(x1))/2,Y(y),(z0+z1)/2),(0,s,0),(1,0,0),(x1-x0)/S,z1-z0,1.,D,True)
area((X(419),Y(43),1.45),(0,-1,0),(1,0,0),2.6,2.5,1.5,D,True); area((X(363),Y(60),1.6),(1,0,0),(0,1,0),.8,2.,1.0,D,True); area((X(687),Y(352),1.65),(0,1,0),(1,0,0),.6,1.,.6,D,True); area((X(779),Y(352),1.65),(0,1,0),(1,0,0),.6,1.,.6,D,True); area((X(563),Y(379),1.6),(0,1,0),(1,0,0),.8,1.2,.7,D,True)
RC=dict(living=(339,116,497,385),balcony=(357.8,38.3,475.8,116),corridor=(490,232,713,273),bed2=(490,92,595,227),bed3=(600,92,709,227),master=(713,115,831,273),kitchen=(497,273,597,381),bath2=(606,277,710,354),mbath=(718,278,831,354),hs=(452,385,535,458))
PC=dict(living=(430,200),balcony=(420,80),corridor=(600,252),bed2=(540,170),bed3=(656,170),master=(767,200),kitchen=(550,330),bath2=(679,320),mbath=(774,305),hs=(490,425))
GRID=(13.,11.); SPAN=16.; START=(455,205)
