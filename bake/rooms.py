# room modules: coordinates are D1 plan pixels; wrap in off(dx,dy) to place them elsewhere
from kit import *

@loosef
def sofa():
    with room('living'):
        # sofa
        sy0,sy1=152,231; 
        blob('sofa',(X(667),Y(sy1-3),.14),(X(701),Y(sy0+3),.31),.03,n=8)
        for k in(0,1): ya=sy0+4.5+k*(sy1-sy0-9)/2; yb=ya+(sy1-sy0-9)/2; blob('sofa',(X(673),Y(yb)+.004,.30),(X(702.5),Y(ya)-.004,.445),.05,n=12,puff=.018,wr=.002)
        blob('sofa',(X(666.5),Y(sy1-3),.2),(X(674),Y(sy0+3),.70),.05,n=10)
        for a in(sy0,sy1-5): blob('sofa',(X(667),Y(a+5),.14),(X(702),Y(a),.62),.05,n=9)
        for x in(670,699):
            for y in(sy0+4,sy1-4): cyl('blackm',X(x),Y(y),0,.14,.011,10)
        for y,m,w,rz in((163,'sofa',.5,97),(177,'burg',.44,80),(189,'cush_stripe',.5,97),(206,'sofa',.5,86),(219,'burg',.44,102),(170,'sofa',.48,88)):
            front={'burg':680.5,'cush_stripe':681,'sofa':677}[m]; cush(m,X(front),Y(y),.45+w*.47,w,w,.17,rz,-18 if 1 else 0,col=False)
@loosef
def bar_shelves():
    with room('living'):
        # bar shelves in panel + table
        for z in(1.42,1.80): B('marble2',667,305,674.5,336,z,z+.022,.003); B('led',667.5,305,668,336,z-.006,z-.001,0,col=False)
        area((X(670),Y(320),1.79),(0.2,0,-1),(0,1,0),.7,.04,.35); area((X(670),Y(320),2.36),(.2,0,-1),(0,1,0),.7,.04,.3)
        for y in(324,328.5,333): bottle(671,y,1.822)
        for y in(307,311,315.5): bottle(671,y+18 if 0 else y,1.442)
        for y in(321,324.5,328,331.5): lathe('glass',[(0,1.443),(.03,1.444),(.004,1.45),(.004,1.52),(.02,1.54),(.034,1.58),(.03,1.64)],18,(X(671),Y(y),0),col=False)
        r_=np.random.default_rng(5)
        for k in range(3):
            for i in range(9): a=i/9*6.28; tube('p_gold',spline([(X(671),Y(309+k*5),1.825),(X(671)+.02*np.cos(a),Y(309+k*5)+.03*np.sin(a),1.9),(X(671)+.05*np.cos(a),Y(309+k*5)+.07*np.sin(a),1.96+.05*r_.random())],4),.004,5,col=False)
@loosef
def bar_table():
    with room('living'):
        pts=[]; 
        for t in np.linspace(0,2*np.pi,48,endpoint=False): # teardrop bar top
            cx,cy=np.cos(t),np.sin(t); pts.append((X(690)+.50*cx*(1-.18*cy), Y(325)+.80*cy))
        pts=[(max(p[0],X(668.5)),p[1]) for p in pts]; slab('marble2',pts,.90,.935,.008)
        lathe('marble2',[(.075,0),(.075,.9)],28,(X(692),Y(325),0)); cyl('bronze',X(692),Y(325),0,.015,.17,32)
        lathe('p_grey',[(0,.937),(.1,.937),(.16,.955),(.165,.965),(.1,.947),(0,.946)],28,(X(690),Y(312),0),col=False)
        for i in range(9): a=i*2.4; lathe('p_brown',[(0,.948),(.022,.955),(.026,.968),(.018,.98),(0,.984)],10,(X(690)+.07*np.cos(a)*(i/9+.2),Y(312)+.07*np.sin(a)*(i/9+.2),0),col=False)
        lathe('p_navy',[(0,1.0),(.06,1.0),(.11,1.07),(.1,1.14),(.05,1.18),(.05,1.2)],24,(X(672),Y(348),-.065),col=False)
        stool(716,309,-78); stool(715,336,-100)
