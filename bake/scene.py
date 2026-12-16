from geo import *
import geo
# ---------------- materials: tex|color, roughness, metal, flags
M={}
def mat(n,tex=None,col='#ffffff',rough=.6,metal=0.,tile=1.,grain=None,lm=True,**f):
    M[n]=dict(tex=tex,col=col,rough=rough,metal=metal,lm=lm,**f); TILE[n]=tile
    if grain: GRAIN[n]=grain
    if not lm: NOLM.add(n)
for n in ('living','master','bed2','bed3','bed4'): mat('rug_'+n,'rug_'+n,rough=.95,spec=.15)
mat('oak','oak',rough=.42,tile=(1.75,1.3)); mat('oakY','oak',rough=.42,tile=(1.75,1.3),grain='y')
mat('linen','linen',rough=.85,tile=.5,spec=.35); mat('paint',col='#d9d2cc',rough=.8,spec=.35); mat('ceil',col='#f1ede8',rough=.9,spec=.25)
mat('stone','stone',rough=.36,tile=1.2); mat('tile_beige','tile_beige',rough=.42,tile=1.2); mat('floor_tile','floor_tile',rough=.34,tile=.6); mat('quartz','quartz',rough=.2,tile=1.5); mat('quartz_top',col='#e9e4da',rough=.22)
mat('marble','marble',rough=.16,tile=1.15); mat('marble2','marble2',rough=.12,tile=1.1)
mat('plaster','plaster',rough=.5,tile=1.1); mat('striated','striated',rough=.7,tile=1.5)
mat('walnut','walnut',rough=.4,tile=(1.2,.5)); mat('walnutV','walnut',rough=.4,tile=(1.2,.5),grain='z'); mat('paleoak','paleoak',rough=.45,tile=(1.2,.5)); mat('frame','taupewood',col='#d8ccc2',rough=.42,tile=(1.2,.4),grain='z'); mat('frameH','taupewood',col='#d8ccc2',rough=.42,tile=(1.2,.4))
mat('ward',col='#b9aa9d',rough=.42); mat('cab',col='#a39486',rough=.38); mat('cabup',col='#978a80',rough=.36)
mat('boucle','boucle',rough=.95,tile=.35,spec=.2); mat('sofa','weave',col='#e9e2d6',rough=.95,tile=.3,spec=.2); mat('bed','weave',col='#dedad2',rough=.9,tile=.4,spec=.2); mat('pil','weave',col='#e6e2da',rough=.9,tile=.4,spec=.2)
mat('burg','weave',col='#7c1f2c',rough=.75,tile=.3,spec=.5); mat('rust','weave',col='#c0522f',rough=.8,tile=.3,spec=.4); mat('tan',col='#a85a30',rough=.38); mat('redlac',col='#b5321f',rough=.32); mat('redlea',col='#a8301f',rough=.45)
mat('brzlea',col='#7d6656',rough=.34); mat('taupefab','weave',col='#a1958a',rough=.85,tile=.3,spec=.3)
for n in('cush_stripe','cush_leaf','cush_knit','cush_spot','teal'): mat(n,n,rough=.9,spec=.2,tile=.4)
mat('art1','art1',rough=.6); mat('art2','art2',rough=.6); mat('relief',col='#efece7',rough=.7); mat('white',col='#f0eeea',rough=.35); mat('ceramic',col='#f6f5f2',rough=.08)
mat('dark',col='#2b2624',rough=.4); mat('umber',col='#3a241d',rough=.35); mat('fluff','fluff',rough=1,tile=.5,spec=.1); mat('towel','weave',col='#f2efe9',rough=.95,tile=.12,spec=.1)
mat('wicker','weave',col='#b98d55',rough=.8,tile=.05); mat('soil',col='#3a2c22',rough=.95)
mat('winf',col='#2e2b2b',rough=.4)
# no-lightmap
mat('bronze',col='#8a6b4a',rough=.3,metal=1,lm=False); mat('brass',col='#c39a58',rough=.22,metal=1,lm=False); mat('blackm',col='#1d1c1d',rough=.4,metal=.3,lm=False); mat('chrome',col='#d9dadb',rough=.08,metal=1,lm=False); mat('steel',col='#a9a9a8',rough=.28,metal=1,lm=False)
mat('flute',col='#a5937f',rough=.26,metal=1,lm=False,flute=1); mat('mirror',col='#e8ecee',rough=.0,metal=1,lm=False,mirror=1); mat('mirt',col='#9a9189',rough=.03,metal=1,lm=False,mirror=1)
mat('glass',col='#dfe9e8',rough=.03,lm=False,glass=.10); mat('glassd',col='#3c3833',rough=.04,lm=False,glass=.45); mat('frost',col='#cfe3e4',rough=.5,lm=False,emis=1.1); mat('blind',col='#e9e6df',rough=.8,lm=False,emis=1.0)
mat('sheer',col='#cfd0cc',rough=1,lm=False,sheer=.36); mat('sheerp',col='#cbbcb0',rough=1,lm=False,sheer=.42)
mat('led',col='#ffd9a6',lm=False,emis=7.); mat('ledw',col='#fff1df',lm=False,emis=6.); mat('lamp',col='#fff0d8',lm=False,emis=10.); mat('sign',col='#f2a53a',lm=False,emis=1.35)
mat('leaf',col='#4c6238',rough=.55,lm=False,dbl=1); mat('leafd',col='#33492b',rough=.5,lm=False,dbl=1); mat('leafo',col='#a4562c',rough=.6,lm=False,dbl=1)
P_=dict(p_green='#1f5b43',p_lime='#6f9a3c',p_amber='#c27a1c',p_smoke='#54616a',p_blue='#22303f'); 
for k,c in P_.items(): mat(k,col=c,rough=.08,lm=False,glass=.62)
for k,c,r in (('p_white','#eeebe5',.5),('p_black','#1b1b1c',.35),('p_navy','#1e2c3a',.25),('p_red','#9c2a1e',.4),('p_yel','#d9a428',.5),('p_brown','#4a2c1d',.25),('p_orange','#c35a24',.6),('p_cream','#dccfb8',.6),('p_teal','#2f6a6b',.5),('p_grey','#8d8b88',.5),('p_gold','#b48b3e',.28),('p_wood','#8c5d38',.5),('p_pot','#5b4f4a',.7)): mat(k,col=c,rough=r,lm=False,metal=1 if k=='p_gold' else 0)
def spot(x,y,z,p=1.,vis=True,col=(1,.80,.585),ang=72):
    x,y=X(x),Y(y); LIGHTS.append(dict(t='spot',p=(x,y,z-.02),w=p,c=col,a=ang))
    if vis:
        with room(ROOM[-1]):
            lathe('white',[(.034,z-.001),(.036,z-.008),(.047,z-.008),(.05,z-.0005)][::-1],20,(x,y,0),col=False); lathe('lamp',[(0,z-.0035),(.035,z-.0035)],16,(x,y,0),col=False)
