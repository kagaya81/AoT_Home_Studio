# Type C4S, 88 sqm: three bedrooms and a study, mirrored against D1 (bedrooms to the east, entrance to the west).
# Layout from the developer's plan; finishes and furniture follow the C4S showflat, which opens bedrooms 2 and 3 into one children's suite.
import geo
geo.OY[0]=495
from rooms import *
pillow.__defaults__=(12,True,.001,2.6)   # closed cushion seams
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
c=lambda r,*a:C.append((r,)+a)
c('out',250,-20,920,37,-1,3.2); c('out',513,-20,738,92,-1,3.2); c('out',736,-20,920,119,-1,3.2); c('out',573,408,650,540,-1,3.2); c('out',598,361,920,540,-1,3.2)
HN=2.6   # dining nook and foyer, under the walnut ceiling
c('living',391,137,509,292,0,H); c('living',391,292,530,369,0,HN); c('living',356,306,391,369,0,HN)
c('corridor',509,235,690.5,281,0,HC); c('master',694.5,235,738,281,0,HC)   # the master's own door stands in the corridor, 0.7 m before the room
if not BARE: c('corridor',691,281,732,291,.06,2.2)   # the showflat's display niche; the sales plan has a plain wall
c('bed3',514,96,619,231,0,2.7); c('bed2',628,96,734,231,0,2.7); c('bed2',623.5,151,628,231,0,2.7); c('master',738,151,742,281,0,2.7)   # past the columns the partitions are 100 mm
if not BARE: c('bed3',619,154,624,231,0,2.7); c('bed2',624,154,628,231,0,2.7)   # showflat joins bedrooms 2 and 3; the developer's plan has a wall
c('master',742,123,856,281,0,2.7)
c('mbath',742,285,854,335,0,HC); c('mbath',742,335,814,357,0,HC); c('bath2',580,285,644,357,0,HC); c('bath2',544,321,580,357,0,HC)
c('study',650,285,690,357,0,HC); c('study',690,285 if BARE else 295,734,357,0,HC)
c('kitchen',421,375,531,469,0,HC); c('kitchen',531,407,569,469,0,HC); c('wc',536,369,594,403,0,HC); c('hs',349,386,410,485,0,HC)
c('balcony',391,44,509,107,0,H); c('balcony',391,107,484,133,0,H)
c('corridor',690.5,235,694.5,281,0,DH); c('corridor',575,231,618,235,0,DH); c('corridor',630,231,672,235,0,DH); c('corridor',582,281,616,285,0,DH); c('corridor',652,281,688,285,0,DH); c('master',746,281,786,285,0,DH)
c('kitchen',421,369,459,375,0,DH); c('kitchen',466,369,507,375,.93,2.3); c('kitchen',410,393,421,422,0,DH); c('kitchen',537,403,568,407,0,DH)
c('balcony',393,133,482,137,0,2.42); c('balcony',391,37,509,44,0,2.6); c('out',509,37,513,92,-1,3.2)
c('bed3',514,92,619,96,.06,2.5); c('bed2',628,92,734,96,.06,2.5); c('master',742,119,856,123,.06,2.5)
c('study',652,357,732,361,.95,2.25); c('bath2',609,357,637,361,1.15,2.15); c('mbath',786,357,812,361,1.15,2.15); c('wc',594,375,598,397,1.6,2.2); c('kitchen',569,413,573,447,.95,2.2)
def smat(r,ax,s,p):
    x,y=px(p[0]),py(p[1])
    if ax==2 and s>0:
        if p[2]>.02: return {'master':'winf','bed2':'winf','bed3':'winf','corridor':'cab'}.get(r,'quartz_top')
        if r=='living': return 'rug_c4l' if x>391 else 'oakl'
        return dict(balcony='tile_beige',corridor='oakl',master='rug_c4m',bed2='oakl',bed3='oakl',study='rug_bed4',mbath='floor_tile',bath2='floor_tile',wc='tile_beige',kitchen='floor_tile',hs='floor_tile')[r]
    if ax==2: return 'nookc' if r=='living' and p[2]<2.7 else 'ceil'
    if r in('mbath','bath2'): return 'stone'
    if r=='kitchen': return 'kstone'
    if r=='wc': return 'tile_beige'
    if r=='hs': return 'paint'
    if r in('bed2','bed3'): return 'ribw'
    if r in('master','study'): return 'fab'
    if r=='corridor' and 2.15<p[2]<2.3 or r=='corridor' and y>282: return 'cab'
    return 'limew'
# the thin partitions between the bedrooms, and the study's front wall, marked yellow on a marked-up sales plan
HACKW[:]=[('a',('living','bed3')),('b',('bed3','corridor')),('c',('bed3','bed2')),('d',('bed2','corridor')),('e',('bed2','master')),('f',('study','corridor'))]
hack('a','bed3',509,137,514,231,2.7); hack('b','corridor',514,231,619,235,HC); hack('c','bed3',619,151,623.5,231,2.7); hack('d','corridor',623.5,231,734,235,HC); hack('e','bed2',734,151,738,231,2.7); hack('f','corridor',650,281,734,285,HC)
hack('ab','corridor',509,231,514,235,HC); hack('bcd','corridor',619,231,623.5,235,HC); hack('de','corridor',734,231,738,235,HC); hack('df','corridor',690.5,235,694.5,281,HC)   # corners go once every wall that meets there has gone
shell(C,smat,{('living','rug_c4l'):lambda x,y:np.stack([(x-391)/139,(y-137)/300],-1),('master','rug_c4m'):lambda x,y:np.stack([(x-742)/114,(y-123)/158],-1),('study','rug_bed4'):lambda x,y:np.stack([(x-650)/84,(y-285)/84],-1)})
# ---------------- doors
door('corridor',690.5,235.5,694.5,280.5); door('corridor',575,231,618,235); door('corridor',630,231,672,235); door('corridor',582,281,616,285); door('corridor',652,281,688,285); door('corridor',746,281,786,285)
door('kitchen',421,369,459,375); door('kitchen',410,393,421,422,m=('white','white')); door('kitchen',537,403,568,407,w=1.5)
with room('living'): # entrance
    main_door('living',356,369-(MDW/2+MDF)*S,1,'frame','lever',hi=False)   # against the south wall of the entrance passage
    B('p_white',356,316,356.6,320.5,1.2,1.3,.003,col=False)
