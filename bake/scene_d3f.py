# Type D3F, 111 sqm. Plan pixels are shifted by (+62,+29) so the bedroom wing lands exactly on D1's modules.
# No showflat exists for this unit: finishes and furniture are carried over from D1.
import geo
geo.OY[0]=514
from rooms import *
mat('screen',col='#0c0d10',rough=.07,lm=False)
BD=14; MD=6      # bedroom 4 is 33 cm longer, the master 14 cm longer than in D1
C=[]
c=lambda r,*a:C.append((r,)+a)
c('out',250,-20,900,49,-1,3.2); c('out',250,-20,655,102,-1,3.2); c('out',250,-20,440,116,-1,3.2); c('out',250,361,440,620,-1,3.2); c('out',440,416,549,620,-1,3.2); c('out',549,361,655,620,-1,3.2); c('out',549,414,683,620,-1,3.2); c('out',683,457,699,620,-1,3.2); c('out',250,-20,320,620,-1,3.2)
c('master',328,121,440,281,0,2.7); c('corridor',440,240,661,281,0,HC); c('bed2',448,106,549,235,0,2.7); c('bed3',557,106,657,235,0,2.7); c('bed3',553,158,557,235,0,2.7); c('bed4',448,285,549,412,0,2.7)
c('mbath',328,285,440,335,0,HC); c('mbath',368,335,440,357,0,HC); c('bath2',557,285,621,357,0,HC); c('bath2',621,321,657,357,0,HC)
c('living',661,136,869,281,0,H); c('living',738,136,869,281,0,H); c('living',760,281,869,397,0,H); c('living',873,337,890,397,0,HC); c('living',869,352,873,397,0,HC)
c('balcony',667,56,869,108,0,H); c('balcony',683,108,869,132,0,H)
c('kitchen',663,287,756,409,0,HC); c('kitchen',687,399,763,453,0,HC); c('wc',703,457,759,489,0,HC); c('hs',773,406,827,489,0,2.6)
c('corridor',438,241,448,280,0,DH); c('corridor',506,235,547,240,0,DH); c('corridor',559,235,599,240,0,DH); c('corridor',506,281,547,285,0,DH); c('corridor',398,281,438,285,0,DH); c('corridor',585,281,619,285,0,DH)
c('kitchen',696,281,732,287,0,DH); c('kitchen',739,281,760,287,1.0,DH); c('kitchen',756,287,760,336,1.0,DH); c('kitchen',729,453,759,457,0,DH); c('kitchen',763,416,773,443,0,DH)
c('balcony',683,132,869,136,0,2.42); c('balcony',667,49,869,56,0,2.6); c('balcony',655,49,667,79,0,2.6)
c('master',328,116,440,121,.06,2.5); c('bed2',448,102,549,106,.06,2.5); c('bed3',557,102,657,106,.06,2.5); c('bed4',448,412,549,416,.92,2.5)
c('mbath',370,357,396,361,1.15,2.15); c('bath2',564,357,592,361,1.15,2.15); c('wc',699,467,703,487,1.6,2.2); c('kitchen',683,416,687,451,.95,2.2)
def smat(r,ax,s,p):
    x,y=px(p[0]),py(p[1])
    if ax==2 and s>0: # floor
        if p[2]>.02: return {'master':'winf','bed2':'winf','bed3':'winf'}.get(r,'quartz_top')
        if r=='living': return 'rug_living' if 738<x<869 else 'oakY' if x>869 else 'oak'
        return dict(balcony='rug_living',corridor='oak',master='rug_master',bed2='oakY',bed3='oakY',bed4='oakY',mbath='floor_tile',bath2='floor_tile',wc='tile_beige',kitchen='floor_tile',hs='floor_tile')[r]
    if ax==2: return 'ceil'
    if r in('mbath','bath2'): return 'stone'
    if r=='wc': return 'tile_beige'
    if r in('hs','balcony','kitchen'): return 'paint'
    if r=='master' and ax==0 and s<0 and y<241: return 'plaster'
    if r=='bed4' and ax==0 and s>0: return 'striated'
    return 'linen'