def area(c,n,u,su,sv,w,col=(1,.76,.52),day=False): LIGHTS.append(dict(t='area',p=c,n=n,u=u,su=su,sv=sv,w=w,c=col,day=day))
# ---------------- shell
H=2.8; HC=2.4
C=[] # carve: room,x0,y0,x1,y1,z0,z1
c=lambda r,*a:C.append((r,)+a)
c('out',250,0,900,62,-1,3.2); c('out',250,0,661,102,-1,3.2); c('out',250,0,440,122,-1,3.2); c('out',250,361,440,600,-1,3.2); c('out',557,361,599,443,-1,3.2); c('out',440,402,549,600,-1,3.2); c('out',250,0,320,600,-1,3.2); c('out',785,0,900,60,-1,3.2)
c('master',328,127,440,281,0,2.7); c('corridor',440,240,661,281,0,HC); c('bed2',448,106,549,235,0,2.7); c('bed3',557,106,657,235,0,2.7); c('bed3',553,158,557,235,0,2.7); c('bed4',448,285,549,398,0,2.7)
c('mbath',328,285,440,335,0,HC); c('mbath',368,335,440,357,0,HC); c('bath2',557,285,621,357,0,HC); c('bath2',621,321,657,357,0,HC); c('wc',603,365,661,399,0,HC)
c('living',661,144,785,281,0,H); c('living',665,281,785,373,0,H); c('living',785,313,841,373,0,HC); c('balcony',669,63,785,117,0,H); c('balcony',685,117,785,140,0,H)
c('kitchen',665,377,758,468,0,HC); c('kitchen',603,403,665,468,0,HC); c('hs',768,389,826,468,0,2.6)
# openings
DH=2.14
c('corridor',438,241,448,280,0,DH); c('corridor',506,235,547,240,0,DH); c('corridor',559,235,599,240,0,DH); c('corridor',506,281,547,285,0,DH); c('corridor',398,281,438,285,0,DH); c('corridor',585,281,619,285,0,DH)
c('kitchen',722,373,758,377,0,DH); c('kitchen',668,373,716,377,1.0,DH); c('kitchen',605,399,635,403,0,DH); c('kitchen',758,395,768,423,0,DH)
c('balcony',685,140,785,144,0,2.42); c('balcony',661,63,669,103,.0,2.6); c('balcony',669,58,785,63,0,2.6)
c('master',328,122,440,127,.06,2.5); c('bed2',448,102,549,106,.06,2.5); c('bed3',557,102,657,106,.06,2.5); c('bed4',448,398,549,402,.92,2.5)
c('mbath',370,357,396,361,1.15,2.15); c('bath2',564,357,592,361,1.15,2.15); c('wc',599,371,603,391,1.6,2.2); c('kitchen',599,406,603,441,.95,2.2)
xs=sorted({v for q in C for v in(q[1],q[3])}); ys=sorted({v for q in C for v in(q[2],q[4])}); zs=sorted({v for q in C for v in(q[5],q[6])})
G=np.full((len(xs)-1,len(ys)-1,len(zs)-1),'',dtype='U10')
for q in C: G[xs.index(q[1]):xs.index(q[3]),ys.index(q[2]):ys.index(q[4]),zs.index(q[5]):zs.index(q[6])]=q[0]
wx=np.array([X(v) for v in xs]); wy=np.array([Y(v) for v in ys]); wz=np.array(zs)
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
E1=.002
for ax in range(3):
    g=np.moveaxis(G,ax,0); co=[wx,wy,wz]; ca=co[ax]; o=[i for i in range(3) if i!=ax]; cu,cv=co[o[0]],co[o[1]]
    for i in range(g.shape[0]+1):
        A=g[i-1] if i>0 else np.full(g.shape[1:],''); Bb=g[i] if i<g.shape[0] else np.full(g.shape[1:],'')
        for empty,solid,s in ((Bb,A,1),(A,Bb,-1)):   # face looks to +index or -index
            ml=np.full(empty.shape,'',dtype='U40')
            for (u,v) in zip(*np.where((empty!='')&(empty!='out')&(solid==''))):
                p=np.zeros(3); p[ax]=ca[i]; p[o[0]]=(cu[u]+cu[u+1])/2; p[o[1]]=(cv[v]+cv[v+1])/2
                sg=s if ax!=1 else -s
                ml[u,v]=empty[u,v]+'|'+smat(empty[u,v],ax,sg,p)
            done=ml==''
            for u in range(ml.shape[0]):
                for v in range(ml.shape[1]):
                    if done[u,v]: continue
                    v1=v
                    while v1+1<ml.shape[1] and ml[u,v1+1]==ml[u,v] and not done[u,v1+1]: v1+=1
                    u1=u
                    while u1+1<ml.shape[0] and (ml[u1+1,v:v1+1]==ml[u,v]).all() and not done[u1+1,v:v1+1].any(): u1+=1
                    done[u:u1+1,v:v1+1]=True; r,m=ml[u,v].split('|')
                    P=np.zeros((2,2,3)); P[...,ax]=ca[i]; P[...,o[0]]=np.array([[cu[u]]*2,[cu[u1+1]]*2]); P[...,o[1]]=np.array([[cv[v],cv[v1+1]]]*2)
                    N=np.zeros((2,2,3)); N[...,ax]=s if ax!=1 else -s
                    uv=None
                    if m=='rug_living': uv=np.stack([(P[...,0]*S+320-661)/124,(472-P[...,1]*S-58)/315],-1)
                    if m=='rug_master': uv=np.stack([(P[...,0]*S+320-328)/116,(472-P[...,1]*S-122)/159],-1)
                    patch(P,m,N,uv=uv,rm=r,dens=1.0)
                    z0=min(P[...,2].flat); L=max(np.ptp(P[...,0]),np.ptp(P[...,1]))
                    if ax<2 and z0<.001 and m in('linen','paint','plaster','striated') and r not in('balcony','kitchen','hs') and L>.15: # skirting
                        q=P.copy(); n=N[0,0]; a=q[...,:2].reshape(-1,2).min(0); b=q[...,:2].reshape(-1,2).max(0); b2=b+np.abs(n[:2])*0
                        e0=a+np.minimum(n[:2]*.01,0); e1=b+np.maximum(n[:2]*.01,0)
                        with room(r): box('frameH',e0[0],e0[1],0,e1[0],e1[1],.07,0.002,skip='-z',col=False)
def door(r,x0,y0,x1,y1,h=DH,w=2.3,o=.6,m=('frame','frameH')):
    with room(r):
        if abs(x1-x0)>abs(y1-y0): # runs along x
            B(m[0],x0-.2,y0-o,x0+w,y1+o,0,h,.003,skip='-z'); B(m[0],x1-w,y0-o,x1+.2,y1+o,0,h,.003,skip='-z'); B(m[1],x0-.2,y0-o-.05,x1+.2,y1+o+.05,h-w/S,h+.012,.003)
        else:
            B(m[0],x0-o,y0-.2,x1+o,y0+w,0,h,.003,skip='-z'); B(m[0],x0-o,y1-w,x1+o,y1+.2,0,h,.003,skip='-z'); B(m[1],x0-o-.05,y0-.2,x1+o+.05,y1+.2,h-w/S,h+.012,.003)
door('corridor',440,240.5,448,280.5); door('corridor',506,235,547,240); door('corridor',559,235,599,240); door('corridor',506,281,547,285); door('corridor',398,281,438,285); door('corridor',585,281,619,285)
door('kitchen',722,373,758,377); door('wc',605,399,635,403,w=1.5); door('kitchen',758,395,768,423); door('living',841,315,845,371,h=2.2)
with room('living'): # entrance door leaf + handle
    B('frame',841.5,317,843.5,369,0,2.16,.003); tube('bronze',[(X(839.6),Y(363),.95),(X(839.6),Y(363),1.15)],.011); B('p_black',840.6,361.4,841.6,364.6,.9,1.2,.006); 
    with room('living'): B('p_grey',786,372.2,791,373,1.2,1.32,.003,col=False)