# ---------------- windows and curtains
window('bed3',514,619,93.5,.06,2.5,[549,584],fin='R'); window('bed2',628,734,93.5,.06,2.5,[663,699],fin='L'); window('master',742,856,120.5,.06,2.5,[780,818],fin='L'); window('study',652,732,359.5,.95,2.25,[692],None,-1)
pel('master',742,856,123,129.5); pel('bed3',514,619,96,102.5); pel('bed2',628,734,96,102.5)
cur('master',743,855.5,126,sd=1); cur('bed3',515,618.5,99,sd=2); cur('bed2',629,733.5,99,sd=3)
for r,a,b,y in (('master',776,790,127),('bed3',515,524,100),('bed3',578,590,100),('bed2',694,706,100)):
    with room(r): curtain(X(a),Y(y),X(b),Y(y),.015,2.6,'sheer',pl=.055,amp=.03,seed=a,col=False)
for r,x0,x1 in (('mbath',786,812),('bath2',609,637)):
    with room(r):
        for x in(x0,x1): B('winf',x-1,356.8,x+1,361,1.13,2.17,.003)
        for z in(1.15,2.15): B('winf',x0,356.8,x1,361,z-.025,z+.025,.003)
        B('frost',x0,358.8,x1,359.2,1.15,2.15,0,skip='-x+x-z+z-y',col=False)
with room('wc'):
    for y in(375,397): B('winf',593.6,y-.8,596.8,y+.8,1.58,2.22,.003)
    for z in(1.6,2.2): B('winf',593.6,375,596.8,397,z-.02,z+.02,.003)
    B('frost',595.8,375,596.2,397,1.6,2.2,0,skip='+x-z+z-y+y',col=False)
with room('kitchen'):
    for y in(413,430,447): B('white',569.4,y-.8,572.5,y+.8,.95,2.2,.003)
    for z in(.95,2.2): B('white',569.4,413,572.5,447,z-.02,z+.02,.003)
    B('blind',568,411.5,568.4,448.5,.95,2.28,0,col=False); B('white',566.6,411,568.7,449,2.28,2.36,.005,col=False)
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
# ---------------- living: wall-hung cabinet over a floating ledge, open display with bronze rods
loose_begin()   # showflat furniture and feature walls, living to master bedroom
with room('living'):
    B('smoke',391,139,391.5,298,0.02,2.62,0,skip='-x-y+y-z+z'); 
    xs=408; ys=[140,160,170,192,202,224,236.]; zs=[.66,1.05,2.02,2.60]
    B('dark',391.6,140,406.6,236,.655,2.605,.001)
    for i,(a,b) in enumerate(zip(ys[:-1],ys[1:])):
        cuts=[.66,1.32,2.60] if i%2 else [.66,2.0,2.60]
        for z0,z1 in zip(cuts[:-1],cuts[1:]): B('cream',406,a+.12,407.6,b-.12,z0+.003,z1-.003,.002)
    B('cream',391.6,139.6,407.6,140.1,.655,2.605,0); B('cream',391.6,235.9,407.6,236.4,.655,2.605,0); B('cream',391.6,139.6,407.6,236.4,2.60,2.64,.001); B('cream',391.6,139.6,407.6,236.4,.645,.66,.001)
    B('ledge',391.6,139,411,297.6,.36,.46,.004); B('led',393,141,393.6,236,.638,.644,0,col=False); area((X(394.5),Y(188),.63),(.25,0,-1),(0,1,0),2.2,.05,.9)
    B('ledw',393,141,393.6,296,.352,.358,0,col=False); area((X(395),Y(218),.34),(.2,0,-1),(0,1,0),3.4,.05,.8)
    for y in(240,252,265,278,291): cyl('bronze',X(409.5),Y(y),0,2.8,.0085,8); cyl('bronze',X(394),Y(y),.46,2.8,.0085,8)
    for z,a,b in((.92,240,291),(1.36,252,291),(1.80,240,278),(2.22,240,291)): B('glassd',392,a,410,b,z,z+.012,0,col=False); B('bronze',409,a,410.2,b,z-.004,z+.016,.001,col=False)
    shellf(402,247,.46,.0001) if 0 else None
    shellf(402,272,.932,.24); shellf(400,258,.932,.21); ribv('p_smoke',402,284,.46,1.15); ribv('p_brz',403,273.5,.46,1.2); blobs('p_shell',(X(401),Y(256),.46),[(0,0,.06,.06,1),(.02,-.07,.05,.05,1),(0,.08,.07,.07,.9),(.01,.02,.13,.05,1)])
    frame('p_cream','art1',399,258,1.372,.2,.26,90,10); frame('p_black','art2',400,270,1.372,.2,.26,96,10); books(401,284,1.372,[('p_cream',.03),('p_grey',.025)],.2,.15,90)
    books(401,247,1.812,[('p_white',.04),('p_cream',.035)],.24,.17,90); blobs('p_gold',(X(401),Y(264),1.812),[(0,0,.055,.055,1)]); vase('p_smoke',401,272,1.812,.9,1); ribv('p_brz',401,250,2.232,.8); vase('p_black',401,284,2.232,.8,0)
    B('limew',391,297.6,409,306.2,0,2.8,.004,skip='-z+z')
    for y in(268,): spot(402,y,H,.5)
    area((X(401),Y(266),2.74),(0,0,-1),(0,1,0),1.0,.1,.5)
    # sofa on the east wall
    s0,s1=150,231
    blob('sofa',(X(479),Y(s1-3),.17),(X(508),Y(s0+3),.31),.03,n=8)
    for k in(0,1): ya=s0+4+k*(s1-s0-8)/2; yb=ya+(s1-s0-8)/2; blob('sofa',(X(477.5),Y(yb)+.004,.30),(X(502),Y(ya)-.004,.445),.05,n=12,puff=.016,wr=.002); blob('sofa',(X(498),Y(yb)+.005,.40),(X(505),Y(ya)-.005,.76),.06,n=10)
    blob('sofa',(X(503.5),Y(s1-3),.2),(X(508.4),Y(s0+3),.70),.04,n=8)
    for a in(s0,s1-4): blob('sofa',(X(478.5),Y(a+4),.17),(X(507),Y(a),.60),.04,n=9)
    for x in(480.5,506):
        for y in(s0+2,s1-2): cyl('blackm',X(x),Y(y),0,.18,.009,10)
    for y,m,w,rz in((158,'greyf',.48,-84),(171,'cush_ink',.44,-100),(214,'greyf',.46,-96),(221,'sofa',.46,-88),(205,'cush_ink',.36,-80)): cush(m,X({'cush_ink':494,'greyf':497,'sofa':498.5}[m]),Y(y),.45+w*.47,w,w,.16,rz,-18,col=False)
    # recessed wall panel: light on its north edge, framed print
    B('limew',506.6,137.2,509.2,146,0,2.8,.003,skip='-z+z'); B('led',508.2,146.2,508.8,146.8,.02,2.78,0,col=False); area((X(507.4),Y(148.4),1.4),(-.5,-1,0),(0,0,1),2.7,.04,1.0); B('limew',507.4,231.5,509.2,235,0,2.8,.003,skip='-z+z')
    frame('p_black','art3',507.8,188,1.12,.74,.92,-90,0,.03,.035)
    # two brass and steel rings beside the balcony door
    for z,dx,sg in((1.92,0,-1),(1.58,.06,1)):
        with xf(T(X(495)+dx,Y(138),z)):
            tube('p_white',[(-sg*.02+.115*np.cos(a),0,.115*np.sin(a)) for a in np.linspace(0,2*np.pi,40)],.011,8,col=False)
            h_=[(sg*.05,0,-.115)]+[(sg*(.05+.115*np.cos(a)),0,.115*np.sin(a)) for a in np.linspace(-np.pi/2,np.pi/2,18)]+[(sg*.05,0,.115)]
            q=np.array(h_); ce=np.array([sg*.09,0,0.]); patch(np.array([[ce+[0,-.014,0],a+[0,-.014,0]] for a in q]),'brass',np.tile([0,-1.,0],(len(q),2,1)),col=False); tube('brass',q,.006,6,closed=True,col=False)
    B('p_white',486,137,490,137.6,1.1,1.19,.003,col=False)
    for x in(425,470):
        for y in(160,205,250): spot(x,y,H,.85)
