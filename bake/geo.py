import numpy as np
from contextlib import contextmanager
S=42.
OFF=[0,0]; OY=[472]            # plan offset for reused modules, plan pixel that sits at y=0
CUT=[0,0]                      # (plan x, shift): everything west of x sits this many pixels further east than drawn
X=lambda p:(p+OFF[0]+(p+OFF[0]<CUT[0])*(len(XF)==1)*CUT[1]-320)/S     # plan pixels -> metres
Y=lambda p:(OY[0]-p-OFF[1])/S
px=lambda x:(lambda q:q-(q<CUT[0]+CUT[1])*CUT[1])(x*S+320)
py=lambda y:OY[0]-y*S
@contextmanager
def off(dx,dy):
    OFF[0]+=dx; OFF[1]+=dy; yield; OFF[0]-=dx; OFF[1]-=dy
PATCH=[]; ROOM=['living']; XF=[np.eye(4)]
class _Lights(list):
    def append(s,l):   # a lamp on furniture that a bare unit leaves out gives no light either
        if not dropping(): list.append(s,l)
LIGHTS=_Lights()
# Bare shell: furniture and decor are built inside loose(); built-ins (wardrobes, kitchen, bathrooms, doors,
# windows, aircon, ceiling lights) are @fixed and survive inside it. SHOWFLAT=1 rebuilds the furnished showflat.
import os,functools
BARE=os.environ.get('SHOWFLAT')!='1'; MODE=[]
def dropping(): return BARE and bool(MODE) and MODE[-1]=='l'
@contextmanager
def loose():
    MODE.append('l')
    try: yield
    finally: MODE.pop()
@contextmanager
def keep():
    MODE.append('k')
    try: yield
    finally: MODE.pop()
def loose_begin(): MODE.append('l')     # for long inline runs of furniture inside a room block
def loose_end(): MODE.pop()
def fixed(f):
    @functools.wraps(f)
    def g(*a,**k):
        with keep(): return f(*a,**k)
    return g
def loosef(f):
    @functools.wraps(f)
    def g(*a,**k):
        with loose(): return f(*a,**k)
    return g
