import sys,asyncio,http.server,threading,functools,os,time
OY=dict(d1=495,d3f=514,c4s=495,c2p=460,d2f=510,c1=470,c3s=490,d4p=510,e1=510)[os.environ.get('UNIT','d1')]
from playwright.async_api import async_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=os.path.join(os.path.dirname(os.path.abspath(__file__)),'pub'))); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
UNIT=os.environ.get('UNIT','d1')
async def main(views,w=int(os.environ.get('W',960)),h=int(os.environ.get('H',600)),mode=os.environ.get('MODE','webgl')):
    async with async_playwright() as p:
        a=['--enable-unsafe-webgpu','--enable-features=Vulkan','--ignore-gpu-blocklist'] if mode=='webgpu' else []
        b=await p.chromium.launch(args=a,**({'executable_path':os.environ['CHROME']} if os.environ.get('CHROME') else {})); pg=await b.new_page(viewport=dict(width=w,height=h)); errs=[]
        pg.on('console',lambda m:errs.append(m.text[:600]) if m.type in('error','warning') else None); pg.on('pageerror',lambda e:errs.append('PE '+str(e)[:800]))
        t=time.time(); await pg.goto(f'http://127.0.0.1:{port}/?still=1&dpr=1'+('&webgl=1' if mode!='webgpu' else '')+'#'+UNIT)
        try: await pg.wait_for_function('window.__ready||document.querySelector("#err").textContent',timeout=240000)
        except Exception as e: print('TO',await pg.evaluate('document.querySelector("#msg").textContent'))
        print('ready',time.time()-t,await pg.evaluate('[window.__backend,window.__ready,document.querySelector("#err").textContent]'))
        import base64; await pg.evaluate(f'window.OY={OY}')
        for v in views:
            js=("(async()=>{const t=__t;"+(f"t.go('{v}',false);" if v!='doll' and ':' not in v else "t.setMode('doll');" if v=='doll' else "{const a='%s'.split(':')[1].split(',').map(Number);t.setMode('walk');const P=(x,y)=>[(x-320)/42,-(OY-y)/42];const [x,z]=P(a[0],a[1]),[u,w]=P(a[2],a[3]);t.S.x=x;t.S.z=z;t.S.yaw=Math.atan2(-(u-x),-(w-z));t.S.pitch=a[4];}"%v)+"t.frame();t.frame();const c=t.renderer.domElement;const n=performance.now();t.frame();await new Promise(r=>requestAnimationFrame(r));return performance.now()-n})()")
            try:
                ms=await pg.evaluate(js); await pg.evaluate("document.querySelector('#load').hidden=true;document.body.classList.add('noplan');document.querySelector('#hint').hidden=true;document.querySelector('#top').hidden=document.querySelector('#rooms').hidden=true")
                if mode=='webgpu':
                    d=await pg.evaluate("(()=>{const t=__t;t.frame();const k=document.createElement('canvas');k.width=innerWidth;k.height=innerHeight;k.getContext('2d').drawImage(t.renderer.domElement,0,0,k.width,k.height);return k.toDataURL('image/jpeg',.9)})()"); open(f'shots/g_{v}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
                await pg.screenshot(path='shots/%s_%s.jpg'%(UNIT,v.split(':')[0]),type='jpeg',quality=88); print(v,round(ms),'ms')
            except Exception as e: print(v,'ERR',str(e)[:500]); break
        for e in dict.fromkeys(errs): print('!',e)
        await b.close()
os.makedirs('shots',exist_ok=True)
asyncio.run(main(sys.argv[1:]))