# ---------------- dining nook under the walnut canopy
    B('nookc',391,289.6,530,292.4,2.6,2.8,.002,skip='+z'); B('led',392,288.6,508,289.3,2.69,2.70,0,col=False); area((X(450),Y(287.5),2.715),(0,.35,1),(1,0,0),2.7,.05,1.4)
    th=np.linspace(0,np.pi/2,13); R=.36; P=[]; N=[]; xw=X(526.5); y0_,y1_=Y(356),Y(306)
    col_=[(xw,.86)]+[(xw-R+R*np.cos(a),2.585-R+R*np.sin(a)) for a in th]
    nn=[(-1,0)]+[(-np.cos(a),-np.sin(a)) for a in th]
    s_=np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(col_),axis=0).T))]
    patch(np.array([[(a,yy_,b) for yy_ in(y0_,y1_)] for a,b in col_]),'nook',np.array([[(u,0,w_)]*2 for u,w_ in nn]),uv=np.array([[(v/1.2,yy_/.5) for yy_ in(y0_,y1_)] for v in s_]))
    for yy_,sg in((306,1),(356,-1)): B('nook',526.4,yy_-.15,530,yy_+.15,.86,2.24,.0); B('led',528.4,yy_-sg*.8,529,yy_-sg*.4,.9,2.5,0,col=False); area((X(528.2),Y(yy_-sg*2.4),1.6),(-.5,sg*1.,0),(0,0,1),1.7,.04,.75)
    # banquette: along the east wall and returning under the kitchen window
    B('dark',513,292.6,530,369,0,.1,.002); B('dark',468,354,513,369,0,.1,.002)
    blob('greyf',(X(511),Y(369),.10),(X(530),Y(292.6),.31),.02,n=8); blob('greyf',(X(467),Y(369),.10),(X(513),Y(352),.31),.02,n=8)
    for k in range(3): a=292.8+k*19.7; blob('greyf',(X(510.4),Y(a+19.5),.30),(X(525),Y(a+.1),.45),.04,n=9,puff=.012)
    for k in range(5): a=466.6+k*8.7; blob('navyf',(X(a),Y(365),.30),(X(a+8.6),Y(351.4),.45),.035,n=6,puff=.01); blob('navyf',(X(a),Y(369),.44),(X(a+8.6),Y(364.6),.84),.035,n=6)
    for k in range(2): a=292.8+k*30; blob('greyf',(X(523.6),Y(a+29.8),.44),(X(527),Y(a+.1),.86),.03,n=9)
    blob('navyf',(X(523.6),Y(368.6),.44),(X(527.4),Y(353),.86),.03,n=6)
    for y,m,w,rz in((302,'navyf',.42,-84),(314,'sofa',.44,-94),(328,'navyf',.42,-98)): cush(m,X(520),Y(y),.46+w*.46,w,w,.15,rz,-16,col=False)
    # table, bench
    tp=rrect(X(474),Y(348),X(508),Y(296),.2,9); slab('travY',tp,.715,.75,.008); slab('umber',rrect(X(477),Y(345),X(505),Y(299),.18,8),.69,.715,.003)
    lathe('cone',[(.27,0),(.275,.015),(.16,.40),(.15,.55),(.2,.69)],40,(X(491),Y(322),0))
    blob('sofa',(X(453.5),Y(344),.33),(X(467),Y(300),.46),.05,n=10,puff=.008)
    for x in(456,464.5):
        for y in(305,339): cyl('bronze',X(x),Y(y),0,.34,.011,10)
    ribv('p_brz',490,312,.75,1.15); ribv('p_brz',497,317,.75,.7)
    lathe('p_wood',[(0,.751),(.08,.752),(.13,.79),(.135,.81),(.125,.81),(0,.79)],28,(X(491),Y(332),0),col=False); leaves('leafd',(X(491),Y(332),.83),110,.12,.05,41,.45); leaves('p_shell',(X(491),Y(332),.87),26,.10,.045,42,.5)
    r_=np.random.default_rng(8)
    for k in range(5): a=r_.random()*6.28; tube('p_wood',spline([(X(491),Y(332),.82),(X(491)+.12*np.cos(a),Y(332)+.12*np.sin(a),.98),(X(491)+.2*np.cos(a+.6),Y(332)+.2*np.sin(a+.6),.90)],6),.003,5,col=False)
    # foyer: smoked mirrors with floating ledges on both sides
    for y,sg,xa,xb_ in((306,1,357,391),(369,-1,357,420)):
        B('smoke',xa+.6,y,xb_,y+sg*.5,.02,2.56,0,skip='-x+x-z+z'+('+y' if sg>0 else '-y')); B('bronze',xb_-.3,y,xb_+.3,y+sg*.7,0,2.58,.001)
    B('ledge',363,306.4,391,319,.44,.54,.004); B('ledge',363,356,402,368.6,.44,.54,.004); B('led',364,307.2,390,307.8,.432,.438,0,col=False); B('led',364,367.2,401,367.8,.432,.438,0,col=False)
    area((X(377),Y(309),.42),(0,-.2,-1),(1,0,0),.6,.05,.35); area((X(382),Y(366),.42),(0,.2,-1),(1,0,0),.8,.05,.4)
    ribv('p_brown',383,312,.54,1.1); ribv('p_brown',388,313.5,.54,.95); lathe('p_cream',[(0,.54),(.07,.54),(.12,.57),(.125,.58),(0,.555)],24,(X(380),Y(362),0),col=False)
    for x,y in((378,338),(420,330),(420,350),(491,310),(491,338),(448,318)): spot(x,y,HN,.95)