@contextmanager
def room(r): ROOM.append(r); yield; ROOM.pop()
@contextmanager
def xf(M): XF.append(XF[-1]@M); yield; XF.pop()
def T(x,y,z=0): M=np.eye(4); M[:3,3]=(x,y,z); return M
def Rz(d): a=np.radians(d); M=np.eye(4); M[:2,:2]=[[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]; return M
def Rx(d): a=np.radians(d); M=np.eye(4); M[1:3,1:3]=[[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]; return M
def Ry(d): a=np.radians(d); M=np.eye(4); M[0,0]=np.cos(a);M[0,2]=np.sin(a);M[2,0]=-np.sin(a);M[2,2]=np.cos(a); return M
def nrm(v): return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
NOLM=set(); TILE={}; GRAIN={}
def patch(P,mat,N=None,uv=None,lm=None,flip=False,col=True,dens=1.,rm=None):
    """P: m x n x 3 grid. normals follow du x dv"""
    if dropping() and mat!='ward': return   # wardrobe carcasses are always built in
    P=np.asarray(P,float)
    auto=N is None
    if auto:
        du=np.gradient(P,axis=0) if P.shape[0]>1 else 0; dv=np.gradient(P,axis=1); N=np.cross(du,dv)
        bad=np.linalg.norm(N,axis=-1)<1e-9
        if bad.any() and not bad.all(): N[bad]=nrm(N[~bad].mean(0))
    N=nrm(np.asarray(N,float))
    if auto and flip: N=-N
    if flip: P=P[::-1]; N=N[::-1]; uv=None if uv is None else uv[::-1]; lm=None if lm is None else lm[::-1]
    # fix orientation: geometric normal must agree w/ N
    g=np.cross(P[-1,0]-P[0,0]+P[-1,-1]-P[0,-1],P[0,-1]-P[0,0]+P[-1,-1]-P[-1,0])
    if lm is None:
        a=np.linalg.norm(np.diff(P,axis=0),axis=-1).max(1); b=np.linalg.norm(np.diff(P,axis=1),axis=-1).max(0)
        u=np.r_[0,np.cumsum(a)]; v=np.r_[0,np.cumsum(b)]; lm=np.stack(np.meshgrid(u,v,indexing='ij'),-1)
    else: lm=lm-lm.reshape(-1,2).min(0)
    M=XF[-1]; W=P@M[:3,:3].T+M[:3,3]; NW=N@M[:3,:3].T
    if uv is None:
        # box projection in local space, metres
        ax=np.argmax(np.abs(N.reshape(-1,3).mean(0))); t=TILE.get(mat,1.); t=(t,t) if np.isscalar(t) else t
        Q=W if len(XF)==1 else P
        h,v=[(1,2),(0,2),(0,1)][ax]
        uv=np.stack([Q[...,h],Q[...,v]],-1)
        if GRAIN.get(mat)=='z' and ax!=2: uv=uv[...,::-1]
        if GRAIN.get(mat)=='y' and ax==2: uv=uv[...,::-1]
        uv=uv/np.array(t)
    PATCH.append(dict(P=W,N=nrm(NW),uv=np.asarray(uv,float),lm=lm*dens,mat=mat,room=rm or ROOM[-1],col=col,loose=bool(MODE) and MODE[-1]=='l'))
def box(mat,x0,y0,z0,x1,y1,z1,r=.004,skip='',k=2,fit=None,uvf=None,**kw):
    lo=np.minimum((x0,y0,z0),(x1,y1,z1)).astype(float); hi=np.maximum((x0,y0,z0),(x1,y1,z1)).astype(float)
    r=min(r,(hi-lo).min()*.49); 
    def ts(a):
        if r<=0: return np.array([lo[a],hi[a]])
        e=r*(1-np.tan(np.linspace(np.pi/4,0,k+1))) if k>0 else np.array([0,r])
        return np.r_[lo[a]+e,(hi[a]-e)[::-1]]
    for a in range(3):
        for s in (0,1):
            nm='-+'[s]+'xyz'[a]
            if nm in skip: continue
            b,c=[(1,2),(2,0),(0,1)][a]
            U,V=np.meshgrid(ts(b),ts(c),indexing='ij'); p=np.zeros(U.shape+(3,)); p[...,b]=U;p[...,c]=V;p[...,a]=hi[a] if s else lo[a]
            if r>0:
                inn=np.clip(p,lo+r,hi-r); n=nrm(p-inn); q=inn+r*n
            else: n=np.zeros_like(p); n[...,a]=2*s-1; q=p
            uv=None
            if fit and nm==fit: 
                u=(p[...,b]-lo[b])/(hi[b]-lo[b]); v=(p[...,c]-lo[c])/(hi[c]-lo[c]); uv=np.stack([u,v],-1) if uvf is None else uvf(u,v)
            patch(q,mat,n,uv=uv,flip=(s==0),**kw)
def B(mat,x0,y0,x1,y1,z0,z1,r=.004,**kw): box(mat,X(x0),Y(y0),z0,X(x1),Y(y1),z1,r,**kw)
def lathe(mat,prof,seg=28,c=(0,0,0),crease=40,a0=0,a1=360,**kw):
    prof=np.array(prof,float); d=nrm(np.diff(prof,axis=0)); cuts=[0]
    for i in range(1,len(prof)-1):
        if np.degrees(np.arccos(np.clip((d[i-1]*d[i]).sum(),-1,1)))>crease: cuts.append(i)
    cuts.append(len(prof)-1); th=np.radians(np.linspace(a0,a1,seg+1))
    for i,j in zip(cuts[:-1],cuts[1:]):
        p=prof[i:j+1]; dd=nrm(np.gradient(p,axis=0)); n2=np.stack([dd[:,1],-dd[:,0]],-1)
        P=np.stack([p[:,0,None]*np.cos(th),p[:,0,None]*np.sin(th),p[:,1,None]*np.ones_like(th)],-1)+np.array(c)
        N=np.stack([n2[:,0,None]*np.cos(th),n2[:,0,None]*np.sin(th),n2[:,1,None]*np.ones_like(th)],-1)
        if max(p[:,0])>1e-3 and min(p[:,0])<1e-3: # disc-like: planar chart
            patch(P.transpose(1,0,2),mat,N.transpose(1,0,2),lm=P[...,:2].transpose(1,0,2),**kw)
        else: patch(P.transpose(1,0,2),mat,N.transpose(1,0,2),**kw)
def cyl(mat,x,y,z0,z1,r,seg=20,b=.003,**kw):
    b=min(b,r*.4,(z1-z0)*.4); lathe(mat,[(0,z0),(r-b,z0),(r,z0+b),(r,z1-b),(r-b,z1),(0,z1)],seg,(x,y,0),crease=30,**kw)
def tube(mat,pts,r,seg=8,closed=False,**kw):
    p=np.array(pts,float); 
    if closed: p=np.vstack([p,p[:1]])
    t=nrm(np.gradient(p,axis=0)); up=np.array([0,0,1.]) if abs(t[:,2]).max()<.95 else np.array([.3,1,.1]); a=nrm(np.cross(t,up)); b=np.cross(a,t)
    th=np.linspace(0,2*np.pi,seg+1); N=a[:,None]*np.cos(th)[None,:,None]+b[:,None]*np.sin(th)[None,:,None]
    patch(p[:,None]+r*N,mat,N,**kw)
def spline(pts,n=8):
    p=np.array(pts,float); q=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); o=[]
    for i in range(1,len(q)-2):
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*((2*q[i])+(-q[i-1]+q[i+1])*t+(2*q[i-1]-5*q[i]+4*q[i+1]-q[i+2])*t*t+(-q[i-1]+3*q[i]-3*q[i+1]+q[i+2])*t**3))
    return np.array(o+[p[-1]])
