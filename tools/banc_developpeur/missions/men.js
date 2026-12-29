module.exports = async ({ p, E, step, shot, txt, log, PH }) => { const st = async n => log(n, await E(`({mode:G.mode,foot:G.onFoot,car:P.car,ride:G.ride&&G.ride.kind,story:storyStep(),m:G.mission&&{t:G.mission.type,c:G.mission.chain,cv:G.mission.cv},act:ACT.on&&ACT.k,j1s:J1S.cur,gps:G.gpsDest,cible:(()=>{const t=gpsTarget();return t&&[Math.round(t.x),Math.round(t.z)]})(),pos:[Math.round(target().x),Math.round(target().z)],cash:P.cash,liv:P.deliveries,c:P.counts})`), await txt());
  for (let k = 0; k < 3; k++) { await E('G.car.x=G.mission.dx-9,G.car.z=G.mission.dz,G.car.h=Math.PI/2,G.car.v=6,0'); await step(k==0?11:7, 20); }
  await st('3 livraisons'); await E('J1S.off=1,G.j1Arm=0,0'); log('LM', await E('({mentor:[LM.mentor.x,LM.mentor.z],marine:[LM.marine.x,LM.marine.z],shop:[LM.shop.x,LM.shop.z],depot:[LM.depot.x,LM.depot.z]})'));
  // libre, on roule vers la marina
  await E('(G.mission=null,destBeacon.visible=false,G.car.x=LM.marine.x-30,G.car.z=LM.marine.z-10,G.car.v=0,0)'); 
  for (let i = 0; i < 4; i++) { await step(17, 20); await st('libre ' + (i + 1) * 17); if (await E('!!G.mission')) await E('(G.mission=null,destBeacon.visible=false,0)'); } await shot('men1');
  await E('(G.mission=null,G.car.x=LM.marine.x-2,G.car.z=LM.marine.z,G.car.v=0,0)'); await step(1); await st('agence'); await shot('men2');
  await p.evaluate(() => { const b = document.querySelector('[data-v="jetski"]'); if (b) b.click(); }); await step(1); await st('jetski touché'); await p.evaluate(() => { const b = document.getElementById('close'); if (b) b.click(); }); await step(1);
  await E('(G.car.x=LM.mentor.x-12,G.car.z=LM.mentor.z,G.car.v=0,0)'); await step(2); await st('voiture au ponton'); await shot('men3');
  await E('toggleCar()'); await step(3); await st('à pied'); await E('(G.me.x=LM.mentor.x-1,G.me.z=LM.mentor.z,0)'); await step(1); await st('mentor'); await shot('men4');
  await p.evaluate(() => document.getElementById('go') && document.getElementById('go').click()); await step(1); await shot('men5');
  for (let i = 0; i < 3; i++) { await p.evaluate(() => { document.querySelector('.opt[data-k="1"]').click(); document.getElementById('nx').click(); }); await step(.5); } await st('fin quiz'); await shot('men6'); await p.evaluate(() => document.getElementById('ok').click());
  for (let i = 0; i < 4; i++) { await step(17, 20); await st('après ' + (i + 1) * 17); if (await E('!!G.mission')) await E('(G.mission=null,destBeacon.visible=false,0)'); } await shot('men7');
};