# ---------------- windows
def window(r,x0,x1,y,z0,z1,mull,tr=.85,s=1,fm='winf'):
    with room(r):
        for x in [x0]+mull+[x1]: w=2.0 if x in mull else 1.4; B(fm,x-w/2,y-1.2,x+w/2,y+1.2,z0,z1,.003)
        for z in [z0,z1]+([tr] if tr else []): B(fm,x0,y-1.,x1,y+1.,z-.028,z+.028,.003)
        B('glass',x0,y-.1,x1,y+.1,z0,z1,0,skip='-x+x-z+z'+('+y' if s>0 else '-y'),col=False)
window('master',328,440,124,.06,2.5,[368,404]); window('bed2',448,549,103.5,.06,2.5,[478,514]); window('bed3',557,657,103.5,.06,2.5,[591,625]); window('bed4',448,549,400.5,.92,2.5,[482,516],None,-1)
def pel(r,x0,x1,ya,yb): # curtain pelmet
    with room(r): B('ceil',x0,ya,x1,yb,2.5,2.7,.002,skip='+z-x+x',col=False)
pel('master',328,440,127,133.5); pel('bed2',448,549,106,112.5); pel('bed3',557,657,106,112.5); pel('bed4',448,549,391.5,398)
def cur(r,x0,x1,y,m='sheer',z1=2.6,sd=0):
    with room(r):
        curtain(X(x0),Y(y),X(x1),Y(y),.015,z1,m,seed=sd)
cur('master',329,439.5,130,sd=1); cur('bed2',449,548.5,109,sd=2); cur('bed3',558,656.5,108.5,sd=3); cur('bed4',449,548.5,395,'sheerp',sd=4)
for r,a,b,y in (('master',380,396,131),('bed2',505,518,110),('bed3',582,592,109.5)): 
    with room(r): curtain(X(a),Y(y),X(b),Y(y),.015,2.6,'sheer',pl=.055,amp=.03,seed=a,col=False)
with room('bed4'): curtain(X(449),Y(393.5),X(463),Y(393.5),.015,2.6,'sheerp',pl=.05,amp=.03,seed=5,col=False); curtain(X(537),Y(393.5),X(548.5),Y(393.5),.015,2.6,'sheerp',pl=.05,amp=.03,seed=6,col=False)
for r,x0,x1,y in (('mbath',370,396,359),('bath2',564,592,359)):
    with room(r):
        for x in(x0,x1): B('winf',x-1,y-2.2,x+1,y+2,1.13,2.17,.003)
        for z in(1.15,2.15): B('winf',x0,y-2.2,x1,y+2,z-.025,z+.025,.003)
        B('frost',x0,y-.2,x1,y+.2,1.15,2.15,0,skip='-x+x-z+z-y',col=False)
with room('wc'):
    for y in(371,391): B('winf',600.2,y-.8,603.4,y+.8,1.58,2.22,.003)
    for z in(1.6,2.2): B('winf',600.2,371,603.4,391,z-.02,z+.02,.003)
    B('frost',600.8,371,601.2,391,1.6,2.2,0,skip='-x-z+z-y+y',col=False)
with room('kitchen'):
    for y in(406,423,441): B('white',599.5,y-.8,602.6,y+.8,.95,2.2,.003)
    for z in(.95,2.2): B('white',599.5,406,602.6,441,z-.02,z+.02,.003)
    B('blind',603.6,404.5,604.0,442.5,.95,2.28,0,col=False); B('white',603.3,404,605.4,443,2.28,2.36,.005,col=False); B('white',603.4,404.5,604.3,442.5,.93,.95,.003,col=False)
# sliding door frame
with room('balcony'):
    for x in(685.8,784.2): B('winf',x-1,139.6,x+1,144.6,0,2.42,.003)
    B('winf',685,139.6,785,144.6,2.34,2.42,.003); B('winf',686.5,140.5,689,143.6,0,2.35,.003); B('winf',689.3,140.5,690.2,143.6,0,2.35,.003); 
    B('blackm',685,139.8,785,144.4,0,.012,.002,col=False)
    # railing
    B('glass',661,60.4,785,60.7,.08,1.0,0,skip='-x+x-z+z-y',col=True); B('blackm',661,59.7,785,61.3,1.0,1.045,.004); B('glass',662.6,60,662.9,103,.08,1.0,0,skip='-y+y-z+z-x'); B('blackm',661.9,60,663.5,103,1.0,1.045,.004); B('white',661,58.5,785,63,0,.09,.003); B('white',661,60,665,103,0,.09,.003)
    curtain(X(667),Y(65.5),X(784),Y(65.5),.1,2.72,'sheer',seed=9); curtain(X(667.5),Y(66),X(667.5),Y(90),.1,2.72,'sheer',seed=10)
    for i in range(11): B('winf',668.6,91+i*2.4,671,92.1+i*2.4,0,2.8,.002,skip='-z+z')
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
    # hanging shelves east
    for y in(74,90,108,126): tube('blackm',[(X(780),Y(y),0),(X(780),Y(y),2.8)],.008)
    for y0,y1,z in((74,98,1.62),(88,112,1.4),(70,90,1.18),(100,130,1.12),(84,108,.92),(108,130,.80)): B('blackm',775.5,y0,784.5,y1,z,z+.012,.002)
    def vase(m,x,y,z,s,k=0):
        pr=[[(0,0),(.05,0),(.055,.02),(.055,.11),(.045,.13),(.045,.15),(.05,.155)],[(0,0),(.035,0),(.06,.06),(.035,.15),(.02,.2),(.035,.3),(.03,.3)],[(0,0),(.045,0),(.05,.01),(.05,.075),(.035,.085),(.035,.11),(.06,.12),(.06,.19),(.055,.2)]][k]
        lathe(m,[(a*s,z+b*s) for a,b in pr],24,(X(x),Y(y),0),col=False)
    globals()['vase']=vase
    vase('p_black',780,82,1.632,1.2,1); vase('p_green',780,93,1.412,1.,0); vase('p_green',780,101,1.412,.9,0); vase('p_lime',780,107,1.132,1.1,0); vase('p_lime',780,117,1.132,1.,0); vase('p_amber',780,77,1.192,1.3,0); vase('p_smoke',780,96,.932,1.2,2); vase('p_green',780,118,.812,1.2,2); vase('p_amber',780,88,.932,.8,0)
    for x in(700,740,772):
        for y in(76,112): spot(x,y,2.8,.6)
# ---------------- LIVING
def fluted(r,x,ya,yb,cols,z1=2.45,rail=.93,t=3.4,face=1,z0=0,m='flute'):
    """bronze framed reeded glass wall along y on plane x"""
    with room(r):
        f=lambda a,b:(x+a*face,x+b*face); a,b=f(0,t*.55); B(m,a,ya,b,yb,z0,z1-.05,0,skip='-x+x-z+z-y+y'.replace('+x' if face>0 else '-x',''))
        a,b=f(0,t); yy=ya
        B('bronze',a,ya-.4,b,yb+.4,z1-.06,z1,.003); B('bronze',a,ya-.4,b,yb+.4,z0,z0+.03,.002)
        if rail: a2,b2=f(0,t*.85); B('bronze',a2,ya,b2,yb,rail-.015,rail+.02,.002)
        tot=sum(cols)
        for i,cw in enumerate([0]+cols):
            yy+=cw/tot*(yb-ya); B('bronze',a,yy-.55,b,yy+.55,z0,z1,.003)
