// ab.js : mission 2 abandonnée au volant de la Constancy City, puis fin normale · la voiture ne change jamais en roulant
module.exports = async ({ p, E, step, shot, txt, log }) => { const T = process.env.T || 'b';
  await step(2); await E('(G.car.x=G.mission.dx-9*Math.sin(G.car.h),G.car.z=G.mission.dz-9*Math.cos(G.car.h),0)'); await step(1); for (let i = 0; i < 12; i++) { await step(0.5); if (await E('CV.on')) break; }
  await E('(window.__o=carMesh,cvsSort(),CVS.n={kind:"voiture",r:{kind:"voiture",mesh:CV.mesh,x:CV.px,z:CV.pz,h:CV.h0}},G.entering={t:0,n:CVS.n},cvsAssis(),cvsPart(),0)'); await step(3);
  await E('(window.__m=carMesh,window.__l=[],G.car.v=16,0)'); await step(0.3); log('au volant', await E('({nac:carMesh===CV.mesh,on:CV.on,v:+G.car.v.toFixed(1)})'));
  await E('(G.mission=null,destBeacon.visible=false,0)');
  for (let i = 0; i < 60; i++) { await step(0.1, 30, `()=>{__EV('(carMesh!==__m&&(__l.push(+G.car.v.toFixed(2)),__m=carMesh),0)')}`); if (i % 15 === 0) log(await E('({v:+G.car.v.toFixed(1),nac:carMesh===CV.mesh,vieille:carMesh===__o,on:CV.on,chg:__l})')); }
  log('fin', await E('({v:+G.car.v.toFixed(1),vieille:carMesh===__o,visible:__o.visible&&!!__o.parent,on:CV.on,ride:G.ride.kind,chg:__l})'), JSON.stringify(await txt())); await shot(T + '1'); };
