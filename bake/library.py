# Shared design library for the Aurelle units.
# Pieces here are parametric and placed with plan coordinates like the rest of the kit.
# Dry kitchen set: ideas taken from the Rivelle Tampines E1 showflat (white quartz peninsula with a thick
# waterfall top, frameless glass screen over the sink, glass partition with a sliding door to the wet kitchen,
# pale greige tall units with a lit open niche, LED cove at the bulkhead).
from kit import *

mat('quartzW','stone',col='#f6f4f1',rough=.28,tile=1.4); mat('greigeL',col='#d3cabf',rough=.32); mat('greigeD',col='#bdb2a6',rough=.35)
mat('glassS',col='#e9efee',rough=.04,lm=False,glass=1); mat('frameK',col='#2b2826',rough=.35,metal=.6,lm=False)

@fixed
def cove(x0,y0,x1,y1,z,face='+y',w=1.2,col=(1,.80,.58)):
    """LED cove along a bulkhead edge: a thin lit strip and a soft upward-and-out area light"""
    if face in('+y','-y'):
        y=y0 if face=='-y' else y1; B('led',x0,y-.5,x1,y+.5,z-.006,z,0,col=False)
        area(((X(x0)+X(x1))/2,Y(y),z+.02),(0,(.6 if face=='-y' else -.6),1),(1,0,0),(x1-x0)/S,.05,w,col)
    else:
        x=x0 if face=='-x' else x1; B('led',x-.5,y0,x+.5,y1,z-.006,z,0,col=False)
        area((X(x),(Y(y0)+Y(y1))/2,z+.02),((-.6 if face=='-x' else .6),0,1),(0,1,0),(y0-y1)/-S,.05,w,col)

