# materials, shell builder and furniture kit shared by every unit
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
# bare-shell finishes: plain white paint, vinyl plank floor
mat('wallw',col='#f3f1ed',rough=.85,spec=.3); mat('vinyl','vinyl',rough=.4,tile=(1.5,1.44)); mat('vinylY','vinyl',rough=.4,tile=(1.5,1.44),grain='y')
WET={'mbath','bath2','wc','jbath','kitchen','yard','dry','hs','shelter'}
def finish(r,ax,s,p,m):
    """developer finishes: white walls and vinyl floors in the dry rooms; tiles stay in kitchens, bathrooms, yard and balcony"""
    if not BARE: return m
    if ax==2 and s>0:
        if p[2]>.02: return m                                   # sills and ledges
        if r in WET or r=='balcony': return m if not (m.startswith('rug') or M[m].get('tex') in('oak','greyoak','paleoak','creamwood','walnut')) else 'floor_tile'
        return 'vinylY' if GRAIN.get(m)=='y' else 'vinyl'
    if ax==2: return m if r in WET else 'ceil'
    if r in WET and M[m].get('tex') in('stone','tile_beige','floor_tile','travertine','marble','marble2','quartz'): return m
    if M[m].get('tex') in('stone','tile_beige','floor_tile') or m in('kstone','splash','tileK'): return m
    return 'wallw'
# no-lightmap
mat('bronze',col='#8a6b4a',rough=.3,metal=1,lm=False); mat('brass',col='#c39a58',rough=.22,metal=1,lm=False); mat('blackm',col='#1d1c1d',rough=.4,metal=.3,lm=False); mat('chrome',col='#d9dadb',rough=.08,metal=1,lm=False); mat('steel',col='#a9a9a8',rough=.28,metal=1,lm=False)
mat('flute',col='#a5937f',rough=.26,metal=1,lm=False,flute=1); mat('mirror',col='#e8ecee',rough=.0,metal=1,lm=False,mirror=1); mat('mirt',col='#9a9189',rough=.03,metal=1,lm=False,mirror=1)
mat('glass',col='#dfe9e8',rough=.03,lm=False,glass=.10); mat('railg',col='#dfe9e8',rough=.03,lm=False,glass=.10); mat('railk',col='#1d1c1d',rough=.4,metal=.3,lm=False)   # balcony railing glass and top rail: their own names so the viewer can drop them for a PES
mat('glassd',col='#3c3833',rough=.04,lm=False,glass=.45); mat('frost',col='#cfe3e4',rough=.5,lm=False,emis=1.1); mat('blind',col='#e9e6df',rough=.8,lm=False,emis=1.0)
mat('sheer',col='#cfd0cc',rough=1,lm=False,sheer=.36); mat('sheerp',col='#cbbcb0',rough=1,lm=False,sheer=.42)
mat('led',col='#ffd9a6',lm=False,emis=7.); mat('ledw',col='#fff1df',lm=False,emis=6.); mat('lamp',col='#fff0d8',lm=False,emis=10.); mat('sign',col='#f2a53a',lm=False,emis=1.35)
mat('leaf',col='#4c6238',rough=.55,lm=False,dbl=1); mat('leafd',col='#33492b',rough=.5,lm=False,dbl=1); mat('leafo',col='#a4562c',rough=.6,lm=False,dbl=1)
P_=dict(p_green='#1f5b43',p_lime='#6f9a3c',p_amber='#c27a1c',p_smoke='#54616a',p_blue='#22303f'); 
for k,c in P_.items(): mat(k,col=c,rough=.08,lm=False,glass=.62)
for k,c,r in (('p_white','#eeebe5',.5),('p_black','#1b1b1c',.35),('p_navy','#1e2c3a',.25),('p_red','#9c2a1e',.4),('p_yel','#d9a428',.5),('p_brown','#4a2c1d',.25),('p_orange','#c35a24',.6),('p_cream','#dccfb8',.6),('p_teal','#2f6a6b',.5),('p_grey','#8d8b88',.5),('p_gold','#b48b3e',.28),('p_wood','#8c5d38',.5),('p_pot','#5b4f4a',.7)): mat(k,col=c,rough=r,lm=False,metal=1 if k=='p_gold' else 0)
def wp(p): return tuple(p) if len(XF)==1 else tuple((XF[-1]@np.r_[p,1.])[:3])
def wd(n): return n if len(XF)==1 else tuple(XF[-1][:3,:3]@np.array(n,float))
@fixed
def spot(x,y,z,p=1.,vis=True,col=(1,.80,.585),ang=72):
    x,y=X(x),Y(y); LIGHTS.append(dict(t='spot',p=wp((x,y,z-.02)),w=p,c=col,a=ang))
    if vis:
        with room(ROOM[-1]):
            lathe('white',[(.034,z-.001),(.036,z-.008),(.047,z-.008),(.05,z-.0005)][::-1],20,(x,y,0),col=False); lathe('lamp',[(0,z-.0035),(.035,z-.0035)],16,(x,y,0),col=False)