@loosef
def feature_wall():
    with room('living'):
        # feature wall: marble niches between curved plaster pilasters
        bays=[(147,184),(188,225),(229,266)]; xb=784.6; dp=9.5
        pil(xb,145,147); pil(xb,184,188); pil(xb,225,229); pil(xb,266,271)
        sh=[[.42,.95,1.45],[.38,.9,1.35],[.45,.98,1.62]]
        for b,(ya,yb) in enumerate(bays):
            niche(xb,ya,yb,sh[b])
        B('plaster',xb-dp,145,xb+.4,271,2.40,2.80,.003,skip='+z'); B('mirt',783.6,272,784.4,310,0.07,2.4,0,skip='+x-y+y-z+z'); B('bronze',783,271,785,272,0,2.4,.002); B('bronze',783,309.8,785,311,0,2.4,.002)
        xo=780.5
        # sculptures
        blobs('p_white',(X(xo),Y(206),.93),[(0,-.09,.08,.075,1.1),(0,.07,.09,.07,1.3),(0,-.02,.19,.065,1.5),(0,-.07,.27,.055,1.1),(0,.06,.24,.045,1.3)])
        for dy in(-.08,.07): 
            with xf(T(X(xo),Y(206)+dy,.41)): slab('p_cream',rrect(-.05,-.05,.05,.05,.012,3),0,.13,.006,col=False); slab('p_brown',rrect(-.052,-.052,.052,.052,.012,3),0,.05,.004,col=False)
        for i in range(16): a=np.pi*(i+.5)/16; tube('p_white',[(X(xo),Y(247)+.17*np.cos(a)*.9,1.68+.02),(X(xo)+.02,Y(247)+.17*np.cos(a),1.68+.2*np.sin(a))],.006,5,col=False)
        tube('p_black',[(X(xo),Y(247)+.18*np.cos(a),1.66+.17-.17*np.sin(a)) for a in np.linspace(0,np.pi,20)],.013,8,col=False)
        blobs('p_gold',(X(xo),Y(250),1.01),[(0,0,.06,.06,1)]); vase('p_navy',xo,240,1.01,1.1,0); vase('p_gold',xo,160,1.48,.9,1); vase('p_teal',xo,172,1.48,.9,0)
        for i in range(14): a=i*2.399; tube('p_gold',[(X(xo),Y(160),1.72),(X(xo)+.06*np.cos(a),Y(160)+.12*np.sin(a),1.92+.03*(i%3))],.006,5,col=False)
        leaves('p_gold',(X(xo),Y(168),1.04),60,.085,.06,31); 
        for k,rr in enumerate((.11,.08)): tube('p_gold',[(X(xo)+.01*k,Y(165)+rr*np.cos(a)+k*.07,.45+.13+rr*np.sin(a)*1.1) for a in np.linspace(0,6.28,28)],.006,6,col=False)
        lathe('p_black',[(0,.41),(.05,.41),(.13,.5),(.14,.56),(.135,.56),(.12,.5),(0,.43)],26,(X(xo),Y(217),0),col=False); 
        for i,(h,mm) in enumerate(((.2,'p_cream'),(.23,'p_teal'),(.18,'p_red'),(.22,'p_grey'))): B(mm,778,253+i*1.4,784,254.2+i*1.4,.48,.48+h,.002,col=False)
        vase('p_black',xo,237,.48,1.2,2); vase('p_white',xo,196,1.385,1.,1); blobs('p_navy',(X(xo),Y(214),1.38),[(0,0,.09,.09,1),(0,.05,.19,.05,1)])
        for i,m_ in enumerate(('p_cream','p_grey','p_brown')): B(m_,777.5,178-i*.4,783.5,187-9+6,.45+i*.03,.478+i*.03,.002,col=False)