loose_end(); ac('living',501.5,240,509,276,2.47,face='-x'); ac('living',424,361.5,459,369,2.28,face='-y')
loose_begin()
# ---------------- corridor: mirrored south wall, lit display niche
with room('corridor'):
    for a,b,n in((511,580.5,4),(617.5,650.5,2)):
        B('mirt',a,280.5,b,281.2,.02,2.385,0,skip='-x+x-z+z+y')
        for i in range(n+1): x=a+(b-a)*i/n; B('p_black',x-.18,280.2,x+.18,281,.0,2.39,0,col=False)
    B('mirror',691.4,290.4,731.6,290.8,.07,2.19,0,skip='-x+x-z+z+y',col=False)
    for a,b in((690.4,691.6),(731.4,732.6)): B('cab',a,280,b,290.6,0.05,2.22,.002)
    B('cab',690.4,280,732.6,290.6,2.17,2.23,.002); B('cab',690.4,280,732.6,281.4,0,.07,.002)
    for z in(.5,.92,1.34,1.76): B('cab',691.4,280.6,731.6,290.6,z,z+.028,.002); B('ledw',692,281.4,731,281.9,z-.006,z-.0005,0,col=False); area((X(711.5),Y(283),z-.01),(0,-.25,-1),(1,0,0),.9,.03,.35)
    blockbox('p_orange',696,288,1.788,.14,.14,.12); blockbox('p_orange',701,288,1.788,.14,.14,.20); vase('p_gold',722,286,1.788,.8,1)
    frame('p_black','art2',700,287.5,1.368,.24,.32,12,10); frame('p_cream','art1',708,286.5,1.368,.22,.30,-6,10); books(722,286,1.368,[('p_cream',.03),('p_grey',.03)],.2,.15)
    blockbox('p_white',696,288,.948,.12,.1,.24); bottle(702.5,286,.948,'p_amber',.7,'p_white'); vase('p_smoke',712,286,.948,.9,2); blobs('p_shell',(X(723),Y(286),.948),[(0,0,.06,.06,1),(.06,0,.05,.045,1)])
    frame('p_black','art3',700,287,.528,.24,.3,0,10); vase('p_cream',711,286,.528,.9,0); books(722,286,.528,[('p_navy',.035),('p_cream',.03),('p_orange',.025)],.22,.16); books(704,286,.09,[('p_grey',.05),('p_white',.05)],.3,.18)
    for x in(525,562,600,640,680,720): spot(x,258,HC,1.2)
    B('p_white',622,234.7,626,235.4,1.15,1.24,.003,col=False); B('p_white',640.8,280.0,645.4,280.5,1.28,1.40,.003,col=False)
# ---------------- study, fitted out as a dressing room
with room('study'):
    B('mirror',733.2,297,733.7,356,.82,2.36,0,skip='+x-y+y-z+z',col=False); B('cab',715,296,733.9,356.6,.04,.80,.002); B('dark',716,296,733.9,356.6,0,.04,0); B('travH',714.5,295.6,733.9,356.8,.80,.825,.002)
    for y in(316,336): B('dark',714.8,y-.15,715.2,y+.15,.05,.79,0,col=False)
    for z in(.30,.55): B('dark',714.8,296,715.2,336,z-.003,z+.003,0,col=False)
    B('p_black',714.7,337,715.6,355.5,.08,.77,0,col=False); B('cab',714.5,337,716,355.5,.40,.42,.001,col=False)
    for y in(298,316.5,335,355): cyl('blackm',X(718.5),Y(y),.825,2.4,.007,8,col=False)
    for z in(1.15,1.50,1.85,2.18): B('p_gbox',718,297,733,356,z,z+.016,.001,col=False); B('ledw',732.2,298,732.8,355,z-.006,z-.0005,0,col=False); B('ledw',719,298,719.5,355,z-.006,z-.0005,0,col=False); area((X(726),Y(326),z-.012),(-.2,0,-1),(0,1,0),1.2,.05,.4)
    for z,y0_s,m,h_,w_ in((1.166,308,'p_orange',.10,.32),(1.166,325,'p_orange',.07,.3),(1.273,324,'p_orange',.07,.26) if 0 else (1.268,308,'p_orange',.07,.28),(1.516,311,'p_gbox',.17,.34),(1.516,329,'p_grey',.17,.34),(1.866,311,'p_grey',.17,.34),(1.866,330,'p_gbox',.17,.34)): box(m,X(719.5),Y(y0_s)-.0,z,X(730),Y(y0_s)+w_,z+h_,.006,col=False)
    blobs('p_cream',(X(725),Y(345),1.166),[(0,0,.05,.05,1)]); books(725,346,1.516,[('p_cream',.04),('p_white',.04)],.24,.18,90); blockbox('p_orange',720,350,2.196,.2,.24,.12)
    blob('towel',(X(719),Y(330),.826),(X(731),Y(318),.90),.03,n=4,col=False); bottle(724,340,.826,'p_amber',.6,'p_gold'); vase('p_shell',724,305,.826,.8,0); blockbox('p_white',721,352,.43,.18,.16,.18)
    B('travH',650.2,335,714.8,356.8,.70,.80,.004); B('dark',678,341,698,352,.796,.803,.001,col=False)
    for i in range(5):
        for j in range(3): B('p_grey',678.6+i*3.9,341.6+j*3.5,681.8+i*3.9,344.5+j*3.5,.803,.809,.001,col=False)
    bottle(655,349,.80,'p_smoke',.55,'p_black'); bottle(659,350,.80,'p_white',.5,'p_black',None); tube('p_black',[(X(664),Y(344),.806),(X(667),Y(343),.806),(X(670),Y(344.6),.806)],.006,6,col=False)
    # oval mirror hung in front of the window
    with xf(T(X(660),Y(353.5),1.52)):
        e=[(.21*np.sin(a),.53*np.cos(a)) for a in np.linspace(0,2*np.pi,48,endpoint=False)]; q=np.array([(a,.012,b) for a,b in e]+[(e[0][0],.012,e[0][1])]); patch(np.array([[(0,.012,0),tuple(p)] for p in q]),'mirror',np.tile([0,1.,0],(len(q),2,1)),lm=q[:,None,[0,2]].repeat(2,1),col=False)
        tube('bronze',q,.011,8,closed=True,col=False); tube('bronze',[(0,0,.53),(0,0,.88)],.007,6,col=False); tube('bronze',[(0,0,-.53),(0,0,-.72)],.007,6,col=False)
    # roman blind
    for i in range(6): z0=1.08+i*.2; B('blindr',651,355.4,733,355.7,z0,z0+.2,0,skip='-x+x-z+z+y',col=False); B('p_cream',651,354.9,733,355.5,z0-.004,z0+.004,.001,col=False)
    B('fab',650.4,353.4,714,356.6,2.28,2.39,.003,col=False)
    # chair
    with xf(T(X(688),Y(325))@Rz(0)):
        blob('boucle',(-.25,-.22,.38),(.25,.24,.50),.05,n=9,puff=.012); P=[]
        for a in np.linspace(-.35,np.pi+.35,20): h_=.74-.10*abs(np.cos(a)); P.append([(.27*np.cos(a)*k,.02+.25*np.sin(a)*k,z) for k,z in((1.0,.44),(1.13,.50),(1.15,h_-.03),(1.08,h_),(.98,h_-.02),(.95,.50))])
        patch(np.array(P),'boucle'); patch(np.array(P)[:,::-1]*1.0,'boucle') if 0 else None
        for sx in(-1,1):
            for sy in(-1,1): tube('p_black',[(sx*.2,sy*.17,.40),(sx*.25,sy*.22,0)],.014,8)
    for x,y in((668,310),(705,322)): spot(x,y,HC,1.1)
