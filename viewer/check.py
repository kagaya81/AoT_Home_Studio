# every automatic check in one command, against the built viewer. Run after `npm run build`; several minutes for everything without a graphics card.
#   python check.py                  all units
#   python check.py c1 d3f           only these units
#   python check.py --only layout    one part: walls, layout, hack, app
# Set CHROME if Playwright has no browser of its own. Exit code 1 if anything failed.
#   walls   wardrobes and air-cons against their walls and doors, from the bake scenes
#   layout  the suggested layout in Standard and Mirror: everything fits, no warnings, a dining set, no page errors
#   hack    walls taken out: undo, saving, links, the floor, and the suggested layout without them
#   app     phone toolbar, Sketch, share links (once, in one unit)
import sys,os,asyncio,http.server,threading,functools,argparse,subprocess,io,contextlib
HERE=os.path.dirname(os.path.abspath(__file__)); BAKE=os.path.join(HERE,'..','bake'); PUB=os.path.join(HERE,'pub')
SHOTS=os.environ.get('SHOTS')   # a folder to keep pictures of the layouts with walls out
HACK={'c1':'abcde','c2p':'abcde','c4s':'abcdef','d2f':'abcdef','d4p':'abcdef','d3f':'abcdef','c3s':'abcdef','d1':'abcdef','e1':'abcdefgh'}   # units with hackable walls
ALL=['c1','c2p','c3s','c4s','d1','d2f','d3f','d4p','e1']

def walls():   # runs in its own process per unit: importing the scene builds it
    sys.path.insert(0,BAKE); os.chdir(BAKE); import numpy as np
    with contextlib.redirect_stdout(io.StringIO()): import scene as S
    X,Y=S.X,S.Y; rooms=[(q[5],q[6],*sorted((X(q[1]),X(q[3]))),*sorted((Y(q[2]),Y(q[4])))) for q in S.C if q[0]!='out']; bad=[]
    ins=lambda x,y,z:any(z0<=z<=z1 and x0<x<x1 and y0<y<y1 for z0,z1,x0,x1,y0,y1 in rooms)
    ov=lambda a,b:min(min(a[2],b[2])-max(a[0],b[0]),min(a[3],b[3])-max(a[1],b[1])); at=lambda b:f'{b[0]:.2f},{b[1]:.2f}'; AC=[]
    def blocks(w,d):   # in front of the opening (standing beside it is fine)
        o=[min(w[k+2],d[k+2])-max(w[k],d[k]) for k in(0,1)]; k=0 if d[2]-d[0]>d[3]-d[1] else 1; return o[k]>.005 and o[1-k]>-.05
    if os.environ.get('CHECK_SELFTEST'): d=S.DOORS[0]; S.WARDS.append((d[0]+.1,d[3]+.01,d[2]-.1,d[3]+.6) if d[2]-d[0]>d[3]-d[1] else (d[2]+.01,d[1]+.1,d[2]+.6,d[3]-.1))
    for a,b,z in S.ACS:
        L=[S.PATCH[i] for i in range(a,b)]
        def f(m): Q=np.vstack([p['P'].reshape(-1,3) for p in L if p['mat']==m]); return Q[:,0].min(),Q[:,1].min(),Q[:,0].max(),Q[:,1].max()
        bx,g=f('white'),f('p_black'); AC.append(bx); k=(int(np.argmax([bx[0]-g[0],bx[1]-g[1],g[2]-bx[2],g[3]-bx[3]]))+2)%4   # the grille shows the front; the back is opposite
        cx,cy=(bx[0]+bx[2])/2,(bx[1]+bx[3])/2; n=[(-1,0),(0,-1),(1,0),(0,1)][k]; px,py=[(bx[0],cy),(cx,bx[1]),(bx[2],cy),(cx,bx[3])][k]; t=0
        while t<.4 and ins(px+n[0]*(t+.001),py+n[1]*(t+.001),z+.12): t+=.005
        if t>.006: bad.append(f'air-con at {at(bx)} stands {t*100:.1f} cm off its wall')
        if not all(ins(x,y,z+.12) for x in(bx[0]+.02,bx[2]-.02) for y in(bx[1]+.02,bx[3]-.02)): bad.append(f'air-con at {at(bx)} is inside a wall')
    for w in S.WARDS:
        bad+=[f'wardrobe at {at(w)} overlaps an air-con' for a in AC if ov(w,a)>.005]+[f'wardrobe at {at(w)} is in a doorway' for d in S.DOORS if blocks(w,d)]
        x0,y0,x1,y1=w[:4]; mx,my=(x0+x1)/2,(y0+y1)/2; e=.012
        if all(ins(x,y,1.2) for x,y in((x0-e,my),(x1+e,my),(mx,y0-e),(mx,y1+e))): bad.append(f'wardrobe at {at(w)} touches no wall')
    print(f'{len(S.WARDS)} wardrobes, {len(S.ACS)} air-cons'); print('\n'.join('! '+b for b in bad)); sys.exit(0)