def area(c,n,u,su,sv,w,col=(1,.76,.52),day=False):
    if dropping(): return
    LIGHTS.append(dict(t='area',p=wp(c),n=wd(n),u=wd(u),su=su,sv=sv,w=w,c=col,day=day))
import os
H=2.8; HC=2.4; DH=2.14   # heights the scenes are drawn with: living, dropped ceiling, door head
# The ceilings that are built come from the developer's Ceiling Height Schedule (clause 18). shell() swaps each room's drawn height
# for the scheduled one, and scene.py moves whatever touches a ceiling (lights, cabinet tops, air-cons) along with it.
def ceil_h(r):
    if r=='living': return 2.86 if os.environ.get('UNIT') in('c4s','d2f','d3f','d4p','e1') else 2.80
    if r=='corridor': return 2.35                       # hallway to the bedrooms
    if r in('mbath','bath2','jbath'): return 2.375
    if r in('kitchen','dry','yard','wc'): return 2.40
    if r=='balcony': return 2.90
    return 2.80                                         # bedrooms, study, household shelter
CEIL=[]                          # (room, x0,y0,x1,y1 in world metres, drawn height, built height)
def _schedule(C):
    for i,q in enumerate(C):
        if q[0]!='out' and q[5]==0 and round(q[6],3) in(2.35,2.4,2.6,2.7,2.8):
            z=2.35 if q[0]=='master' and q[6]==HC else ceil_h(q[0])   # the hallway's ceiling runs on over the space behind the master's door
            CEIL.append((q[0],*sorted((X(q[1]),X(q[3]))),*sorted((Y(q[2]),Y(q[4]))),q[6],z)); C[i]=(*q[:6],z)
    for i,h in enumerate(HACK): HACK[i]=(*h[:6],ceil_h(h[1]))
DOORS=[]; WARDS=[]; ACS=[]       # for the planning studio: door openings and wardrobe fronts, world metres (x, y)
def _rect(x0,y0,x1,y1):
    q=np.array([wp((X(a),Y(b),0))[:2] for a,b in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]); return [round(float(v),3) for v in (*q.min(0),*q.max(0))]
# walls the owner may hack away. Every wall face, floor strip and fitting that depends on one carries a condition, so the viewer can
# show any combination: p['go'] shows it only when all those walls are gone, p['st'] hides it once all those walls are gone
HACKW=[]; HACK=[]                # walls: (id, the two rooms it parts); solid boxes: (ids, room its floor joins, x0,y0,x1,y1, ceiling height)
def hack(ids,room_,x0,y0,x1,y1,z): HACK.append((tuple(ids),room_,x0,y0,x1,y1,z))
def tag(n0,go=(),st=()):
    for p in PATCH[n0:]:
        p['shell']=1
        if go: p['go']=tuple(go)
        if st: p['st']=tuple(st)