@loosef
def bed2():
    with room('bed2'):
        uvr=lambda u,v:np.stack([u,v],-1)
        B('rug_bed2',470,112,547,207,0.001,.014,.004,fit='+z',skip='-z')
        ribbed('tan',448,110,208,.06,.98,9,2.8); B('winf',448,109.2,451.2,110,0,1.0,.002); B('winf',448,208,451.2,208.8,0,1.0,.002); B('winf',448,109.2,451.4,208.8,.98,1.0,.002)
        bedset(451.5,124,526,165); pillows([('pil',459,135,.69,.62,.42,.17,90,-24),('pil',460,154,.69,.62,.42,.17,92,-24),('p_brown',466,138,.69,.4,.4,.13,84,-26),('cush_spot',470,146,.70,.44,.44,.15,96,-28)])
        cyl('p_white',X(459),Y(117),.0,.04,.12,24); cyl('p_white',X(459),Y(117),.04,.48,.055,24); cyl('p_cream',X(459),Y(117),.48,.515,.17,30); table_lamp(459,117,.515)
        slab('white',rrect(X(451),Y(204),X(487),Y(176),.32,9),.72,.745,.006); 
        for x,y in((480,181),(480,199)): tube('blackm',[(X(x),Y(y),0),(X(x),Y(y),.72)],.011)
        books(461,197,.745,[('p_black',.035),('p_red',.02)],.22,.16,90); vase('p_white',463,184,.745,.9,0); blobs('p_white',(X(463),Y(184),.745),[(0,0,.09,.075,1)])
        cyl('boucle',X(496),Y(190),.40,.47,.2,28,b=.02); 
        for i in range(4): a=i*np.pi/2+.78; tube('p_wood',[(X(496)+.14*np.cos(a),Y(190)+.14*np.sin(a),.41),(X(496)+.19*np.cos(a),Y(190)+.19*np.sin(a),0)],.012,8)
        tube('boucle',spline([(X(490),Y(199),.62),(X(498),Y(200.5),.66),(X(504.5),Y(190),.67),(X(498),Y(179.5),.66),(X(490),Y(181),.62)],6),.045,10); 
        for y in(181,199): tube('p_wood',[(X(499),Y(y),.42),(X(500),Y(y),.63)],.01,7)
        # pill mirror, shelf, sign
        ar=lambda y0,y1,z0,z1,rr:[(Y(y1)+rr-rr*np.sin(a),(z0+z1)/2-rr*np.cos(a)) for a in np.linspace(np.pi,0,14)][::1]+[(Y(y0),z0),(Y(y0),z1)]
        flat('mirt',ar(137,195,1.28,1.86,.29),X(448.8)); tube('blackm',[(X(448.8),a,b) for a,b in ar(137,195,1.28,1.86,.29)],.008,6,closed=True,col=False)
        B('paleoak',448.2,116,455,176,1.215,1.245,.003); tube('blackm',[(X(454.6),Y(117),1.245),(X(454.6),Y(117),1.31),(X(454.6),Y(150),1.31),(X(454.6),Y(150),1.245)],.004,5,col=False)
        frame('p_cream','art1',451.6,139,1.247,.16,.2,90,10); frame('p_grey','art2',451.6,131,1.247,.17,.24,90,10); tube('p_white',[(X(452),Y(122.5)+.055*np.cos(a),1.25+.16*np.sin(a)) for a in np.linspace(0,np.pi,16)],.017,8,col=False)
        lathe('p_orange',[(0,1.246),(.035,1.246),(.02,1.32),(0,1.36)],16,(X(452),Y(168),0),col=False); tube('brass',[(X(452),Y(164)+.07*np.cos(a),1.40+.06*np.sin(a)) for a in np.linspace(0,6.28,22)],.004,5,col=False)
        pass
        area((X(451.5),Y(120),1.6),(1,0,0),(0,1,0),.5,.2,.12)
        # east shelves/mirror + LED display cabinet
        cm=lambda yc,zc,r_:[(Y(yc)+r_*np.cos(a),zc+r_*np.sin(a)) for a in np.linspace(0,2*np.pi,40,endpoint=False)]
        flat('mirror',cm(146,1.55,.46),X(548.3),-1); tube('blackm',[(X(548.3),a,b) for a,b in cm(146,1.55,.46)],.009,6,closed=True,col=False)
        for z,a,b in((1.02,114,172),(1.34,118,166)):
            slab('paleoak',rrect(X(541),Y(b),X(549),Y(a),.06,5),z,z+.028,.004); tube('blackm',[(X(541.6),Y(a+2),z+.03),(X(541.6),Y(a+2),z+.1),(X(541.6),Y(b-2),z+.1),(X(541.6),Y(b-2),z+.03)],.004,5,col=False)
        frame('p_black','art2',546,124,1.37,.22,.3,-90,8); frame('p_black','art1',545,131,1.37,.2,.24,-90,8); books(545,124,1.048,[('p_teal',.03),('p_cream',.03),('p_orange',.025)],.2,.14,90); lathe('p_cream',[(0,1.048),(.035,1.048),(.04,1.12),(.036,1.12)],18,(X(545),Y(116.5),0),col=False)
        cx0,cx1,ya,yb=537.5,549,186,231
        B('winf',cx0,ya,cx1,yb,0,.06,.002); B('winf',cx0,ya,cx1,yb,2.38,2.44,.002); B('dark',548.2,ya,549,yb,.06,2.38,0)
        for x in(cx0+.5,):
            for y in(ya+.5,(ya+yb)/2,yb-.5): B('winf',x-.5,y-.6,x+.5,y+.6,.06,2.38,.002)
        B('glass',cx0+.2,ya+.3,cx0+.3,yb-.3,.06,2.38,0,skip='+x-y+y-z+z'); B('glass',cx0+.5,ya+.1,cx1,ya+.2,.06,2.38,0,skip='+y-x+x-z+z')
        for z in(.42,.80,1.18,1.56,1.94): B('p_grey',cx0+1,ya+.6,cx1-.6,yb-.6,z,z+.012,0,col=False); B('ledw',cx1-1.2,ya+.8,cx1-.8,yb-.8,z-.008,z-.001,0,col=False); B('ledw',cx0+1.1,ya+.8,cx0+1.4,yb-.8,z-.006,z-.001,0,col=False)
        for y in(ya+1,(ya+yb)/2,yb-1): B('ledw',cx1-1.2,y-.25,cx1-.8,y+.25,.08,2.36,0,col=False)
        for zz in(.6,1.2,1.8): area((X(cx0-.5),Y((ya+yb)/2),zz),(-1,0,0),(0,1,0),1.0,.5,.25,(1,.92,.8))
        ball(543,197,1.192); ball(543,219,1.192,.115,'p_red'); shoe(543,199,.812,'p_white','p_orange'); shoe(543,221,.812,'p_cream','p_black'); shoe(543,199,1.572,'p_white','p_yel'); shoe(543,221,.432,'p_white','p_teal'); shoe(543,199,.432,'p_grey','p_red'); shoe(543,221,1.572,'p_black','p_white')
        ward(448,211,500,235); spot(466,140,2.7,.85); spot(466,185,2.7,.85); spot(520,150,2.7,.8); spot(520,210,2.7,.8)
    ac('bed2',509,226.5,544,235,2.3,'-y')