SUGGEST='''async()=>{const s=__t.studio;document.querySelector('#astart').click();let n=-1,same=0;for(let i=0;i<200&&same<8;i++){await new Promise(r=>setTimeout(r,250));const k=s.items.length;same=k&&k===n?same+1:0;n=k}
return s.items.map(i=>{const c=s.check(i);return [i.name,c.level,c.errors.concat(c.warnings).join('; ')]})}'''
class Page:
    def __init__(s,b,base): s.b,s.base=b,base
    async def open(s,q,h,ctx=None,**k):
        ctx=ctx or await s.b.new_context(**{**dict(viewport=dict(width=1300,height=760)),**k}); pg=await ctx.new_page(); pg.errs=[]
        pg.on('console',lambda m:pg.errs.append(m.text[:160]) if m.type=='error' and '404' not in m.text else None); pg.on('pageerror',lambda e:pg.errs.append(str(e)[:160]))
        await pg.goto(f'{s.base}/?webgl=1&{q}#{h}'); await pg.wait_for_function('window.__ready',timeout=120000); return pg

async def layout(P,u,v):
    pg=await P.open(f'still=1&dpr=.25&design=1&v={v}',u); r=await pg.evaluate(SUGGEST); bad=[f'{n}: {t or l}' for n,l,t in r if l!='good']+pg.errs[:3]
    chairs=sum(n.startswith('Dining chair') for n,_,_ in r); tables=sum(n.startswith('Dining table') for n,_,_ in r)
    if tables!=1 or chairs<2: bad.append(f'dining set is {tables} table, {chairs} chairs')
    await pg.context.close(); return f'{len(r)} pieces, {chairs} dining chairs',bad

async def phone(P,u):
    pg=await P.open('dpr=1',u,viewport=dict(width=390,height=844),has_touch=True,is_mobile=True); bad=[]
    J="(()=>{const t=document.querySelector('#tools');return [t.scrollWidth-t.clientWidth,[...t.children].filter(e=>e.offsetWidth).filter(e=>{const r=e.getBoundingClientRect();return r.left<0||r.right>innerWidth||r.height<40}).map(e=>e.id)]})()"
    for mode in('walk','Design'):
        if mode=='Design': await pg.evaluate("document.querySelector('#design').click()"); await pg.wait_for_timeout(800)
        o,off=await pg.evaluate(J)
        if o>1 or off: bad.append(f'{mode}: toolbar runs {o} px over, badly placed {off}')
    await pg.context.close(); return 'toolbar fits at 390 px',bad+pg.errs[:3]

async def sketch(P,u):
    from PIL import Image,ImageChops,ImageStat
    pg=await P.open('dpr=.5&still=1',u); bad=[]; await pg.add_style_tag(content='body>*:not(#view){display:none!important}'); await pg.evaluate('__t.frame()')
    async def shot(): await pg.evaluate('__t.frame()'); return Image.open(io.BytesIO(await pg.locator('#view').screenshot())).convert('L')
    a=await shot()
    if (await pg.evaluate('__t.sketch'))['built']: bad.append('the Sketch pass is built before it is switched on')
    await pg.evaluate('__t.setSketch(true)'); b=await shot(); await pg.evaluate('__t.setSketch(false)'); c=await shot()
    d=lambda p,q:ImageStat.Stat(ImageChops.difference(p,q)).mean[0]
    if d(a,b)<.5: bad.append(f'Sketch changes nothing ({d(a,b):.2f})')
    if d(a,c)>.3: bad.append(f'the picture differs after Sketch is off again ({d(a,c):.2f})')
    await pg.context.close(); return f'lines {d(a,b):.1f}, back to plain {d(a,c):.2f}',bad+pg.errs[:3]