def shell(C,smat,uvs):
    """turns carved room boxes (pixels of the plan) into walls, floors, ceilings and skirting"""
    _schedule(C); C_=C+[('',h[2],h[3],h[4],h[5],0,h[6]) for h in HACK]
    xs=sorted({v for q in C_ for v in(q[1],q[3])}); ys=sorted({v for q in C_ for v in(q[2],q[4])}); zs=sorted({v for q in C_ for v in(q[5],q[6])})
    G=np.full((len(xs)-1,len(ys)-1,len(zs)-1),'',dtype='U10')
    for q in C: G[xs.index(q[1]):xs.index(q[3]),ys.index(q[2]):ys.index(q[4]),zs.index(q[5]):zs.index(q[6])]=q[0]
    K=np.full(G.shape,-1)   # which hackable box a solid cell belongs to (door openings stay open)
    for k,h in enumerate(HACK):
        a=K[xs.index(h[2]):xs.index(h[4]),ys.index(h[3]):ys.index(h[5]),zs.index(0):zs.index(h[6])]; b=G[xs.index(h[2]):xs.index(h[4]),ys.index(h[3]):ys.index(h[5]),zs.index(0):zs.index(h[6])]; a[b=='']=k
    wx=np.array([X(v) for v in xs]); wy=np.array([Y(v) for v in ys]); wz=np.array(zs)
    for ax in range(3):
        g=np.moveaxis(G,ax,0); kk=np.moveaxis(K,ax,0); no=np.full(g.shape[1:],-1); co=[wx,wy,wz]; ca=co[ax]; o=[i for i in range(3) if i!=ax]; cu,cv=co[o[0]],co[o[1]]
        for i in range(g.shape[0]+1):
            A=g[i-1] if i>0 else np.full(g.shape[1:],''); Bb=g[i] if i<g.shape[0] else np.full(g.shape[1:],'')
            Ka=kk[i-1] if i>0 else no; Kb=kk[i] if i<g.shape[0] else no
            for empty,solid,s,Ke,Ks in ((Bb,A,1,Kb,Ka),(A,Bb,-1,Ka,Kb)):   # face looks to +index or -index
                ml=np.full(empty.shape,'',dtype='U80')
                def label(u,v,r,go,st):
                    p=np.zeros(3); p[ax]=ca[i]; p[o[0]]=(cu[u]+cu[u+1])/2; p[o[1]]=(cv[v]+cv[v+1])/2; sg=s if ax!=1 else -s
                    ml[u,v]='|'.join((r,finish(r,ax,sg,p,smat(r,ax,sg,p)),','.join(go),','.join(st)))
                for (u,v) in zip(*np.where((empty!='')&(empty!='out')&(solid==''))):
                    label(u,v,empty[u,v],(),HACK[Ks[u,v]][0] if Ks[u,v]>=0 else ())
                for (u,v) in zip(*np.where((Ke>=0)&(solid=='')&(Ke!=Ks))):   # where a hacked wall stood: floor, ceiling and the ends of what is left
                    a=HACK[Ke[u,v]]; b=HACK[Ks[u,v]][0] if Ks[u,v]>=0 else ()
                    if b and set(b)<=set(a[0]): continue
                    label(u,v,a[1],a[0],b)
                done=ml==''
                for u in range(ml.shape[0]):
                    for v in range(ml.shape[1]):
                        if done[u,v]: continue
                        v1=v
                        while v1+1<ml.shape[1] and ml[u,v1+1]==ml[u,v] and not done[u,v1+1]: v1+=1
                        u1=u
                        while u1+1<ml.shape[0] and (ml[u1+1,v:v1+1]==ml[u,v]).all() and not done[u1+1,v:v1+1].any(): u1+=1
                        done[u:u1+1,v:v1+1]=True; r,m,go,st=ml[u,v].split('|'); go=[x for x in go.split(',') if x]; st=[x for x in st.split(',') if x]; n0=len(PATCH)
                        P=np.zeros((2,2,3)); P[...,ax]=ca[i]; P[...,o[0]]=np.array([[cu[u]]*2,[cu[u1+1]]*2]); P[...,o[1]]=np.array([[cv[v],cv[v1+1]]]*2)
                        N=np.zeros((2,2,3)); N[...,ax]=s if ax!=1 else -s
                        uv=None
                        if (r,m) in uvs: uv=uvs[r,m](px(P[...,0]),py(P[...,1]))
                        patch(P,m,N,uv=uv,rm=r,dens=1.0)
                        z0=min(P[...,2].flat); L=max(np.ptp(P[...,0]),np.ptp(P[...,1]))
                        if ax<2 and z0<.001 and m in('linen','paint','plaster','striated','wallw') and r not in('balcony','kitchen','hs') and L>.15: # skirting
                            q=P.copy(); n=N[0,0]; a=q[...,:2].reshape(-1,2).min(0); b=q[...,:2].reshape(-1,2).max(0); b2=b+np.abs(n[:2])*0
                            e0=a+np.minimum(n[:2]*.01,0); e1=b+np.maximum(n[:2]*.01,0)
                            with room(r): box('frameH',e0[0],e0[1],0,e1[0],e1[1],.07,0.002,skip='-z',col=False)
                        tag(n0,go,st)