shell(C,smat,{('living','rug_living'):lambda x,y:np.stack([(x-738)/131,(y-49)/348],-1),('balcony','rug_living'):lambda x,y:np.stack([(y-49)/87,(x-655)/215],-1),('master','rug_master'):lambda x,y:np.stack([(x-328)/116,(y-116)/165],-1)})
# ---------------- doors
door('corridor',440,240.5,448,280.5); door('corridor',506,235,547,240); door('corridor',559,235,599,240); door('corridor',506,281,547,285); door('corridor',398,281,438,285); door('corridor',585,281,619,285)
door('kitchen',696,281,732,287); door('kitchen',729,453,759,457,w=1.5); door('kitchen',763,416,773,443); door('living',890,339,894,395,h=2.2)
with off(49,24): entrance()
# ---------------- windows
window('master',328,440,118,.06,2.5,[368,404]); window('bed2',448,549,103.5,.06,2.5,[478,514]); window('bed3',557,657,103.5,.06,2.5,[591,625]); window('bed4',448,549,414.5,.92,2.5,[482,516],None,-1)
pel('master',328,440,121,127.5); pel('bed2',448,549,106,112.5); pel('bed3',557,657,106,112.5); pel('bed4',448,549,391.5+BD,412)
cur('master',329,439.5,124,sd=1); cur('bed2',449,548.5,109,sd=2); cur('bed3',558,656.5,108.5,sd=3); cur('bed4',449,548.5,395+BD,'sheerp',sd=4)
for r,a,b,y in (('master',380,396,125),('bed2',505,518,110),('bed3',582,592,109.5)):
    with room(r): curtain(X(a),Y(y),X(b),Y(y),.015,2.6,'sheer',pl=.055,amp=.03,seed=a,col=False)
with room('bed4'):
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
    for x in(683.8,868.2): B('winf',x-1,131.6,x+1,136.6,0,2.42,.003)
    B('winf',683,131.6,869,136.6,2.34,2.42,.003); B('winf',684.5,132.5,687,135.6,0,2.35,.003); B('winf',687.3,132.5,688.2,135.6,0,2.35,.003); B('winf',864.8,132.5,867.3,135.6,0,2.35,.003)
    B('blackm',683,131.8,869,136.4,0,.012,.002,col=False)
    B('glass',655,51.4,869,51.7,.08,1.0,0,skip='-x+x-z+z-y',col=True); B('blackm',655,50.7,869,52.3,1.0,1.045,.004); B('glass',656.6,51,656.9,79,.08,1.0,0,skip='-y+y-z+z-x'); B('blackm',655.9,51,657.5,79,1.0,1.045,.004); B('white',655,49.5,869,54,0,.09,.003); B('white',655,51,659,79,0,.09,.003)
    curtain(X(663),Y(57),X(868),Y(57),.1,2.72,'sheer',seed=9); curtain(X(662.5),Y(57.5),X(662.5),Y(78.5),.1,2.72,'sheer',seed=10)
    for i in range(11): B('winf',668.6,81.5+i*2.4,671,82.6+i*2.4,0,2.8,.002,skip='-z+z')
with off(-1,-9): balcony_set()
with off(84.5,-11): balcony_shelves()
with room('balcony'): # lounge end: two armchairs and a side table
    def lounge(x,y,rz,m='boucle'):
        with xf(T(X(x),Y(y))@Rz(rz)): # faces -y
            blob(m,(-.36,-.36,.14),(.36,.30,.30),.04,n=7); blob(m,(-.27,-.38,.28),(.27,.22,.43),.05,n=10,puff=.015); blob(m,(-.36,.18,.2),(.36,.36,.74),.07,n=9)
            for s in(-1,1): blob(m,(s*.31-.06,-.34,.2),(s*.31+.06,.30,.58),.05,n=7)
            for a in(-.28,.28):
                for b in(-.28,.28): cyl('blackm',a,b,0,.15,.012,10)
            with xf(T(0,.10,.63)@Rx(-16)): pillow('burg',.42,.42,.14,col=False)
    globals()['lounge']=lounge
    lounge(800,94,-90); lounge(848,94,90)
    cyl('umber',X(824),Y(94),0,.03,.16,30); cyl('umber',X(824),Y(94),.03,.43,.035,18); cyl('marble2',X(824),Y(94),.43,.455,.25,40)
    vase('p_amber',822,90,.455,.9,0); books(827,98,.455,[('p_cream',.025),('p_teal',.02)],.2,.14,30)
    for x in(695,740,785,835):
        for y in(70,108): spot(x,y,H,.6)