@loosef
def bed3():
    with room('bed3'):
        B('rug_bed3',563,112,655,206,.001,.014,.004,fit='+z',skip='-z')
        blob('redlea',(X(653.2),Y(207),.02),(X(657),Y(109),1.0),.015,n=5,skip='+x'); B('redlac',655.4,109,657,207,1.0,1.03,.002); B('led',655.6,110,656,206,1.031,1.036,0,col=False); area((X(655),Y(158),1.05),(-.35,0,1),(0,1,0),2.2,.03,.7)
        for a,b,c_,d in((109,110.2,1.0,2.45),(205.8,207,1.0,2.45)): B('redlac',655.2,a,657,b,c_,d,.002)
        B('redlac',655.2,109,657,207,2.43,2.46,.002)
        # relief tiles
        n1,n2=12,6; y0_,y1_=116,200; s_=(y1_-y0_)/S/n1
        for i in range(n1):
            for j in range(n2):
                yy=Y(y1_)+i*s_; zz=1.28+j*s_; box('relief',X(655.6),yy+.002,zz+.002,X(656.9),yy+s_-.002,zz+s_-.002,.003,skip='+x',k=1,col=False)
                k=(i+j*(i%3))%4; m_=8; P=np.zeros((m_+1,m_+1,3)); u=np.linspace(0,1,m_+1)
                U,V=np.meshgrid(u,u,indexing='ij'); R_={0:(U,V),1:(V,1-U),2:(1-U,1-V),3:(1-V,U)}[k]; d=np.clip(1-(R_[0]**2*1.05+(R_[1]-.5)**2*4.2),0,1)**.5*.028
                P[...,0]=X(655.5)-d; P[...,1]=yy+.006+U*(s_-.012); P[...,2]=zz+.006+V*(s_-.012); patch(P,'relief',flip=True,col=False)
        bedset(580,121,653,186,head=-1); pillows([('pil',645,137,.70,.62,.42,.17,-90,-24),('pil',645,169,.70,.62,.42,.17,-92,-24),('pil',640,139,.69,.6,.42,.16,-86,-28),('pil',640,168,.69,.6,.42,.16,-92,-28),('cush_knit',632,146,.69,.42,.42,.15,-84,-30),('cush_knit',633,165,.69,.42,.42,.15,-98,-30)])
        # red ledge west + window
        B('redlac',557,106.5,567,200,.74,.785,.003); B('redlac',557,106.5,596,115,.74,.785,.003); B('mirt',557.2,158.2,557.6,200,.79,2.4,0,skip='-x-y+y-z+z',col=False) if 0 else None
        B('mirt',553.2,158.5,553.5,209,.79,2.45,0,skip='-x-y+y-z+z',col=False); B('winf',553,157.4,558,158.6,.785,2.45,.002); B('redlac',553.2,158.5,557,200,.74,.785,.003)
        frame('p_black','art2',558.0,140,1.35,.34,.44,90,0,.02,.035)
        for x in(594,628): tube('blackm',[(X(x),Y(111.5),0.0),(X(x),Y(111.5),2.5)],.007)
        B('paleoak',590,107.5,654,115,.90,.925,.003); B('redlac',622,107.5,654,114.5,1.12,1.135,.002); B('redlac',622,107.5,654,114.5,1.36,1.375,.002)
        for x,c_ in((632,'p_red'),(636.5,'p_yel'),(641,'p_teal'),(646,'p_orange')): blobs(c_,(X(x),Y(111),1.375),[(0,0,.04,.045,.9),(0,0,.1,.032,1)])
        books(631,111,1.135,[('p_cream',.03),('p_grey',.025)],.2,.14); blobs('p_red',(X(645),Y(111),1.135),[(0,0,.05,.045,1),(.05,0,.05,.03,1)]); 
        for x in(607,611): lathe('steel',[(0,.926),(.02,.926),(.022,.98),(0,.99)],14,(X(x),Y(111),0),col=False)
        books(585,111,.785,[('p_cream',.028),('p_yel',.02),('p_grey',.022)],.21,.15); lathe('p_yel',[(0,.855),(.045,.86),(.05,.9),(.02,.95),(0,.96)],20,(X(585),Y(111),0),col=False)
        lathe('p_red',[(0,.785),(.04,.785),(.012,.8),(.012,.92),(.05,.93),(.035,1.02),(0,1.025)],20,(X(572),Y(111),0),col=False)
        for k,(y,c1) in enumerate(((176,'p_yel'),(184,'p_red'))): tube(c1,[(X(560),Y(y)+.06*np.cos(a),.80+.1*np.sin(a)) for a in np.linspace(0,np.pi,14)],.02,8,col=False); tube('p_orange',[(X(560),Y(y)+.028*np.cos(a),.80+.055*np.sin(a)) for a in np.linspace(0,np.pi,14)],.014,8,col=False)
        cyl('rust',X(643),Y(198),.0,.44,.17,28,b=.03)
        ward(605,210.5,657,235); B('ward',604.4,210.3,605.1,235,0,2.45,.001); B('winf',604.4,210,605.1,210.3,0,2.45,.001); spot(580,140,2.7,.8); spot(580,205,2.7,.8); spot(640,140,2.7,.85); spot(640,180,2.7,.85)
    ac('bed3',562,226.5,597,235,2.3,'-y')