# ---------------- children's suite: bedrooms 2 and 3 opened up, loft bed across both, toy brick column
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
with room('bed3'):
    bricks(514,153.9,90,7,0.0,10,1); bricks(514,153.9,90,7,2.03,3,2)          # west wall
    bricks(618.9,96.9,-90,7,0.0,10,3); bricks(618.9,96.9,-90,7,2.03,3,4)
    bricks(617.5,154,0,1,0.0,14,5,s=.286)
with room('bed2'):
    bricks(628.1,152.6,90,7,0.0,10,6); bricks(628.1,152.6,90,7,2.03,3,7)
for r,xa,xb in(('bed3',515.4,617.4),('bed2',629.6,734)):
    with room(r):
        B('paleoak' if 0 else 'goak',xa,103.5,xb,152,LZ,LZ+.13,.004); blob('bed',(X(xa+1),Y(150),LZ+.12),(X(xb-1),Y(104.5),LZ+.29),.05,n=12,puff=.012)
        for z in(LZ+.36,): tube('blackm',[(X(xa),Y(151.6),z),(X(xb),Y(151.6),z)],.011,8,col=False)
        for x in np.linspace(xa+1,xb-1,4): cyl('blackm',X(x),Y(151.6),LZ+.12,LZ+.36,.009,8,col=False)
        for x in np.linspace(xa+14,xb-14,4): lathe('lamp',[(0,LZ-.002),(.032,LZ-.002)],14,(X(x),Y(126),0),col=False); lathe('white',[(.032,LZ-.003),(.043,LZ-.003),(.045,LZ)],16,(X(x),Y(126),0),col=False); LIGHTS.append(dict(t='spot',p=(X(x),Y(126),LZ-.02),w=.45,c=(1,.82,.62),a=90))
with room('bed3'):
    for x,rz in((610,-74),(604,-96)): cush('pil',X(x),Y(118 if rz>-80 else 136),LZ+.48,.62,.42,.16,rz,-20,col=False)
    # desk facing the window
    B('tealt',527,108,617.2,124,.715,.745,.004); 
    for x in(540,604): tube('blackm',[(X(x),Y(110),0),(X(x),Y(110),.715)],.011); tube('blackm',[(X(x),Y(122),0),(X(x),Y(122),.715)],.011)
    with xf(T(X(560),Y(116),.745)): box('steel',-.16,-.11,0,.16,.11,.013,.004,col=False); box('p_black',-.135,-.03,.0131,.135,.085,.0145,0,col=False)
    with xf(T(X(560),Y(116)+.11,.755)@Rx(-14)): box('steel',-.16,0,0,.16,.007,.21,.003,col=False); box('p_black',-.152,-.001,.01,.152,.0005,.2,0,skip='+y',col=False)
    table_lamp(578,115,.745); 
    for k in range(6): tube('p_orange',[(X(592)+(.085-.013*k)*np.cos(a),Y(116),.752+.0+(.15-.023*k)*np.sin(a)) for a in np.linspace(0,np.pi,14)],.012,8,col=False)
    def kidchair(x,y,rz):
        with xf(T(X(x),Y(y))@Rz(rz)): # faces +y
            slab('seat',rrect(-.20,-.19,.20,.20,.10,6),.43,.46,.008)
            with xf(T(0,-.20,.60)@Rx(8)): 
                q=rrect(-.21,0,.21,.19,.09,6); slab_=[(a,b) for a,b in q]
                with xf(Rx(90)): slab('seat',slab_,-.012,.012,.005)
            for a,b in((-.16,-.16),(.16,-.16),(.16,.16),(-.16,.16)): tube('blackm',[(a,b,.43),(a*1.2,b*1.2,0)],.010,8)
            for a in(-.10,.10): tube('blackm',[(a,-.15,.43),(a,-.20,.50),(a,-.21,.68)],.009,8)
    kidchair(552,137,0); kidchair(594,138,-6)
    # west bookcase and ladder
    for z in(.0,.42,.84,1.26,1.66): B('goakY',516.3,128,527,153,z,z+.03,.003)
    for y in(128,152.2): B('goakV',516.3,y-.4,527,y+.8,0,1.86,.002)
    for i,(h_,m) in enumerate(((.24,'p_cream'),(.27,'p_teal'),(.22,'p_orange'),(.26,'p_navy'),(.23,'p_yel'),(.25,'p_grey'))): B(m,518,130+i*1.6,525,131.4+i*1.6,.87,.87+h_,.002,col=False)
    blockbox('p_teal',518,148,.45,.16,.2,.2); ball(522,136,.45,.11); blobs('p_yel',(X(522),Y(146),1.29),[(0,0,.07,.07,1),(0,0,.17,.05,1)]); books(522,136,1.29,[('p_red',.03),('p_cream',.03)],.22,.16,90)
    for x in(531,541): tube('blackm',[(X(x),Y(155.2),0),(X(x),Y(155.2),2.42),(X(x),Y(152),2.46)],.012,8)
    for z in np.arange(.28,1.9,.27): tube('blackm',[(X(531),Y(155.2),z),(X(541),Y(155.2),z)],.010,8)
    ward(514,206,569,231); B('brass',621.2,155,623.6,231,0,.006,.001,col=False)
    for x,y in((545,178),(595,178),(598,212)): spot(x,y,2.7,.85)
    # rounded shelves on the pier between the two doors
    for k,z in enumerate((.42,.82,1.22,1.62)): 
        a=np.linspace(0,np.pi,16); slab('paleoak',[(X(618.6)+0,Y(230.6)),(X(629.4),Y(230.6))]+[(X(624)+.1286*np.cos(t),Y(225)+.16*np.sin(t)) for t in a],z,z+.026,.003,col=False)
    lampk(624,225,1.646); books(624,226,1.246,[('p_brown',.03),('p_grey',.025),('p_cream',.03)],.22,.15); books(624,226,.846,[('p_teal',.035),('p_cream',.03)],.22,.15)
    for dx,m in((-.05,'p_grey'),(.06,'p_shell')): blobs(m,(X(624)+dx,Y(226),.911),[(0,0,.05,.045,1.1),(0,0,.13,.035,1),(-.03,0,.16,.018,1),(.03,0,.16,.018,1)])
    blobs('p_yel',(X(624),Y(226),.446),[(0,0,.08,.07,1.2),(-.035,0,.17,.02,1.5),(.035,0,.17,.02,1.5)])