@fixed
def door(r,x0,y0,x1,y1,h=DH,w=2.3,o=.6,m=('frame','frameH')):
    DOORS.append(_rect(x0,y0,x1,y1))
    with room(r):
        if abs(x1-x0)>abs(y1-y0): # runs along x
            B(m[0],x0-.2,y0-o,x0+w,y1+o,0,h,.003,skip='-z'); B(m[0],x1-w,y0-o,x1+.2,y1+o,0,h,.003,skip='-z'); B(m[1],x0-.2,y0-o-.05,x1+.2,y1+o+.05,h-w/S,h+.012,.003)
        else:
            B(m[0],x0-o,y0-.2,x1+o,y0+w,0,h,.003,skip='-z'); B(m[0],x0-o,y1-w,x1+o,y1+.2,0,h,.003,skip='-z'); B(m[1],x0-o-.05,y0-.2,x1+o+.05,y1+.2,h-w/S,h+.012,.003)
@fixed
def window(r,x0,x1,y,z0,z1,mull,tr=.85,s=1,fm='winf',fin=None):
    """fin='L' or 'R': a full-height sun fin outside, on the mullion a third of the way in from that end
    (a window with fewer than two mullions gets them at thirds), inside an RC ledge frame as deep as the fin"""
    if fin and len(mull)<2: mull=[x0+(x1-x0)/3,x0+(x1-x0)*2/3]
    with room(r):
        if fin:
            xf=mull[0] if fin=='L' else mull[-1]; t,d=.075*S/2,.64*S; ya,yb=(y-1.2-d,y-1.2) if s>0 else (y+1.2,y+1.2+d)
            # RC ledge frame: ledge slab at floor level, the floor above's ledge over it, a cheek wall at each end of
            # the bay (half a party wall thick, so neighbouring bays meet), and the fin between the slabs
            c=.05*S
            B('white',x0,ya,x1,yb,-.16,-.02,.004,col=False); B('white',x0,ya,x1,yb,2.84,3.0,.004,col=False)
            for a_,b_ in((x0-c,x0),(x1,x1+c)): B('white',a_,ya,b_,yb,-.16,3.0,.004,col=False)
            B('white',xf-t,ya,xf+t,yb,-.02,2.84,.004,col=False)
        for x in [x0]+mull+[x1]: w=2.0 if x in mull else 1.4; B(fm,x-w/2,y-1.2,x+w/2,y+1.2,z0,z1,.003)
        for z in [z0,z1]+([tr] if tr else []): B(fm,x0,y-1.,x1,y+1.,z-.028,z+.028,.003)
        B('glass',x0,y-.1,x1,y+.1,z0,z1,0,skip='-x+x-z+z'+('+y' if s>0 else '-y'),col=False)
