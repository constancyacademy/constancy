// V310.197 (GamePix 6/12 : « packs de Néons payants en euros avec Secure payment » refusés) : sur chaque porte, onglet Néons de la boutique ouvert en jeu,
// texte lu : aucun prix, aucun euro, aucun paiement sur les portes « sans mail ni lien » ; constancy.fr / itch / gj gardent la liste « Bientôt »
// node tests/boutique_sans_achat.js page.html sortie_ portail1 portail2 … [lang=en|fr]
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3], lang = (process.argv.find(a => /^lang=/.test(a)) || 'lang=en').slice(5), ports = process.argv.slice(4).filter(a => !/=/.test(a));
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] }); let bad = 0;
  for (const pt of ports) { const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, locale: lang === 'fr' ? 'fr-FR' : 'en-US' }); await ctx.route(/^https?:/, r => r.abort());
    await ctx.addInitScript(() => Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }));
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
    await p.goto('file://' + page + '?nostat=1&noprologue=1' + (pt === 'site' ? '' : '&portail=' + pt) + (lang === 'en' ? '&lang=en' : ''), { timeout: 300000 });
    await p.waitForFunction(() => { try { return window.__W().G.mode === 'play' && !document.getElementById('plLoad'); } catch (e) { return false; } }, null, { timeout: 600000, polling: 1000 }).catch(() => {});
    const r = await p.evaluate(() => { try { window.__shop.openShop(null, 'packs'); } catch (e) { return { err: e.message }; } const sc = document.getElementById('screen') || document.body; return { t: sc.innerText, n: sc.querySelectorAll('[data-pk]').length }; });
    await p.screenshot({ path: out + pt + '.png' });
    const t = (r.t || '').replace(/\s+/g, ' '), money = /€|EUR|\$|Secure|PayPal|paiement|payment|0,99|0\.99|2,99|4,99/i.test(t), off = !['site', 'itch', 'gj'].includes(pt);
    const ok = !r.err && (off ? !money && r.n === 0 : true); if (!ok) bad++;
    console.log(ok ? 'OK ' : 'KO ', pt, '· packs', r.n, '· argent', money, '·', (r.err || t).slice(0, 260), '· ERR', errs.length ? errs.slice(0, 2).join(' | ') : 'none');
    await ctx.close(); }
  console.log(bad ? 'BOUTIQUE KO ' + bad : 'BOUTIQUE OK'); await b.close(); })().catch(e => { console.log('ERREUR', e.message); process.exit(1); });