# ---------------- living
def glow(x,y0,y1):
    B('led',x-1.2,y0,x-.4,y1,2.452,2.458,0,col=False); area((X(x-.8),(Y(y0)+Y(y1))/2,2.47),(.15,0,1),(0,1,0),(y1-y0)/S,.03,1.)
fluted('living',661,146,238,[17,17,38,10,10]); fluted('living',760,340,396,[9,38,9])
with room('living'):
    glow(663.2,146,238); glow(762,340,396)
    for y in(239.4,281.8): B('bronze',660.6,y-.8,665.4,y+.8,0,2.42,.003)
    B('bronze',737.6,136.6,738.4,281,0,.007,.001,col=False)
with off(85,0): sofa()
with off(95,47): bar_shelves()
with room('living'):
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
    # coffee table
    slab('marble2',rrect(X(806),Y(212),X(830),Y(170),.26,9),.36,.39,.008); slab('umber',rrect(X(811),Y(204),X(825),Y(178),.16,8),0,.36,.004)
    books(816,184,.39,[('p_cream',.03),('p_orange',.025)],.26,.19,80); lathe('p_pot',[(0,.39),(.09,.39),(.15,.43),(.155,.44),(.1,.41),(0,.405)],28,(X(819),Y(199),0),col=False); blobs('p_gold',(X(819),Y(199),.41),[(0,0,.035,.035,1),(.05,.02,.03,.03,1)])
    # dining for six under a bronze bar light
    slab('marble2',rrect(X(800),Y(321),X(867),Y(294),.14,8),.715,.745,.008); slab('umber',rrect(X(806),Y(317),X(862),Y(298),.1,6),.69,.715,.003)
    for x in(814,853): slab('umber',rrect(X(x-4),Y(315),X(x+4),Y(300),.09,7),0,.69,.004)
    for x in(813,833.5,854): stool(x,286.5,0,h=.46); stool(x,328.5,180,h=.46)
    for x in(813,833.5,854):
        for y in(299,316): lathe('p_pot',[(0,.747),(.1,.747),(.135,.757),(.137,.761),(.1,.753),(0,.752)],28,(X(x),Y(y),0),col=False); lathe('p_navy',[(0,.758),(.06,.758),(.098,.768),(.1,.771),(.06,.763),(0,.762)],28,(X(x),Y(y),0),col=False)
    lathe('p_pot',[(0,.746),(.05,.746),(.1,.80),(.105,.85),(.075,.905),(.06,.91),(.055,.9)],28,(X(843.5),Y(307.5),0),col=False); leaves('leafo',(X(843.5),Y(307.5),1.0),110,.14,.065,21,.8); leaves('p_yel',(X(843.5),Y(307.5),1.01),24,.14,.045,22,.8)
    B('bronze',808,306.6,859,308.4,1.80,1.835,.004,col=False); B('led',809,306.9,858,308.1,1.793,1.7995,0,col=False); area((X(833.5),Y(307.5),1.785),(0,0,-1),(1,0,0),1.15,.04,2.2)
    for x in(814,853): tube('bronze',[(X(x),Y(307.5),1.83),(X(x),Y(307.5),H)],.004,6,col=False)
    # flexi space: open study behind the sofa
    B('paleoak',664.4,162,690,224,.725,.755,.004); B('umber',666,164,688,222,.64,.725,.003)
    for y in(165,221): tube('bronze',[(X(687.5),Y(y),0),(X(687.5),Y(y),.66)],.011); tube('bronze',[(X(667.5),Y(y),0),(X(667.5),Y(y),.66)],.011)
    stool(700,192,-90,h=.46); table_lamp(672,216,.755,1); books(676,172,.755,[('p_teal',.03),('p_cream',.025),('p_red',.02)],.24,.17,90); frame('p_black','art1',668.5,183,.755,.22,.28,90,8); vase('p_white',671,200,.755,.8,0)
    for z,a,b in((1.34,172,212),(1.70,172,212)): B('paleoak',663.4,a,672.5,b,z,z+.026,.003); B('led',663.6,a+1,664.1,b-1,z-.006,z-.001,0,col=False); area((X(669),Y(192),z-.01),(.1,0,-1),(0,1,0),.8,.03,.35)
    for i,(h,mm) in enumerate(((.22,'p_cream'),(.24,'p_navy'),(.2,'p_orange'),(.23,'p_grey'),(.21,'p_teal'),(.24,'p_brown'))): B(mm,665,176+i*1.5,671,177.3+i*1.5,1.366,1.366+h,.002,col=False)
    vase('p_amber',668,196,1.366,.9,0); vase('p_green',668,203,1.366,.8,0); vase('p_black',668,178,1.726,1.,1); blobs('p_white',(X(668),Y(192),1.726),[(0,0,.07,.07,1),(0,.05,.16,.045,1)]); books(668,204,1.726,[('p_yel',.03),('p_grey',.03)],.2,.14,90)
    def plant(x,y,h,seed,n=15):
        lathe('p_pot',[(0,0),(.13,0),(.17,.05),(.18,.34),(.165,.34),(.16,.3),(0,.3)],28,(X(x),Y(y),0)); r=np.random.default_rng(seed); b=np.array([X(x),Y(y),.3]); tube('p_wood',spline([b,b+[.03,.02,h*.35],b+[-.02,.04,h*.7]]),.014,col=False)
        for j in range(n):
            t=r.uniform(.3,.72); s0=b+np.array([0,.02,h*t]); d=nrm(r.normal(size=3)*[1,1,.5]+[0,0,.75]); e=s0+d*r.uniform(.2,.42); tube('p_wood',[s0,(s0+e)/2+[0,0,.03],e],.004,5,col=False)
            for q in range(11): w=s0+(e-s0)*r.uniform(.35,1.05); leaves('leaf',tuple(w),2,.035,.10,int(r.integers(1e6)))
    plant(724,149,1.7,5); plant(769,331,1.5,8)
    frame('bronze','art2',678,280.6,1.15,.5,.75,180,0,.02,.02); frame('bronze','art1',805,396.6,1.1,1.0,.75,180,0,.02,.02)
    for x in(700,768,828):
        for y in(162,208,252): spot(x,y,H,1.05 if x<720 else .85)
    for x,y in((790,352),(842,352),(782,300)): spot(x,y,H,1.)
    spot(881,372,HC,1.6); spot(678,262,H,.8)
