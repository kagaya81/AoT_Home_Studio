# geometry + nav grid + material table -> viewer/pub/<unit>
import sys,json,cv2,os
import pack as pk; pk.pack(float(os.environ.get('DENS',100)),4096)
from bl import *
v,t=sign() if UNIT in('d1','d3f') and not BARE else (np.zeros((3,3)),np.array([[0,1,2]]))  # the neon words belong to D1 and D3F
v0=v[t].reshape(-1,3); nn=np.repeat(nrm(np.cross(v[t][:,1]-v[t][:,0],v[t][:,2]-v[t][:,0])),3,0)
groups={}
for p in PATCH: groups.setdefault((p['room'],p['mat'],p.get('go',()),p.get('st',())),[]).append(p)
bb=[]; lo=np.array([-1.,-1.,-.5]); span=SPAN
out=bytearray(); tab=[]; tv=0;ti=0
def emit(r,m,V,N,U,L,I,go=(),st=()):
    global tv,ti
    assert len(V)<4e6; q=np.round((V-lo)/span*65535).astype('<u2'); q=np.c_[q,np.zeros(len(q),'<u2')].astype('<u2'); n=np.c_[np.round(N*127),np.zeros(len(N))].astype('i1')
    l=np.round(np.clip(L,0,1)*65535).astype('<u2'); small=len(V)<65536; ix=I.astype('<u2' if small else '<u4')
    while len(out)%4: out.append(0)
    o=len(out); out.extend(q.tobytes()); out.extend(n.tobytes()); out.extend(U.astype('<f4').tobytes()); out.extend(l.tobytes()); out.extend(ix.tobytes())
    tab.append(dict(r=r,m=m,o=o,v=len(V),i=int(ix.size),w=2 if small else 4,c=[round(float(x),3) for x in V.mean(0)],lo=[round(float(x),3) for x in V.min(0)],hi=[round(float(x),3) for x in V.max(0)],**(dict(go=list(go)) if go else {}),**(dict(st=list(st)) if st else {}))); tv+=len(V); ti+=ix.size
MIRS=[]
for (r,m,go,st),ps in sorted(groups.items()):
    sets=[ps] if not M[m].get('mirror') else [[p] for p in ps]
    for ps_ in sets:
        V=[];N=[];U=[];L=[];I=[];o=0
        for p in ps_:
            P=p['P']; a,b=P.shape[:2]; i=np.arange(a*b).reshape(a,b); A,B_,C_,D_=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(); f=np.c_[A,B_,C_,A,C_,D_].reshape(-1,3)
            Q=P.reshape(-1,3); g=np.cross(Q[f[:,1]]-Q[f[:,0]],Q[f[:,2]]-Q[f[:,0]]); ar=np.linalg.norm(g,axis=1); nv=p['N'].reshape(-1,3)
            if (g*nv[f[:,0]]).sum()<0: f=f[:,::-1]
            f=f[ar>1e-10]; V.append(Q);N.append(nv);U.append(p['uv'].reshape(-1,2));L.append(p['auv'].reshape(-1,2) if 'auv' in p else np.zeros((len(Q),2)));I.append(f+o);o+=len(Q)
        emit(r,m,np.vstack(V),np.vstack(N),np.vstack(U),np.vstack(L),np.vstack(I).ravel(),go,st)
if UNIT in('d1','d3f') and not BARE: emit('bed2','sign',v0,nn,np.zeros((len(v0),2)),np.zeros((len(v0),2)),np.arange(len(v0)))
import base64 as b64
json.dump(dict(encoding='base64',bytes=len(out),data=b64.b64encode(bytes(out)).decode()),open(OUT+'geometry.json','w'))
# nav grid 5cm
CS=.05; W,H_=int(GRID[0]/CS),int(GRID[1]/CS); g=np.zeros((H_,W),np.uint8)
inside=np.zeros_like(g)
for q in C:
    if q[0]!='out' and q[5]<=.06 and q[6]>1.8: cv2.rectangle(inside,(int(round(X(q[1])/CS)),int(round(Y(q[4])/CS))),(int(round(X(q[3])/CS))-1,int(round(Y(q[2])/CS))-1),1,-1)
