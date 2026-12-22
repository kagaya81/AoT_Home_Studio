# Type D1, 95 sqm: carved rooms, openings and which modules go where (units: floor plan pixels, 42 px = 1 m)
# Room sizes follow the owners' studio model (dimensioned plan); the furniture modules in rooms.py are placed with off().
import geo
geo.OY[0]=495
from rooms import *
C=[] # carve: room,x0,y0,x1,y1,z0,z1
c=lambda r,*a:C.append((r,)+a)
c('out',250,0,900,55,-1,3.2); c('out',250,0,676,102,-1,3.2); c('out',250,0,449,125,-1,3.2); c('out',250,368,449,600,-1,3.2); c('out',566,368,614,457,-1,3.2); c('out',449,415,566,600,-1,3.2); c('out',250,0,320,600,-1,3.2)
c('master',328,129,445,288,0,2.7); c('master',445,160.5,449,288,0,2.7); c('master',449,244,487,288,0,HC); c('corridor',491,244,676,288,0,HC); c('bed2',453,106,558,240,0,2.7); c('bed3',566,106,671,240,0,2.7); c('bed3',562,160.5,566,240,0,2.7); c('bed4',453,292,562,411,0,2.7)
c('mbath',328,292,440,342,0,HC); c('mbath',368,342,440,364,0,HC); c('bath2',567,292,631,364,0,HC); c('bath2',631,328,667,364,0,HC); c('wc',618,379,676,413,0,HC)
c('living',676,146,802,288,0,H); c('living',680,288,802,387,0,H); c('living',802,322,841,387,0,HC); c('balcony',680,53,802,114,0,H); c('out',676,53,680,102,-1,3.2); c('balcony',697.5,114,802,142,0,H)   # solid pipe box in the inner corner, by the living room
c('kitchen',680,391,773,482,0,HC); c('kitchen',618,417,680,482,0,HC); c('hs',783.5,404,844,483,0,2.6)
# openings
c('corridor',487,246,491,286,0,DH); c('corridor',513,240,554,244,0,DH); c('corridor',566,240,606,244,0,DH); c('corridor',513,288,554,292,0,DH); c('corridor',398,288,438,292,0,DH); c('corridor',595,288,629,292,0,DH)
c('kitchen',737,387,773,391,0,DH); c('kitchen',683,387,731,391,1.0,DH); c('kitchen',620,413,650,417,0,DH); c('kitchen',773,410,783.5,438,0,DH)
c('balcony',697.5,142,802,146,0,2.42)
c('master',328,125,445,129,.06,2.5); c('bed2',453,102,558,106,.06,2.5); c('bed3',566,102,671,106,.06,2.5); c('bed4',453,411,562,415,.92,2.5)
c('mbath',370,364,396,368,1.15,2.15); c('bath2',574,364,602,368,1.15,2.15); c('wc',614,385,618,405,1.6,2.2); c('kitchen',614,420,618,455,.95,2.2)
def smat(r,ax,s,p):
    x,y=p[0]*S+320,geo.OY[0]-p[1]*S
    if ax==2 and s>0: # floor
        if p[2]>.02: return {'master':'winf','bed2':'winf','bed3':'winf','kitchen':'quartz_top'}.get(r,'quartz_top')
        if r=='living': return 'oakY' if x>802 else 'rug_living'
        return dict(balcony='rug_living',corridor='oak',master='rug_master',bed2='oakY',bed3='oakY',bed4='oakY',mbath='floor_tile',bath2='floor_tile',wc='tile_beige',kitchen='floor_tile',hs='floor_tile')[r]
    if ax==2: return 'ceil'
    if r in('mbath','bath2'): return 'stone'
    if r=='wc': return 'tile_beige'
    if r=='kitchen': return 'stone' if ax==0 and s>0 and 679<x<682 and y<418 else 'paint'
    if r in('hs','balcony'): return 'paint'
    if r=='master' and ax==0 and s<0 and y<248: return 'plaster'
    if r=='bed4' and ax==0 and s>0: return 'striated'
    return 'linen'