ac('living',661,243,669.5,278,2.47); ac('living',698,272.5,731,281,2.45,'-y')
corridor()
# ---------------- kitchen: long hob run on the west wall, sink run on the east wall under the glass
with room('kitchen'):
    W=(1,.86,.7)
    with xf(T(X(663),Y(287))@Rz(-90)): # local x runs south along the wall, y out into the room
        D=.585; box('cab',0,0,0,.04,D+.02,2.38,.002); box('cab',.70,0,0,.74,D+.02,2.38,.002)
        box('cabup',.042,0,2.0,.37,D,2.38,.002); box('cabup',.373,0,2.0,.698,D,2.38,.002); box('dark',.04,0,0,.70,D-.02,.08,0); box('p_black',.042,0,.08,.698,D-.01,1.99,.003); box('mirt',.06,D-.01,.1,.68,D,1.97,0,skip='-y-x+x-z+z'); box('steel',.042,D-.02,.08,.06,D+.004,1.99,.001); box('steel',.68,D-.02,.08,.698,D+.004,1.99,.001)
        box('dark',.74,0,0,2.9,D-.05,.10,0)
        for a,b in((.742,1.09),(1.094,1.446),(2.194,2.545),(2.549,2.9)): box('cab',a,0,.10,b,D-.01,.86,.002)
        box('p_black',1.45,0,.27,2.19,D-.004,.84,.004); box('glassd',1.49,D-.003,.32,2.15,D+.002,.68,0,col=False); tube('steel',[(1.5,D+.02,.74),(2.14,D+.02,.74)],.008); box('cab',1.45,0,.1,2.19,D-.01,.262,.002)
        box('quartz_top',.74,0,.865,2.905,D+.015,.90,.004); box('quartz',.74,.004,.9,2.905,.018,1.62,0,skip='-y-x+x-z+z')
        box('p_black',1.46,.12,.90,2.18,.48,.908,.003)
        for x,y,rr in((1.64,.30,.085),(2.0,.30,.1)):
            cyl('steel',x,y,.908,.922,rr*.55,20)
            for a in range(4): an=a*np.pi/2+.4; tube('blackm',[(x+.03*np.cos(an),y+.03*np.sin(an),.945),(x+rr*1.25*np.cos(an),y+rr*1.25*np.sin(an),.945),(x+rr*1.25*np.cos(an),y+rr*1.25*np.sin(an),.91)],.006,6)
        lathe('p_green',[(0,.952),(.095,.952),(.105,.965),(.11,1.05),(.113,1.052),(.09,1.07),(.02,1.085),(.018,1.1),(0,1.102)],30,(2.0,.30,0),col=False)
        for a,b in((.742,1.09),(1.094,1.446),(2.194,2.545),(2.549,2.9)): box('cabup',a,0,1.5,b,.34,2.38,.002)
        box('cabup',1.45,0,1.62,2.19,.34,2.38,.002); box('steel',1.45,0,1.555,2.19,.47,1.615,.004); box('p_black',1.455,.465,1.565,2.185,.476,1.605,.002,col=False)
        for a,b in((.76,1.43),(2.21,2.88)): box('ledw',a,.15,1.494,b,.175,1.4995,0,col=False); area(((a+b)/2,.17,1.49),(0,.15,-1),(1,0,0),b-a,.03,.7,(1,.85,.68))
        box('p_wood',2.35,.16,.9,2.7,.40,.918,.006,col=False); lathe('p_black',[(0,.9),(.065,.9),(.07,1.0),(.05,1.06),(0,1.08)],22,(.95,.2,0),col=False); lathe('p_white',[(0,.9),(.04,.9),(.045,.98),(.02,1.02),(0,1.03)],18,(1.16,.2,0),col=False); lathe('glass',[(0,.919),(.03,.919),(.033,1.0)],18,(2.6,.3,0),col=False)
    bottle(670,393,.918,s=.85,cap='p_white'); bottle(670,397,.918,s=.85,cap='p_white')
    with xf(T(X(756),Y(399))@Rz(90)): # local x runs north, y out towards the hob run
        D=.56; L=2.665; box('cab',0,0,.1,L,D,.86,.002); box('dark',0,0,0,L,D-.05,.1,0)
        for a in(.66,1.32,1.98): box('dark',a-.002,D-.001,.1,a+.002,D+.001,.86,0,col=False)
        sx,sy,ex,ey=1.74,.12,2.36,.46
        for a,b,c_,d in((0,0,L,sy),(0,ey,L,D+.015),(0,sy,sx,ey),(ex,sy,L,ey)): box('quartz_top',a,b,.865,c_,d,.9,.0)
        for a,b,c_,d in((sx,sy,sx+.012,ey),(ex-.012,sy,ex,ey),(sx,sy,ex,sy+.012),(sx,ey-.012,ex,ey)): box('steel',a,b,.70,c_,d,.895,0)
        box('steel',sx,sy,.695,ex,ey,.70,0); tube('chrome',spline([(2.05,.06,.9),(2.05,.06,1.16),(2.05,.12,1.23),(2.05,.22,1.22),(2.05,.24,1.16)],6),.012,10); cyl('chrome',2.05,.06,.9,.95,.022,16)
        box('quartz',0,.004,.9,1.5,.018,1.5,0,skip='-y-x+x-z+z')
        for a,b in((0,.7),(.704,1.40)): box('cabup',a,0,1.5,b,.34,2.38,.002)
        box('ledw',.03,.15,1.494,1.38,.175,1.4995,0,col=False); area((.7,.17,1.49),(0,.15,-1),(1,0,0),1.3,.03,.9,(1,.85,.68))
        for k_ in range(3): lathe('p_navy',[(0,.9),(.03,.9),(.06,.94),(.062,.945),(.03,.91),(0,.91)],22,(1.5,.3,.018*k_),col=False)
        box('wicker',.15,.12,.9,.5,.40,1.03,.012,col=False)
    # corner glass to the dining room
    B('glass',739,282.6,759,282.9,1.0,DH,0,skip='-x+x-z+z-y',col=False); B('glass',758.3,283,758.6,336,1.0,DH,0,skip='-y+y-z+z-x',col=False)
    for x,y in((739.8,282.8),(758.4,282.8),(758.4,335.2)): B('frame',x-1,y-1.2,x+1,y+1.2,1.0,DH,.002)
    B('quartz_top',738.6,280.6,760.4,287.3,.965,1.014,.003); B('quartz_top',755.7,287,760.4,336.5,.965,1.014,.003)
    B('frameH',739,281.6,759.6,284,DH-.05,DH,.002); B('frameH',757.2,283,759.6,336,DH-.05,DH,.002)
    # yard
    with off(83,-16): washer()
    B('cab',687.3,428.6,689,453,0,.865,.002); B('cab',712.4,428.6,714,453,0,.865,.002); B('quartz_top',687.2,426.6,714.5,453,.865,.90,.004); B('cabup',687.2,439,700.5,453,1.5,2.38,.002); B('cabup',700.7,439,714,453,1.5,2.38,.002)
    B('wicker',690,438,702,450,.9,1.03,.012,col=False); bottle(707,447,.9,s=.85,cap='p_white'); bottle(710.5,446,.9,s=.8,m='p_lime',cap='p_white')
    for y in(418,423): tube('steel',[(X(687),Y(y),2.12),(X(763),Y(y),2.12)],.011,10,col=False)
    for x,y in((709,305),(709,345),(709,385),(740,425),(708,420)): spot(x,y,HC,.75,col=W)
