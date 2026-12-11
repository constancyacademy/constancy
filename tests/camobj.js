const { chromium, devices } = require('/home/claude/pw/node_modules/playwright');
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=swiftshader','--enable-unsafe-swiftshader','--mute-audio'] });
 const ctx = await b.newContext({ ...devices['iPhone 13'] }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort()); const p = await ctx.newPage(); const errs=[]; p.on('pageerror', e => errs.push(e.message.slice(0,100)));
 await p.goto(process.argv[2]); for (let i=0;i<120;i++){ await p.waitForTimeout(1000); if (await p.evaluate(()=>{try{return window.__TG().G.mode==='play'&&!document.getElementById('plLoad');}catch(e){return false;}})) break; }
 await p.waitForTimeout(8000);
 const r = await p.evaluate(() => { const T = window.__TG(); const out = {}; const a = T.traffic.find(a => a.mesh && a.mesh.visible); const q = T.peds.find(q => q.mesh && q.mesh.visible);
   const tryIn = (m, dy) => { T.camera.position.copy(m.position); T.camera.position.y += dy; T.camShield(); const hid = !m.visible; T.camera.position.x += 6; T.camShield(); return [hid, m.visible]; };
   if (a) out.voiture = tryIn(a.mesh, 1.0); if (q) out.passant = tryIn(q.mesh, 1.2); out.n = T.CSH.n; out.stats = (window.__stats||[]).filter(x=>/camera-objet/.test(x)).join(' '); return out; });
 console.log(JSON.stringify(r), 'erreurs', errs.length); await b.close(); })();
