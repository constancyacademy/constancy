module.exports = async ({ E, step, shot, txt, log, PH }) => { const st = async n => log(n, await E(`({mode:G.mode,foot:G.onFoot,car:P.car,ride:G.ride&&G.ride.kind,obj:P.objective,story:storyStep(),m:G.mission&&{t:G.mission.type,c:G.mission.chain,cv:G.mission.cv},gps:G.gpsDest,cible:(()=>{const t=gpsTarget();return t&&[Math.round(t.x),Math.round(t.z)]})(),pos:[Math.round(target().x),Math.round(target().z)],cash:P.cash,liv:P.deliveries})`), await txt());
  await st('0'); await shot('dep0'); for (let i = 1; i <= 6; i++) { await step(3); await st(String(i * 3) + 's'); } await shot('dep1');
  // livre en se posant près du client
  for (let k = 0; k < 3; k++) { await E('G.car.x=G.mission.dx-9,G.car.z=G.mission.dz,G.car.h=Math.PI/2,G.car.v=6,0').catch(()=>{}); for (let i = 0; i < 5; i++) { await step(2); await st('L' + k + '+' + (i * 2 + 2)); if (i === 1 || i === 4) await shot('liv' + k + '_' + i); } }
};
