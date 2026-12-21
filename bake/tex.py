import numpy as np, cv2
import os
OUT='tex/'; os.makedirs('tex',exist_ok=True); os.makedirs('../viewer/pub/t',exist_ok=True)
def noise(h,w,beta=2.,seed=0,lo=1,hi=1e9,ax=1.,ay=1.):
    r=np.random.default_rng(seed)
    f=np.fft.rfft2(r.standard_normal((h,w)).astype(np.float32))
    fy=np.fft.fftfreq(h)[:,None]*h*ay; fx=np.fft.rfftfreq(w)[None]*w*ax
    k=np.sqrt(fx*fx+fy*fy); k[0,0]=1
    f*=np.where((k>=lo)&(k<=hi),k**(-beta/1.),0)
    n=np.fft.irfft2(f,(h,w)); n-=n.mean(); return (n/(n.std()+1e-9)).astype(np.float32)
def warp(img,dx,dy):
    h,w=img.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32)
    return cv2.remap(img,(x+dx.astype(np.float32)),(y+dy.astype(np.float32)),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def C(s): return np.array([int(s[i:i+2],16) for i in (1,3,5)],np.float32)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def mix(a,b,t): 
    t=t[...,None] if t.ndim==2 else t
    return a*(1-t)+b*t
def save(n,im,q=88):
    im=np.clip(im,0,255).astype(np.uint8)
    cv2.imwrite(OUT+n+'.png',im[...,::-1]); cv2.imwrite('../viewer/pub/t/'+n+'.webp',im[...,::-1],[cv2.IMWRITE_WEBP_QUALITY,q])
    print(n,im.shape,im.reshape(-1,3).mean(0).round())
def const(h,w,c): return np.ones((h,w,3),np.float32)*C(c)
def pile(h,w,s,amt=10): # tufted yarn texture
    n=noise(h,w,.0,s,lo=h/6); m=noise(h,w,.6,s+1,lo=12); return (n*amt*.55+m*amt*.5)[...,None]

# living rug : 2.74m x 7.2m
def patch_rug(n,h,w,pal,seed,bias=None,scale=1.,pileamt=9):
    a=np.concatenate if 0 else None
    out=const(h,w,pal[0][0]); dx=noise(h,w,1.7,seed+50)*w*.03; dy=noise(h,w,1.7,seed+51)*w*.03
    fr=noise(h,w,1.0,seed+90,lo=20,ay=w/h)
    for i,(c,cov,sc,ay) in enumerate(pal[1:]):
        f=noise(h,w,1.8,seed+i*7,lo=max(1,sc*scale),ay=min(1,ay*1.35)*w/h)
        f=warp(f,dx,dy)+.16*fr+.1*np.sign(np.sin(noise(h,w,1.2,seed+i+200,lo=8)*3))
        if bias is not None and i in bias: f=f+bias[i]
        th=np.quantile(f,1-cov); m=ss(th-.05,th+.05,f)
        e=np.exp(-((f-th)/.1)**2)*.22          # carved outline
        tone=1+.07*noise(h,w,1.2,seed+300+i,lo=6)
        out=mix(out,C(c)*tone[...,None],m)*(1-e[...,None]*.6)
    out+=pile(h,w,seed+400,pileamt); save(n,out,84)
h,w=2560,1024
yy=np.linspace(0,1,h)[:,None]*np.ones((1,w)); xx=np.linspace(0,1,w)[None]*np.ones((h,1))
rb=.9*np.exp(-((yy-.16)/.12)**2)+.8*np.exp(-((yy-.92+.2*xx)/.12)**2)+.7*np.exp(-((yy-.36-.2*xx)/.07)**2)-.4
patch_rug('rug_living',h,w,[('#8f9ba0',),('#c9c3b4',.42,3,1),('#6f8793',.34,4,1),('#a9b6b8',.22,5,1),('#d9c9a6',.17,5,1),('#b5532f',.20,3,1),('#8e2f22',.075,5,1),('#cf8a4a',.07,7,1),('#33434f',.07,8,1)],11,{4:rb,5:rb,6:rb*.8,1:(yy-.5)*.6})
patch_rug('rug_master',1280,1024,[('#a98a5c',),('#b8622a',.36,3,.6),('#57737c',.34,3,.6),('#d8c49c',.2,5,.5),('#c98a33',.18,5,.5),('#2e4450',.11,7,.5),('#8c3b1c',.12,7,.5)],70)
patch_rug('rug_bed4',1024,1024,[('#cfc8ba',),('#a7a197',.36,5,.6),('#ebe6da',.3,6,.6),('#8b877f',.13,9,.5)],120,pileamt=12)
# swirl rug bed2
h=w=1024; y,x=np.mgrid[0:h,0:w].astype(np.float32)/w
f=noise(h,w,2.3,5)*.5+x*1.2+noise(h,w,1.9,8)*.12; f=warp(f,noise(h,w,2.,6)*60,noise(h,w,2.,7)*60)
p=[C(c) for c in ('#e4d3b4','#c8793c','#ead9bd','#a4532a','#d9a868','#efe4cf','#8f5a37','#d8c3a0')]
t=(f*7)%8; i=np.floor(t).astype(int); fr=ss(.8,1,t-i)
P=np.array(p); out=mix(P[i%8],P[(i+1)%8],fr); out*=(1-.14*np.exp(-((t-i-.9)/.06)**2))[...,None]; save('rug_bed2',out+pile(h,w,3,9),85)
# concentric pebble lines bed3
o=const(h,w,'#e6ddcd'); r=np.random.default_rng(4); pts=r.random((16,2)); d=np.full((h,w),9.,np.float32); 
for px,py in pts:
    q=np.sqrt((x-px)**2*1.0+(y-py)**2*1.9); d=np.minimum(d,q)
l=np.abs(((d*24)%1)-.5); o=mix(o,C('#b7a58c'),ss(.13,.05,l)*.85); save('rug_bed3',o+pile(h,w,6,9),86)
# fluffy bath rug
save('fluff',const(512,512,'#b9b4ac')+ (noise(512,512,.9,9,lo=6)*22)[...,None],82)
# oak planks: tile 1.6m(len x) x 1.2m
h,w=1024,1536; o=np.zeros((h,w,3),np.float32); n=8; ph=h//n; r=np.random.default_rng(2)
for i in range(n):
    s=r.integers(0,9999); g=noise(ph,w,1.1,s,lo=2,ax=9,ay=.35); k=noise(ph,w,1.8,s+1,lo=1,ax=5,ay=.7); fi=noise(ph,w,.3,s+2,lo=30,ax=14,ay=.4)
    v=1+.035*g+.045*k+.018*fi+r.uniform(-.045,.045); b=C('#d2b78f')*v[...,None]*np.array([1,1-.01*r.random(),1-.04*r.random()])
    cut=r.integers(0,w); v2=r.uniform(-.05,.05); L=slice(cut,w); b[:,L]*=1+v2
    b[:,cut:cut+3]*=.72; b[:2]*=.76; b[-1:]*=.85; o[i*ph:(i+1)*ph]=b
save('oak',o,86)
# vinyl planks for the bare shell: light greige oak look, 18 cm boards (tile 1.5 m x 1.44 m), faint bevels
h,w=1024,1536; o=np.zeros((h,w,3),np.float32); n=8; ph=h//n; r=np.random.default_rng(7)
for i in range(n):
    s=r.integers(0,9999); g=noise(ph,w,1.1,s,lo=2,ax=9,ay=.35); k=noise(ph,w,1.8,s+1,lo=1,ax=5,ay=.7); fi=noise(ph,w,.3,s+2,lo=30,ax=14,ay=.4)
    v=1+.03*g+.035*k+.015*fi+r.uniform(-.03,.03); b=C('#d3c6b4')*v[...,None]*np.array([1,1-.008*r.random(),1-.02*r.random()])
    cut=r.integers(0,w); b[:,cut:]*=1+r.uniform(-.035,.035); b[:,cut:cut+2]*=.8; b[:2]*=.84; b[-1:]*=.9; o[i*ph:(i+1)*ph]=b
save('vinyl',o,86)
# walnut, pale wood
def wood(n,c,seed,amp=.1):
    a=noise(512,1024,1.2,seed,lo=2,ax=8,ay=.4);b=noise(512,1024,1.9,seed+1,ax=4,ay=.8);save(n,C(c)*(1+amp*a+amp*.8*b)[...,None],84)
wood('walnut','#4f3c32',20,.13); wood('paleoak','#d9b483',24,.06); wood('taupewood','#8b7a6b',28,.06)
# marble niches (panda / blue-grey with black + gold veins)
def marble(n,base,vs,seed,h=1024,w=1024,cl='#b9bcc0',ca=.5):
    q=noise(h,w,1.7,seed); o=const(h,w,base); o=mix(o,C(cl),ss(-.6,1.8,q)*ca); o=o*(1+.02*noise(h,w,1.,seed+3,lo=10))[...,None]
    for i,(c,fq,wd,a) in enumerate(vs):
        f=noise(h,w,2.6,seed+10+i,lo=fq)+.05*noise(h,w,1.5,seed+80+i,lo=12); f=warp(f,noise(h,w,2.1,seed+30+i,lo=3)*22,noise(h,w,2.1,seed+31+i,lo=3)*22); wd=wd*.55
        m=np.exp(-np.abs(f/wd)**1.2)*ss(-.7,1.1,noise(h,w,1.8,seed+60+i)); o=mix(o,C(c),np.clip(m*a,0,1))
    save(n,o,87)
marble('marble',"#dcdad6",[('#8f969c',2,.10,.75),('#a08a68',3,.05,.6),('#5d6770',4,.05,.6),('#16191d',1,.085,1.0),('#f4f2ee',4,.08,.6)],41)
marble('marble2',"#eceae6",[('#9c98a2',2,.09,.7),('#77727c',4,.04,.7),('#b9a58c',4,.05,.4)],77,cl='#d6d4d6',ca=.6)
# distressed metallic plaster
h=w=1024; a=noise(h,w,.75,31,lo=3,ay=.25,ax=1.); b=noise(h,w,.6,33,lo=3,ay=1.,ax=.25); c=noise(h,w,1.5,35,lo=2)
m=ss(.0,1.7,a*.6+b*.6+c*.7); o=mix(const(h,w,'#b9ab97'),C('#e0d8cb'),ss(-1.6,.4,a*.5+b*.5+c*.4)); o=mix(o,C('#94795a'),m*.6); save('plaster',o,85)
# wallpaper linen
h=w=512; v=noise(h,w,.3,51,lo=20,ax=.3,ay=6); u=noise(h,w,.3,52,lo=20,ax=6,ay=.3); save('linen',const(h,w,'#cdc3ba')*(1+.02*v+.014*u)[...,None],86)
# striated wallpaper bed4 (2m tile)
h=w=1024; a=noise(h,w,1.15,61,lo=3,ax=4.5,ay=.7); b=noise(h,w,.5,62,lo=20,ax=3); m=ss(-.5,.9,a+.2*b); o=mix(const(h,w,'#a3978a'),C('#ddd6cb'),m)*(1+.025*b)[...,None]; o*=(1-.05*(np.mgrid[0:h,0:w][0]%8<1))[...,None]; save('striated',o,84)
# tiles with grout: 1.2 x1.2m, two rows of 0.6 running
def tile(n,c,seed,vein=.35,vc='#efece6',dk='#8d867e',g='#8c857d',split=True,amp=.05):
    h=w=1024; a=noise(h,w,1.5,seed,lo=2); f=warp(noise(h,w,2.5,seed+1,lo=3)+.04*noise(h,w,1.4,seed+3,lo=12),noise(h,w,1.4,seed+5,lo=3)*14,noise(h,w,1.4,seed+6,lo=3)*14)
    o=const(h,w,c)*(1+amp*a+.012*noise(h,w,.4,seed+2,lo=20))[...,None]; o=mix(o,C(vc),np.exp(-np.abs(f/.028))*vein*ss(0,1.2,noise(h,w,1.8,seed+9)));
    o=mix(o,C(dk),np.exp(-np.abs((f+.8)/.03))*vein*.8*ss(0,1.2,noise(h,w,1.8,seed+8)))
    k=3
    if split:
        for yy in (0,512): o[yy:yy+k]=o[yy:yy+k]*.4+C(g)*.6
        o[:512,:k]=o[:512,:k]*.4+C(g)*.6; o[512:,512:512+k]=o[512:,512:512+k]*.4+C(g)*.6
    else: o[:k]=o[:k]*.5+C(g)*.5; o[:,:k]=o[:,:k]*.5+C(g)*.5
    save(n,o,86)
tile('stone','#aaa5a0',81,.5,amp=.03); tile('floor_tile','#cfc9c0',91,.2,split=False,amp=.025,g='#aaa49b'); tile('tile_beige','#cbbdac',95,.0,amp=.012,g='#a39584')
tile('quartz','#d8d2c9',99,.25,split=False,amp=.02,g='#d0cac1')
# fabrics
def boucle(n,c,s,amt): 
    a=noise(512,512,.45,s,lo=22,hi=110); save(n,const(512,512,c)*(1+amt*a)[...,None],84)
boucle('boucle','#ddd6ca',101,.075); boucle('velvet','#ffffff',102,.02)
h=w=512; y,x=np.mgrid[0:h,0:w]; wv=.5+.5*np.sin(x*2*np.pi/8)*np.sin(y*2*np.pi/8); save('weave',const(h,w,'#ffffff')*(.86+.12*wv+.018*noise(h,w,.5,103,lo=8))[...,None],84)
h=w=512; f=(np.arange(w)[None]/w*3+np.arange(h)[:,None]/h*1.2+noise(h,w,2.,104)*.12)%1
o=const(h,w,'#d9d0c2'); o=mix(o,C('#26324a'),ss(.0,.03,f)*ss(.5,.47,f)); o=mix(o,C('#a9825e'),ss(.62,.64,f)*ss(.74,.72,f)); save('cush_stripe',o*(.93+.05*wv)[...,None],84)
o=const(h,w,'#e2dac9'); r=np.random.default_rng(9)
for i in range(34):
    c=r.random(2)*512; an=r.uniform(0,6.28); L=r.uniform(40,95); col=[(96,106,74),(58,66,54),(181,164,92),(140,140,120)][r.integers(4)]
    for sx in(-512,0,512):
        cv2.ellipse(o,(int(c[0])+sx,int(c[1])),(int(L),int(L*.22)),np.degrees(an),0,360,col,-1,cv2.LINE_AA); e=(np.cos(an)*L,np.sin(an)*L); cv2.line(o,(int(c[0]-e[0])+sx,int(c[1]-e[1])),(int(c[0]+e[0])+sx,int(c[1]+e[1])),(225,218,200),2,cv2.LINE_AA)
save('cush_leaf',o*(.93+.05*wv)[...,None],84)
g=noise(h,w,.2,110,lo=30)
P=np.array([C(c) for c in('#3b3a3f','#b98a3a','#8c5a52','#cfc6b4','#55606b','#7c6a35')]); k=noise(h,w,.7,111,lo=26,hi=80); idx=np.clip(((k+1.6)/3.2*6),0,5.99).astype(int); save('cush_knit',P[idx]*(.8+.2*wv)[...,None],84)
o=const(h,w,'#d59a3c'); 
for i in range(60):
    c=r.random(2)*512; cv2.ellipse(o,(int(c[0]),int(c[1])),(int(r.uniform(9,22)),int(r.uniform(6,14))),r.uniform(0,180),0,360,(52,34,24),-1,cv2.LINE_AA)
save('cush_spot',o*(.9+.06*wv+.04*g)[...,None],84)
boucle('teal','#2f5566',120,.09)
# abstract art
h,w=512,512; o=const(h,w,'#ece6da'); 
for c,s,q in(('#c9694a',131,.8),('#2f4b57',133,.85),('#d9b36a',135,.88)): 
    f=noise(h,w,2.4,s); o=mix(o,C(c),ss(0,.03,f-np.quantile(f,q)))
save('art1',o*(1+.02*g)[...,None],86)
o=const(h,w,'#d8d4cc'); f=noise(h,w,2.,141,ax=2.5); Y=np.arange(h)[:,None]/h
for i,c in enumerate(('#b9bcbc','#8f999c','#66757a','#46535a','#2f3a40')): o=mix(o,C(c),ss(0,.02,Y-(.38+i*.12)+f*(.07-.008*i)*.8))
save('art2',o,86)
# ---------------- Type C4S: lime-washed walls, travertine, pale carpets, grey oak, graphic fabrics
h=w=1024; a=noise(h,w,1.5,201,lo=2); b=noise(h,w,.8,203,lo=14); save('limewash',const(h,w,'#cdc4bc')*(1+.030*a+.012*b)[...,None],86)
a=noise(h,w,1.25,211,lo=4,ax=6.,ay=.45); b=noise(h,w,.5,212,lo=24,ax=3.,ay=.5); f=warp(noise(h,w,1.2,214,lo=5,ax=7.,ay=.5),noise(h,w,1.5,215,lo=3)*9,np.zeros((h,w)))
o=mix(const(h,w,'#cfc0ad'),C('#e9dfd1'),ss(-1.2,1.1,a)); o=mix(o,C('#a88f76'),ss(1.2,2.4,f)*.55)*(1+.02*b)[...,None]
pit=noise(h,w,.75,216,lo=18,ax=2.6,ay=.8)+.8*noise(h,w,1.2,217,lo=3,ax=5.,ay=.6); o=mix(o,C('#6b5644'),ss(2.75,3.3,pit)*.85); save('travertine',o,87)
def flow_rug(n,h,w,base,cols,seed,ax,ay,lines,pa):
    o=const(h,w,base); dx=noise(h,w,1.8,seed+50)*w*.05; dy=noise(h,w,1.8,seed+51)*w*.05
    for i,(c,cov,lo_) in enumerate(cols):
        f=warp(noise(h,w,1.9,seed+i*7,lo=lo_,ax=ax,ay=ay),dx,dy)+.12*noise(h,w,.9,seed+90+i,lo=18); th=np.quantile(f,1-cov); o=mix(o,C(c)*(1+.05*noise(h,w,1.1,seed+200+i,lo=8))[...,None],ss(th-.22,th+.22,f)*.9)
    for i,(c,wd,lo_) in enumerate(lines):
        f=warp(noise(h,w,2.6,seed+300+i,lo=lo_,ax=ax,ay=ay),dx,dy); g_=np.gradient(f); m=np.exp(-(f/(np.hypot(*g_)*wd+1e-4))**2)*ss(-.9,.6,noise(h,w,1.8,seed+330+i)); o=mix(o,C(c),np.clip(m,0,1)*.85)
    save(n,o+pile(h,w,seed+400,pa),85)
h,w=2304,1152; yy=np.linspace(0,1,h)[:,None]*np.ones((1,w)); xx=np.linspace(0,1,w)[None]*np.ones((h,1))  # broad worn bands
ed=.035*noise(h,w,1.9,520,lo=1,ax=1.,ay=1.2)+.010*noise(h,w,1.0,521,lo=12,ay=.5); wr=noise(h,w,.75,523,lo=16,ax=1.,ay=.45)+.8*noise(h,w,1.4,524,lo=3)
o=mix(const(h,w,'#d6ccbe'),C('#e6dfd2'),ss(-.9,1.2,noise(h,w,1.8,525,lo=2)))
for c,y0_,hw,sl,k in (('#b59f88',.16,.022,.05,.9),('#a39b93',.30,.05,-.06,.55),('#8f745a',.43,.016,.04,.95),('#c3b19b',.55,.06,-.03,.7),('#9c8166',.70,.026,-.07,.9),('#a8a098',.84,.045,.05,.55),('#7d6450',.93,.012,.03,.8)):
    d=np.abs(yy+sl*(xx-.5)+ed-y0_); o=mix(o,C(c),ss(hw,hw*.55,d)*ss(-1.3,.5,wr)*k)
o=mix(o,C('#efe9dd'),ss(1.0,2.2,wr)*.6); save('rug_c4l',o+pile(h,w,920,10),85)
flow_rug('rug_c4m',1408,1024,'#ddd3c3',[('#e8e0d3',.4,3),('#cdbfaa',.2,4)],560,1.,.8,[('#8a6a3f',6,2),('#5d4a3a',4,3),('#b08b52',5,3)],9)
wood('greyoak','#c2af9d',36,.05); wood('creamwood','#e2d8ca',40,.016)
h=w=512; y,x=np.mgrid[0:h,0:w].astype(np.float32)/w
o=const(h,w,'#efe9de')  # nested arches under a low sun
for i,c_ in enumerate(('#8d4a33','#c08a63','#2f4a52','#d9c7ab','#6c6a58')):
    R=.36-.062*i; d=np.where(y<.66,np.hypot(x-.56,y-.66),np.abs(x-.56)); m=ss(R,R-.004,d)*(y<.90); o=mix(o,C(c_)*(.93+.07*np.sin(d*330))[...,None],m)
o=mix(o,C('#cf9a3f'),ss(.085,.081,np.hypot(x-.24,y-.20)))
save('art3',o,88)
o=const(h,w,'#2d3230'); 
for i in range(4):
    for j in range(6):
        u=x*4-i-.5; v=y*6-j-.5; o=mix(o,C(('#8d8f82','#c8bda6')[(i+j)%2]),ss(.5,.47,np.abs(u)*1.02+np.abs(v)*.55)*ss(.02,.04,np.abs(u)))
save('cush_geo',o*(.92+.06*wv)[...,None],85)
f=noise(h,w,1.3,591,lo=6); o=mix(const(h,w,'#e4ddd0'),C('#24384f'),ss(.55,.62,f)); o=mix(o,C('#9aa3a6'),ss(-.7,-.78,f)); save('cush_ink',o*(.92+.06*wv)[...,None],85)
f=np.sin((x*1.0+.06*np.sin(y*14)+.02*noise(h,w,1.6,595,lo=3))*60); save('zebra',mix(const(h,w,'#f1ece2'),C('#1d1b1a'),ss(-.05,.15,f+.5*np.sin(y*9))),84)
save('throw',mix(const(h,w,'#7f898c'),C('#b4b5b0'),ss(-.8,1.1,noise(h,w,.35,597,lo=20,ax=5.,ay=.6)))*(.82+.2*wv)[...,None],84)
# ---------------- Type C2P: swirl-band living carpet, grey marbled bedroom carpet, leaf and giraffe mural, woven wallcovering
h,w=2304,1152
f=noise(h,w,3.2,701,lo=1,hi=5,ax=1.,ay=.5)+.06*noise(h,w,2.4,702,lo=4,hi=9)
g=np.gradient(f); gm=np.hypot(*g)+1e-5; K=1.1; ph=f*K; fr=ph-np.floor(ph)
d=np.abs(fr-.5)/(gm*K)          # pixel distance to the band centre line
wd=13+12*ss(-1,1.4,noise(h,w,2.5,703,lo=1,hi=6))
o=const(h,w,'#ebe5db')*(1+.03*noise(h,w,1.,704,lo=6))[...,None]
o=mix(o,C('#c8b29b'),ss(wd+6,wd+4,d)*.6); o=mix(o,C('#4c3326')*(1+.06*noise(h,w,1.2,705,lo=8))[...,None],ss(wd,wd-2.5,d))
o=mix(o,C('#8e6a52'),ss(2.5,1,np.abs(d-wd*.45))*ss(wd,wd-2,d)*.5)
save('rug_c2p',o+pile(h,w,706,9),85)
h=w=1024; v=warp(noise(h,w,1.9,711,lo=2,ax=1.,ay=.6),noise(h,w,1.6,712)*40,noise(h,w,1.6,713)*40)
o=const(h,w,'#d9d8d6')*(1+.03*noise(h,w,1.,714,lo=5))[...,None]; o=mix(o,C('#f2f1ef'),ss(-.4,1.1,v)*.7)
l=np.abs(warp(noise(h,w,2.3,715,lo=2),noise(h,w,1.4,716)*60,noise(h,w,1.4,717)*60)); o=mix(o,C('#9a9796'),ss(.06,.01,l)*.75); o=mix(o,C('#b9a98f'),ss(.03,.0,np.abs(l-.25))*.35)
save('rug_c2m',o+pile(h,w,718,7),85)
# mural: banana leaves and a giraffe, soft grey-blue wash
H_=2048; im=np.zeros((H_,H_,3),np.uint8); im[:]=(226,230,233)[::-1]
r_=np.random.default_rng(5)
bg=(noise(H_//2,H_//2,1.5,721,lo=2)*9)[...,None]; im=np.clip(im.astype(np.float32)+cv2.resize(bg,(H_,H_))[...,None],0,255).astype(np.uint8)
def leaf(c,ang,L,Wd,col,mid):
    t=np.linspace(0,1,40); a=np.radians(ang); bend=.18*L
    sp=np.c_[c[0]+np.cos(a)*t*L+np.sin(a)*bend*t*t, c[1]-np.sin(a)*t*L+np.cos(a)*bend*t*t]
    nx,ny=-np.sin(a),-np.cos(a); wv_=Wd*np.sin(np.pi*t)**.7*(1+.08*np.sin(t*55))
    for side,cc in((1,col),(-1,tuple(int(v*.86) for v in col))):
        pts=np.r_[sp,(sp+side*np.c_[nx*wv_,ny*wv_])[::-1]].astype(np.int32); cv2.fillPoly(im,[pts],cc,cv2.LINE_AA)
        for k in np.linspace(.08,.95,16): p0=sp[int(k*39)]; p1=p0+side*np.array([nx,ny])*wv_[int(k*39)]*.95+np.array([np.cos(a),-np.sin(a)])*Wd*.35; cv2.line(im,tuple(p0.astype(int)),tuple(p1.astype(int)),tuple(int(v*.78) for v in cc),3,cv2.LINE_AA)
    cv2.polylines(im,[sp.astype(np.int32)],False,mid,6,cv2.LINE_AA)
    cv2.line(im,tuple(c),tuple((np.array(c)+[np.cos(a+.15)*-L*.35,L*.55]).astype(int)),mid,9,cv2.LINE_AA)
for c,ang,L,Wd,col in (((380,1500),70,900,170,(150,140,128)),((300,1600),110,800,150,(124,118,110)),((520,1650),40,760,140,(170,164,156)),((1750,1450),120,850,170,(140,132,122)),((1850,1700),150,700,140,(120,116,110)),((1640,1700),80,950,150,(168,160,150)),((150,1900),20,600,120,(110,108,104))):
    leaf(c,ang,L,Wd,col[::-1],(205,205,200))
# giraffe: neck and head, spotted
g=np.zeros((H_,H_),np.uint8); neck=np.array([[880,2048],[1140,2048],[1090,900],[1040,560],[960,560],[930,900]],np.int32); cv2.fillPoly(g,[neck],255,cv2.LINE_AA)
cv2.ellipse(g,(1060,520),(140,62),-28,0,360,255,-1,cv2.LINE_AA); cv2.ellipse(g,(1180,470),(70,44),-28,0,360,255,-1,cv2.LINE_AA)
for x0 in(985,1030): cv2.line(g,(x0,480),(x0-20,380),255,16,cv2.LINE_AA); cv2.circle(g,(x0-20,378),17,255,-1,cv2.LINE_AA)
cv2.ellipse(g,(950,470),(55,22),25,0,360,255,-1,cv2.LINE_AA)
gm_=cv2.GaussianBlur(g,(3,3),0).astype(np.float32)/255; yy,xx=np.mgrid[0:H_,0:H_]
pts=np.c_[r_.uniform(820,1220,90),r_.uniform(560,2048,90)]; dd=np.full((H_,H_),1e9,np.float32); d2=dd.copy()
for p in pts: q=(xx-p[0])**2+(yy-p[1])**2; d2=np.minimum(d2,np.maximum(dd,q)); dd=np.minimum(dd,q)
edge=(np.sqrt(d2)-np.sqrt(dd)); spot=(edge>14).astype(np.float32)*(yy>600)
body=np.float32([235,226,208])[::-1]; sp_c=np.float32([196,142,98])[::-1]
gi=body*(1-spot[...,None])+sp_c*spot[...,None]; gi*= (1-.12*(xx>1080)*(yy>600))[...,None]
im=(im.astype(np.float32)*(1-gm_[...,None])+gi*gm_[...,None]); cv2.circle(im,(1205,455),9,(60,60,60),-1,cv2.LINE_AA)
for c,ang,L,Wd,col in (((1350,2048),95,1000,190,(178,172,164)),((700,2048),85,700,130,(160,156,150))):
    pass
im=cv2.resize(np.clip(im,0,255).astype(np.uint8),(1024,1024),interpolation=cv2.INTER_AREA).astype(np.float32)[...,::-1]
im=im*.85+.15*im.mean(-1,keepdims=True); save('mural',im*(1+.02*noise(1024,1024,.2,722,lo=60))[...,None],88)
h=w=512; f=np.sin(np.arange(w)*2*np.pi/6)[None]*np.ones((h,1)); g_=np.sin(np.arange(h)*2*np.pi/6)[:,None]*np.ones((1,w))
save('weavewall',const(h,w,'#d8d2c9')*(1+.035*f*g_+.03*noise(h,w,.4,731,lo=30)+.02*noise(h,w,1.3,732,lo=3))[...,None],86)
h=w=512; y,x=np.mgrid[0:h,0:w]/w; q=(np.abs(((x*8)%1)-.5)<.42)&(np.abs(((y*8+.5*(np.floor(x*8)%2))%1)-.5)<.42)
save('quilt',const(h,w,'#f1efeb')*(1-.035*(1-q)-.05*np.hypot((x*8)%1-.5,(y*8+.5*(np.floor(x*8)%2))%1-.5))[...,None],86)
h=w=512; save('knit',const(h,w,'#c79a4b')*(.82+.2*np.abs(np.sin(x*w/5))*np.abs(np.sin(y*w/9+np.sin(x*w/5))))[...,None],85)