loose_end(); ac('bed3',577,223.5,614,231,2.28,'-y'); ac('bed2',633,223.5,670,231,2.28,'-y')
loose_begin()
with room('bed2'):
    for y,x,rz in((118,637,74),(136,641,96),(126,648,88)): cush('pil' if y!=126 else 'greyf',X(x),Y(y),LZ+.47,.6 if y!=126 else .42,.42,.16,rz,-20,col=False)
    blobs('p_shell',(X(652),Y(140),LZ+.29),[(0,0,.10,.10,1),(.08,0,.08,.08,1),(-.08,0,.08,.08,1)])
    # brick shelves with toys on the column
    for y0,z,n,m in((112,1.33,2,'bwhite'),(122,.95,2,'bteal'),(134,1.14,2,'bwhite'),(118,.57,3,'bteal')):
        B(m,629.4,y0,637.4,y0+n*7.98,z,z+.10,.004,col=False)
        for i in range(n):
            for a in(.25,.75): cyl(m,X(633.4),Y(y0+(i+a)*7.98),z+.10,z+.118,.034,14,col=False)
    blockbox('p_black',631,146,1.25,.12,.12,.16); blobs('p_shell',(X(633.4),Y(130),1.065),[(0,0,.07,.07,1),(0,.07,.06,.06,1),(0,-.06,.05,.05,1),(0,.02,.13,.06,1)]); blobs('p_red',(X(633.4),Y(119),1.445),[(0,0,.05,.05,1),(0,0,.13,.04,1),(0,.05,.08,.025,1)]); blobs('p_cream',(X(633.4),Y(134),.685),[(0,0,.08,.08,1),(0,.06,.08,.06,1)])
    # bars under the loft
    for x in(648,664,680,696,712): tube('blackm',[(X(x),Y(112),LZ),(X(x),Y(112),LZ-.10),(X(x)+.0,Y(124),LZ-.10),(X(x),Y(124),LZ)],.011,8,col=False)
    # table football
    with xf(T(X(662),Y(128))@Rz(90)):
        for dx in(-.16,.16): cyl('sofa',dx,0,0,.62,.095,24,b=.02)
        for a,b,c_,d in((-.42,-.24,.42,-.21),(-.42,.21,.42,.24),(-.42,-.24,-.39,.24),(.39,-.24,.42,.24)): box('burg',a,b,.62,c_,d,.78,.006)
        box('p_teal',-.39,-.21,.62,.39,.21,.665,0,col=False)
        for i,x in enumerate(np.linspace(-.3,.3,6)): 
            tube('steel',[(x,-.34,.74),(x,.34,.74)],.006,6,col=False); cyl('p_black',x,(-.34 if i%2 else .34)-.03,.728,.752,.016,10,col=False)
            for y in(-.12,0,.12): box('p_red' if i%2 else 'p_cream',x-.012,y-.018,.67,x+.012,y+.018,.77,.004,col=False)
    # dog house
    with xf(T(X(712),Y(126))@Rz(-70)):
        for a in(-.27,.27):
            for b in(-.22,.22): box('paleoak',a-.018,b-.018,0,a+.018,b+.018,.34,.002)
        box('paleoak',-.29,-.24,.0,.29,.24,.05,.003); box('paleoak',-.29,.22,.05,.29,.24,.34,.002); blob('greyf',(-.25,-.21,.05),(.25,.2,.13),.03,n=6,puff=.01)
        for s in(-1,1):
            with xf(T(0,0,.58)@Ry(s*44)): box('paleoak',min(0,s*.45),-.27,-.02,max(0,s*.45),.27,0,.002)
        blobs('p_brown',(-.02,0,.12),[(0,0,.06,.06,1),(.07,0,.10,.045,1)])
    z_=[(X(690)+(.42*np.cos(a)*(1+.28*abs(np.cos(2*a))**3)),Y(168)+(.30*np.sin(a)*(1+.5*abs(np.sin(2*a))**4))) for a in np.linspace(0,2*np.pi,60,endpoint=False)]; slab('zebra',z_,.003,.014,.003,under=False,col=False)
    # east wall: oak panel with round cubbies
    B('goakV',730,104,734,152,0,LZ,.002)
    for j,z in enumerate((.35,.72,1.09,1.46)):
        for i,y in enumerate((112,124,136)):
            if (i+j)%3==2: continue
            with xf(T(X(729.9),Y(y),z)@Ry(-90)): lathe('p_navy',[(0,.002),(.115,.002)],28,col=False); tube('goak' if 0 else 'p_brown',[(.116*np.cos(a),.116*np.sin(a),.004) for a in np.linspace(0,2*np.pi,30)],.004,5,col=False)
            B('goakY',726.6,y-3.6,730,y+3.6,z-.085,z-.075,.001,col=False); m=('p_red','p_teal','p_yel','p_grey')[(i+j*2)%4]; B(m,727.2,y-2,729.4,y+2,z-.062,z-.030,.006,col=False); B(m,727.4,y-1,729.2,y+1.2,z-.032,z-.008,.006,col=False)
            for d in(-1.2,1.2): 
                with xf(T(X(727.1),Y(y+d),z-.062)@Ry(90)): cyl('p_black',0,0,-.002,.06,.012,10,col=False)
    for x in(716,726): tube('blackm',[(X(x),Y(155.2),0),(X(x),Y(155.2),2.42),(X(x),Y(152),2.46)],.012,8)
    for z in np.arange(.28,1.9,.27): tube('blackm',[(X(716),Y(155.2),z),(X(726),Y(155.2),z)],.010,8)
    B('mirror',733.4,160,733.8,203,.06,2.36,0,skip='+x-y+y-z+z',col=False); B('winf',733,159.4,734,160,.05,2.37,.001); B('winf',733,203,734,203.6,.05,2.37,.001)
    ward(680,206,733.8,231); B('ward',679.4,206,680.1,231,0,2.7,.001)
    for x,y in((652,178),(705,178),(655,212)): spot(x,y,2.7,.85)
