// arret.js : aucune façon de changer de voiture ne la change en roulant · CAS=coupe|tel|pret|rendu|abandon · V=vitesse
module.exports = async ({ p, E, step, shot, txt, log }) => { const e = process.env, T = e.T || 'a', C = e.CAS || 'coupe', V = +(e.V || 14);
  await step(2);
  await E('(P.deliveries=4,G.j1N=4,G.mission=null,destBeacon.visible=false,G.j1Arm=0,0)');
  const mes = `(()=>{const q=window.__q=window.__q||{id:G.ride.kind+":"+P.car,m:carMesh,l:[]};const id=G.ride.kind+":"+P.car;if(q.m!==carMesh||q.id!==id){q.l.push({de:q.id,a:id,v:+G.car.v.toFixed(2),pied:G.onFoot});q.m=carMesh;q.id=id}return 0})()`;
  const va = async s => { for (let i = 0; i < s * 10; i++) await step(0.1, 30, `()=>{__EV('${mes}')}`); };
  const dis = async n => log(n, await E('({car:P.car,v:+G.car.v.toFixed(1),cash:P.cash,mode:G.mode,att:!!(typeof ARR!=="undefined"&&ARR.f),pret:P.pret&&Math.round(P.pret.t),chg:window.__q&&window.__q.l})'), JSON.stringify(await txt()).slice(0, 260));
  if (C === 'rendu') await E('(P.pret={t:1.5,old:P.car},P.car="nacre",setCar("nacre"),0)');
  if (C === 'tel') await E('(P.cars.push("coupe"),0)');
  if (C === 'coupe') await E('(P.cash=9e4,0)');
  if (C === 'pret') await E('(P.srJ=0,srDue=()=>true,0)');
  await E(mes); await E(`(G.car.v=${V},0)`); await va(0.2); await dis('depart');
  if (C === 'coupe') await E('(coupeBuy(),0)');
  if (C === 'pret') await E('(srTake(),0)');
  if (C === 'tel') { await E('(setMode("phone"),phoneShop(),0)'); await p.evaluate(() => { const b = [...document.querySelectorAll('[data-deliver]')].find(b => /coupe/.test(b.dataset.deliver)); if (b) b.click(); }); }
  await va(0.3); await dis('demande'); await shot(T + '1'); await va(3); await dis('3 s'); await shot(T + '2'); 
  if (C === 'rendu') { await E('(G.car.v=12,0)'); await va(1); await dis('roule encore'); await E('(G.car.v=0,0)'); await va(3); await dis('arret'); }
  await va(3); await dis('fin'); await shot(T + '3'); };