cg={}   # what blocks walking, kept apart for pieces that come and go with a hackable wall
for p in PATCH:
    if not p['col']: continue
    t=g if 'go' not in p and 'st' not in p else cg.setdefault((p.get('go',()),p.get('st',())),np.zeros_like(g))
    P=p['P']; 
    if P[...,2].max()<.1 or P[...,2].min()>1.75: continue
    a,b=P.shape[:2]
    for i in range(a-1):
        for j in range(b-1):
            q=P[[i,i+1,i+1,i],[j,j,j+1,j+1]]
            if q[:,2].max()<.1 or q[:,2].min()>1.75: continue
            cv2.fillPoly(t,[np.round(q[:,:2]/CS*16-8).astype(np.int32)],1,shift=4)
g0=g.copy()
for (go_,st_),t in cg.items():
    if not go_: g|=t
walk=(inside==1)&(g==0)
rad=.12; k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*int(round(rad/CS))+1,)*2); er=cv2.erode(walk.astype(np.uint8),k)
n,lab,st,ce=cv2.connectedComponentsWithStats(er,connectivity=4)
start=lab[int(Y(START[1])/CS),int(X(START[0])/CS)]; nav=lab==start
print('comps',[(i,st[i][4]) for i in range(n)],'start',start)
rooms={}
HT=dict(corridor=HC,mbath=HC,bath2=HC,wc=HC,kitchen=HC,hs=2.6,living=H,balcony=H)
for r,(a,b,c_,d) in RC.items():
    s_=nav[int(Y(d)/CS):int(Y(b)/CS),int(X(a)/CS):int(X(c_)/CS)].mean(); print(r,'walk frac',round(float(s_),2)); rooms[r]=dict(lo=[round(X(a),3),round(Y(d),3),0],hi=[round(X(c_),3),round(Y(b),3),HT.get(r,2.7)],p=[round(X(PC[r][0]),3),round(Y(PC[r][1]),3),1.45])
vs=np.where(nav[::-1],255,0).astype(np.uint8); vs=cv2.resize(np.where(walk[::-1],90,0).astype(np.uint8)|vs,None,fx=3,fy=3,interpolation=0); cv2.imwrite(f'nav_{UNIT}.png',vs)
bits=np.packbits(nav.ravel()).tobytes(); import base64
mt={n:{k:v for k,v in m.items() if v is not None} for n,m in M.items() if any(x['m']==n for x in tab)}
pts=[dict(p=[round(l['p'][0],2),round(l['p'][1],2),round(l['p'][2],2)]) for l in LIGHTS if l['t']=='spot']
# planning studio: floor of each room (carved boxes at floor level, world metres), doors, wardrobe fronts, fixed fittings
areas={}
for q in C:
    if q[0]!='out' and q[5]<=.06 and q[6]>1.8: areas.setdefault(q[0],[]).append([round(X(q[1]),3),round(Y(q[4]),3),round(X(q[3]),3),round(Y(q[2]),3)])
studio=dict(areas=areas,doors=DOORS,wards=WARDS,fix=base64.b64encode(np.packbits((g>0).ravel()).tobytes()).decode())
hk={}
if HACK:
    pack=lambda a:base64.b64encode(np.packbits(a.ravel()).tobytes()).decode(); wr=lambda h:[round(X(h[2]),3),round(Y(h[5]),3),round(X(h[4]),3),round(Y(h[3]),3)]
    hk=dict(hack=dict(walls=[dict(id=w,rooms=list(rs),r=wr(next(h for h in HACK if h[0]==(w,))),door=sum(c==(w,) for c in DOORC),ward=sum(c==(w,) for c in WARDC),ac=sum(c==(w,) for c in ACC)) for w,rs in HACKW],
        cells=[dict(ids=list(h[0]),room=h[1],r=wr(h)) for h in HACK],col=[dict(go=list(a),st=list(b),i=np.flatnonzero(t.ravel()).tolist()) for (a,b),t in cg.items()],
        fix=pack(g0>0),start=[round(X(START[0]),3),round(Y(START[1]),3)],doors=[list(c) for c in DOORC],wards=[list(c) for c in WARDC]))
json.dump(dict(**hk,lit=False,lo=lo.tolist(),span=span,parts=tab,mats=mt,rooms=rooms,nav=dict(w=W,h=H_,cs=CS,b=base64.b64encode(bits).decode(),wall=base64.b64encode(np.packbits(inside.ravel()).tobytes()).decode()),studio=studio),open(OUT+'unit.json','w'),separators=(',',':'))
print(len(out)/1e6,'MB',tv,ti//3,len(tab))