_l=lambda x,y:np.stack([(x-676)/126,(y-53)/334],-1)
# the thin partitions between the bedrooms and bedroom 4's front wall, marked yellow on a marked-up sales plan
HACKW[:]=[('a',('living','bed3')),('b',('bed3','corridor')),('c',('bed2','bed3')),('d',('bed2','corridor')),('e',('bed2','master')),('f',('bed4','corridor'))]
hack('a','bed3',671,146,676,240,2.7); hack('b','corridor',562,240,671,244,HC); hack('c','bed2',558,160.5,562,240,2.7); hack('d','corridor',453,240,558,244,HC); hack('e','bed2',449,160.5,453,240,2.7); hack('f','corridor',453,288,562,292,HC)
hack('ab','corridor',671,240,676,244,HC); hack('bcd','corridor',558,240,562,244,HC); hack('de','corridor',449,240,453,244,HC); hack('df','corridor',487,244,491,288,HC)   # corners go once every wall that meets there has gone; the master's door hangs between d and f
shell(C,smat,{('living','rug_living'):_l,('balcony','rug_living'):_l,('master','rug_master'):lambda x,y:np.stack([(x-328)/121,(y-124)/164],-1)})
door('corridor',487,246,491,286); door('corridor',513,240,554,244); door('corridor',566,240,606,244); door('corridor',513,288,554,292); door('corridor',398,288,438,292); door('corridor',595,288,629,292)
door('kitchen',737,387,773,391); door('wc',620,413,650,417,w=1.5); door('kitchen',773,410,783.5,438)
with off(0,12): entrance(387-12-(MDW/2+MDF)*S,hi=False)   # against the south wall of the entrance passage
# ---------------- windows
window('master',328,445,126.5,.06,2.5,[370,407],fin='R'); window('bed2',453,558,103.5,.06,2.5,[483,519],fin='R'); window('bed3',566,671,103.5,.06,2.5,[598,634],fin='L'); window('bed4',453,562,413.5,.92,2.5,[488,524],None,-1)
pel('master',328,445,129,135.5); pel('bed2',453,558,106,112.5); pel('bed3',566,671,106,112.5); pel('bed4',453,562,404.5,411)
cur('master',329,448.5,132,sd=1); cur('bed2',454,557.5,109,sd=2); cur('bed3',563,670.5,108.5,sd=3); cur('bed4',454,561.5,408,'sheerp',sd=4)
for r,a,b,y in (('master',382,398,133),('bed2',510,523,110),('bed3',589,599,109.5)): 
    with room(r): curtain(X(a),Y(y),X(b),Y(y),.015,2.6,'sheer',pl=.055,amp=.03,seed=a,col=False)
with room('bed4'): curtain(X(454),Y(406.5),X(468),Y(406.5),.015,2.6,'sheerp',pl=.05,amp=.03,seed=5,col=False); curtain(X(549),Y(406.5),X(561.5),Y(406.5),.015,2.6,'sheerp',pl=.05,amp=.03,seed=6,col=False)
for r,x0,x1,y in (('mbath',370,396,366),('bath2',574,602,366)):
    with room(r):
        for x in(x0,x1): B('winf',x-1,y-2.2,x+1,y+2,1.13,2.17,.003)
        for z in(1.15,2.15): B('winf',x0,y-2.2,x1,y+2,z-.025,z+.025,.003)
        B('frost',x0,y-.2,x1,y+.2,1.15,2.15,0,skip='-x+x-z+z-y',col=False)
with off(15,14): wc_window(); yard_window()
# sliding door frame
with room('balcony'):
    for x in(698.3,801.2): B('winf',x-1,141.6,x+1,146.6,0,2.42,.003)
    B('winf',697.5,141.6,802,146.6,2.34,2.42,.003); slider(699.3,800.2,141.6,146.6,3)
    B('blackm',697.5,141.8,802,146.4,0,.012,.002,col=False)
    # railing
    B('railg',680,55.4,802,55.7,.08,1.0,0,skip='-x+x-z+z-y',col=True); B('railk',680,54.7,802,56.3,1.0,1.045,.004); B('white',680,53.5,802,58,0,.09,.003)
    side_rail(680,55.7,102,1)   # west side open down to the wall above the pipe box; east side is solid wall
    curtain(X(682),Y(60.5),X(801),Y(60.5),.1,2.72,'sheer',seed=9)
with off(14,-3): balcony_set(); balcony_shelves()
with room('balcony'):
    for x in(712,752,786):
        for y in(73,114): spot(x,y,2.8,.6)
# ---------------- living
with room('living'), loose():
    fluted('living',676,149,241,[17,17,38,10,10]); fluted('living',680,291,380,[10,10,32,14,13])
    for x,y0,y1 in((678.2,149,241),(682,291,380)):
        B('led',x-1.2,y0,x-.4,y1,2.452,2.458,0,col=False); area((X(x-.8),(Y(y0)+Y(y1))/2,2.47),(.15,0,1),(0,1,0),(y1-y0)/S,.03,1.)
    # corridor portal trim
    for y in(243.4,288.8): B('bronze',675.6,y-.8,680.4,y+.8,0,2.42,.003)