with room('living'):
    fluted('living',661,146,238,[17,17,38,10,10]); fluted('living',665,283,372,[10,10,32,14,13])
    for x,y0,y1 in((663.2,146,238),(667,283,372)):
        B('led',x-1.2,y0,x-.4,y1,2.452,2.458,0,col=False); area((X(x-.8),(Y(y0)+Y(y1))/2,2.47),(.15,0,1),(0,1,0),(y1-y0)/S,.03,1.)
    # corridor portal trim
    for y in(239.4,281.8): B('bronze',660.6,y-.8,665.4,y+.8,0,2.42,.003)
    # sofa
    sy0,sy1=152,231; 
    blob('sofa',(X(667),Y(sy1-3),.14),(X(701),Y(sy0+3),.31),.03,n=8)
    for k in(0,1): ya=sy0+4.5+k*(sy1-sy0-9)/2; yb=ya+(sy1-sy0-9)/2; blob('sofa',(X(673),Y(yb)+.004,.30),(X(702.5),Y(ya)-.004,.445),.05,n=12,puff=.018,wr=.002)
    blob('sofa',(X(666.5),Y(sy1-3),.2),(X(674),Y(sy0+3),.70),.05,n=10)
    for a in(sy0,sy1-5): blob('sofa',(X(667),Y(a+5),.14),(X(702),Y(a),.62),.05,n=9)
    for x in(670,699):
        for y in(sy0+4,sy1-4): cyl('blackm',X(x),Y(y),0,.14,.011,10)
    def cush(m,x,y,z,w,h,t,rz,tilt,**k):
        with xf(T(x,y,z)@Rz(rz)@Rx(tilt)): pillow(m,w,h,t,**k)
    for y,m,w,rz in((163,'sofa',.5,97),(177,'burg',.44,80),(189,'cush_stripe',.5,97),(206,'sofa',.5,86),(219,'burg',.44,102),(170,'sofa',.48,88)):
        front={'burg':680.5,'cush_stripe':681,'sofa':677}[m]; cush(m,X(front),Y(y),.45+w*.47,w,w,.17,rz,-18 if 1 else 0,col=False)
    # bar shelves in panel + table
    for z in(1.42,1.80): B('marble2',667,305,674.5,336,z,z+.022,.003); B('led',667.5,305,668,336,z-.006,z-.001,0,col=False)
    area((X(670),Y(320),1.79),(0.2,0,-1),(0,1,0),.7,.04,.35); area((X(670),Y(320),2.36),(.2,0,-1),(0,1,0),.7,.04,.3)
    def bottle(x,y,z,m='p_green',s=1.,cap='p_gold',lab='p_cream'):
        c=(X(x),Y(y),0); lathe(m,[(0,z),(.036*s,z),(.038*s,z+.01),(.038*s,z+.17*s),(.03*s,z+.2*s),(.014*s,z+.235*s),(.014*s,z+.3*s),(0,z+.3*s)],16,c,col=False); lathe(cap,[(.0155*s,z+.25*s),(.0155*s,z+.303*s),(0,z+.303*s)],14,c,col=False)
        if lab: lathe(lab,[(.0388*s,z+.06*s),(.0388*s,z+.14*s)],16,c,col=False)
    for y in(324,328.5,333): bottle(671,y,1.822)
    for y in(307,311,315.5): bottle(671,y+18 if 0 else y,1.442)
    for y in(321,324.5,328,331.5): lathe('glass',[(0,1.443),(.03,1.444),(.004,1.45),(.004,1.52),(.02,1.54),(.034,1.58),(.03,1.64)],18,(X(671),Y(y),0),col=False)
    r_=np.random.default_rng(5)
    for k in range(3):
        for i in range(9): a=i/9*6.28; tube('p_gold',spline([(X(671),Y(309+k*5),1.825),(X(671)+.02*np.cos(a),Y(309+k*5)+.03*np.sin(a),1.9),(X(671)+.05*np.cos(a),Y(309+k*5)+.07*np.sin(a),1.96+.05*r_.random())],4),.004,5,col=False)
    pts=[]; 
    for t in np.linspace(0,2*np.pi,48,endpoint=False): # teardrop bar top
        cx,cy=np.cos(t),np.sin(t); pts.append((X(690)+.50*cx*(1-.18*cy), Y(325)+.80*cy))
    pts=[(max(p[0],X(668.5)),p[1]) for p in pts]; slab('marble2',pts,.90,.935,.008)
    lathe('marble2',[(.075,0),(.075,.9)],28,(X(692),Y(325),0)); cyl('bronze',X(692),Y(325),0,.015,.17,32)
    lathe('p_grey',[(0,.937),(.1,.937),(.16,.955),(.165,.965),(.1,.947),(0,.946)],28,(X(690),Y(312),0),col=False)
    for i in range(9): a=i*2.4; lathe('p_brown',[(0,.948),(.022,.955),(.026,.968),(.018,.98),(0,.984)],10,(X(690)+.07*np.cos(a)*(i/9+.2),Y(312)+.07*np.sin(a)*(i/9+.2),0),col=False)
    lathe('p_navy',[(0,1.0),(.06,1.0),(.11,1.07),(.1,1.14),(.05,1.18),(.05,1.2)],24,(X(672),Y(348),-.065),col=False)
    def stool(x,y,rz,m='redlac',s='redlea',h=.64):
        with xf(T(X(x),Y(y))@Rz(rz)):
            slab(s,rrect(-.21,-.2,.21,.2,.12,5),h-.02,h+.02,.012,under=True)
            L=[(-.17,-.16),(.17,-.16),(.17,.16),(-.17,.16)]
            for a,b in L: top=h+.0 if b<0 else h+.25; tube(m,[(a*1.22,b*1.22,0),(a,b,h-.02),(a*1.08,b*1.1,top)],.012,8)
            tube(m,spline([(-.23,-.02,h+.22),(-.2,.16,h+.25),(0,.235,h+.26),(.2,.16,h+.25),(.23,-.02,h+.22)],5),.017,8)
            for z in(.22,): tube(m,[(-.2,-.19,z),(.2,-.19,z),(.2,.19,z),(-.2,.19,z)],.009,6,closed=True)
    globals()['stool']=stool; stool(716,309,-78); stool(715,336,-100)
    # feature wall: marble niches between curved plaster pilasters
    bays=[(147,184),(188,225),(229,266)]; xb=784.6; dp=9.5
    def pil(ya,yb): B('plaster',xb-dp,ya,xb+.4,yb,0,2.45,.004,skip='-z')
    def flare(yc,s): # concave quarter from pilaster edge to back
        R=.10; th=np.linspace(0,np.pi/2,9); cx=X(xb)-R; cyy=yc+s*R; P=[]
        for a in th: P.append([(cx+R*np.sin(a),cyy-s*R*np.cos(a),z) for z in(0,2.42)])
        P=np.array(P); N=np.array([[(-np.sin(a),s*np.cos(a),0)]*2 for a in th]); patch(P,'plaster',N,flip=(s<0))
    pil(145,147); pil(184,188); pil(225,229); pil(266,271)
    sh=[[.42,.95,1.45],[.38,.9,1.35],[.45,.98,1.62]]
    for b,(ya,yb) in enumerate(bays):
        B('marble',xb-.2,ya,xb+.2,yb,0,2.45,0,skip='+x-y+y-z+z'); flare(Y(ya),-1); flare(Y(yb),1)
        B('plaster',xb-dp,ya,xb,yb,0,.10,.003); area((X(xb-4.5),(Y(ya)+Y(yb))/2,2.4),(.15,0,-1),(0,1,0),(yb-ya)/S*.8,.05,.8)
        for z in sh[b]:
            B('bronze',xb-dp+1.2,ya,xb,yb,z,z+.03,.004); B('led',xb-.9,ya+3,xb-.5,yb-3,z-.004,z-.0005,0,col=False); B('ledw',xb-dp+1.9,ya+3,xb-dp+2.2,yb-3,z-.003,z-.0005,0,col=False); area((X(xb-1.2),(Y(ya)+Y(yb))/2,z-.01),(-.1,0,-1),(0,1,0),(yb-ya)/S*.75,.03,.45)
    B('plaster',xb-dp,145,xb+.4,271,2.40,2.80,.003,skip='+z'); B('mirt',783.6,272,784.4,310,0.07,2.4,0,skip='+x-y+y-z+z'); B('bronze',783,271,785,272,0,2.4,.002); B('bronze',783,309.8,785,311,0,2.4,.002)
    xo=780.5
    # sculptures
    def blobs(m,c,L,**k):
        for (dx,dy,dz,r,sq) in L:
            th=np.linspace(0,np.pi,11); lathe(m,[(r*np.sin(a),-r*sq*np.cos(a)+c[2]+dz) for a in th],18,(c[0]+dx,c[1]+dy,0),crease=200,col=False)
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
    for y in(165,205,245,290,335): 
        for x in(690,750): spot(x,y,2.8,1.15 if x<700 else .8)
    spot(775,165,2.8,.5,False); spot(722,345,2.8,.9); spot(812,343,HC,1.6)
