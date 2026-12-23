module.exports = async ({ p, E, step, shot, log }) => {
  await step(1, 20); const req = [];
  await p.route(/action=avis/, r => { req.push(decodeURIComponent(r.request().url().split('?')[1]).slice(0, 160)); r.fulfill({ status: 200, contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: req.length < 2 ? '{"ok":false}' : '{"ok":true}' }); });
  await E('(()=>{P.deliveries=1;openMenu()})()'); await p.waitForTimeout(400); await shot('avis1', 1);
  await p.evaluate(() => document.getElementById('avisM').click()); await p.waitForTimeout(300); await p.focus('#avT');
  await p.keyboard.type('More cars please, mail me a.b@c.com 0612345678 fun'); await shot('avis2', 1);
  await p.evaluate(() => 0); const c0 = await E('P.cash'); await E('(()=>{window.__ac=[];const f=addCash;addCash=function(n,a,b){window.__ac.push([n,(new Error().stack.split(String.fromCharCode(10))[2]||"").trim().slice(0,40)]);return f.apply(this,arguments)}})()');
  const go = async () => { await p.evaluate(() => document.getElementById('avGo').click()); await p.waitForTimeout(600); return p.evaluate(() => { const e = document.getElementById('avE'); return e && e.offsetParent ? e.textContent : 'fermé · ' + document.getElementById('help').textContent; }); };
  log(await go()); log(await go(), 'gain', (await E('P.cash')) - c0, 'mode', await E('G.mode'), 'avis', await E('P.avis'), await E('JSON.stringify([window.__ac,P.cash])'));
  log(req.join('\n')); await E('openMenu()'); log('encore là', await p.evaluate(() => !!document.getElementById('avisM')));
};
