# Type D1, 95 sqm: carved rooms, openings and which modules go where (units: floor plan pixels, 42 px = 1 m)
from rooms import *
import geo
C=[] # carve: room,x0,y0,x1,y1,z0,z1
c=lambda r,*a:C.append((r,)+a)
c('out',250,0,900,62,-1,3.2); c('out',250,0,661,102,-1,3.2); c('out',250,0,440,122,-1,3.2); c('out',250,361,440,600,-1,3.2); c('out',557,361,599,443,-1,3.2); c('out',440,402,549,600,-1,3.2); c('out',250,0,320,600,-1,3.2); c('out',785,0,900,60,-1,3.2)
c('master',328,127,440,281,0,2.7); c('corridor',448,240,661,281,0,HC); c('corridor',440,241,448,280,0,DH); c('bed2',448,106,549,235,0,2.7); c('bed3',557,106,657,235,0,2.7); c('bed3',553,158,557,235,0,2.7); c('bed4',448,285,549,398,0,2.7)
c('mbath',328,285,440,335,0,HC); c('mbath',368,335,440,357,0,HC); c('bath2',557,285,621,357,0,HC); c('bath2',621,321,657,357,0,HC); c('wc',603,365,661,399,0,HC)
c('living',661,144,785,281,0,H); c('living',665,281,785,373,0,H); c('living',785,313,841,373,0,HC); c('balcony',669,63,785,117,0,H); c('balcony',685,117,785,140,0,H)
c('kitchen',665,377,758,468,0,HC); c('kitchen',603,403,665,468,0,HC); c('hs',768,389,826,468,0,2.6)
# openings
c('corridor',438,241,448,280,0,DH); c('corridor',506,235,547,240,0,DH); c('corridor',559,235,599,240,0,DH); c('corridor',506,281,547,285,0,DH); c('corridor',398,281,438,285,0,DH); c('corridor',585,281,619,285,0,DH)
c('kitchen',722,373,758,377,0,DH); c('kitchen',668,373,716,377,1.0,DH); c('kitchen',605,399,635,403,0,DH); c('kitchen',758,395,768,423,0,DH)
c('balcony',685,140,785,144,0,2.42); c('balcony',661,63,669,103,.0,2.6); c('balcony',669,58,785,63,0,2.6)
c('master',328,122,440,127,.06,2.5); c('bed2',448,102,549,106,.06,2.5); c('bed3',557,102,657,106,.06,2.5); c('bed4',448,398,549,402,.92,2.5)
c('mbath',370,357,396,361,1.15,2.15); c('bath2',564,357,592,361,1.15,2.15); c('wc',599,371,603,391,1.6,2.2); c('kitchen',599,406,603,441,.95,2.2)
def smat(r,ax,s,p):
    x,y=p[0]*S+320,472-p[1]*S
    if ax==2 and s>0: # floor
        if p[2]>.02: return {'master':'winf','bed2':'winf','bed3':'winf','kitchen':'quartz_top'}.get(r,'quartz_top')
        if r=='living': return 'oakY' if x>785 else 'rug_living'
        return dict(balcony='rug_living',corridor='oak',master='rug_master',bed2='oakY',bed3='oakY',bed4='oakY',mbath='floor_tile',bath2='floor_tile',wc='tile_beige',kitchen='floor_tile',hs='floor_tile')[r]
    if ax==2: return 'ceil'
    if r in('mbath','bath2'): return 'stone'
    if r=='wc': return 'tile_beige'
    if r=='kitchen': return 'stone' if ax==0 and s>0 and 664<x<667 and y<404 else 'paint'
    if r in('hs','balcony'): return 'paint'
    if r=='master' and ax==0 and s<0 and y<241: return 'plaster'
    if r=='bed4' and ax==0 and s>0: return 'striated'
    return 'linen'
_l=lambda x,y:np.stack([(x-661)/124,(y-58)/315],-1)
shell(C,smat,{('living','rug_living'):_l,('balcony','rug_living'):_l,('master','rug_master'):lambda x,y:np.stack([(x-328)/116,(y-122)/159],-1)})
door('corridor',440,240.5,448,280.5); door('corridor',506,235,547,240); door('corridor',559,235,599,240); door('corridor',506,281,547,285); door('corridor',398,281,438,285); door('corridor',585,281,619,285)
door('kitchen',722,373,758,377); door('wc',605,399,635,403,w=1.5); door('kitchen',758,395,768,423); door('living',841,315,845,371,h=2.2)
entrance()
# ---------------- windows
window('master',328,440,124,.06,2.5,[368,404]); window('bed2',448,549,103.5,.06,2.5,[478,514]); window('bed3',557,657,103.5,.06,2.5,[591,625]); window('bed4',448,549,400.5,.92,2.5,[482,516],None,-1)
pel('master',328,440,127,133.5); pel('bed2',448,549,106,112.5); pel('bed3',557,657,106,112.5); pel('bed4',448,549,391.5,398)
cur('master',329,439.5,130,sd=1); cur('bed2',449,548.5,109,sd=2); cur('bed3',558,656.5,108.5,sd=3); cur('bed4',449,548.5,395,'sheerp',sd=4)
for r,a,b,y in (('master',380,396,131),('bed2',505,518,110),('bed3',582,592,109.5)): 
    with room(r): curtain(X(a),Y(y),X(b),Y(y),.015,2.6,'sheer',pl=.055,amp=.03,seed=a,col=False)