with off(16,6): sofa(); bar_shelves(); bar_table(); feature_wall()
with room('living'):
    for y in(170,212,255,300,348): 
        for x in(706,766): spot(x,y,2.8,1.15 if x<716 else .8)
    spot(791,170,2.8,.5,False); spot(738,355,2.8,.9); spot(821,355,HC,1.6)
ac('living',676,248,684.5,284,2.47); ac('living',740,378.5,773,387,2.45,'-y')
# ---------------- corridor
with off(8,5): corridor()
# ---------------- kitchen
with room('kitchen'), off(15,14):
    cy=443.5
    B('dark',604,445.5,726,468,0,.10,.0); B('cab',629.5,cy+.6,651,468,.10,.86,.002); B('cab',683,cy+.6,704,468,.1,.86,.002); B('cab',704.15,cy+.6,725.8,468,.1,.86,.002); B('cab',603,cy+.6,605.5,468,.1,.86,.002)
    for i,(z0,z1) in enumerate(((.1,.34),(.343,.6),(.603,.86))): pass
    B('p_black',651.4,cy+.3,682.6,468,.27,.84,.004); B('glassd',653,cy+.05,681,cy+.35,.32,.68,0,col=False); tube('steel',[(X(654),Y(cy-.8),.74),(X(680),Y(cy-.8),.74)],.008); B('cab',651.4,cy+.6,682.6,468,.1,.262,.002)
    B('quartz_top',603,cy-.6,726.5,468,.865,.90,.004); B('quartz',603,467.2,726.5,467.8,.9,1.62,0,skip='-y-x+x-z+z')
    washer()
    # hob + pot
    B('p_black',652,448,682,463,.90,.908,.003)
    for x,y,rr in((659,455.5,.085),(675,455.5,.1)):
        cyl('steel',X(x),Y(y),.908,.922,rr*.55,20)
        for a in range(4): an=a*np.pi/2+.4; tube('blackm',[(X(x)+.03*np.cos(an),Y(y)+.03*np.sin(an),.945),(X(x)+rr*1.25*np.cos(an),Y(y)+rr*1.25*np.sin(an),.945),(X(x)+rr*1.25*np.cos(an),Y(y)+rr*1.25*np.sin(an),.91)],.006,6)
    with loose(): lathe('p_green',[(0,.952),(.095,.952),(.105,.965),(.11,1.05),(.113,1.052),(.09,1.07),(.02,1.085),(.018,1.1),(0,1.102)],30,(X(675),Y(455.5),0),col=False)
    # uppers
    for a,b in((604,625),(625.2,651)): B('cabup',a,454,b,468,1.5,2.38,.002)
    B('cabup',651.2,454,683,468,1.62,2.38,.002); B('steel',651.4,448.5,682.8,468,1.555,1.615,.004); B('p_black',651.6,448.2,682.6,448.7,1.565,1.605,.002,col=False)
    for a,b in((683.2,704),(704.2,726)): B('cabup',a,454,b,468,1.5,2.38,.002)
    for a,b in((606,650),(684,725)): B('ledw',a,461,b,462,1.494,1.4995,0,col=False); area(((X(a)+X(b))/2,Y(461),1.49),(0,-.15,-1),(1,0,0),(b-a)/S,.03,.8,(1,.85,.68))
    # tall housing with mirror-front fridge (fridge not supplied by the developer)
    B('cab',726.6,442.5,728.4,468,0,2.38,.002); B('cab',756,442.5,757.8,468,0,2.38,.002); B('cabup',728.5,443,742,468,2.0,2.38,.002); B('cabup',742.2,443,755.9,468,2.0,2.38,.002)
    with loose(): B('dark',728.5,444,756,468,.0,.08,0); B('p_black',728.6,443.6,755.8,468,.08,1.99,.003); B('mirt',729.2,443.2,755.2,443.5,.1,1.97,0,skip='-y-x+x-z+z'); B('steel',728.5,443,729.2,443.7,.08,1.99,.001); B('steel',755.2,443,755.9,443.7,.08,1.99,.001)
    # sink counter
    B('cab',666,378.5,715,402,.1,.86,.002); B('dark',667,380,713,400,0,.1,0)
    for a,b,c_,d in((665.2,377.2,716,383),(665.2,397.5,716,403),(665.2,383,679,397.5),(703,383,716,397.5)): B('quartz_top',a,c_ if 0 else b,c_,d,.865,.9,.0)
    for a,b,c_,d in((679,383,679.6,397.5),(702.4,383,703,397.5),(679,383,703,383.6),(679,396.9,703,397.5)): B('steel',a,b,c_,d,.70,.895,0)
    B('steel',679,383,703,397.5,.695,.70,0); tube('chrome',spline([(X(691),Y(380.5),.9),(X(691),Y(380.5),1.16),(X(691),Y(383),1.23),(X(691),Y(387),1.22),(X(691),Y(388),1.16)],6),.012,10); cyl('chrome',X(691),Y(380.5),.9,.95,.022,16)
    B('glass',668,374.8,716,375.1,1.0,2.14,0,skip='-x+x-z+z-y',col=False)
    for x in(668,716): B('frame',x-.8,372.6,x+.8,377.6,.98,2.15,.002)
    B('quartz_top',667.5,372.3,716.5,377.3,.965,1.014,.003)
    with loose():
     for k in range(3): lathe('p_navy',[(0,.9),(.03,.9),(.06,.94),(.062,.945),(.03,.91),(0,.91)],22,(X(708),Y(388+0*k),.018*k),col=False); lathe('p_navy',[(0,.9),(.03,.9),(.06,.94),(.062,.945),(.03,.91),(0,.91)],22,(X(672),Y(390),.018*k),col=False)
    # yard props
    with loose():
     B('p_wood',628,450,643,460,.9,.918,.006,col=False); bottle(633,457,.918,s=.85,lab='p_cream',cap='p_white'); bottle(637.5,458,.918,s=.85,cap='p_white'); lathe('glass',[(0,.919),(.03,.919),(.033,1.0)],18,(X(640),Y(453),0),col=False)
     B('wicker',606.5,452,620,464,.9,1.03,.012,col=False); lathe('glass',[(0,.901),(.045,.901),(.05,1.0),(.03,1.03),(.035,1.05)],20,(X(626),Y(463),0),col=False)
     lathe('p_black',[(0,.9),(.065,.9),(.07,1.0),(.05,1.06),(0,1.08)],22,(X(712),Y(460),0),col=False); lathe('p_white',[(0,.9),(.04,.9),(.045,.98),(.02,1.02),(0,1.03)],18,(X(703),Y(459),0),col=False)
    for x,y in((690,422),(740,410),(740,432),(640,422),(690,395)): spot(x,y,HC,.75,col=(1,.86,.7))