@fixed
def mbath(ya=285.2,yb=331):   # ya, yb: where the shower screen starts and ends
    with room('mbath'):
        vanity(404.5,335,439.8,357,'S','mbath'); B('mirror',405,346.6,439.8,346.9,1.15,2.1,0,skip='-y-x+x-z+z',col=False); B('cabup',405,347,440,357,1.15,2.1,.002); B('ledw',406,351,439,352,1.142,1.149,0,col=False); area((X(422),Y(351),1.14),(0,.1,-1),(1,0,0),.8,.04,.8,(1,.85,.68))
        B('stone',368.2,349,404.5,357,0,1.02,.002); B('quartz_top',368.2,348.6,404.5,357,1.02,1.04,.003); toilet(386,349,0,tow=True)
        for a,b in((379,0),): pass
        B('glass',366.2,ya,366.5,yb,0.02,2.1,0,skip='-x-y+y-z+z'); tube('chrome',[(X(365.8),Y(318),.95),(X(365.8),Y(318),1.25)],.009); B('chrome',366,ya-.2,366.7,ya+.8,0,2.1,.001); B('floor_tile',365.8,ya+.8,367,yb,0,.03,.002)
        shower(345,285.2,0 if 0 else 180) if 0 else shower(346,335,0); B('fluff',398,296,432,322,.001,.03,.012,skip='-z'); soap(436,353,.835); soap(432.5,354,.835,.8); lathe('p_yel',[(0,.836),(.03,.836),(.04,.85),(0,.86)],14,(X(408),Y(352),0),col=False); 
        with xf(T(X(369),Y(343),.72)@Ry(90)): cyl('p_white',0,0,0,.1,.05,20,col=False)
        for x,y in((345,308),(395,312),(424,322),(424,296)): spot(x,y,HC,1.15)
@fixed
def bath2(dx=0,yb=357,yt=338.5,ya=321.2):   # dx: shower screen and rail moved along; ya: the wall at the shower's far end; yb: the window wall; yt: centre of the WC
    with room('bath2'):
        vanity(557.2,287,576.5,321,'W','bath2'); B('mirror',565.5,287,565.8,343,1.3,2.15,0,skip='-x-y+y-z+z',col=False); B('cabup',557.2,287,565.4,343,1.3,2.15,.002); B('cabup',557.2,321,565.4,343,1.04,1.07,.002); B('ledw',561,288,562,342,1.292,1.299,0,col=False); area((X(561.5),Y(315),1.29),(.1,0,-1),(0,1,0),1.2,.04,.9,(1,.85,.68))
        B('stone',557.2,321.2,565.4,yb,0,1.02,.002); B('quartz_top',557.2,321.2,566,yb,1.02,1.04,.003); toilet(565.4,yt,-90)
        soap(561.5,326,1.07); soap(561.5,330,1.07); cyl('p_red',X(561.5),Y(337),1.07,1.13,.03,18); cyl('p_red',X(561.5),Y(340.5),1.07,1.13,.03,18); soap(560.5,316,.835); soap(562.5,313,.835,.8); B('p_teal',562,316,565,319,.835,.9,.003,col=False)
        B('glass',620.8+dx,ya+.1,621.1+dx,yb,.02,2.1,0,skip='+x-y+y-z+z'); B('floor_tile',620.2+dx,ya-.2,621.8+dx,yb,0,.03,.002); B('chrome',620.5+dx,yb-.8,621.5+dx,yb,0,2.1,.001); shower(641+dx,ya,180); B('fluff',580,300,606,322,.001,.03,.012,skip='-z')
        for x,y in((600,300),(590,340),(640,340)): spot(x,y,HC,1.35)
@loosef
def hs():
    with room('hs'):
        B('walnut',793,449,826,468,0,.62,.003); B('walnut',808,392,826,449,0,.62,.003) if 0 else None
        rs(770,826,1.0); rs(770,826,1.75); rs(792,826,1.3); rs(792,826,1.52); rs(770,826,2.1)
        for x in(781,805): cyl('brass',X(x),Y(459),.62 if x>793 else 0,2.6,.01,10)
        for x in(784,789): bottle(x,459,1.035,s=1.0,cap='p_white')
        B('wicker',795,454,810,465,.62,.82,.014); blob('towel',(X(797),Y(462),.8),(X(808),Y(453),.86),.025,n=5); 
        for i in range(4): blob('towel',(X(812),Y(465),.625+i*.05),(X(824),Y(453),.67+i*.05),.02,n=4)
        for x in(811,820): lathe('glass',[(0,1.036),(.06,1.036),(.065,1.05),(.065,1.17),(.05,1.2),(.052,1.21),(.02,1.22),(.015,1.25),(0,1.25)],22,(X(x),Y(459),0)); blobs('p_teal' if x<815 else 'p_red',(X(x),Y(459),1.04),[(.02,.02,.03,.025,1),(-.02,.01,.03,.025,1),(0,-.03,.035,.025,1),(.01,0,.07,.025,1)])
        B('wicker',800,454,820,465,1.555,1.67,.012)
        lathe('p_black',[(0,0),(.12,0),(.125,.04),(.125,.8),(.13,.85),(.11,.85),(0,.8)],24,(X(815),Y(440),0)); 
        for i in range(4): a=i*1.7; p=np.array([X(815)+.05*np.cos(a),Y(440)+.05*np.sin(a),.8]); tube('steel',[p,p+[.02*np.cos(a),.02*np.sin(a),.28]],.006,6); blobs('p_black' if i%2 else 'steel',tuple(p+[.03*np.cos(a),.02,.28]),[(0,0,.02,.04,.7)])
        box('p_grey',X(806),Y(428),.03,X(822),Y(414),.62,.04,k=3); spot(786,428,2.6,6,col=(1,.86,.7))