KEEP="JSON.stringify(__t.studio.items.map(i=>[i.type,i.model,i.shape,i.name,...[i.w,i.d,i.h,i.x,i.z,i.lift].map(v=>Math.round(v*1000)),Math.round(i.rot*10),i.color,i.price,i.url]))"
BAR="[...document.querySelectorAll('#shared,#shared button')].filter(e=>e.offsetWidth).map(e=>e.id)"
async def share(P,u):
    bad=[]; pg=await P.open('still=1&dpr=.25&design=1',u); await pg.evaluate(SUGGEST); want=await pg.evaluate(KEEP); code=await pg.evaluate('__t.studio.share()'); own=pg.context
    q=await P.open('still=1&dpr=.25&design=1',f'{u}~{code}')   # a visitor with nothing of their own
    if await q.evaluate(KEEP)!=want: bad.append('the opened design differs from the shared one')
    if '~' in await q.evaluate('location.hash'): bad.append('the link stays in the address after it was saved')
    await q.reload(); await q.wait_for_function('window.__ready',timeout=120000)
    if await q.evaluate(KEEP)!=want: bad.append('the opened design was not saved')
    await q.context.close(); errs=q.errs
    await pg.evaluate("document.querySelector('#slist [data-sel]')?.click()"); before=await pg.evaluate("JSON.stringify({...localStorage})")   # a visitor who has their own design
    evil=await pg.evaluate("""async()=>{const r=[1,[['box','../x','zzz','<img src=x onerror=window.__pwn=1>',1000,1000,1000,2000,-2000,0,0,'red;x',5,'javascript:window.__pwn=1'],['box','','box','far',1e12,-5,null,'a',0,0,0,'#ffffff','','']],{living:'url(x)',__proto__:'#fff'},'x'];
        const u=new TextEncoder().encode(JSON.stringify(r));let t='';for(const c of u)t+=String.fromCharCode(c);return 'j'+btoa(t).replace(/\\+/g,'-').replace(/\\//g,'_').replace(/=+$/,'')}""")
    q=await P.open('still=1&dpr=.25&design=1',f'{u}~{evil}',ctx=own); await q.wait_for_timeout(500)
    if await q.evaluate("window.__pwn||__t.studio.items.some(i=>/^javascript/i.test(i.url)||![i.w,i.d,i.h,i.x,i.z].every(Number.isFinite))"): bad.append('a hostile link got through the cleaning')
    if sorted(await q.evaluate(BAR))!=['shared','skeep','smine']: bad.append(f'wrong shared bar: {await q.evaluate(BAR)}')
    if await q.evaluate("JSON.stringify({...localStorage})")!=before: bad.append("opening a link changed the visitor's own design")
    await q.evaluate("document.querySelector('#smine').click()")
    if await q.evaluate(KEEP)!=want: bad.append("'Show mine' does not bring the visitor's design back")
    errs+=q.errs; await q.close(); q=await P.open('still=1&dpr=.25&design=1',f'{u}~{code[:len(code)//2]}',ctx=own)
    if await q.evaluate(KEEP)!=want or 'shared' not in await q.evaluate(BAR): bad.append('a cut-off link is not reported')
    errs+=q.errs; await own.close(); return f'{len(code)} characters',bad+errs[:3]

async def hacks(P,u,combos):   # walls taken out: walkable floor, undo, saving, links, and the suggested layout with each set of walls gone
    pg=await P.open('still=1&dpr=.25&design=1&live=1',u); bad=[]; W='JSON.stringify(__t.studio.state().walls)'
    if combos=='basics':
        if not await pg.evaluate("(()=>{const a=__t.nav.slice();__t.setWalls(['a']);__t.setWalls([]);return a.every((v,i)=>v===__t.nav[i])})()"): bad.append('the walkable floor differs after a wall is put back')
        ids=await pg.evaluate("[...document.querySelectorAll('[data-tab=wall]')].map(b=>b.click())&&[...document.querySelectorAll('[data-wall]')].map(b=>b.dataset.wall)"); n0=await pg.evaluate('__t.nav.reduce((a,b)=>a+b)')
        for w in ids:
            await pg.evaluate(f"document.querySelector('[data-wall={w}]').click()"); n=await pg.evaluate('__t.nav.reduce((a,b)=>a+b)')
            if n<=n0: bad.append(f'removing wall {w} opens no floor')
            n0=n
        want=await pg.evaluate(W); code=await pg.evaluate('__t.studio.share()'); await pg.evaluate("document.querySelector('#sundo').click()")
        if len(await pg.evaluate('__t.studio.state().walls'))!=len(ids)-1: bad.append('undo does not put the wall back')
        await pg.evaluate("document.querySelector('#sredo').click()"); await pg.reload(); await pg.wait_for_function('window.__ready',timeout=120000)
        if await pg.evaluate(W)!=want: bad.append('removed walls are not saved')
        q=await P.open('still=1&dpr=.25&design=1',f'{u}~{code}')
        if await q.evaluate(W)!=want or await q.evaluate('__t.nav.reduce((a,b)=>a+b)')!=n0: bad.append('a shared link does not carry the removed walls')
        await q.context.close(); await pg.context.close(); return f'{len(ids)} walls',bad+pg.errs[:3]
    out=[]
    for c in combos:
        await pg.evaluate("(w)=>{const s=__t.studio.state();s.items.length=0;document.querySelector('[data-tab=wall]').click();document.querySelector('#wback').click();for(const k of w)document.querySelector(`[data-wall=${k}]`).click()}",list(c))
        r=await pg.evaluate(SUGGEST); bad+=[f'{c} out: {n}: {t or l}' for n,l,t in r if l!='good']; out.append(f'{c} {len(r)}')
        if not any(n.startswith('Dining table') for n,_,_ in r): bad.append(f'{c} out: no dining table')
        if SHOTS: await pg.evaluate("document.querySelector('[data-tab=wall]').click()"); await pg.screenshot(path=f'{SHOTS}/{u}_{c}.png')
    await pg.context.close(); return 'pieces with walls out: '+', '.join(out),bad+pg.errs[:3]