# ---------------- WC
with room('wc'):
    toilet(703,473,-90); box('ceramic',X(742),Y(489),.78,X(756),Y(480.5),.90,.02,k=3); tube('chrome',spline([(X(749),Y(487.6),.9),(X(749),Y(487.6),.98),(X(749),Y(484.5),.99)],5),.011,8); B('mirror',741.5,488.6,757,488.9,1.2,1.9,0,skip='-y-x+x-z+z',col=False)
    tube('chrome',[(X(717),Y(457.8),1.2),(X(717),Y(457.8),1.8)],.009,8,col=False); tube('steel',spline([(X(715.5),Y(459.5),1.0),(X(716),Y(461),.72),(X(718.5),Y(461),1.1),(X(717),Y(460.6),1.68)],10),.007,7,col=False)
    with xf(T(X(717),Y(460.5),1.72)@Rx(60)): cyl('chrome',0,0,0,.03,.05,18,col=False)
    spot(733,474,HC,1.5)
with off(1,21): hs()
bed2(); bed3(); bed4(BD); master(MD); mbath(); bath2()
# ---------------- daylight portals
D=(.78,.9,1.0)
for x0,x1,y,s,z0,z1 in ((330,438,127,-1,.05,2.45),(450,547,112,-1,.05,2.45),(559,655,113,-1,.05,2.45),(450,547,391+BD,1,.92,2.45)):
    area(((X(x0)+X(x1))/2,Y(y),(z0+z1)/2),(0,s,0),(1,0,0),(x1-x0)/S,z1-z0,1.,D,True)