def ac(r,x0,y0,x1,y1,z=2.44,face='+x'):
    with room(r):
        box('white',X(x0),Y(y0),z,X(x1),Y(y1),z+.27,.03,k=4,col=False); a={'+x':(x1-2.5,y0+1,x1+.1,y1-1),'-y':(x0+1,min(y0,y1)-.1,x1-1,min(y0,y1)+2.5),'+y':(x0+1,max(y0,y1)-2.5,x1-1,max(y0,y1)+.1)}[face]
        B('p_black',*a,z-.002,z+.022,.002,col=False); B('p_grey',*a,z+.03,z+.034,.001,col=False)
ac('living',661,243,669.5,278,2.47); ac('living',724,364.5,757,373,2.45,'-y')
# ---------------- CORRIDOR
with room('corridor'):
    for x in(470,527,580,636): spot(x,260,HC,1.5)
    B('frame',624,280.2,658,281.2,.02,2.2,.002,col=False); B('p_white',549.5,280.4,553,281,1.32,1.42,.003,col=False); B('p_blue',550.2,280.2,552.3,280.5,1.35,1.4,.001,col=False); B('p_white',603,239.8,606,240.5,1.15,1.24,.003,col=False)
# ---------------- KITCHEN
with room('kitchen'):
    cy=443.5
    B('dark',604,445.5,726,468,0,.10,.0); B('cab',629.5,cy+.6,651,468,.10,.86,.002); B('cab',683,cy+.6,704,468,.1,.86,.002); B('cab',704.15,cy+.6,725.8,468,.1,.86,.002); B('cab',603,cy+.6,605.5,468,.1,.86,.002)
    for i,(z0,z1) in enumerate(((.1,.34),(.343,.6),(.603,.86))): pass
    B('p_black',651.4,cy+.3,682.6,468,.27,.84,.004); B('glassd',653,cy+.05,681,cy+.35,.32,.68,0,col=False); tube('steel',[(X(654),Y(cy-.8),.74),(X(680),Y(cy-.8),.74)],.008); B('cab',651.4,cy+.6,682.6,468,.1,.262,.002)
    B('quartz_top',603,cy-.6,726.5,468,.865,.90,.004); B('quartz',603,467.2,726.5,467.8,.9,1.62,0,skip='-y-x+x-z+z')
    # washer
    B('white',605.8,cy+1,629.2,467,.04,.855,.012); n=28; 
    with xf(T(X(617.5),Y(cy+1),.42)@Rx(90)): lathe('chrome',[(.165,0),(.215,.0),(.21,.022),(.17,.02)][::-1],32); lathe('p_black',[(0,.03),(.1,.026),(.168,.012)][::-1],32)
    B('p_black',617,cy+.7,627.5,cy+1.1,.745,.8,.003,col=False)
    with xf(T(X(612),Y(cy+1),.77)@Rx(90)): cyl('steel',0,0,0,.02,.026,20)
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
# ---------------- WC
def toilet(x,y,rz,h=.40,tow=False):
    with xf(T(X(x),Y(y))@Rz(rz)): # faces +y local, wall at y=0
        def ol(w,l): return [(w*np.cos(a),.17+(l if np.sin(a)>0 else .17)*np.sin(a)) for a in np.linspace(0,2*np.pi,36,endpoint=False)]
        o1=np.array(ol(.18,.37)); P=[]; 
        for s,z in((.62,.10),(.8,.16),(.95,.27),(1,h-.02),(1,h)): q=o1.copy(); q[:,0]*=s; q[:,1]=q[:,1]*(s if s<1 else 1); P.append(np.c_[q,np.full(len(q),z)])
        P=np.array(P).transpose(1,0,2); P=np.concatenate([P,P[:1]]); patch(P,'ceramic'); slab('ceramic',ol(.183,.375),h,h+.035,.012); slab('ceramic',ol(.183,.375),h+.037,h+.055,.01)
        if tow:
            for i in range(3): blob('towel',(-.14+.01*i,.12,h+.056+i*.045),(.14-.01*i,.38,h+.1+i*.045),.02,n=4,col=False)
with room('wc'):
    toilet(661,382,90); B('tile_beige',657.5,367,661,397,0,1.15,.003) if 0 else None
    box('ceramic',X(605),Y(365.2),.78,X(619),Y(373.5),.90,.02,k=3); tube('chrome',spline([(X(612),Y(366.5),.9),(X(612),Y(366.5),.98),(X(612),Y(370),.99)],5),.011,8); B('mirror',604.5,365.1,620,365.4,1.2,1.9,0,skip='+y-x+x-z+z',col=False)
    tube('steel',spline([(X(640.5),Y(367.5),1.0),(X(641),Y(369),.72),(X(643.5),Y(369),1.1),(X(642),Y(368.6),1.68)],10),.007,7,col=False); tube('chrome',[(X(642),Y(365.8),1.2),(X(642),Y(365.8),1.8)],.009,8,col=False)
    with xf(T(X(642),Y(368.5),1.72)@Rx(60)): cyl('chrome',0,0,0,.03,.05,18,col=False)
    spot(630,382,HC,1.5)
# ---------------- HS
with room('hs'):
    B('walnut',793,449,826,468,0,.62,.003); B('walnut',808,392,826,449,0,.62,.003) if 0 else None
    def rs(x0,x1,z): slab('walnut',[(X(826),Y(451)),(X(826),Y(468)),(X(x0)+.1,Y(468))]+[(X(x0)+.17-.17*np.cos(a) if 0 else X(x0)+.2-.2*np.sin(a),(Y(468)+Y(451))/2-.2*np.cos(a)) for a in np.linspace(0,np.pi,9)][::1]+[],z,z+.035,.004) if 0 else slab('walnut',rrect(X(x0),Y(468),X(x1),Y(451),.19,7),z,z+.035,.004)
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
# ---------------- BEDROOM 2
def bedset(x0,y0,x1,y1,h=.50,throw=None,base='dark'):
    B(base,x0+2,y0+1.2,x1-2.5,y1-1.2,.08,.22,.006); blob('bed',(X(x0),Y(y1),.2),(X(x1),Y(y0),h-.03),.05,n=8)
    xa,xb=min(X(x0),X(x1)),max(X(x0),X(x1)); blob('bed',(xa+(.5 if x0<x1 and HEAD>0 else .02),Y(y1)-.03,.24),(xb+(.03 if HEAD>0 else -.5),Y(y0)+.03,h+.035),.06,n=22,puff=.02,wr=.004)
