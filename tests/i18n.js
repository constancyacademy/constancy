// node i18n.js <url> <tag> : textes français restants (Concession, deux-roues, boutique des néons, agence) dans un zip anglais
const { chromium, devices } = require('/home/claude/pw/node_modules/playwright');
(async () => { const [url, tag] = process.argv.slice(2); const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=swiftshader','--enable-unsafe-swiftshader','--mute-audio'] });
 const ctx = await b.newContext({ ...devices['iPhone 13'] }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort()); await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
 const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160))); await p.goto(url);
 const tapTxt = async (re) => p.evaluate((src) => { const R = new RegExp(src, 'i'); const el = [...document.querySelectorAll('button,div,span,a')].filter(e => e.getClientRects().length && R.test(e.textContent) && e.children.length < 4).pop(); if (!el) return false; el.click(); return true; }, re);
 for (let i = 0; i < 150; i++) { await p.waitForTimeout(1000); if (i % 3 === 0) await tapTxt('Tap to|Continue|Play now|Touchez|Jouer'); const ok = await p.evaluate(() => { try { return window.__TG().G.mode === 'play' && window.__zonesPretes; } catch (e) { return false; } }); if (ok) break; }
 await p.waitForTimeout(2000); const shot = async n => { await p.waitForTimeout(700); await p.screenshot({ path: `/home/claude/cap/${tag}_${n}.jpg`, quality: 60 }); };
 const W = f => p.evaluate(f).catch(e => 'ERR ' + String(e).slice(0, 80));
 await W(() => { const P = window.__W().P || window.__TG().P; window.__W().openShop(); }); await shot('concession');
 await W(() => document.getElementById('shop2r') && document.getElementById('shop2r').click()); await shot('deuxroues');
 await W(() => { const T = window.__TG(); T.G.mode = 'play'; document.getElementById('screen').classList.add('hidden'); document.getElementById('shopBtn').click(); }); await shot('neons');
 await W(() => { const t = document.querySelector('[data-gt="car"]'); t && t.click(); }); await shot('neons_car');
 await W(() => { const T = window.__TG(); T.G.mode = 'play'; document.getElementById('screen').classList.add('hidden'); try { window.__W().phoneAgence(); } catch (e) { return String(e); } }); await shot('agence');
 const miss = await W(() => (window.__i18nMiss ? window.__i18nMiss() : [])); const txt = await W(() => { const s = document.getElementById('screen'), ph = document.querySelector('#phone, .phone, [id*=phone]'); return ((s ? s.innerText : '') + ' ¶ ' + (ph ? ph.innerText : '')).replace(/\n+/g, ' · ').slice(0, 1500); }); console.log('ÉCRAN AGENCE :', txt);
 require('fs').writeFileSync('/tmp/miss_' + tag + '.json', JSON.stringify(miss)); console.log(tag, 'manquants', miss.length); console.log('erreurs', errs.length, errs.slice(0, 3)); await b.close(); })();