@fixed
def peninsula(x0,y0,x1,y1,sink=None,front='-y',top=.05,h=.90,base='greigeL',waterfall='+x'):
    """Counter in white quartz with a thick top. front: the side seen from the living area (a plain panel);
    the working side gets drawer fronts. sink=(a,b) along x for an undermount sink. waterfall: end that drops to the floor."""
    t=top; B('dark',x0+.6,y0+.6,x1-.6,y1-.6,0,.08,.002)
    B(base,x0+.3,y0+.3,x1-(3 if waterfall=='+x' else .3),y1-.3,.08,h-t,.002)
    yw=y1 if front=='-y' else y0   # working side face
    for i in range(int((x1-x0)//22)+1):
        a=x0+1+i*22
        if a<x1-4: B('dark',a-.1,yw-.2,a+.1,yw+.2,.1,h-t-.02,0,col=False)
    for z in(.36,.62): B('dark',x0+.6,yw-.2,x1-3.5,yw+.2,z-.004,z+.004,0,col=False)
    if sink:
        a,b=sink; m=(y0+y1)/2; d=(y1-y0)*.34
        for p,q,r,s in((x0,y0,x1,m-d),(x0,m+d,x1,y1),(x0,m-d,a,m+d),(b,m-d,x1,m+d)): B('quartzW',p,q,r,s,h-t,h,.003)
        for p,q,r,s in((a,m-d,a+.5,m+d),(b-.5,m-d,b,m+d),(a,m-d,b,m-d+.5),(a,m+d-.5,b,m+d)): B('steel',p,q,r,s,h-.2,h-.005,0)
        B('steel',a,m-d,b,m+d,h-.205,h-.2,0)
        fx=b+3; fy=y0+3 if front=='-y' else y1-3; tube('chrome',spline([(X(fx),Y(fy),h),(X(fx),Y(fy),h+.32),(X(fx),Y(fy)+(-.06 if front=='-y' else .06),h+.38),(X(fx),Y(m),h+.33),(X(fx),Y(m),h+.25)],8),.011,10); cyl('chrome',X(fx),Y(fy),h,h+.05,.022,16)
    else: B('quartzW',x0,y0,x1,y1,h-t,h,.003)
    if waterfall=='+x': B('quartzW',x1-3,y0,x1,y1,0,h-.002,.003)
    elif waterfall=='-x': B('quartzW',x0,y0,x0+3,y1,0,h-.002,.003)
    B('ledw',x0+1,(y0 if front=='-y' else y1)-.6,x1-4,(y0 if front=='-y' else y1)+.6,.08,.086,0,col=False)  # toe-kick glow

@fixed
def screen(x0,x1,y,z0,z1,m='glassS'):
    """frameless glass panel standing on a counter, with a slim dark cap"""
    B(m,x0,y-.2,x1,y+.2,z0,z1,0,skip='-z',col=False); B('frameK',x0,y-.35,x1,y+.35,z1-.012,z1,.001,col=False)

@fixed
def partition(x0,x1,y,door,z1=2.4,dark='frameK'):
    """glass partition across a room at plan y, with an open sliding door at door=(a,b) shown parked beside the gap"""
    a,b=door; w=b-a
    for p,q in((x0,a),(b,x1)):
        if q-p>.5: B('glassS',p,y-.25,q,y+.25,.03,z1-.03,0,col=False)
    for x in (x0,a,b,x1): B(dark,x-.4,y-.7,x+.4,y+.7,0,z1,.001,col=False)
    B(dark,x0,y-.7,x1,y+.7,z1-.04,z1,.001,col=False); B(dark,x0,y-.7,x1,y+.7,0,.03,.001,col=False)
    # sliding leaf parked over the fixed panel on the far side
    s=b+.6 if b+w<=x1 else a-w-.6; B('glassS',s,y+.9,s+w,y+1.3,.04,z1-.06,0,col=False); B(dark,s,y+.8,s+w,y+1.4,z1-.08,z1-.05,.001,col=False)
    for x in(s,s+w): B(dark,x-.35,y+.8,x+.35,y+1.4,.04,z1-.06,.001,col=False)

@fixed
def tall_unit(x0,y0,x1,y1,face='-x',niche=(1.0,1.55),fridge=None,m='greigeL'):
    """floor-to-ceiling cabinets with a lit open niche. face: side the doors look toward. fridge=(a,b) along y keeps a full-height door."""
    H_=2.4; B('dark',x0,y0,x1,y1,0,.08,.002)
    fx=x0 if face=='-x' else x1; d=-1 if face=='-x' else 1; inner=fx-d*.8
    n0,n1=niche
    segs=[]; cuts=[y0]+([fridge[0],fridge[1]] if fridge else [])+[y1]
    for p,q in zip(cuts[:-1],cuts[1:]):
        isf=fridge and abs(p-fridge[0])<.01
        if isf and BARE: continue   # fridge not supplied: leave the housing open
        if isf: B(m,min(fx,inner),p+.15,max(fx,inner),q-.15,.08,H_,.002); B('steel',fx+d*.2-.3,q-2.2,fx+d*.2+.3,q-1.6,.9,1.6,.002,col=False); continue
        B(m,min(fx,inner),p+.15,max(fx,inner),q-.15,.08,n0-.03,.002); B(m,min(fx,inner),p+.15,max(fx,inner),q-.15,n1+.03,H_,.002)
        for z in(.42,.72): B('dark',fx-.2,p+.3,fx+.2,q-.3,z-.004,z+.004,0,col=False)
        back=fx-d*(abs(x1-x0)-1); B('greigeD',min(back,back+d*.6),p+.15,max(back,back+d*.6),q-.15,n0-.03,n1+.03,.002)
        B('greigeL',min(fx,back),p+.15,max(fx,back),q-.15,n0-.03,n0,.002); B('greigeL',min(fx,back),p+.15,max(fx,back),q-.15,n1,n1+.03,.002)
        B('ledw',min(fx,back)+1,p+1,max(fx,back)-1,q-1,n1-.006,n1-.001,0,col=False)
        area(((X(fx)+X(back))/2,(Y(p)+Y(q))/2,n1-.01),(0,0,-1),(1,0,0),abs(x1-x0)/S*.8,(q-p)/S*.8,.45,(1,.86,.7))
        cx=(fx+back)/2; yy=np.linspace(p+4,q-4,4)
        for i,y in enumerate(yy):
          with loose():
            if i<2: lathe('glass',[(0,n0),(.03,n0),(.006,n0+.01),(.005,n0+.12),(.035,n0+.16),(.036,n0+.24),(0,n0+.24)],16,(X(cx),Y(y),0),col=False)
            else: lathe('glass',[(0,n0),(.04,n0),(.045,n0+.1),(.04,n0+.11),(0,n0+.11)],16,(X(cx),Y(y),0),col=False)

# Dining set after the Rivelle E1 showflat: green marble table on walnut sled legs, cognac leather chairs,
# and a row of opal globe pendants.
mat('marbleG','marble',col='#6f9a82',rough=.22,tile=1.); mat('cognac',col='#8f532c',rough=.42)

@loosef
def dining_table(x0,y0,x1,y1,top='marbleG',legs='walnut',h=.75):
    """marble top with a slim edge, on two walnut sled legs set in from the ends (legs run along y)"""
    slab(top,rrect(X(x0),Y(y1),X(x1),Y(y0),.05,6),h-.035,h,.006)
    slab(legs,rrect(X(x0+2),Y(y1-2),X(x1-2),Y(y0+2),.04,4),h-.06,h-.035,.003)
    for x in(x0+9,x1-9):
        B(legs,x-1.3,y0+5,x+1.3,y1-5,.02,h-.06,.004); B(legs,x-1.6,y0+4,x+1.6,y1-4,0,.03,.004)

@loosef
def leather_chair(x,y,rz,m='cognac',legs='walnut'):
    """dining chair with a padded cognac leather seat and a curved low back on tapered walnut legs; faces local +y"""
    with xf(T(X(x),Y(y))@Rz(rz)):
        blob(m,(-.22,-.20,.42),(.22,.22,.50),.035,n=8)
        P=[(.24*np.sin(a),-.13-.10*np.cos(a)) for a in np.linspace(-1.15,1.15,13)]
        for z0,z1 in((.66,.84),):
            for (a,b),(c_,d) in zip(P[:-1],P[1:]): box(m,min(a,c_),min(b,d)-.018,z0,max(a,c_),max(b,d)+.018,z1,.012,col=False)
        for a,b in((-.18,-.15),(.18,-.15),(.18,.17),(-.18,.17)): tube(legs,[(a,b,.42),(a*1.08,b*1.08,0)],.013,8)
        for s in(-1,1): tube(legs,[(s*.2,-.15,.48),(s*.21,-.17,.70)],.011,8,col=False)

@loosef
def globe_pendants(xs,y,z=1.75,r=.11,ceiling=2.8,w=.35):
    """opal glass globes on black cords, each with a warm point light"""
    for x in xs:
        tube('p_black',[(X(x),Y(y),z+r),(X(x),Y(y),ceiling)],.004,6,col=False); cyl('blackm',X(x),Y(y),ceiling-.02,ceiling,.05,16,col=False)
        lathe('lamp',[(r*np.sin(a),z+r-r*np.cos(a)) for a in np.linspace(0,np.pi,14)],24,(X(x),Y(y),0),col=False)
        LIGHTS.append(dict(t='pt',p=(X(x),Y(y),z),w=w,c=(1,.82,.6)))