@fixed
def wc():
    with room('wc'):
        toilet(661,382,90); B('tile_beige',657.5,367,661,397,0,1.15,.003) if 0 else None
        box('ceramic',X(605),Y(365.2),.78,X(619),Y(373.5),.90,.02,k=3); tube('chrome',spline([(X(612),Y(366.5),.9),(X(612),Y(366.5),.98),(X(612),Y(370),.99)],5),.011,8); B('mirror',604.5,365.1,620,365.4,1.2,1.9,0,skip='+y-x+x-z+z',col=False)
        tube('steel',spline([(X(640.5),Y(367.5),1.0),(X(641),Y(369),.72),(X(643.5),Y(369),1.1),(X(642),Y(368.6),1.68)],10),.007,7,col=False); tube('chrome',[(X(642),Y(365.8),1.2),(X(642),Y(365.8),1.8)],.009,8,col=False)
        with xf(T(X(642),Y(368.5),1.72)@Rx(60)): cyl('chrome',0,0,0,.03,.05,18,col=False)
        spot(630,382,HC,1.5)
@fixed
def wc_window():
    with room('wc'):
        for y in(371,391): B('winf',600.2,y-.8,603.4,y+.8,1.58,2.22,.003)
        for z in(1.6,2.2): B('winf',600.2,371,603.4,391,z-.02,z+.02,.003)
        B('frost',600.8,371,601.2,391,1.6,2.2,0,skip='-x-z+z-y+y',col=False)
@fixed
def yard_window():
    with room('kitchen'):
        for y in(406,423,441): B('white',599.5,y-.8,602.6,y+.8,.95,2.2,.003)
        for z in(.95,2.2): B('white',599.5,406,602.6,441,z-.02,z+.02,.003)
        B('blind',603.6,404.5,604.0,442.5,.95,2.28,0,col=False); B('white',603.3,404,605.4,443,2.28,2.36,.005,col=False); B('white',603.4,404.5,604.3,442.5,.93,.95,.003,col=False)
@loosef
def balcony_set():
    with room('balcony'):
        # planter + bench
        B('paint',669,72,684.6,116.8,0,.98,.004); B('soil',670.5,74,683.5,115.5,.95,.985,0)
        for i,(x,y,rr,n,sd) in enumerate(((676,80,.17,170,1),(677,90,.19,200,2),(676,100,.18,190,3),(677,110,.18,170,4))): leaves('leafd',(X(x),Y(y),1.1),n,rr,.075,sd,.75)
        for k,(px,py,hh) in enumerate(((677,92,1.15),)):
            base=np.array([X(px),Y(py),.95]); r=np.random.default_rng(3); tube('p_wood',spline([base,base+[.03,.02,.45],base+[-.02,.05,hh]]),.014)
            for j in range(22):
                t=r.uniform(.3,1); s0=base+np.array([0,.02,hh*t]); d=nrm(r.normal(size=3)+[0,0,.7]); e=s0+d*np.array([.8,1,1])*r.uniform(.22,.5)*(1.25-t*.6); tube('p_wood',[s0,(s0+e)/2+[0,0,.03],e],.004,5)
                for q in range(13): w=s0+(e-s0)*r.uniform(.35,1.05); leaves('leaf',tuple(w),2,.03,.085,int(r.integers(1e6)))
        for i in range(6): # channel back
            blob('boucle',(X(685.2),Y(138.5),.42+i*.095),(X(689.6),Y(69),.42+(i+1)*.095),.04,n=7)
        blob('boucle',(X(689),Y(138.5),.30),(X(705.5),Y(69),.46),.045,n=12,puff=.012)
        B('taupewood_' if 0 else 'frameH',687,71,703,137,.06,.30,.004); B('dark',689,73,700,135,0,.06,.002)
        # dining table
        slab('marble2',rrect(X(708),Y(130),X(740),Y(76),.24,9),.715,.745,.008); slab('umber',rrect(X(714),Y(122),X(734),Y(84),.2,8),.695,.715,.003)
        for yy in(91,115): slab('umber',rrect(X(716),Y(yy+5),X(732),Y(yy-5),.115,8),0,.70,.004)
        blob('rust',(X(747),Y(128),.2),(X(762),Y(76),.45),.035,n=10,puff=.01); B('dark',749,78,760,126,0,.2,.004)
        for x,y in((716,88),(716,104),(732,96),(732,113),(722,121)):
            lathe('p_pot',[(0,.747),(.1,.747),(.135,.757),(.137,.761),(.1,.753),(0,.752)],28,(X(x),Y(y),0),col=False); lathe('p_navy',[(0,.758),(.06,.758),(.098,.768),(.1,.771),(.06,.763),(0,.762)],28,(X(x),Y(y),0),col=False)
        lathe('p_pot',[(0,.746),(.05,.746),(.1,.80),(.105,.85),(.075,.905),(.06,.91),(.055,.9)],28,(X(723),Y(82),0),col=False); leaves('leafo',(X(723),Y(82),1.02),120,.15,.07,21,.8); leaves('p_yel',(X(723),Y(82),1.03),26,.15,.045,22,.8)
        for a in range(5): tube('steel',[(X(720)+a*.018,Y(101),.750),(X(722)+a*.018,Y(106),.752)],.003,5,col=False)