with room('bed4'): curtain(X(449),Y(393.5),X(463),Y(393.5),.015,2.6,'sheerp',pl=.05,amp=.03,seed=5,col=False); curtain(X(537),Y(393.5),X(548.5),Y(393.5),.015,2.6,'sheerp',pl=.05,amp=.03,seed=6,col=False)
for r,x0,x1,y in (('mbath',370,396,359),('bath2',564,592,359)):
    with room(r):
        for x in(x0,x1): B('winf',x-1,y-2.2,x+1,y+2,1.13,2.17,.003)
        for z in(1.15,2.15): B('winf',x0,y-2.2,x1,y+2,z-.025,z+.025,.003)
        B('frost',x0,y-.2,x1,y+.2,1.15,2.15,0,skip='-x+x-z+z-y',col=False)
wc_window(); yard_window()
# sliding door frame
with room('balcony'):
    for x in(685.8,784.2): B('winf',x-1,139.6,x+1,144.6,0,2.42,.003)
    B('winf',685,139.6,785,144.6,2.34,2.42,.003); B('winf',686.5,140.5,689,143.6,0,2.35,.003); B('winf',689.3,140.5,690.2,143.6,0,2.35,.003); 
    B('blackm',685,139.8,785,144.4,0,.012,.002,col=False)
    # railing
    B('glass',661,60.4,785,60.7,.08,1.0,0,skip='-x+x-z+z-y',col=True); B('blackm',661,59.7,785,61.3,1.0,1.045,.004); B('glass',662.6,60,662.9,103,.08,1.0,0,skip='-y+y-z+z-x'); B('blackm',661.9,60,663.5,103,1.0,1.045,.004); B('white',661,58.5,785,63,0,.09,.003); B('white',661,60,665,103,0,.09,.003)
    curtain(X(667),Y(65.5),X(784),Y(65.5),.1,2.72,'sheer',seed=9); curtain(X(667.5),Y(66),X(667.5),Y(90),.1,2.72,'sheer',seed=10)
    for i in range(11): B('winf',668.6,91+i*2.4,671,92.1+i*2.4,0,2.8,.002,skip='-z+z')
balcony_set(); balcony_shelves()
with room('balcony'):
    for x in(700,740,772):
        for y in(76,112): spot(x,y,2.8,.6)
# ---------------- living
with room('living'):
    fluted('living',661,146,238,[17,17,38,10,10]); fluted('living',665,283,372,[10,10,32,14,13])
    for x,y0,y1 in((663.2,146,238),(667,283,372)):
        B('led',x-1.2,y0,x-.4,y1,2.452,2.458,0,col=False); area((X(x-.8),(Y(y0)+Y(y1))/2,2.47),(.15,0,1),(0,1,0),(y1-y0)/S,.03,1.)
    # corridor portal trim
    for y in(239.4,281.8): B('bronze',660.6,y-.8,665.4,y+.8,0,2.42,.003)
sofa(); bar_shelves(); bar_table(); feature_wall()
with room('living'):
    for y in(165,205,245,290,335): 
        for x in(690,750): spot(x,y,2.8,1.15 if x<700 else .8)
    spot(775,165,2.8,.5,False); spot(722,345,2.8,.9); spot(812,343,HC,1.6)