with off(15,14): wc()
with off(18,15): hs()
with off(4,3): bed2()
with off(7,3): bed3()
with off(6,10): bed4()
with off(0,4): master()
with off(0,7): mbath()
with off(10,7): bath2()
# daylight portals (just inside curtains)
D=(.78,.9,1.0)
for r,x0,x1,y,s,z0,z1 in (('m',330,447,135,-1,.05,2.45),('2',455,556,112,-1,.05,2.45),('3',564,669,113,-1,.05,2.45),('4',455,560,404,1,.92,2.45)):
    area(((X(x0)+X(x1))/2,Y(y),(z0+z1)/2),(0,s,0),(1,0,0),(x1-x0)/S,z1-z0,1.,D,True)
area((X(741),Y(62),1.45),(0,-1,0),(1,0,0),2.85,2.5,1.9,D,True)
area((X(620.5),Y(437),1.6),(1,0,0),(0,1,0),.85,1.2,.7,D,True); area((X(383),Y(361),1.65),(0,1,0),(1,0,0),.6,1.,.6,D,True); area((X(588),Y(361),1.65),(0,1,0),(1,0,0),.65,1.,.6,D,True); area((X(619),Y(395),1.9),(1,0,0),(0,1,0),.45,.55,.5,D,True)
RC=dict(master=(328,129,449,288),corridor=(449,244,676,288),bed2=(453,106,558,240),bed3=(562,106,671,240),bed4=(453,292,562,411),mbath=(328,292,440,364),bath2=(567,292,667,364),wc=(618,379,676,413),living=(676,146,841,387),balcony=(680,53,802,146),kitchen=(618,391,773,482),hs=(783.5,404,844,483))
PC=dict(living=(744,256),balcony=(756,136),corridor=(560,266),master=(424,240),bed2=(519,175),bed3=(597,203),bed4=(528,315),mbath=(402,332),bath2=(610,342),wc=(641,399),kitchen=(705,438),hs=(812,440))   # where each room's reflections are captured
GRID=(13.4,11.1); SPAN=15.5; START=(756,266)