def ward(x0,y0,x1,y1,n=2,z=2.42,face=-1):
    yb=y1 if face<0 else y0; B('ward',x0,y0+.8 if face<0 else y0,x1,y1 if face<0 else y1-.8,0,z,.002)
    for i in range(n): a=x0+(x1-x0)*i/n; b=x0+(x1-x0)*(i+1)/n; d=.5*(i%2); (B('ward',a+.1,y0-.4+d,b-.1,y0+.8,.03,z-.02,.002) if face<0 else B('ward',a+.1,y1-.8,b-.1,y1+.4-d,.03,z-.02,.002))
    B('ward',x1-.1,y0+.4 if face<0 else y0,x1+.6,y1 if face<0 else y1-.4,0,z,.001); B('winf',x1-.1,y0-.4 if face<0 else y1+.1,x1+.6,y0-.1 if face<0 else y1+.4,0,z,.001); B('ward',x0,y0,x1+.6,y1,z,2.7,.001)
def books(x,y,z,L,w=.2,d=.15,rz=0):
    with xf(T(X(x),Y(y),z)@Rz(rz)):
        zz=0
        for i,(m_,t) in enumerate(L): s=1-.06*i; box(m_,-w/2*s,-d/2*s,zz,w/2*s,d/2*s,zz+t,.002,col=False); box('p_white',-w/2*s+.004,-d/2*s-.0008,zz+.003,w/2*s-.004,d/2*s-.004,zz+t-.003,0,col=False); zz+=t
def frame(m,art,x,y,z,w,h,rz=0,tilt=8,t=.02,bd=.02):
    with xf(T(X(x),Y(y),z)@Rz(rz)@Rx(-tilt)): # faces -y local
        box(m,-w/2,0,0,w/2,t,h,.002,col=False); patch(np.array([[(-w/2+bd,-.0015,bd),(-w/2+bd,-.0015,h-bd)],[(w/2-bd,-.0015,bd),(w/2-bd,-.0015,h-bd)]]),art,np.tile([0,-1.,0],(2,2,1)),uv=np.array([[(0,1),(0,0)],[(1,1),(1,0)]],float),col=False)
def pbox(m,c,rx,ry,rz): pass
HEAD=1
def ribbed(m,x,y0,y1,z0,z1,n,t=2.6,axis='z',face=1):
    for i in range(n):
        if axis=='z': a=z0+(z1-z0)*i/n; b=z0+(z1-z0)*(i+1)/n; blob(m,(min(X(x),X(x+t*face)),Y(y1),a),(max(X(x),X(x+t*face)),Y(y0),b),min(.03,(b-a)*.45),n=4,skip='-x' if face>0 else '+x')
        else: a=y0+(y1-y0)*i/n; b=y0+(y1-y0)*(i+1)/n; blob(m,(min(X(x),X(x+t*face)),Y(b),z0),(max(X(x),X(x+t*face)),Y(a),z1),.02,n=4,skip='-x' if face>0 else '+x')
def pillows(L):
    for m_,x,y,z,w,h,t,rz,tl in L: cush(m_,X(x),Y(y),z,w,h,t,rz,tl,col=False)
def table_lamp(x,y,z,k=0):
    if k==0: lathe('p_black',[(0,z),(.05,z),(.05,z+.012),(.018,z+.02),(.018,z+.11),(.05,z+.12),(0,z+.125)],22,(X(x),Y(y),0),col=False); th=np.linspace(.35,np.pi,12); lathe('p_blue',[(.1*np.sin(a)*(1.15),z+.17+-.06*np.cos(a)) for a in th][::1],26,(X(x),Y(y),0),crease=200,col=False); lathe('lamp',[(.026*np.sin(a),z+.155-.026*np.cos(a)) for a in np.linspace(0,np.pi,9)],14,(X(x),Y(y),0),crease=200,col=False)
    else: lathe('p_navy',[(0,z),(.075,z),(.08,z+.02),(.07,z+.12),(.05,z+.14),(0,z+.14)],26,(X(x),Y(y),0),col=False); lathe('glass',[(.05,z+.14),(.1,z+.18),(.115,z+.26),(.11,z+.34)],30,(X(x),Y(y),0),col=False); lathe('lamp',[(.042*np.sin(a),z+.21-.05*np.cos(a)) for a in np.linspace(0,np.pi,11)],16,(X(x),Y(y),0),crease=200,col=False)
    LIGHTS.append(dict(t='pt',p=(X(x),Y(y),z+.24),w=.5,c=(1,.72,.45)))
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
    def flat(mm,poly,x,face=1,uv=None):
        p=np.array(poly); ce=p.mean(0); q=np.vstack([p,p[:1]]); P=np.array([[(x,ce[0],ce[1]),(x,a[0],a[1])] for a in q]); patch(P,mm,np.tile([face,0.,0],(len(q),2,1)),lm=P[...,1:],col=False)
    flat('mirt',ar(137,195,1.28,1.86,.29),X(448.8)); tube('blackm',[(X(448.8),a,b) for a,b in ar(137,195,1.28,1.86,.29)],.008,6,closed=True,col=False)
    B('paleoak',448.2,116,455,176,1.215,1.245,.003); tube('blackm',[(X(454.6),Y(117),1.245),(X(454.6),Y(117),1.31),(X(454.6),Y(150),1.31),(X(454.6),Y(150),1.245)],.004,5,col=False)
    frame('p_cream','art1',451.6,139,1.247,.16,.2,90,10); frame('p_grey','art2',451.6,131,1.247,.17,.24,90,10); tube('p_white',[(X(452),Y(122.5)+.055*np.cos(a),1.25+.16*np.sin(a)) for a in np.linspace(0,np.pi,16)],.017,8,col=False)
    lathe('p_orange',[(0,1.246),(.035,1.246),(.02,1.32),(0,1.36)],16,(X(452),Y(168),0),col=False); tube('brass',[(X(452),Y(164)+.07*np.cos(a),1.40+.06*np.sin(a)) for a in np.linspace(0,6.28,22)],.004,5,col=False)
    globals()['SIGN']=True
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
    def ball(x,y,z,r_=.12,m_='p_orange'):
        th=np.linspace(0,np.pi,16); lathe(m_,[(r_*np.sin(a),z+r_-r_*np.cos(a)) for a in th],24,(X(x),Y(y),0),crease=200,col=False)
        for k in range(2):
            with xf(T(X(x),Y(y),z+r_)@Rz(40+90*k)): tube('p_black',[(r_*1.002*np.cos(a),0,r_*1.002*np.sin(a)) for a in np.linspace(0,6.28,30)],.0022,4,col=False)
        with xf(T(X(x),Y(y),z+r_)): tube('p_black',[(r_*1.002*np.cos(a),r_*1.002*np.sin(a),0) for a in np.linspace(0,6.28,30)],.0022,4,col=False)
    def shoe(x,y,z,m1,m2,rz=180):
        for dy in(0,.1):
            with xf(T(X(x),Y(y)+dy,z)@Rz(rz)):
                xs_=np.linspace(-.13,.13,14); wv=.036+.010*np.sin((xs_+.13)/.26*np.pi)-.006*np.cos(xs_*22); hh=np.interp(xs_,[-.13,-.1,-.03,.03,.09,.13],[.075,.105,.10,.07,.045,.02]); P=[]
                for a in np.linspace(0,np.pi,9): P.append(np.c_[xs_,wv*np.cos(a),.022+hh*np.sin(a)**.6])
                patch(np.array(P),m1,col=False); patch(np.array([np.c_[xs_,wv*s_*1.08,np.full(14,z_)] for s_,z_ in((1,0),(1,.026),(-1,.026),(-1,0))]),'p_white',col=False); 
                patch(np.array([np.c_[xs_[8:],wv[8:]*np.cos(a)*1.02,.024+hh[8:]*np.sin(a)**.6*1.03] for a in np.linspace(0,np.pi,9)]),m2,col=False); patch(np.array([np.c_[xs_[:4],wv[:4]*np.cos(a)*1.02,.024+hh[:4]*np.sin(a)**.6*1.02] for a in np.linspace(0,np.pi,9)]),m2,col=False)
    ball(543,197,1.192); ball(543,219,1.192,.115,'p_red'); shoe(543,199,.812,'p_white','p_orange'); shoe(543,221,.812,'p_cream','p_black'); shoe(543,199,1.572,'p_white','p_yel'); shoe(543,221,.432,'p_white','p_teal'); shoe(543,199,.432,'p_grey','p_red'); shoe(543,221,1.572,'p_black','p_white')
    ward(448,211,500,235); spot(466,140,2.7,.85); spot(466,185,2.7,.85); spot(520,150,2.7,.8); spot(520,210,2.7,.8)