async def relight(P,u):   # a baked unit: its light map no longer fits once a wall goes, so the page reloads itself with live lighting
    pg=await P.open('still=1&dpr=.25',u); L="document.querySelector('#load p').textContent"; bad=[]
    if 'ray tracing' not in await pg.evaluate(L): await pg.context.close(); return 'not baked, nothing to switch',pg.errs[:3]
    await pg.evaluate("document.querySelector('#design').click();document.querySelector('[data-tab=wall]').click()"); at=await pg.evaluate('[__t.S.x,__t.S.z]')
    async with pg.expect_navigation(timeout=60000): await pg.evaluate("setTimeout(()=>document.querySelector('[data-wall]').click())")
    await pg.wait_for_function('window.__ready',timeout=120000)
    if len(await pg.evaluate('__t.studio.state().walls'))!=1: bad.append('the wall is back after the reload')
    if 'lit live' not in await pg.evaluate(L): bad.append('still lit by the light map with a wall out')
    if not await pg.evaluate("!!document.querySelector('[data-wall]')?.offsetWidth"): bad.append('Design mode does not come back on the Walls tab')
    if max(abs(a-b) for a,b in zip(at,await pg.evaluate('[__t.S.x,__t.S.z]')))>.5: bad.append('the visitor is moved elsewhere')
    await pg.context.close(); return 'switches to live lighting',bad+pg.errs[:3]

async def main(units,only):
    from playwright.async_api import async_playwright
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(s,*a): pass
    class Srv(http.server.ThreadingHTTPServer):
        request_queue_size=128   # the default of 5 refuses connections on Windows when several pages load at once
        def handle_error(s,*a): pass   # a page closed mid-download
    srv=Srv(('127.0.0.1',0),functools.partial(H,directory=PUB)); threading.Thread(target=srv.serve_forever,daemon=True).start()
    fails=0; gate=asyncio.Semaphore(3)
    async def run(name,f):
        nonlocal fails
        async with gate:
            try: note,bad=await asyncio.wait_for(f(),300)
            except Exception as e: note,bad='',[f'{type(e).__name__} {str(e)[:200]}']
        fails+=bool(bad); print('FAIL' if bad else 'ok  ',name,note,flush=True)
        for b in bad: print('      ',b,flush=True)
    async def wall(u):
        p=await asyncio.create_subprocess_exec(sys.executable,os.path.abspath(__file__),'--scene',env={**os.environ,'UNIT':u},stdout=-1,stderr=-1); o,e=await p.communicate(); L=o.decode().split('\n')
        return L[0],[l[2:] for l in L if l.startswith('! ')] if p.returncode==0 else [e.decode()[-300:]]
    async with async_playwright() as p:
        b=await p.chromium.launch(**({'executable_path':os.environ['CHROME']} if os.environ.get('CHROME') else {})); P=Page(b,f'http://127.0.0.1:{srv.server_address[1]}'); J=[]
        if only in(None,'app'): J+=[run(f'app {f.__name__} {units[0]}',functools.partial(f,P,units[0])) for f in(share,sketch,phone)]
        if only in(None,'hack'):
            for u in units:
                if u in HACK: J+=[run(f'hack {u} relight',functools.partial(relight,P,u))]; L=list(HACK[u])+[HACK[u]]; J+=[run(f'hack {u} basics',functools.partial(hacks,P,u,'basics')),run(f'hack {u} layouts',functools.partial(hacks,P,u,L[::2])),run(f'hack {u} layouts',functools.partial(hacks,P,u,L[1::2]))]
        if only in(None,'walls'): J+=[run(f'walls {u}',functools.partial(wall,u)) for u in units]
        if only in(None,'layout'): J+=[run(f'layout {u} {"mirror" if v=="m" else "standard"}',functools.partial(layout,P,u,v)) for u in units for v in('','m')]
        await asyncio.gather(*J); await b.close()
    print(f'{fails} of {len(J)} checks failed' if fails else f'All {len(J)} checks passed'); return fails
if __name__=='__main__':
    if '--scene' in sys.argv: walls()
    a=argparse.ArgumentParser(); a.add_argument('units',nargs='*'); a.add_argument('--only',choices=['walls','layout','app','hack']); a=a.parse_args()
    if set(a.units)-set(ALL): sys.exit('Unknown unit: '+', '.join(set(a.units)-set(ALL)))
    sys.exit(bool(asyncio.run(main(a.units or ALL,a.only))))