@fixed
def side_rail(x,y0,y1,s):
    """Balcony side railing, the same as the front one (white base, clear glass, black top rail): along the balcony's
    side edge x (plan px) from y0 to y1; s=+1 when the balcony lies to +x of the edge, -1 when to -x"""
    xs=lambda a,b:(min(x+s*a,x+s*b),max(x+s*a,x+s*b))
    a,b=xs(-.5,4); B('white',a,y0,b,y1,0,.09,.003)
    a,b=xs(1.6,1.9); B('railg',a,y0,b,y1,.08,1.0,0,skip='-y+y-z+z',col=True)
    a,b=xs(.9,2.6); B('railk',a,y0,b,y1,1.0,1.045,.004)
@fixed
def slider(x0,x1,y0,y1,n):
    """Balcony sliding door between the inner faces of the outer posts (x0..x1) in a frame y0..y1 deep (plan px).
    n=3: one fixed panel and two sliding panels on three tracks, the last parked over the middle one, so the
    right third is open. n=6: two such sets parting at the centre, so the middle third is open."""
    sw,ov,th=.05*S,.05*S,.035*S/2; tr=[y0+(y1-y0)*(i+1)/4 for i in range(3)]
    def panel(a,b,t):
        yc=tr[t]
        for x in(a,b-sw): B('winf',x,yc-th,x+sw,yc+th,.015,2.33,.002)
        B('winf',a+sw,yc-th,b-sw,yc+th,.015,.1,.002); B('winf',a+sw,yc-th,b-sw,yc+th,2.27,2.33,.002)
        B('glass',a+sw,yc-.15,b-sw,yc+.15,.1,2.27,0,skip='-x+x-z+z',col=False)
    def three(a,b,flip):
        w=(b-a+2*ov)/3; st=.22*S; L=[(a,a+w,0),(a+w-ov,a+2*w-ov,1),(a+w-ov+st,a+2*w-ov+st,2)] # parked panel stands a little proud so all three read
        for p,q,t in L: panel(*((a+b-q,a+b-p) if flip else (p,q)),t)
    if n==6: m=(x0+x1)/2; three(x0,m,False); three(m,x1,True)
    else: three(x0,x1,False)
MDW,MDH,MDF=1.0,2.1,.06   # main door: leaf width and height, frame width (m), the same in every unit
@fixed
def main_door(r,xw,yc,s,leaf='dark',handle='pull',hi=True):
    """Closed main door on a wall plane x=xw (plan px), centred at y=yc, room on the +x side when s>0.
    handle: 'pull' (steel D pull) or 'lever' (bronze lever on a black plate), near the high-y end when hi."""
    w,f=MDW*S/2,MDF*S; xs=lambda a,b:(min(xw+s*a,xw+s*b),max(xw+s*a,xw+s*b))
    DOORS.append(_rect(min(xw,xw-s*4),yc-w,max(xw,xw-s*4),yc+w))   # keep-clear zone for Design mode
    with room(r):
        fa,fb=xs(0,2.4); la,lb=xs(0,1.2); pa,pb=xs(1.2,1.6)
        for a,b in((yc-w-f,yc-w),(yc+w,yc+w+f)): B('frame',fa,a,fb,b,0,MDH+MDF,.003,skip='-z')
        B('frameH',fa,yc-w-f,fb,yc+w+f,MDH,MDH+MDF,.003)
        B(leaf,la,yc-w,lb,yc+w,0,MDH,.002)
        yh=yc+(w-.08*S)*(1 if hi else -1); xh=xw+s*1.9
        if handle=='lever':
            tube('bronze',[(X(xh),Y(yh),.95),(X(xh),Y(yh),1.2)],.011); B('p_black',pa,yh-1.5,pb,yh+1.5,.9,1.25,.004)
        else:
            tube('steel',[(X(xw+s*1.6),Y(yh),.9),(X(xw+s*2.2),Y(yh),.9),(X(xw+s*2.2),Y(yh),1.25),(X(xw+s*1.6),Y(yh),1.25)],.011)
