# loads the unit named by the UNIT environment variable (d1, d3f, d2f, c4s, c2p or c1)
import os
UNIT=os.environ.get('UNIT','d1')
if UNIT=='d1': from scene_d1 import *
elif UNIT=='d3f': from scene_d3f import *
elif UNIT=='c4s': from scene_c4s import *
elif UNIT=='c2p': from scene_c2p import *
elif UNIT=='d2f': from scene_d2f import *
elif UNIT=='c1': from scene_c1 import *
else:
    import importlib; _m=importlib.import_module('scene_'+UNIT); globals().update({k:v for k,v in vars(_m).items() if not k.startswith('__')})
# built-in wardrobes sit tight against the walls behind and beside them. Room modules are shared between units whose rooms
# differ by a few centimetres, so each wardrobe (carcass, doors, filler and door mirrors) slides onto the nearest wall within 20 cm
def _snap_wards():
    import numpy as np
    CS=.005; gw,gh=int(GRID[0]/CS)+1,int(GRID[1]/CS)+1; ins=np.zeros((gh,gw),bool)
    for q in C:
        if q[0]!='out' and q[5]<=.06 and q[6]>1.8:
            xa,xb=sorted((X(q[1]),X(q[3]))); ya,yb=sorted((Y(q[2]),Y(q[4]))); ins[int(round(ya/CS)):int(round(yb/CS)),int(round(xa/CS)):int(round(xb/CS))]=True
    def free(x,y): i,j=int(y/CS),int(x/CS); return 0<=i<gh and 0<=j<gw and ins[i,j]
    def gap(x,y,dx,dy):
        for k in range(41):
            if not free(x+dx*(k*CS+.001),y+dy*(k*CS+.001)): return k*CS
        return None
    bb=lambda p:(p['P'][...,0].min(),p['P'][...,1].min(),p['P'][...,0].max(),p['P'][...,1].max())
    bx=[list(bb(p)) for p in PATCH if p['mat']=='ward' and p['P'][...,2].max()>1]
    while True:
        for i in range(len(bx)):
            for j in range(i+1,len(bx)):
                a,b=bx[i],bx[j]
                if a[0]<=b[2]+.01 and b[0]<=a[2]+.01 and a[1]<=b[3]+.01 and b[1]<=a[3]+.01: bx[i]=[min(a[0],b[0]),min(a[1],b[1]),max(a[2],b[2]),max(a[3],b[3])]; bx.pop(j); break
            else: continue
            break
        else: break
    for x0,y0,x1,y1 in bx:
        if x1-x0<.3 and y1-y0<.3: continue
        F=(.1,.3,.5,.7,.9); side={}
        for k,(dx,dy),pts in (('-x',(-1,0),[(x0,y0+(y1-y0)*f) for f in F]),('+x',(1,0),[(x1,y0+(y1-y0)*f) for f in F]),('-y',(0,-1),[(x0+(x1-x0)*f,y0) for f in F]),('+y',(0,1),[(x0+(x1-x0)*f,y1) for f in F])):
            g=[gap(x,y,dx,dy) for x,y in pts]
            if all(v is not None for v in g): side[k]=min(g)
        d=[0.,0.]
        for a,(n,p_) in enumerate((('-x','+x'),('-y','+y'))):
            if (n in side)!=(p_ in side): d[a]=-side[n] if n in side else side[p_]
        d=[v if abs(v)>.003 else 0. for v in d]
        if not any(d): continue
        e=.03
        for p in PATCH:
            a=bb(p)
            if a[0]>=x0-e and a[1]>=y0-e and a[2]<=x1+e and a[3]<=y1+e: p['P'][...,0]+=d[0]; p['P'][...,1]+=d[1]
        for w in WARDS:
            if w[0]>=x0-e and w[1]>=y0-e and w[2]<=x1+e and w[3]<=y1+e: w[0]+=d[0]; w[2]+=d[0]; w[1]+=d[1]; w[3]+=d[1]
        print(f'wardrobe at {x0:.2f},{y0:.2f} moved {d[0]*100:+.1f} cm x, {d[1]*100:+.1f} cm y')
_snap_wards()
# wall-mounted air-con units: the body's back goes onto the wall behind it (the side opposite the grille), measured at the unit's height
def _snap_acs():
    import numpy as np
    CS=.005; gw,gh=int(GRID[0]/CS)+1,int(GRID[1]/CS)+1
    for a,b,z in ACS:
        if b<=a: continue
        zc=z+.12; ins=np.zeros((gh,gw),bool)
        for q in C:
            if q[0]!='out' and q[5]<=zc<=q[6]:
                xa,xb=sorted((X(q[1]),X(q[3]))); ya,yb=sorted((Y(q[2]),Y(q[4]))); ins[int(round(ya/CS)):int(round(yb/CS)),int(round(xa/CS)):int(round(xb/CS))]=True
        L=[PATCH[i] for i in range(a,b)]; ext=lambda m:(lambda Q:(Q[:,0].min(),Q[:,1].min(),Q[:,0].max(),Q[:,1].max()))(np.vstack([p['P'].reshape(-1,3) for p in L if p['mat']==m]))
        bx=ext('white'); g=ext('p_black')
        # the grille sticks out at the front; the back is the opposite side
        out={'-x':bx[0]-g[0],'+x':g[2]-bx[2],'-y':bx[1]-g[1],'+y':g[3]-bx[3]}; front=max(out,key=out.get)
        back={'-x':'+x','+x':'-x','-y':'+y','+y':'-y'}[front]; dx,dy={'-x':(-1,0),'+x':(1,0),'-y':(0,-1),'+y':(0,1)}[back]
        F=(.15,.5,.85); x0,y0,x1,y1=bx
        pts=[(x0 if dx<0 else x1,y0+(y1-y0)*f) for f in F] if dx else [(x0+(x1-x0)*f,y0 if dy<0 else y1) for f in F]
        def gap(x,y):
            for k in range(41):
                u,v=x+dx*(k*CS+.001),y+dy*(k*CS+.001); i,j=int(v/CS),int(u/CS)
                if not(0<=i<gh and 0<=j<gw and ins[i,j]): return k*CS
            return None
        gs=[gap(x,y) for x,y in pts]
        if any(v is None for v in gs): print(f'air-con at {x0:.2f},{y0:.2f}: no wall behind within 20 cm'); continue
        d=min(gs)
        if d<=.003: continue
        for p in L: p['P'][...,0]+=dx*d; p['P'][...,1]+=dy*d
        print(f'air-con at {x0:.2f},{y0:.2f} moved {d*100:.1f} cm back ({back})')
_snap_acs()
OUT=f'../viewer/pub/{UNIT}/'; os.makedirs(OUT,exist_ok=True)
if __name__=='__main__':
    print(len(PATCH),sum((p['P'].shape[0]-1)*(p['P'].shape[1]-1)*2 for p in PATCH),'tris'); A=0
    from collections import Counter; c_=Counter(); a_=Counter()
    for p in PATCH:
        t=(p['P'].shape[0]-1)*(p['P'].shape[1]-1)*2; c_[p['mat']]+=t
        if p['mat'] not in NOLM: q=p['lm'].reshape(-1,2).max(0); a_[p['mat']]+=q[0]*q[1]
    print(c_.most_common(14)); print(sum(a_.values()),a_.most_common(14)); print(len({(p['mat'],p['room']) for p in PATCH}),'batches')
    print(sum(p['mat'] not in M for p in PATCH))