@loosef
def balcony_shelves():
    with room('balcony'):
        # hanging shelves east
        for y in(74,90,108,126): tube('blackm',[(X(780),Y(y),0),(X(780),Y(y),2.8)],.008)
        for y0,y1,z in((74,98,1.62),(88,112,1.4),(70,90,1.18),(100,130,1.12),(84,108,.92),(108,130,.80)): B('blackm',775.5,y0,784.5,y1,z,z+.012,.002)
        pass
        vase('p_black',780,82,1.632,1.2,1); vase('p_green',780,93,1.412,1.,0); vase('p_green',780,101,1.412,.9,0); vase('p_lime',780,107,1.132,1.1,0); vase('p_lime',780,117,1.132,1.,0); vase('p_amber',780,77,1.192,1.3,0); vase('p_smoke',780,96,.932,1.2,2); vase('p_green',780,118,.812,1.2,2); vase('p_amber',780,88,.932,.8,0)
@loosef
def bed4(dy=0):
    with room('bed4'):
        B('rug_bed4',470,313,547,391+dy,.001,.014,.004,fit='+z',skip='-z'); blob('taupefab',(X(448),Y(384+dy),.1),(X(451.4),Y(319),1.0),.02,n=6,skip='-x'); B('led',448.3,320,448.8,383+dy,1.002,1.007,0,col=False); area((X(449.2),Y(351),1.02),(.3,0,1),(0,1,0),1.45,.03,.7)
        with off(0,.8*dy):
            bedset(451.5,321,525,382,); pillows([('pil',458.5,336,.70,.62,.42,.17,90,-24),('pil',458.5,367,.70,.62,.42,.17,92,-24),('taupefab',465,341,.69,.46,.46,.14,86,-27),('boucle',465,362,.69,.46,.46,.14,94,-27),('cush_leaf',471,351,.70,.46,.46,.15,92,-30)])
        B('mirt',448.2,310,448.5,318,.5,2.45,0,skip='-x-y+y-z+z',col=False); 
        for y in(310.5,317.6): cyl('bronze',X(450),Y(y),0,2.45,.008,8); cyl('bronze',X(459),Y(y),0,2.45,.008,8) if y>315 else None
        for z in(.52,.95): B('paleoak',448.6,309.8,460,318,z,z+.025,.004)
        books(454,314,.545,[('p_red',.03),('p_navy',.025),('p_black',.03)],.2,.14); cyl('p_white',X(453),Y(313),.975,1.07,.033,18); cyl('p_black',X(456.5),Y(315),.975,1.05,.028,18)
        ward(448,285,500,309,face=1)
        with off(0,.6*dy):
            # east: pill mirror with shelves + console
            flat('mirror',rrect(Y(375),.95,Y(352),2.2,.2,7),X(548.3),-1); tube('bronze',[(X(548.2),a,b) for a,b in rrect(Y(375),.95,Y(352),2.2,.2,7)],.014,8,closed=True,col=False)
            slab('paleoak',rrect(X(540),Y(380),X(549),Y(318),.1,6),.72,.75,.004); 
            for z,a,b in((1.28,350,378),(1.72,350,378)): B('bronze',542,a,549,b,z,z+.014,.003)
            for y,m_ in((356,'p_brown'),(360,'p_amber'),(364,'p_brown'),(368,'p_amber')): cyl(m_,X(545.5),Y(y),1.734,1.734+.08,.028,18); 
            for y in(357,363): lathe('p_smoke',[(0,1.295),(.035,1.295),(.04,1.45),(.037,1.45)],20,(X(545.5),Y(y),0),col=False)
            frame('p_white','art2',546,371,1.296,.15,.22,-90,8); frame('p_black','art1',545.5,332,.752,.36,.46,-90,7,.02,.03); books(543,344,.75,[('p_grey',.03),('p_teal',.025)],.2,.14,90); 
            cyl('taupefab',X(528),Y(322),0,.44,.17,28,b=.03) if 0 else None
        spot(466,350,2.7,.9); spot(466,325,2.7,.7); spot(522,345,2.7,.8); spot(526,300,2.7,.7)
    ac('bed4',509,285,544,293.5,2.3,'+y')