@loosef
def pel(r,x0,x1,ya,yb): # curtain pelmet
    with room(r): B('ceil',x0,ya,x1,yb,2.5,2.7,.002,skip='+z-x+x',col=False)
@loosef
def cur(r,x0,x1,y,m='sheer',z1=2.6,sd=0):
    with room(r):
        curtain(X(x0),Y(y),X(x1),Y(y),.015,z1,m,seed=sd)
def vase(m,x,y,z,s,k=0):
    pr=[[(0,0),(.05,0),(.055,.02),(.055,.11),(.045,.13),(.045,.15),(.05,.155)],[(0,0),(.035,0),(.06,.06),(.035,.15),(.02,.2),(.035,.3),(.03,.3)],[(0,0),(.045,0),(.05,.01),(.05,.075),(.035,.085),(.035,.11),(.06,.12),(.06,.19),(.055,.2)]][k]
    lathe(m,[(a*s,z+b*s) for a,b in pr],24,(X(x),Y(y),0),col=False)
def cush(m,x,y,z,w,h,t,rz,tilt,**k):
    with xf(T(x,y,z)@Rz(rz)@Rx(tilt)): pillow(m,w,h,t,**k)
def bottle(x,y,z,m='p_green',s=1.,cap='p_gold',lab='p_cream'):
    c=(X(x),Y(y),0); lathe(m,[(0,z),(.036*s,z),(.038*s,z+.01),(.038*s,z+.17*s),(.03*s,z+.2*s),(.014*s,z+.235*s),(.014*s,z+.3*s),(0,z+.3*s)],16,c,col=False); lathe(cap,[(.0155*s,z+.25*s),(.0155*s,z+.303*s),(0,z+.303*s)],14,c,col=False)
    if lab: lathe(lab,[(.0388*s,z+.06*s),(.0388*s,z+.14*s)],16,c,col=False)
def stool(x,y,rz,m='redlac',s='redlea',h=.64):
    with xf(T(X(x),Y(y))@Rz(rz)):
        slab(s,rrect(-.21,-.2,.21,.2,.12,5),h-.02,h+.02,.012,under=True)
        L=[(-.17,-.16),(.17,-.16),(.17,.16),(-.17,.16)]
        for a,b in L: top=h+.0 if b<0 else h+.25; tube(m,[(a*1.22,b*1.22,0),(a,b,h-.02),(a*1.08,b*1.1,top)],.012,8)
        tube(m,spline([(-.23,-.02,h+.22),(-.2,.16,h+.25),(0,.235,h+.26),(.2,.16,h+.25),(.23,-.02,h+.22)],5),.017,8)
        for z in(.22,): tube(m,[(-.2,-.19,z),(.2,-.19,z),(.2,.19,z),(-.2,.19,z)],.009,6,closed=True)
def blobs(m,c,L,**k):
    for (dx,dy,dz,r,sq) in L:
        th=np.linspace(0,np.pi,11); lathe(m,[(r*np.sin(a),-r*sq*np.cos(a)+c[2]+dz) for a in th],18,(c[0]+dx,c[1]+dy,0),crease=200,col=False)
def flat(mm,poly,x,face=1,uv=None):
    p=np.array(poly); ce=p.mean(0); q=np.vstack([p,p[:1]]); P=np.array([[(x,ce[0],ce[1]),(x,a[0],a[1])] for a in q]); patch(P,mm,np.tile([face,0.,0],(len(q),2,1)),lm=P[...,1:],col=False)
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
def rs(x0,x1,z): slab('walnut',rrect(X(x0),Y(468),X(x1),Y(451),.19,7),z,z+.035,.004)
@fixed
def ac(r,x0,y0,x1,y1,z=2.44,face='+x'):
    with room(r):
        ACS.append([len(PATCH),0,z])   # patch range, so the unit can be pushed back onto its wall after the scene is built
        box('white',X(x0),Y(y0),z,X(x1),Y(y1),z+.27,.03,k=4,col=False); a={'+x':(x1-2.5,y0+1,x1+.1,y1-1),'-x':(x0-.1,y0+1,x0+2.5,y1-1),'-y':(x0+1,min(y0,y1)-.1,x1-1,min(y0,y1)+2.5),'+y':(x0+1,max(y0,y1)-2.5,x1-1,max(y0,y1)+.1)}[face]
        B('p_black',*a,z-.002,z+.022,.002,col=False); B('p_grey',*a,z+.03,z+.034,.001,col=False)
        ACS[-1][1]=len(PATCH)
