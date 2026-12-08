// V310.203 (tâche 3 de la file du 6/12 23h25 · GamePix a refusé 2 fois) : un zip de plateforme sans lien ne contient AUCUN code de paiement, et la boutique marche toujours.
// 1) Lecture de chaque fichier texte du dossier du zip : échec si « paypal », « SHOP_PAY », « buyPack », « Secure payment », « client-id », « NEON_EUR », une balise ACHAT ou un prix en euros (cg, pg, y8, pk, ng, gx, dc).
//    itch et gj : le code d'achat doit être là (sinon on a cassé leur boutique).
// 2) Le jeu tourne tel quel (file://), en jeu : boutique onglet Néons (« Neons are earned by playing »), fiche d'un gadget, bouton « Acheter » sans assez de Néons, retour au jeu · 0 erreur de page.
// node tests/sans_achat.js dossier_build sortie_ [statique]   → code 0 si tout est vert, 1 sinon
const fs = require('fs'), path = require('path');
const dir = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/sa_', onlyStatic = process.argv.includes('statique');
const html = fs.readFileSync(dir + '/index.html', 'utf8'), por = (html.match(/window\.CONSTANCY_PORTAIL\s*=\s*"(\w+)"/) || [])[1] || 'site';
const SANS = ['cg', 'pg', 'y8', 'pk', 'ng', 'gx', 'dc', 'kg', 'gs', 'gm', 'idev', 'armor'].includes(por);
const RE = /paypal|SHOP_PAY|buyPack|Secure payment|client-id|NEON_EUR|@ACHAT|SANS-ACHAT|\d[.,]\d\d ?€|€ ?\d|\d+ ?€/gi;
let hits = {}, nFiles = 0;
(function walk(d) { for (const f of fs.readdirSync(d)) { const p = path.join(d, f), st = fs.statSync(p); if (st.isDirectory()) walk(p); else if (/\.(html|js|json|css|txt|md|xml|svg|webmanifest)$/i.test(f)) { nFiles++; const m = fs.readFileSync(p, 'utf8').match(RE); if (m) hits[path.relative(dir, p)] = m.length; } } })(dir);
const nHits = Object.values(hits).reduce((a, b) => a + b, 0);
let bad = 0;
if (SANS) { console.log((nHits ? 'KO ' : 'OK ') + 'STATIQUE ' + por + ' · ' + nFiles + ' fichiers lus · mots de paiement ' + nHits + (nHits ? ' ' + JSON.stringify(hits) : '')); if (nHits) bad++; }
else { const keep = (html.match(/SHOP_PAY/g) || []).length; console.log((keep ? 'OK ' : 'KO ') + 'STATIQUE ' + por + ' garde la boutique payante · SHOP_PAY ' + keep); if (!keep) bad++; }
if (onlyStatic) { console.log(bad ? 'SANS ACHAT : ROUGE' : 'SANS ACHAT : VERT'); process.exit(bad ? 1 : 0); }
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, locale: 'en-US' }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }));
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  const shot = async n => { try { const c = await ctx.newCDPSession(p); const r = await c.send('Page.captureScreenshot', { format: 'png' }); fs.writeFileSync(out + n + '.png', Buffer.from(r.data, 'base64')); await c.detach(); } catch (e) {} };
  await p.goto('file://' + dir + '/index.html?nostat=1&noprologue=1', { timeout: 300000 });
  await p.waitForFunction(() => { try { return window.__W().G.mode === 'play' && !document.getElementById('plLoad'); } catch (e) { return false; } }, null, { timeout: 900000, polling: 1000 }).catch(() => {});
  const txt = () => p.evaluate(() => ((document.getElementById('screen') || document.body).innerText || '').replace(/\s+/g, ' '));
  const r1 = await p.evaluate(() => { try { (window.__shop || window.__W()).openShop(null, 'packs'); return { n: document.querySelectorAll('[data-pk]').length }; } catch (e) { return { err: e.message }; } }); await p.waitForTimeout(600); const t1 = await txt(); await shot('packs');
  const r2 = await p.evaluate(() => { try { (window.__shop || window.__W()).openShop(null, 'car'); const c = document.querySelector('[data-g]'); if (c) c.click(); return { g: c && c.dataset.g }; } catch (e) { return { err: e.message }; } }); await p.waitForTimeout(800); const t2 = await txt(); await shot('gadget');
  const r3 = await p.evaluate(() => { try { const x = document.getElementById('gBuy'); if (x) x.click(); return { buy: !!x }; } catch (e) { return { err: e.message }; } }); await p.waitForTimeout(600); const t3 = await txt();
  const r4 = await p.evaluate(() => { try { const x = document.getElementById('gBack'); if (x) x.click(); return { back: !!x, mode: window.__W().G.mode }; } catch (e) { return { err: e.message }; } }); await p.waitForTimeout(800);
  const mode = await p.evaluate(() => { try { return window.__W().G.mode; } catch (e) { return '?'; } });
  const money = /€|EUR|Secure|PayPal|payment|0,99|0\.99|2,99|4,99/i;
  const okShop = !r1.err && !r2.err && !r3.err && !r4.err && (SANS ? r1.n === 0 && /earned by playing/i.test(t1) && !money.test(t1 + ' ' + t2 + ' ' + t3) : true);
  console.log((okShop ? 'OK ' : 'KO ') + 'BOUTIQUE ' + por + (r1.err||r2.err||r3.err||r4.err ? ' · exception ' + (r1.err||r2.err||r3.err||r4.err) : '') + ' · packs ' + r1.n + ' · onglet Néons : ' + t1.slice(0, 160));
  console.log('   fiche ' + (r2.g || '-') + ' : ' + t2.slice(0, 140) + ' | après « Acheter » : ' + t3.slice(0, 100) + ' | retour au jeu : ' + mode);
  console.log((errs.length ? 'KO ' : 'OK ') + 'ERREURS ' + (errs.length ? errs.slice(0, 3).join(' | ') : '0'));
  if (!okShop) bad++; if (errs.length) bad++;
  console.log(bad ? 'SANS ACHAT : ROUGE' : 'SANS ACHAT : VERT'); await b.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.log('ERREUR', e.message); process.exit(1); });