area((X(767),Y(60),1.45),(0,-1,0),(1,0,0),4.6,2.5,1.5,D,True); area((X(665),Y(68),1.6),(1,0,0),(0,1,0),.4,2.,1.0,D,True)
area((X(689.5),Y(433),1.6),(1,0,0),(0,1,0),.75,1.2,.7,D,True); area((X(383),Y(354),1.65),(0,1,0),(1,0,0),.6,1.,.6,D,True); area((X(578),Y(354),1.65),(0,1,0),(1,0,0),.65,1.,.6,D,True); area((X(704),Y(477),1.9),(1,0,0),(0,1,0),.45,.55,.5,D,True)
RC=dict(master=(328,121,440,281),corridor=(440,240,661,281),bed2=(448,106,549,235),bed3=(553,106,657,235),bed4=(448,285,549,412),mbath=(328,285,440,357),bath2=(557,285,657,357),wc=(703,457,759,489),living=(661,136,869,397),balcony=(655,49,869,136),kitchen=(663,281,763,453),hs=(773,406,827,489))
PC=dict(living=(790,252),balcony=(776,120),corridor=(552,260),master=(422,235),bed2=(515,172),bed3=(590,200),bed4=(522,305),mbath=(402,325),bath2=(600,335),wc=(733,471),kitchen=(710,350),hs=(795,446))
GRID=(14.3,11.7); SPAN=16.; START=(740,260)
