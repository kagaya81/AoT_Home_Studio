# Pictures for the "Simple shapes" cards in Design: renders each shape on its own in the viewer and writes viewer/pub/cat/s/<id>.webp.
# Run after changing a shape or adding one (npm run build in viewer first): python shape_thumbs.py [id,id,...]   needs playwright with chromium
import asyncio,http.server,threading,functools,sys,json,re,base64,os
import numpy as np, cv2
from playwright.async_api import async_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
ROOT=os.path.dirname(os.path.abspath(__file__)); PUB=os.path.join(ROOT,'..','viewer','pub')
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=PUB)); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
src=open(os.path.join(ROOT,'..','viewer','studio.js')).read(); cat=src[src.index('const CAT = ['):src.index('const BYTYPE')]
IDS=re.findall(r"\['(\w+)', '[^']+', '[^']+', [\d.]+,",cat)
if len(sys.argv)>1: IDS=sys.argv[1].split(',')
os.makedirs(PUB+'/cat/s',exist_ok=True)
JS="""async (id)=>{const t=window.__t,s=t.studio,st=s.state();st.items.length=0;const i=s.add(id,'living');i.x=11.1;i.z=-7.6;i.rot=0;s.select(i.id);s.select(null);
 await new Promise(r=>setTimeout(r,700));
 let G=null;t.scene.traverse(o=>{if(!G&&o.userData.sid===i.id&&!(o.parent&&o.parent.userData.sid===i.id))G=o});
 const mine=o=>{for(let p=o;p;p=p.parent)if(p===G)return true;return false};const saved=[];
 t.scene.traverse(o=>{if(o.isMesh||o.isLine||o.isPoints||o.isSprite){saved.push([o,o.visible]);o.visible=mine(o)}});
 const bg=t.scene.background;let col=null;G.traverse(o=>{if(!col&&o.material&&o.material.color)col=o.material.color});t.scene.background=new col.constructor('#ffffff');
 const cam=new t.cam.constructor(28,t.renderer.domElement.width/t.renderer.domElement.height,.05,60);const R=Math.hypot(i.w,i.d,i.h)/2,th=20*Math.PI/180,ph=22*Math.PI/180,dist=R/Math.sin(14*Math.PI/180)*1.05;
 const c={x:i.x,y:(i.lift||0)+i.h/2,z:i.z};cam.position.set(c.x+dist*Math.sin(th)*Math.cos(ph),c.y+dist*Math.sin(ph),c.z+dist*Math.cos(th)*Math.cos(ph));cam.lookAt(c.x,c.y,c.z);cam.updateProjectionMatrix();
 const fog=t.scene.fog;t.scene.fog=null;t.renderer.render(t.scene,cam);const url=t.renderer.domElement.toDataURL('image/png');
 for(const [o,v] of saved)o.visible=v;t.scene.background=bg;t.scene.fog=fog;return url}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport=dict(width=800,height=800))
        await pg.goto(f'http://127.0.0.1:{port}/?dpr=1&webgl=1&live=1&design=1#d3f'); await pg.wait_for_function('window.__ready',timeout=400000); await pg.wait_for_timeout(1500)
        for id in IDS:
            url=await pg.evaluate(JS,id); a=cv2.imdecode(np.frombuffer(base64.b64decode(url.split(',')[1]),np.uint8),cv2.IMREAD_COLOR)
            bg=np.median(np.r_[a[:4].reshape(-1,3),a[-4:].reshape(-1,3)],0).astype(float); a=np.clip(a.astype(float)/bg*255,0,255).astype(np.uint8)   # background to white, shading kept
            m=(255*3-a.astype(int).sum(2))>24; ys,xs=np.nonzero(m)
            if not len(xs): print('empty',id); continue
            x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max(); sz=int(max(x1-x0,y1-y0)*1.12)+4; cx,cy=(x0+x1)//2,(y0+y1)//2
            c=np.full((sz,sz,3),255,np.uint8); X0,Y0=cx-sz//2,cy-sz//2
            sx0,sy0=max(0,X0),max(0,Y0); sx1,sy1=min(a.shape[1],X0+sz),min(a.shape[0],Y0+sz); c[sy0-Y0:sy1-Y0,sx0-X0:sx1-X0]=a[sy0:sy1,sx0:sx1]
            cv2.imwrite(f'{PUB}/cat/s/{id}.webp',cv2.resize(c,(128,128),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,82])
        print(len(IDS),'thumbs')
        await b.close()
asyncio.run(main())