@fixed
def toilet(x,y,rz,h=.40,tow=False):
    with xf(T(X(x),Y(y))@Rz(rz)): # faces +y local, wall at y=0
        def ol(w,l): return [(w*np.cos(a),.17+(l if np.sin(a)>0 else .17)*np.sin(a)) for a in np.linspace(0,2*np.pi,36,endpoint=False)]
        o1=np.array(ol(.18,.37)); P=[]; 
        for s,z in((.62,.10),(.8,.16),(.95,.27),(1,h-.02),(1,h)): q=o1.copy(); q[:,0]*=s; q[:,1]=q[:,1]*(s if s<1 else 1); P.append(np.c_[q,np.full(len(q),z)])
        P=np.array(P).transpose(1,0,2); P=np.concatenate([P,P[:1]]); patch(P,'ceramic'); slab('ceramic',ol(.183,.375),h,h+.035,.012); slab('ceramic',ol(.183,.375),h+.037,h+.055,.01)
        if tow:
            for i in range(3): blob('towel',(-.14+.01*i,.12,h+.056+i*.045),(.14-.01*i,.38,h+.1+i*.045),.02,n=4,col=False)
@loosef
def bedset(x0,y0,x1,y1,h=.50,base='dark',head=1):
    B(base,x0+2,y0+1.2,x1-2.5,y1-1.2,.08,.22,.006); blob('bed',(X(x0),Y(y1),.2),(X(x1),Y(y0),h-.03),.05,n=8)
    xa,xb=min(X(x0),X(x1)),max(X(x0),X(x1)); blob('bed',(xa+(.5 if x0<x1 and head>0 else .02),Y(y1)-.03,.24),(xb+(.03 if head>0 else -.5),Y(y0)+.03,h+.035),.06,n=22,puff=.02,wr=.004)
@fixed
def ward(x0,y0,x1,y1,n=2,z=2.42,face=-1):
    WARDS.append(_rect(x0,y0,x1+.6,y1)+[round(float(v),3) for v in wd((0,-face,0))[:2]])   # rect + door-side normal (plan y runs opposite to world y)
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
def ribbed(m,x,y0,y1,z0,z1,n,t=2.6,axis='z',face=1):
    for i in range(n):
        if axis=='z': a=z0+(z1-z0)*i/n; b=z0+(z1-z0)*(i+1)/n; blob(m,(min(X(x),X(x+t*face)),Y(y1),a),(max(X(x),X(x+t*face)),Y(y0),b),min(.03,(b-a)*.45),n=4,skip='-x' if face>0 else '+x')
        else: a=y0+(y1-y0)*i/n; b=y0+(y1-y0)*(i+1)/n; blob(m,(min(X(x),X(x+t*face)),Y(b),z0),(max(X(x),X(x+t*face)),Y(a),z1),.02,n=4,skip='-x' if face>0 else '+x')
@loosef
def pillows(L):
    for m_,x,y,z,w,h,t,rz,tl in L: cush(m_,X(x),Y(y),z,w,h,t,rz,tl,col=False)
