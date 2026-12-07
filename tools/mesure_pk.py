# Mesure Poki (expert jeu, 7/12) : python3 tools/mesure_pk.py <dossier build_pk servi> <port> sortie.json <1 téléphone | 0 ordinateur>
# Servir avant : cd build_pk && python3 -m http.server <port>
import sys, os, time, json, gzip, asyncio
from playwright.async_api import async_playwright
ROOT=sys.argv[1]; PORT=int(sys.argv[2]); OUTJ=sys.argv[3]; MOBILE=sys.argv[4]=='1' if len(sys.argv)>4 else True
T3='/tmp/three128/package'
MOCK="""window.PokiSDK={init:()=>Promise.resolve(),gameLoadingFinished:()=>{window.__pkGLF=performance.now()},gameplayStart:()=>{if(!window.__pkGS)window.__pkGS=performance.now()},gameplayStop:()=>{},commercialBreak:()=>Promise.resolve(),rewardedBreak:()=>Promise.resolve(false),setDebug:()=>{}};"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
        ctx=await b.new_context(viewport={'width':390,'height':844} if MOBILE else {'width':1280,'height':720},is_mobile=MOBILE,has_touch=MOBILE)
        pg=await ctx.new_page()
        async def route(r):
            u=r.request.url
            if 'poki-sdk' in u: return await r.fulfill(body=MOCK,content_type='application/javascript')
            if 'fonts.googleapis' in u: return await r.fulfill(body='',content_type='text/css')
            if u.startswith('http://localhost') or u.startswith('data:') or u.startswith('blob:'): return await r.continue_()
            return await r.abort()
        await pg.route('**/*',route)
        logs=[]
        pg.on('console',lambda m: logs.append(m.type+': '+m.text[:200]) if m.type in('error',) else None)
        pg.on('pageerror',lambda e: logs.append('PAGEERROR '+str(e)[:200]))
        t0=time.time()
        await pg.goto(f'http://localhost:{PORT}/index.html',wait_until='commit')
        gs=None
        while time.time()-t0<240:
            await asyncio.sleep(2)
            try:
                v=await pg.evaluate('window.__pkGS||0')
                if v: gs=v;break
            except Exception as e: pass
            if MOBILE:
                try: await pg.touchscreen.tap(195,600)
                except: pass
            else:
                try: await pg.mouse.click(640,500)
                except: pass
        entries=await pg.evaluate("""(gs)=>performance.getEntriesByType('resource').map(e=>({n:e.name,s:e.startTime,t:e.transferSize,d:e.decodedBodySize,end:e.responseEnd}))""",gs)
        nav=await pg.evaluate("(()=>{const n=performance.getEntriesByType('navigation')[0];return {n:location.href,d:n.decodedBodySize,t:n.transferSize}})()")
        glf=await pg.evaluate('window.__pkGLF||0')
        json.dump({'gs':gs,'glf':glf,'entries':entries,'nav':nav,'logs':logs,'wall':time.time()-t0},open(OUTJ,'w'))
        print('gameplayStart ms',gs,'GLF',glf,'wall',round(time.time()-t0),'errors',len(logs))
        await b.close()
asyncio.run(main())