def slab(mat,poly,z0,z1,b=.006,uvm=True,under=True,side=None,**kw):
    """extruded convex-ish outline (n x 2 CCW), star-shaped about centroid"""
    p=np.array(poly,float); c=p.mean(0); p=np.vstack([p,p[:1]]); t=nrm(np.roll(p[:-1],-1,0)-np.roll(p[:-1],1,0)); t=np.vstack([t,t[:1]]); n=np.stack([t[:,1],-t[:,0]],-1)
    zz=lambda q,z:np.c_[q,np.full(len(q),z)]
    q=p-n*b
    side=side or mat
    rows=[(q,z0,(0,-1)),(p,z0+b,(1,0)),(p,z1-b,(1,0)),(q,z1,(0,1))]
    P=np.stack([zz(r[0],r[1]) for r in rows],1); N=np.stack([np.c_[n*r[2][0],np.full(len(n),r[2][1])] for r in rows],1); patch(P,side,N,**kw)
    ring=[np.tile(c,(len(q),1)),c+(q-c)*.5,q]
    for z,s in ((z1,1),(z0,-1)):
        if s<0 and not under: continue
        P=np.stack([zz(r,z) for r in ring],0); N=np.zeros_like(P); N[...,2]=s; patch(P,mat,N,lm=P[...,:2],flip=(s<0),**kw)
def rrect(x0,y0,x1,y1,r,n=6):
    r=min(r,(x1-x0)/2,(y1-y0)/2); o=[]
    for cx,cy,a in ((x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180),(x1-r,y0+r,270)):
        for t in np.radians(np.linspace(a,a+90,n+1)): o.append((cx+r*np.cos(t),cy+r*np.sin(t)))
    return o
def pillow(mat,w,h,t,n=12,fit=True,seam=.012,p=2.6,**kw):
    """pillow in local XZ plane, thickness along Y, centre at origin"""
    u=np.sin(np.linspace(-1,1,n+1)*np.pi/2); U,V=np.meshgrid(u,u,indexing='ij')
    f=np.clip((1-np.abs(U)**p)*(1-np.abs(V)**p),0,1)**.42
    pin=1-.07*(1-np.abs(V)**2)*np.abs(U)**3; pin2=1-.07*(1-np.abs(U)**2)*np.abs(V)**3
    x=U*w/2*pin; z=V*h/2*pin2; wr=1+.035*np.sin(5*U+3*V)*f
    for s in (1,-1):
        P=np.stack([x,-s*(seam/2+(t/2-seam/2)*f*wr),z],-1); uv=np.stack([(U+1)/2,(1-V)/2],-1) if fit else None
        patch(P,mat,uv=uv,flip=(s<0),**kw)