ac('living',661,243,669.5,278,2.47); ac('living',724,364.5,757,373,2.45,'-y')
# ---------------- corridor
corridor()
# ---------------- kitchen
with room('kitchen'):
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
    lathe('p_green',[(0,.952),(.095,.952),(.105,.965),(.11,1.05),(.113,1.052),(.09,1.07),(.02,1.085),(.018,1.1),(0,1.102)],30,(X(675),Y(455.5),0),col=False)
    # uppers
    for a,b in((604,625),(625.2,651)): B('cabup',a,454,b,468,1.5,2.38,.002)
    B('cabup',651.2,454,683,468,1.62,2.38,.002); B('steel',651.4,448.5,682.8,468,1.555,1.615,.004); B('p_black',651.6,448.2,682.6,448.7,1.565,1.605,.002,col=False)
    for a,b in((683.2,704),(704.2,726)): B('cabup',a,454,b,468,1.5,2.38,.002)
    for a,b in((606,650),(684,725)): B('ledw',a,461,b,462,1.494,1.4995,0,col=False); area(((X(a)+X(b))/2,Y(461),1.49),(0,-.15,-1),(1,0,0),(b-a)/S,.03,.8,(1,.85,.68))
    # tall mirror-front fridge
    B('cab',726.6,442.5,728.4,468,0,2.38,.002); B('cab',756,442.5,757.8,468,0,2.38,.002); B('cabup',728.5,443,742,468,2.0,2.38,.002); B('cabup',742.2,443,755.9,468,2.0,2.38,.002); B('dark',728.5,444,756,468,.0,.08,0); B('p_black',728.6,443.6,755.8,468,.08,1.99,.003); B('mirt',729.2,443.2,755.2,443.5,.1,1.97,0,skip='-y-x+x-z+z'); B('steel',728.5,443,729.2,443.7,.08,1.99,.001); B('steel',755.2,443,755.9,443.7,.08,1.99,.001)
    # sink counter
    B('cab',666,378.5,715,402,.1,.86,.002); B('dark',667,380,713,400,0,.1,0)
    for a,b,c_,d in((665.2,377.2,716,383),(665.2,397.5,716,403),(665.2,383,679,397.5),(703,383,716,397.5)): B('quartz_top',a,c_ if 0 else b,c_,d,.865,.9,.0)
    for a,b,c_,d in((679,383,679.6,397.5),(702.4,383,703,397.5),(679,383,703,383.6),(679,396.9,703,397.5)): B('steel',a,b,c_,d,.70,.895,0)
    B('steel',679,383,703,397.5,.695,.70,0); tube('chrome',spline([(X(691),Y(380.5),.9),(X(691),Y(380.5),1.16),(X(691),Y(383),1.23),(X(691),Y(387),1.22),(X(691),Y(388),1.16)],6),.012,10); cyl('chrome',X(691),Y(380.5),.9,.95,.022,16)
    B('glass',668,374.8,716,375.1,1.0,2.14,0,skip='-x+x-z+z-y',col=False)
    for x in(668,716): B('frame',x-.8,372.6,x+.8,377.6,.98,2.15,.002)
    B('quartz_top',667.5,372.3,716.5,377.3,.965,1.014,.003)
    for k in range(3): lathe('p_navy',[(0,.9),(.03,.9),(.06,.94),(.062,.945),(.03,.91),(0,.91)],22,(X(708),Y(388+0*k),.018*k),col=False); lathe('p_navy',[(0,.9),(.03,.9),(.06,.94),(.062,.945),(.03,.91),(0,.91)],22,(X(672),Y(390),.018*k),col=False)
    # yard props
    B('p_wood',628,450,643,460,.9,.918,.006,col=False); bottle(633,457,.918,s=.85,lab='p_cream',cap='p_white'); bottle(637.5,458,.918,s=.85,cap='p_white'); lathe('glass',[(0,.919),(.03,.919),(.033,1.0)],18,(X(640),Y(453),0),col=False)
    B('wicker',606.5,452,620,464,.9,1.03,.012,col=False); lathe('glass',[(0,.901),(.045,.901),(.05,1.0),(.03,1.03),(.035,1.05)],20,(X(626),Y(463),0),col=False)
    lathe('p_black',[(0,.9),(.065,.9),(.07,1.0),(.05,1.06),(0,1.08)],22,(X(712),Y(460),0),col=False); lathe('p_white',[(0,.9),(.04,.9),(.045,.98),(.02,1.02),(0,1.03)],18,(X(703),Y(459),0),col=False)
    for x,y in((690,422),(740,410),(740,432),(640,422),(690,395)): spot(x,y,HC,.75,col=(1,.86,.7))
wc(); hs(); bed2(); bed3(); bed4(); master(); mbath(); bath2()
# daylight portals (just inside curtains)
D=(.78,.9,1.0)
for r,x0,x1,y,s,z0,z1 in (('m',330,438,133,-1,.05,2.45),('2',450,547,112,-1,.05,2.45),('3',559,655,113,-1,.05,2.45),('4',450,547,391,1,.92,2.45)):
    area(((X(x0)+X(x1))/2,Y(y),(z0+z1)/2),(0,s,0),(1,0,0),(x1-x0)/S,z1-z0,1.,D,True)
area((X(727),Y(67),1.45),(0,-1,0),(1,0,0),2.7,2.5,1.9,D,True); area((X(670),Y(76),1.6),(1,0,0),(0,1,0),.4,2.,1.0,D,True)
area((X(605.5),Y(423),1.6),(1,0,0),(0,1,0),.85,1.2,.7,D,True); area((X(383),Y(354),1.65),(0,1,0),(1,0,0),.6,1.,.6,D,True); area((X(578),Y(354),1.65),(0,1,0),(1,0,0),.65,1.,.6,D,True); area((X(604),Y(381),1.9),(1,0,0),(0,1,0),.45,.55,.5,D,True)
RC=dict(master=(328,127,440,281),corridor=(440,240,661,281),bed2=(448,106,549,235),bed3=(553,106,657,235),bed4=(448,285,549,398),mbath=(328,285,440,357),bath2=(557,285,657,357),wc=(603,365,661,399),living=(661,144,785,373),balcony=(661,58,785,144),kitchen=(603,377,758,468),hs=(768,389,826,468))
PC=dict(living=(728,250),balcony=(742,134),corridor=(552,260),master=(422,235),bed2=(515,172),bed3=(590,200),bed4=(522,305),mbath=(402,325),bath2=(600,335),wc=(626,385),kitchen=(690,424),hs=(790,425))   # where each room's reflections are captured
GRID=(13,10.6); SPAN=15.; START=(740,260)
