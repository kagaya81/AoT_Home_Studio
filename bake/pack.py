# lightmap chart packing (shelf) -> writes p['auv'] normalised 0..1
import numpy as np
from scene import *
def pack(dens,SZ=4096,pad=3):
    R=[]
    for p in PATCH:
        if p['mat'] in NOLM: continue
        q=p['lm'].reshape(-1,2).max(0); d=dens*DS(p); w=max(2,int(np.ceil(q[0]*d))+1); h=max(2,int(np.ceil(q[1]*d))+1); rot=h>w; R.append((min(w,h),max(w,h),rot,p))
    R.sort(key=lambda r:(-r[0],-r[1])); x=pad;y=pad;sh=0
    # skyline packer
    sky=[(0,0,SZ)] # x,y,w
    import bisect
    for a,b,rot,p in R:
        w,h=b+2*pad,a+2*pad; best=None
        for i in range(len(sky)):
            X0=sky[i][0]
            if X0+w>SZ: break
            yy=0;j=i;rem=w
            while rem>0: yy=max(yy,sky[j][1]); rem-=sky[j][2]; j+=1
            if best is None or yy+h<best[0]: best=(yy+h,i,X0,yy)
        if best is None or best[0]>SZ: return None
        _,i,X0,yy=best; new=(X0,yy+h,w); j=i; rem=w; keep=None
        while rem>0:
            if sky[j][2]>rem: keep=(sky[j][0]+rem,sky[j][1],sky[j][2]-rem); rem=0
            else: rem-=sky[j][2]
            j+=1
        sky[i:j]=[new]+([keep] if keep else [])
        k=i
        if k+1<len(sky) and sky[k+1][1]==sky[k][1]: sky[k:k+2]=[(sky[k][0],sky[k][1],sky[k][2]+sky[k+1][2])]
        if k>0 and sky[k-1][1]==sky[k][1]: sky[k-1:k+1]=[(sky[k-1][0],sky[k-1][1],sky[k-1][2]+sky[k][2])]
        l=p['lm'].copy(); q=np.maximum(p['lm'].reshape(-1,2).max(0),1e-6); 
        W_,H_=(a,b) if rot else (b,a); u=l[...,0]/q[0]*(W_-1)+.5; v=l[...,1]/q[1]*(H_-1)+.5
        if rot: u,v=v,u
        p['auv']=np.stack([(X0+pad+u)/SZ,(yy+pad+v)/SZ],-1)
    return max(s[1] for s in sky)/SZ
LOW={'winf':.35,'dark':.4,'frame':.6,'frameH':.6,'white':.5,'cab':.75,'cabup':.75,'towel':.5,'ward':.75,'walnut':.7,'wicker':.4,'soil':.4,'umber':.6,'ceramic':.8,'ceil':.7,'redlac':.8,'relief':1.}
def DS(p):
    d=LOW.get(p['mat'],1.)
    if p['mat'] in('frame','frameH','winf') : return d
    return d
for dens in np.arange(150,60,-5):
    u=pack(dens)
    if u: break
print('density',dens,'px/m','fill',u)