def blob(mat,lo,hi,r,n=10,puff=0,ax=2,skip='',wr=0.,**kw):
    """soft box (mattress, seat cushions): rounded box w/ dense grid + puff of top"""
    lo=np.array(lo,float);hi=np.array(hi,float); r=min(r,(hi-lo).min()*.49)
    def ts(a): e=r*(1-np.tan(np.linspace(np.pi/4,0,5))); m=np.linspace(lo[a]+r,hi[a]-r,n); return np.r_[lo[a]+e[:-1],m,(hi[a]-e[:-1])[::-1]]
    for a in range(3):
        for s in (0,1):
            if '-+'[s]+'xyz'[a] in skip: continue
            b,c=[(1,2),(2,0),(0,1)][a]; U,V=np.meshgrid(ts(b),ts(c),indexing='ij'); p=np.zeros(U.shape+(3,)); p[...,b]=U;p[...,c]=V;p[...,a]=hi[a] if s else lo[a]
            inn=np.clip(p,lo+r,hi-r); nn=nrm(p-inn); q=inn+r*nn
            if puff:
                o=[i for i in range(3) if i!=ax]; g=1.
                for i in o: g=g*(1-(2*(q[...,i]-lo[i])/(hi[i]-lo[i])-1)**4)
                h=(q[...,ax]-lo[ax])/(hi[ax]-lo[ax]); w=0
                if wr: w=wr*(np.sin(q[...,o[0]]*23+np.sin(q[...,o[1]]*9)*2)*np.sin(q[...,o[1]]*17+1)+.6*np.sin(q[...,o[0]]*9+q[...,o[1]]*31))
                q=q.copy(); q[...,ax]+=h*g*(puff+w)
            patch(q,mat,nn if not puff else None,flip=(s==0),**kw)
@loosef
def curtain(x0,y0,x1,y1,z0,z1,mat='sheer',pl=.11,amp=.035,seed=0,**kw):
    L=np.hypot(x1-x0,y1-y0); n=max(8,int(L/pl*10)); s=np.linspace(0,1,n+1); r=np.random.default_rng(seed); d=np.array([(x1-x0)/L,(y1-y0)/L]); nn=np.array([-d[1],d[0]])
    ph=s*L/pl*2*np.pi+.8*np.sin(s*L*2.1+seed)+.5*np.sin(s*L*5.3+2*seed); zz=np.linspace(0,1,5); P=[]
    for k,t in enumerate(zz):
        a=amp*(.8+.35*(1-t)+.15*np.sin(s*L*3+t*2)); o=a*np.sin(ph+.25*(1-t)*np.sin(s*7)); e=.25*a*np.sin(2*ph); P.append(np.c_[x0+d[0]*(s*L+e)+nn[0]*o,y0+d[1]*(s*L+e)+nn[1]*o,np.full(n+1,z0+(z1-z0)*t)])
    patch(np.stack(P,1),mat,uv=np.stack([np.tile(s[:,None]*L,(1,5)),np.tile(zz[None],(n+1,1))],-1),**kw)
def leaves(mat,c,n,rad,size,seed=0,squash=1.,droop=.3):
    r=np.random.default_rng(seed); d=nrm(r.normal(size=(n,3))); R=rad*r.random(n)**.45; p=d*R[:,None]*np.array([1,1,squash])+np.array(c)
    for i in range(n):
        t=nrm(d[i]*.8+r.normal(size=3)*.6-np.array([0,0,droop])); b=nrm(np.cross(t,r.normal(size=3))); nn=np.cross(b,t); L=size*r.uniform(.6,1.2); w=L*.32
        q=[]
        for k,(u,ww) in enumerate(((0,.1),(.35,1),(.7,.75),(1,.05))): 
            m=p[i]+t*L*u-nn*L*.18*u*u; q.append([m-b*w*ww/2+nn*w*.12*ww,m,m+b*w*ww/2+nn*w*.12*ww])
        patch(np.array(q),mat,uv=np.zeros((4,3,2))+r.random(),col=False)