@loosef
def master(d=0):
    with room('master'):
        fluted('master',328,133-d,254,[26,26,18,18],2.45,None,2.6,1,1.0)
        for a,b,z0,z1,n in((133-d,254,.30,.66,9),(133-d,254,.66,1.02,13)):
            for i in range(n): ya=a+(b-a)*i/n; blob('brzlea',(X(328),Y(ya+(b-a)/n),z0),(X(331.2),Y(ya),z1),.022,n=4,skip='-x')
        B('led',329.5,134-d,330.2,253,1.022,1.028,0,col=False); area((X(331),Y(193),1.05),(.2,0,1),(0,1,0),2.7,.03,.9); B('led',328.6,134-d,329.2,253,2.452,2.458,0,col=False); area((X(329.5),Y(193),2.47),(.2,0,1),(0,1,0),2.7,.03,.5)
        bedset(332,146,408,217); pillows([('pil',340,164,.71,.68,.44,.18,90,-24),('pil',340,198,.71,.68,.44,.18,90,-24),('pil',346,165,.70,.64,.42,.17,92,-28),('pil',346,197,.70,.64,.42,.17,88,-28),('teal',354,170,.70,.5,.46,.16,86,-30),('teal',354,193,.70,.5,.46,.16,94,-30),('pil',361,181,.64,.5,.3,.14,90,-34)])
        cyl('bronze',X(338),Y(138.5),0,.02,.13,26); cyl('bronze',X(338),Y(138.5),.02,.5,.02,14); cyl('glassd',X(338),Y(138.5),.5,.515,.17,32); table_lamp(338,138.5,.515,1)
        B('marble2',331,222,346,252,.74,.765,.004); B('umber',332,223,345,251,.60,.74,.003)
        for x in(332.6,344.4):
            for y in(223.6,250.4): tube('bronze',[(X(x),Y(y),0),(X(x),Y(y),.6)],.01)
        with xf(T(X(336),Y(245),.765)@Rz(75)): 
            slab('chrome',rrect(-.09,-.05,.09,.05,.02,3),0,.012,.002,col=False); tube('chrome',[(0,0,.01),(0,0,.06)],.006)
        q=rrect(Y(251),.84,Y(239),1.16,.05,5); flat('mirror',q,X(334.5)); tube('chrome',[(X(334.5),a,b) for a,b in q],.009,8,closed=True,col=False)
        books(339,231,.765,[('p_gold',.05)],.16,.11,90); table_lamp(336,226,.765,1); cyl('boucle',X(357),Y(237),.0,.44,.2,30,b=.04)
        # east shelf wall : curved plaster returns + mirror niche
        ya,yb=152,206
        for a,b in((133.5-d,ya),(yb,239.5)):
            P=[]; N=[]; xw=X(440); y_a,y_b=Y(a),Y(b); t_=np.linspace(0,1,15); bul=.16
            for u in t_: s_=np.sin(u*np.pi)**.6 if 0 else (1-(2*u-1)**4); dx=-.02-bul*s_; P.append([(xw+dx,y_a+(y_b-y_a)*u,z) for z in(0,2.45)])
            patch(np.array(P),'plaster'); P=np.array(P)
            if (np.cross(P[8,0]-P[7,0],P[7,1]-P[7,0])[0])>0: geo.PATCH.pop(); patch(P[::-1],'plaster')
            LEDG=0
        B('mirror',439.2,ya,439.5,yb,.7,2.45,0,skip='+x-y+y-z+z',col=False); B('plaster',433,133.5-d,440,239.5,2.45,2.7,.002,skip='+z'); B('plaster',434.5,ya,440,yb,0,.7,.003)
        for z in(.7,1.02,1.36,1.72): B('bronze',431.8,ya-3,440,yb+3,z,z+.026,.003); B('led',438.5,ya+1,438.9,yb-1,z-.004,z-.0005,0,col=False); area((X(437.5),Y((ya+yb)/2),z-.01),(-.2,0,-1),(0,1,0),1.1,.03,.45)
        table_lamp(436,201,1.386+.0,1); frame('steel','art1',436.5,186,1.386,.16,.22,-90,8); frame('steel','art2',436.5,176,1.386,.18,.25,-90,8)
        frame('p_white','art2',436,169,1.046,.2,.25,-90,5); frame('p_teal','art1',436,159,1.046,.19,.24,-90,5); box('p_black',X(434),Y(181),1.046,X(438),Y(176),1.12,.004,col=False); books(436,192,1.046,[('p_cream',.03),('p_navy',.03)],.2,.13,90)
        frame('p_black','art2',436,170,.726,.2,.2,-90,10); vase('p_smoke',436,190,.726,1.1,2); vase('p_gold',436,160,1.746,.9,1); books(436,180,1.746,[('p_grey',.03),('p_teal',.025)],.2,.13,90)
        ward(328,257,392,281); ac('master',399,272,436,281,2.3,'-y')
        for x,y in((346,150),(346,215),(398,150),(398,215),(418,260)): spot(x,y,2.7,.9)
@loosef
def corridor():
    with room('corridor'):
        for x in(470,527,580,636): spot(x,260,HC,1.5)
        B('frame',624,280.2,658,281.2,.02,2.2,.002,col=False); B('p_white',549.5,280.4,553,281,1.32,1.42,.003,col=False); B('p_blue',550.2,280.2,552.3,280.5,1.35,1.4,.001,col=False); B('p_white',603,239.8,606,240.5,1.15,1.24,.003,col=False)
@fixed
def entrance(yc=343,hi=True):
    with room('living'): # entrance door leaf + handle
        main_door('living',841,yc,-1,'frame','lever',hi=hi)
        with room('living'): B('p_grey',786,372.2,791,373,1.2,1.32,.003,col=False)