# ---------------- master bedroom
with room('master'):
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
loose_end(); ac('master',790,247,827,254.4,2.3,'-y') if 0 else ac('master',744.5,273.5,781,281,2.25,'-y')
# ---------------- bathrooms: D1 modules, mirrored left to right
FX=np.diag([-1.,1,1,1])
with xf(T(542/S,0)@FX): mbath()
with xf(T(561/S,0)@FX): bath2()
with off(-67,4): wc()
# ---------------- store: pegboard wall over an oak cabinet
with room('hs'), off(0,8.5), loose():
    B('peg',349,386.2,350.6,467.8,.92,2.4,0,skip='-x-y+y+z'); B('goak' if 0 else 'peg',349,386.2,374,467.8,.04,.90,.002); B('dark',349,386.2,373,467.8,0,.04,0); B('quartz_top',349,386.2,374.6,467.8,.90,.925,.003); B('dark',373.9,426.8,374.3,427.2,.05,.89,0,col=False)
    for i in range(14):
        for j in range(9): 
            with xf(T(X(350.7),Y(390+i*5.6),1.02+j*.155)@Ry(90)): lathe('p_black',[(0,.0005),(.0085,.0005)][::-1],8,col=False)
    for y0,y1,z in((392,424,1.98),(420,446,1.70),(440,467,1.42),(440,467,1.95)):
        B('peg',350.6,y0,359,y1,z,z+.025,.002,col=False)
        for y in(y0+3,y1-3): tube('brass',[(X(351),Y(y),z-.07),(X(351.4),Y(y),z-.004),(X(358.6),Y(y),z-.004),(X(358.6),Y(y),z+.05)],.006,6,col=False)
    lathe('p_smoke',[(0,.926),(.12,.926),(.17,.98),(.175,1.05),(.17,1.05),(0,.95)],28,(X(362),Y(396),0),col=False); blobs('p_teal',(X(362),Y(396),.95),[(.03,.02,.03,.03,1),(-.04,.01,.03,.03,1),(0,-.04,.03,.03,1)])
    for y in(428,434): lathe('glass',[(0,.927),(.045,.927),(.05,.94),(.05,1.06),(.02,1.10),(.018,1.14)],20,(X(361),Y(y),0),col=False)
    B('wicker',355,444,368,460,.925,1.06,.012,col=False)
    for i,y in enumerate((444,450,456,462)): lathe('p_white' if i%2 else 'p_cream',[(0,1.446),(.03,1.446),(.04,1.51),(.036,1.51)],18,(X(355),Y(y),0),col=False)
    for y in(396,404,412): bottle(355,y,2.006,s=.8,m=('p_lime','p_smoke','p_amber')[int(y/4)%3],cap='p_white')
    spot(388,408,HC,1.7); spot(388,446,HC,1.7)