ac('bed2',509,226.5,544,235,2.3,'-y')
# ---------------- BEDROOM 3 (red)
with room('bed3'):
    B('rug_bed3',563,112,655,206,.001,.014,.004,fit='+z',skip='-z'); HEAD=-1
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
    bedset(580,121,653,186); pillows([('pil',645,137,.70,.62,.42,.17,-90,-24),('pil',645,169,.70,.62,.42,.17,-92,-24),('pil',640,139,.69,.6,.42,.16,-86,-28),('pil',640,168,.69,.6,.42,.16,-92,-28),('cush_knit',632,146,.69,.42,.42,.15,-84,-30),('cush_knit',633,165,.69,.42,.42,.15,-98,-30)])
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
# ---------------- BEDROOM 4
with room('bed4'):
    HEAD=1; B('rug_bed4',470,313,547,391,.001,.014,.004,fit='+z',skip='-z'); blob('taupefab',(X(448),Y(384),.1),(X(451.4),Y(319),1.0),.02,n=6,skip='-x'); B('led',448.3,320,448.8,383,1.002,1.007,0,col=False); area((X(449.2),Y(351),1.02),(.3,0,1),(0,1,0),1.45,.03,.7)
    bedset(451.5,321,525,382,); pillows([('pil',458.5,336,.70,.62,.42,.17,90,-24),('pil',458.5,367,.70,.62,.42,.17,92,-24),('taupefab',465,341,.69,.46,.46,.14,86,-27),('boucle',465,362,.69,.46,.46,.14,94,-27),('cush_leaf',471,351,.70,.46,.46,.15,92,-30)])
    B('mirt',448.2,310,448.5,318,.5,2.45,0,skip='-x-y+y-z+z',col=False); 
    for y in(310.5,317.6): cyl('bronze',X(450),Y(y),0,2.45,.008,8); cyl('bronze',X(459),Y(y),0,2.45,.008,8) if y>315 else None
    for z in(.52,.95): B('paleoak',448.6,309.8,460,318,z,z+.025,.004)
    books(454,314,.545,[('p_red',.03),('p_navy',.025),('p_black',.03)],.2,.14); cyl('p_white',X(453),Y(313),.975,1.07,.033,18); cyl('p_black',X(456.5),Y(315),.975,1.05,.028,18)
    ward(448,285,500,309,face=1)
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
# ---------------- MASTER
with room('master'):
    HEAD=1; fluted('master',328,133,254,[26,26,18,18],2.45,None,2.6,1,1.0)
    for a,b,z0,z1,n in((133,254,.30,.66,9),(133,254,.66,1.02,13)):
        for i in range(n): ya=a+(b-a)*i/n; blob('brzlea',(X(328),Y(ya+(b-a)/n),z0),(X(331.2),Y(ya),z1),.022,n=4,skip='-x')
    B('led',329.5,134,330.2,253,1.022,1.028,0,col=False); area((X(331),Y(193),1.05),(.2,0,1),(0,1,0),2.7,.03,.9); B('led',328.6,134,329.2,253,2.452,2.458,0,col=False); area((X(329.5),Y(193),2.47),(.2,0,1),(0,1,0),2.7,.03,.5)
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
    for a,b in((133.5,ya),(yb,239.5)):
        P=[]; N=[]; xw=X(440); y_a,y_b=Y(a),Y(b); t_=np.linspace(0,1,15); bul=.16
        for u in t_: s_=np.sin(u*np.pi)**.6 if 0 else (1-(2*u-1)**4); dx=-.02-bul*s_; P.append([(xw+dx,y_a+(y_b-y_a)*u,z) for z in(0,2.45)])
        patch(np.array(P),'plaster'); P=np.array(P)
        if (np.cross(P[8,0]-P[7,0],P[7,1]-P[7,0])[0])>0: geo.PATCH.pop(); patch(P[::-1],'plaster')
        LEDG=0
    B('mirror',439.2,ya,439.5,yb,.7,2.45,0,skip='+x-y+y-z+z',col=False); B('plaster',433,133.5,440,239.5,2.45,2.7,.002,skip='+z'); B('plaster',434.5,ya,440,yb,0,.7,.003)
    for z in(.7,1.02,1.36,1.72): B('bronze',431.8,ya-3,440,yb+3,z,z+.026,.003); B('led',438.5,ya+1,438.9,yb-1,z-.004,z-.0005,0,col=False); area((X(437.5),Y((ya+yb)/2),z-.01),(-.2,0,-1),(0,1,0),1.1,.03,.45)
    table_lamp(436,201,1.386+.0,1); frame('steel','art1',436.5,186,1.386,.16,.22,-90,8); frame('steel','art2',436.5,176,1.386,.18,.25,-90,8)
    frame('p_white','art2',436,169,1.046,.2,.25,-90,5); frame('p_teal','art1',436,159,1.046,.19,.24,-90,5); box('p_black',X(434),Y(181),1.046,X(438),Y(176),1.12,.004,col=False); books(436,192,1.046,[('p_cream',.03),('p_navy',.03)],.2,.13,90)
    frame('p_black','art2',436,170,.726,.2,.2,-90,10); vase('p_smoke',436,190,.726,1.1,2); vase('p_gold',436,160,1.746,.9,1); books(436,180,1.746,[('p_grey',.03),('p_teal',.025)],.2,.13,90)
    ward(328,257,392,281); ac('master',399,272,436,281,2.3,'-y')
    for x,y in((346,150),(346,215),(398,150),(398,215),(418,260)): spot(x,y,2.7,.9)
