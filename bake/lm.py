import numpy as np,cv2,sys,time,os
UNIT=os.environ.get('UNIT','d1')
L=np.load(f'lm_raw_{UNIT}.npy').astype('f'); a=L[...,3]>0; rgb=np.ascontiguousarray(L[...,:3]); print('max',rgb.max(),'mean',rgb[a].mean(), 'pct',np.percentile(rgb[a],[5,50,95,99.5]))
def dilate(rgb,a,n):
    rgb=rgb.copy();a=a.copy(); k=np.ones((3,3),'f')
    for _ in range(n):
        w=cv2.filter2D(a.astype('f'),-1,k,borderType=cv2.BORDER_CONSTANT); s=np.dstack([cv2.filter2D(rgb[...,i]*a,-1,k,borderType=cv2.BORDER_CONSTANT) for i in range(3)]); m=(~a)&(w>0); rgb[m]=s[m]/w[m][:,None]; a=a|m
    return rgb
rgb=np.minimum(rgb,30); rgb=dilate(rgb,a,4)
try:
    import oidn
    t=time.time(); d=oidn.NewDevice(); oidn.CommitDevice(d); f=oidn.NewFilter(d,'RTLightmap' if '--rt' not in sys.argv else 'RT'); out=np.zeros_like(rgb); oidn.SetSharedFilterImage(f,'color',rgb,oidn.FORMAT_FLOAT3,rgb.shape[1],rgb.shape[0]); oidn.SetSharedFilterImage(f,'output',out,oidn.FORMAT_FLOAT3,rgb.shape[1],rgb.shape[0])
    try: oidn.SetFilter1b(f,'hdr',True)
    except Exception as e: print(e)
    oidn.CommitFilter(f); oidn.ExecuteFilter(f); print('oidn',time.time()-t,out.mean(),oidn.GetDeviceError(d) if hasattr(oidn,'GetDeviceError') else ''); assert out.mean()>.5*rgb.mean(); res=out
except Exception as e:
    print('oidn failed',repr(e)); lg=np.log1p(rgb*4); res=np.expm1(cv2.bilateralFilter(lg,7,.12,3))/4
res=dilate(np.where(a[...,None],res,0),a,5); MAX=8.
k=res/(1+np.maximum(res-4,0)/8)   # gentle knee for lamp hot spots
e=np.clip(k/MAX,0,1)**(1/2.2)*255; e=np.clip(e+(np.random.default_rng(0).random(e.shape[:2])[...,None]-.5)*.9*a[...,None],0,255).round().astype(np.uint8)
cv2.imwrite('../viewer/pub/'+UNIT+'/lm.webp',e[...,::-1],[cv2.IMWRITE_WEBP_QUALITY,int(next((x for x in sys.argv[1:] if x.isdigit()),'99'))])
import os; print(os.path.getsize('../viewer/pub/'+UNIT+'/lm.webp')/1e6,'MB')
import json; _u='../viewer/pub/'+UNIT+'/unit.json'; _j=json.load(open(_u)); _j['lit']=True; json.dump(_j,open(_u,'w'),separators=(',',':'))   # the viewer uses the light map only when this is set
