// V310.219b · arrivée par lien : une requête « arrivee-lien » par code ?s= et par navigateur, avec le code du lien (pas la 1re source)
// node tests/arrivee_lien.js http://127.0.0.1:PORT
const { chromium } = require('playwright');
(async () => { const base = process.argv[2]; const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'] });
  const ctx = await b.newContext(); const hits = []; await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => { const u = r.request().url(); if (/action=ev/.test(u)) hits.push(u.replace(/^.*\?/, '').slice(0, 90)); r.abort(); });
  const fs = require('fs'); await ctx.route(/three/, r => { const u = r.request().url(); let f = null; if (/three\.min\.js/.test(u)) f = '/tmp/three128/package/build/three.min.js'; else { const m = /three@0\.128\.0\/(examples\/js\/.*)$/.exec(u); if (m) f = '/tmp/three128/package/' + m[1]; } if (f && fs.existsSync(f)) r.fulfill({ body: fs.readFileSync(f), contentType: 'application/javascript' }); else r.fallback(); });
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 120)));
  for (const c of ['tt', 'jvc', 'tt', 'ig1']) { await p.goto(base + '/?s=' + c); await p.waitForTimeout(6000); console.log(c, '→', hits.filter(h => /arrivee/.test(h)).join(' | ')); hits.length = 0; }
  console.log('erreurs', errs.length, errs.slice(0, 2).join(' | ')); await b.close(); })();