# ---------------- kitchen
with room('kitchen'):
    W=(1,.86,.7)
    with xf(T(X(421),Y(469))): # south run: local x east, y out to the north
        D=.60; L_=3.52; box('kcab',0,0,0,.04,D+.03,2.38,.002); box('kcab',.76,0,0,.80,D+.03,2.38,.002); box('kup',.042,0,2.02,.398,D,2.38,.002); box('kup',.402,0,2.02,.758,D,2.38,.002)
        loose_begin()   # fridge: not supplied, housing left open
        box('dark',.04,0,0,.76,D-.02,.06,0); box('p_black',.042,0,.06,.758,D-.01,2.01,.003); box('mirror',.055,D-.01,.08,.745,D+.002,1.99,0,skip='-y-x+x-z+z'); 
        for a,b in((.042,.055),(.745,.758)): box('steel',a,D-.02,.06,b,D+.008,2.01,.001)
        box('steel',.042,D-.02,1.99,.758,D+.008,2.01,.001); loose_end()
        box('dark',.80,0,0,2.86,D-.05,.10,0)
        ed=[.80,1.28,1.76,2.31,2.86]
        for a,b in zip(ed[:-1],ed[1:]): box('kcab',a+.002,0,.10,b-.002,D-.01,.86,.002)
        box('kcab',2.86,0,0,2.88,D,.86,.001); box('quartz_top',.80,0,.865,L_,D+.02,.90,.004); box('splash',.80,.004,.9,L_,.016,1.52,0,skip='-y-x+x-z+z')
        box('p_black',1.76,.10,.90,2.50,.50,.908,.003)
        for x,y,rr in((1.95,.30,.085),(2.3,.30,.1)):
            cyl('steel',x,y,.908,.922,rr*.55,20)
            for a in range(4): an=a*np.pi/2+.4; tube('blackm',[(x+.03*np.cos(an),y+.03*np.sin(an),.945),(x+rr*1.25*np.cos(an),y+rr*1.25*np.sin(an),.945),(x+rr*1.25*np.cos(an),y+rr*1.25*np.sin(an),.91)],.006,6)
        for a,b in zip([.80,1.28,1.76,2.13,2.50,3.01],[1.28,1.76,2.13,2.50,3.01,3.52]): box('kup',a+.002,0,1.52 if not 1.7<a<2.4 else 1.60,b-.002,.35,2.38,.002)
        box('p_black',1.76,0,1.54,2.5,.42,1.598,.004)
        for a,b in((.83,1.73),(2.53,3.49)): box('ledw',a,.15,1.512,b,.175,1.5185,0,col=False); area(((a+b)/2,.18,1.505),(0,.15,-1),(1,0,0),b-a,.03,.75,(1,.85,.68))
        loose_begin()
        for x,m in((.98,'p_yel'),(1.18,'p_cream')): lathe('glass',[(0,.901),(.06,.901),(.065,.93),(.065,1.05),(.05,1.07)],22,(x,.25,0),col=False); cyl(m,x,.25,.903,1.0,.056,20,col=False); blobs('p_smoke',(x,.25,1.07),[(0,0,.02,.02,1)])
        lathe('p_wood',[(0,.901),(.08,.901),(.14,.95),(.155,.985),(.145,.985),(.07,.92),(0,.915)],28,(3.18,.34,0),col=False); blobs('p_lime',(3.18,.34,.94),[(.04,0,.03,.03,1),(-.03,.04,.03,.03,1),(0,-.05,.03,.03,1)]); loose_end()
    with off(-63.2,0): # washer under the yard end of the counter
        with xf(T(0,0)): washer()
    with loose(): bottle(560,463,.9,s=.95,cap='p_white'); bottle(564,463,.9,s=.95,cap='p_white')
    with xf(T(X(531),Y(375))@Rz(180)): # sink run: local x west, y out to the south
        D=.58; L_=1.50; box('kcab',0,0,.1,L_,D,.86,.002); box('dark',0,0,0,L_-.02,D-.05,.1,0); box('kcab',L_-.001,0,0,L_+.018,D+.004,.865,.001)
        for a in(.5,1.0): box('dark',a-.002,D-.001,.1,a+.002,D+.001,.86,0,col=False)
        sx,sy,ex,ey=.78,.13,1.34,.48
        for a,b,c_,d in((0,0,L_+.02,sy),(0,ey,L_+.02,D+.02),(0,sy,sx,ey),(ex,sy,L_+.02,ey)): box('quartz_top',a,b,.865,c_,d,.9,.0)
        for a,b,c_,d in((sx,sy,sx+.012,ey),(ex-.012,sy,ex,ey),(sx,sy,ex,sy+.012),(sx,ey-.012,ex,ey)): box('steel',a,b,.70,c_,d,.895,0)
        box('steel',sx,sy,.695,ex,ey,.70,0); tube('chrome',spline([(1.06,.06,.9),(1.06,.06,1.16),(1.06,.12,1.23),(1.06,.22,1.22),(1.06,.24,1.16)],6),.012,10); cyl('chrome',1.06,.06,.9,.95,.022,16)
        box('splash',0,.004,.9,.565,.016,1.52,0,skip='-y-x+x-z+z'); box('kup',.002,0,1.52,.57,.35,2.38,.002); box('ledw',.03,.15,1.512,.54,.175,1.5185,0,col=False); area((.29,.18,1.505),(0,.15,-1),(1,0,0),.5,.03,.6,(1,.85,.68))
        loose_begin(); cyl('p_wood',.30,.30,.901,.918,.17,36,col=False)
        for x,y,m in((.22,.36,'p_orange'),(.32,.40,'p_yel'),(.40,.32,'p_cream')): lathe('glass',[(0,.919),(.035,.919),(.04,.94),(.04,1.0),(.03,1.03)],18,(x,y,0),col=False); cyl(m,x,y,.92,.98,.033,16,col=False)
        for x,y,m in((.24,.22,'p_black'),(.35,.22,'p_green')): lathe(m,[(0,.919),(.032,.919),(.034,.93),(.034,1.10),(.014,1.16),(.014,1.22),(0,1.22)],18,(x,y,0),col=False)
        loose_end()
    # glass between the sink and the dining table
    B('glass',466,371.6,507,372,.935,2.3,0,skip='-x+x-z+z-y',col=False); B('quartz_top',465.6,368.7,507.4,375.2,.905,.945,.003)
    for x in(466.8,506.2): B('frame',x-.9,370.4,x+.9,373.4,.94,2.3,.002)
    B('frameH',466,370.4,507,373.4,2.25,2.3,.002)
    with xf(T(X(421.1),Y(407.5),2.27)@Ry(90)): lathe('dark',[(0,.03),(.10,.03),(.115,.02),(.115,.0)][::-1],32,col=False) if 0 else cyl('cone',0,0,0,.035,.115,32,col=False)
    for y in(412,417): tube('steel',[(X(532),Y(y),2.16),(X(568),Y(y),2.16)],.010,10,col=False)
    for x,y in((445,400),(445,435),(490,418),(530,425),(552,425)): spot(x,y,HC,.85,col=W)
# ---------------- balcony
with room('balcony'):
    for x in(393.8,481.2): B('winf',x-1,132.6,x+1,137.6,0,2.42,.003)
    B('winf',393,132.6,482,137.6,2.34,2.42,.003); B('blackm',393,132.8,482,137.4,0,.012,.002,col=False); slider(394.8,480.2,132.6,137.6,3)
    B('railg',391,39.4,509,39.7,.08,1.0,0,skip='-x+x-z+z-y',col=True); B('railk',391,38.7,509,40.3,1.0,1.045,.004); B('white',391,37.5,509,42,0,.09,.003)
    side_rail(509,39.7,92,-1)   # east side open down to the wall above the pipe box; west side is solid wall
    curtain(X(392),Y(45.5),X(508.5),Y(45.5),.1,2.72,'sheer',seed=9)
    loose_begin()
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
    loose_end()
    for x,y in((425,75),(465,75),(440,115)): spot(x,y,H,.6)
# ---------------- daylight portals
D_=(.78,.9,1.0)
for x0,x1,y in((516,617,103),(630,732,103),(744,854,130)): area(((X(x0)+X(x1))/2,Y(y),1.25),(0,-1,0),(1,0,0),(x1-x0)/S,2.4,1.,D_,True)
area((X(450),Y(57),1.45),(0,-1,0),(1,0,0),2.7,2.5,1.5,D_,True); area((X(692),Y(354.6),1.6),(0,1,0),(1,0,0),1.8,1.2,.7,D_,True)
area((X(566.5),Y(430),1.6),(-1,0,0),(0,1,0),.75,1.2,.7,D_,True); area((X(799),Y(354),1.65),(0,1,0),(1,0,0),.6,1.,.6,D_,True); area((X(623),Y(354),1.65),(0,1,0),(1,0,0),.65,1.,.6,D_,True); area((X(593),Y(386),1.9),(-1,0,0),(0,1,0),.45,.55,.5,D_,True)
RC=dict(living=(356,137,530,369),balcony=(391,37,509,137),corridor=(509,235,742,285),bed3=(514,96,624,231),bed2=(624,96,734,231),master=(742,123,856,281),mbath=(742,285,854,357),bath2=(544,285,644,357),study=(650,285,734,357),kitchen=(421,369,569,469),wc=(536,369,594,403),hs=(349,386,410,485))
PC=dict(living=(440,240),balcony=(440,100),corridor=(620,258),bed3=(580,185),bed2=(670,185),master=(775,235),mbath=(780,320),bath2=(600,320),study=(675,315),kitchen=(470,420),wc=(565,386),hs=(390,428))
GRID=(13.2,10.6); SPAN=16.; START=(440,250)
