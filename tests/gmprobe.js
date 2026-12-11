const { chromium, devices } = require('/home/claude/pw/node_modules/playwright');
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=swiftshader','--enable-unsafe-swiftshader','--mute-audio'] });
 const ctx = await b.newContext({ ...devices['iPhone 13'] }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort()); const p = await ctx.newPage(); const errs=[]; p.on('pageerror', e => errs.push(e.message.slice(0,100)));
 await p.goto(process.argv[2]); let tIn=0; const t0=Date.now(); const log=[];
 for (let i=0;i<120;i++){ await p.waitForTimeout(1000); const r = await p.evaluate(()=>{ try{ const T=window.__TG(); return {m:T.G.mode, gm:(window.__gmLog||[]).join(','), busy:!!(window.pgInter&&pgInter.busy), st:(window.__stats||[]).filter(x=>/pub-|partie-lancee/.test(x)).join(' ')}; }catch(e){ return {m:'?', gm:(window.__gmLog||[]).join(',')}; } }).catch(()=>({}));
   if (r.m==='play'&&!tIn) tIn=i; log.push(i+'s '+r.m+' gm['+r.gm+'] '+(r.st||'')); if (tIn && i>tIn+10) break; }
 console.log(log.filter((x,i)=>i%3==0||/pub-gm/.test(x)).slice(-12).join('\n')); console.log('erreurs', errs.length, errs.slice(0,2)); await b.close(); })();
