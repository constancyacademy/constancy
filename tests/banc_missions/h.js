// node h.js scenario.js [page] · PHONE=1 PARAMS=... LG=en
const { chromium } = require('/home/user/nm/node_modules/playwright-core'), path = require('path');
(async () => { const sc = require(path.resolve(process.argv[2])), page0 = process.argv[3] || 't-mis.html', PH = !!process.env.PHONE;
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--mute-audio','--no-sandbox'] });
  const c = await b.newContext(PH ? { viewport: { width: 844, height: 390 }, hasTouch: true, isMobile: true, deviceScaleFactor: 1, userAgent: 'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 Chrome/130 Mobile Safari/537.36' } : { viewport: { width: 960, height: 540 } });
  const p = await c.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 300))); p.on('console', m => { if (m.type() === 'warning' && /mis|j1s|MIS/.test(m.text())) errs.push('W ' + m.text().slice(0, 200)); });
  await c.addInitScript(() => { window.__st = []; });
  if (sc.init) await c.addInitScript(sc.init, sc.initArg);
  const t0 = Date.now(), T = () => ((Date.now() - t0) / 1000).toFixed(0) + 's';
  await p.goto('http://127.0.0.1:8765/' + page0 + '?nostat=1&portail=y8&lang=' + (process.env.LG || 'en') + (process.env.PARAMS ? '&' + process.env.PARAMS : ''), { waitUntil: 'domcontentloaded' });
  const ev = s => p.evaluate(s => { const r = window.__EV(s); return r === undefined ? null : r; }, s), W = ms => p.waitForTimeout(ms);
  let ok = false; for (let i = 0; i < 160 && !ok; i++) { await W(1500); try { ok = await ev('!!(G && G.started && G.mode === "play" && P && carMesh)'); } catch (e) {} if (!ok) { try { PH ? await p.touchscreen.tap(422, 250) : await p.mouse.click(480, 330); } catch (e) {} } }
  console.log('entrée', ok, T());
  const shot = async n => { await p.screenshot({ path: '/home/user/t/s/' + n + '.jpg', type: 'jpeg', quality: 80 }); };
  try { if (ok) await sc.run({ p, ev, W, shot, T, PH }); } catch (e) { console.log('ÉCHEC', e.message.slice(0, 600)); }
  console.log('erreurs', errs.length, errs.slice(0, 6)); await b.close(); })();