def table_lamp(x,y,z,k=0):
    if k==0: lathe('p_black',[(0,z),(.05,z),(.05,z+.012),(.018,z+.02),(.018,z+.11),(.05,z+.12),(0,z+.125)],22,(X(x),Y(y),0),col=False); th=np.linspace(.35,np.pi,12); lathe('p_blue',[(.1*np.sin(a)*(1.15),z+.17+-.06*np.cos(a)) for a in th][::1],26,(X(x),Y(y),0),crease=200,col=False); lathe('lamp',[(.026*np.sin(a),z+.155-.026*np.cos(a)) for a in np.linspace(0,np.pi,9)],14,(X(x),Y(y),0),crease=200,col=False)
    else: lathe('p_navy',[(0,z),(.075,z),(.08,z+.02),(.07,z+.12),(.05,z+.14),(0,z+.14)],26,(X(x),Y(y),0),col=False); lathe('glass',[(.05,z+.14),(.1,z+.18),(.115,z+.26),(.11,z+.34)],30,(X(x),Y(y),0),col=False); lathe('lamp',[(.042*np.sin(a),z+.21-.05*np.cos(a)) for a in np.linspace(0,np.pi,11)],16,(X(x),Y(y),0),crease=200,col=False)
    LIGHTS.append(dict(t='pt',p=wp((X(x),Y(y),z+.24)),w=.5,c=(1,.72,.45)))
@fixed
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
@fixed
def shower(x,y,n,up=1.9):
    with xf(T(X(x),Y(y))@Rz(n)): # wall plane y=0, faces -y
        tube('chrome',[(0,-.035,1.0),(0,-.035,up)],.01,10); tube('steel',spline([(.04,-.04,1.02),(.10,-.07,.62),(.14,-.08,1.0),(.03,-.07,up-.18)],8),.007,7); box('chrome',-.12,-.06,.98,.12,-.0,1.03,.012,k=3)
        with xf(T(0,-.09,up-.14)@Rx(-55)): cyl('chrome',0,0,0,.028,.055,20)
@loosef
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
def pil(xb,ya,yb,dp=9.5): B('plaster',xb-dp,ya,xb+.4,yb,0,2.45,.004,skip='-z')
def flare(xb,yc,s): # concave quarter from pilaster edge to back
    R=.10; th=np.linspace(0,np.pi/2,9); cx=X(xb)-R; cyy=yc+s*R; P=[]
    for a in th: P.append([(cx+R*np.sin(a),cyy-s*R*np.cos(a),z) for z in(0,2.42)])
    P=np.array(P); N=np.array([[(-np.sin(a),s*np.cos(a),0)]*2 for a in th]); patch(P,'plaster',N,flip=(s<0))
def niche(xb,ya,yb,shelves,dp=9.5):
    """lit marble niche with bronze shelves on a wall facing west"""
    B('marble',xb-.2,ya,xb+.2,yb,0,2.45,0,skip='+x-y+y-z+z'); flare(xb,Y(ya),-1); flare(xb,Y(yb),1)
    B('plaster',xb-dp,ya,xb,yb,0,.10,.003); area((X(xb-4.5),(Y(ya)+Y(yb))/2,2.4),(.15,0,-1),(0,1,0),(yb-ya)/S*.8,.05,.8)
    for z in shelves:
        B('bronze',xb-dp+1.2,ya,xb,yb,z,z+.03,.004); B('led',xb-.9,ya+3,xb-.5,yb-3,z-.004,z-.0005,0,col=False); B('ledw',xb-dp+1.9,ya+3,xb-dp+2.2,yb-3,z-.003,z-.0005,0,col=False); area((X(xb-1.2),(Y(ya)+Y(yb))/2,z-.01),(-.1,0,-1),(0,1,0),(yb-ya)/S*.75,.03,.45)
@fixed
def washer():
    cy=443.5
    # washer
    B('white',605.8,cy+1,629.2,467,.04,.855,.012); n=28; 
    with xf(T(X(617.5),Y(cy+1),.42)@Rx(90)): lathe('chrome',[(.165,0),(.215,.0),(.21,.022),(.17,.02)][::-1],32); lathe('p_black',[(0,.03),(.1,.026),(.168,.012)][::-1],32)
    B('p_black',617,cy+.7,627.5,cy+1.1,.745,.8,.003,col=False)
    with xf(T(X(612),Y(cy+1),.77)@Rx(90)): cyl('steel',0,0,0,.02,.026,20)
