// node sess.js PORT page.html "query" [w h mobile]
const { chromium } = require('/opt/node-tools/node_modules/playwright'); const http = require('http'), fs = require('fs');
const [port, page, q = '', w = 1280, h = 720, mob] = process.argv.slice(2);
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: +w, height: +h }, deviceScaleFactor: +(process.env.DSF || 1), ...(mob ? { isMobile: true, hasTouch: true, userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1' } : {}) });
  await ctx.route(u => !/^http:\/\/localhost/.test(u.href) && /^http/.test(u.href), r => r.abort());
  await ctx.addInitScript(() => { try { localStorage.setItem('skipgc', '1'); } catch (e) {} const R = window.requestAnimationFrame.bind(window); let Q = []; window.__hold = false;
    window.requestAnimationFrame = f => { if (window.__hold) { Q.push(f); return 1; } return R(t => { if (window.__hold) Q.push(f); else f(t); }); };
    window.__step = async n => { for (let i = 0; i < n; i++) { const c = Q; Q = []; const t = performance.now(); for (const f of c) { try { f(t); } catch (e) { console.error('step', e.message); } } await new Promise(r => setTimeout(r, 5)); } };
    window.__go = () => { window.__hold = false; const c = Q; Q = []; c.forEach(f => R(f)); }; });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push('PE ' + e.message.slice(0, 300))); p.on('console', m => { if (m.type() === 'error' || /THREE|shader|bras/i.test(m.text())) errs.push(m.text().slice(0, 900)); });
  await p.goto('http://localhost:8765/' + page + '?nostat=1&portail=y8&lang=en&defer=0' + q);
  http.createServer((rq, rs) => { let d = ''; rq.on('data', c => d += c); rq.on('end', async () => { const u = new URL(rq.url, 'http://x'); try {
    if (u.pathname === '/eval') { const r = await p.evaluate(s => (new (Object.getPrototypeOf(async function () {}).constructor)(s))().then(v => ({ ok: v }), e => ({ err: String(e && e.stack || e) })), d); rs.end(JSON.stringify(r)); }
    else if (u.pathname === '/shot') { await p.screenshot({ path: u.searchParams.get('path'), type: 'jpeg', quality: +(u.searchParams.get('q') || 88), timeout: 110000 }); rs.end('ok'); }
    else if (u.pathname === '/click') { await p.mouse.click(+u.searchParams.get('x'), +u.searchParams.get('y')); rs.end('ok'); }
    else if (u.pathname === '/errs') rs.end(errs.join('\n')); else if (u.pathname === '/quit') { rs.end('ok'); await b.close(); process.exit(0); } } catch (e) { rs.end(JSON.stringify({ err: String(e).slice(0, 500) })); } }); }).listen(+port); console.log('pret'); })();