# ---------------- BATHS
def vanity(x0,y0,x1,y1,wall,r):
    """cabinet + top + basin ; wall: 'S' or 'W'"""
    B('cabup',x0,y0,x1,y1,.42,.80,.003); 
    if wall=='S': B('p_black',(x0+x1)/2-.1,y0-.05,(x0+x1)/2+.1,y0+.1,.43,.79,0,col=False)
    else: B('p_black',x1-.1,(y0+y1)/2-.1,x1+.05,(y0+y1)/2+.1,.43,.79,0,col=False)
    B('quartz_top',x0-.0,y0-.4,x1+.4,y1,.80,.835,.004)
    cx,cy_=(x0+x1)/2,(y0+y1)/2; (slab('ceramic',rrect(X(cx)-.2,Y(cy_)-.14,X(cx)+.2,Y(cy_)+.14,.05,4),.836,.842,.002) if wall=='S' else slab('ceramic',rrect(X(cx)-.14,Y(cy_)-.2,X(cx)+.14,Y(cy_)+.2,.05,4),.836,.842,.002))
    ins=.02
    if wall=='S': slab('p_white',rrect(X(cx)-.185,Y(cy_)-.125,X(cx)+.185,Y(cy_)+.125,.05,4),.842,.8425,0,col=False,under=False); tube('chrome',spline([(X(cx),Y(y1-2.4),.835),(X(cx),Y(y1-2.6),.93),(X(cx),Y(cy_+1),.95)],6),.013,9)
    else: slab('p_white',rrect(X(cx)-.125,Y(cy_)-.185,X(cx)+.125,Y(cy_)+.185,.05,4),.842,.8425,0,col=False,under=False); tube('chrome',spline([(X(x0+2.4),Y(cy_),.835),(X(x0+2.6),Y(cy_),.93),(X(cx-1),Y(cy_),.95)],6),.013,9)
def soap(x,y,z,s=1.): lathe('p_brown',[(0,z),(.03*s,z),(.032*s,z+.01),(.032*s,z+.11*s),(.012*s,z+.135*s),(.012*s,z+.15*s),(0,z+.15*s)],18,(X(x),Y(y),0),col=False); lathe('p_cream',[(.0325*s,z+.03*s),(.0325*s,z+.09*s)],18,(X(x),Y(y),0),col=False); tube('p_black',[(X(x),Y(y),z+.15*s),(X(x),Y(y),z+.18*s),(X(x)+.03,Y(y)+.01,z+.18*s)],.004,6,col=False)
def shower(x,y,n,up=1.9):
    with xf(T(X(x),Y(y))@Rz(n)): # wall plane y=0, faces -y
        tube('chrome',[(0,-.035,1.0),(0,-.035,up)],.01,10); tube('steel',spline([(.04,-.04,1.02),(.10,-.07,.62),(.14,-.08,1.0),(.03,-.07,up-.18)],8),.007,7); box('chrome',-.12,-.06,.98,.12,-.0,1.03,.012,k=3)
        with xf(T(0,-.09,up-.14)@Rx(-55)): cyl('chrome',0,0,0,.028,.055,20)
with room('mbath'):
    vanity(404.5,335,439.8,357,'S','mbath'); B('mirror',405,346.6,439.8,346.9,1.15,2.1,0,skip='-y-x+x-z+z',col=False); B('cabup',405,347,440,357,1.15,2.1,.002); B('ledw',406,351,439,352,1.142,1.149,0,col=False); area((X(422),Y(351),1.14),(0,.1,-1),(1,0,0),.8,.04,.8,(1,.85,.68))
    B('stone',368.2,349,404.5,357,0,1.02,.002); B('quartz_top',368.2,348.6,404.5,357,1.02,1.04,.003); toilet(386,349,0,tow=True)
    for a,b in((379,0),): pass
    B('glass',366.2,285.2,366.5,331,0.02,2.1,0,skip='-x-y+y-z+z'); tube('chrome',[(X(365.8),Y(318),.95),(X(365.8),Y(318),1.25)],.009); B('chrome',366,285,366.7,286,0,2.1,.001); B('floor_tile',365.8,286,367,331,0,.03,.002)
    shower(345,285.2,0 if 0 else 180) if 0 else shower(346,335,0); B('fluff',398,296,432,322,.001,.03,.012,skip='-z'); soap(436,353,.835); soap(432.5,354,.835,.8); lathe('p_yel',[(0,.836),(.03,.836),(.04,.85),(0,.86)],14,(X(408),Y(352),0),col=False); 
    with xf(T(X(369),Y(343),.72)@Ry(90)): cyl('p_white',0,0,0,.1,.05,20,col=False)
    for x,y in((345,308),(395,312),(424,322),(424,296)): spot(x,y,HC,1.15)
with room('bath2'):
    vanity(557.2,287,576.5,321,'W','bath2'); B('mirror',565.5,287,565.8,343,1.3,2.15,0,skip='-x-y+y-z+z',col=False); B('cabup',557.2,287,565.4,343,1.3,2.15,.002); B('cabup',557.2,321,565.4,343,1.04,1.07,.002); B('ledw',561,288,562,342,1.292,1.299,0,col=False); area((X(561.5),Y(315),1.29),(.1,0,-1),(0,1,0),1.2,.04,.9,(1,.85,.68))
    B('stone',557.2,321.2,565.4,357,0,1.02,.002); B('quartz_top',557.2,321.2,566,357,1.02,1.04,.003); toilet(565.4,338.5,-90)
    soap(561.5,326,1.07); soap(561.5,330,1.07); cyl('p_red',X(561.5),Y(337),1.07,1.13,.03,18); cyl('p_red',X(561.5),Y(340.5),1.07,1.13,.03,18); soap(560.5,316,.835); soap(562.5,313,.835,.8); B('p_teal',562,316,565,319,.835,.9,.003,col=False)
    B('glass',620.8,321.3,621.1,357,.02,2.1,0,skip='+x-y+y-z+z'); B('floor_tile',620.2,321,621.8,357,0,.03,.002); B('chrome',620.5,356.2,621.5,357,0,2.1,.001); shower(641,321.2,180); B('fluff',580,300,606,322,.001,.03,.012,skip='-z')
    for x,y in((600,300),(590,340),(640,340)): spot(x,y,HC,1.35)
# daylight portals (just inside curtains)
D=(.78,.9,1.0)
for r,x0,x1,y,s,z0,z1 in (('m',330,438,133,-1,.05,2.45),('2',450,547,112,-1,.05,2.45),('3',559,655,113,-1,.05,2.45),('4',450,547,391,1,.92,2.45)):
    area(((X(x0)+X(x1))/2,Y(y),(z0+z1)/2),(0,s,0),(1,0,0),(x1-x0)/S,z1-z0,1.,D,True)
area((X(727),Y(67),1.45),(0,-1,0),(1,0,0),2.7,2.5,1.9,D,True); area((X(670),Y(76),1.6),(1,0,0),(0,1,0),.4,2.,1.0,D,True)
area((X(605.5),Y(423),1.6),(1,0,0),(0,1,0),.85,1.2,.7,D,True); area((X(383),Y(354),1.65),(0,1,0),(1,0,0),.6,1.,.6,D,True); area((X(578),Y(354),1.65),(0,1,0),(1,0,0),.65,1.,.6,D,True); area((X(604),Y(381),1.9),(1,0,0),(0,1,0),.45,.55,.5,D,True)
if __name__=='__main__':
    print(len(PATCH),sum((p['P'].shape[0]-1)*(p['P'].shape[1]-1)*2 for p in PATCH),'tris'); A=0
    from collections import Counter; c_=Counter(); a_=Counter()
    for p in PATCH:
        t=(p['P'].shape[0]-1)*(p['P'].shape[1]-1)*2; c_[p['mat']]+=t
        if p['mat'] not in NOLM: q=p['lm'].reshape(-1,2).max(0); a_[p['mat']]+=q[0]*q[1]
    print(c_.most_common(14)); print(sum(a_.values()),a_.most_common(14)); print(len({(p['mat'],p['room']) for p in PATCH}),'batches')
    print(sum(p['mat'] not in M for p in PATCH))
