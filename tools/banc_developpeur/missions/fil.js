module.exports = async ({ p, E, step, shot, txt, log, PH }) => { const st = async n => log(n, await E(`({mode:G.mode,foot:G.onFoot,ride:G.ride&&G.ride.kind,m:G.mission&&G.mission.type,gps:G.gpsDest,cible:(()=>{const t=gpsTarget();return t&&[Math.round(t.x),Math.round(t.z)]})(),pos:[Math.round(target().x),Math.round(target().z)],ht:hintTarget(),ph:Object.keys(beacons).filter(k=>beacons[k].visible).join(),cash:P.cash})`), await txt());
  const T = process.env.T || (PH ? 'h' : 'pc');
  // objectif « Ma boîte » : le Mentor d'abord
  await E('(destBeacon.visible=false,G.mission=null,P.objective="boite",P.storyI=0,r3Mission(),0)'); await step(2); await st('boite'); await shot('fil1' + T);
  await E('(G.car.x=LM.marine.x-60,G.car.z=LM.marine.z,G.car.h=Math.PI/2,G.car.v=14,0)'); await step(3, 30, '()=>{const E=window.__EV;E("G.car.z=LM.marine.z,G.car.v=14,0")}'); await st('passe devant la marine');
  await E('(G.car.x=LM.marine.x-2,G.car.z=LM.marine.z,G.car.v=0,0)'); await step(1); await st('arrêté à la marine'); await shot('fil2' + T);
  await E('(G.car.x=LM.mentor.x-14,G.car.z=LM.mentor.z,G.car.v=0,0)'); await step(2); await st('ponton'); await shot('fil3' + T);
  await E('(P.counts.mentor=1,P.mentorDone=1,storyCheck(),G.r3Goal=null,0)');
  // jour 2, pas assez d'argent
  await E('(G.j1Arm=0,J1S.done=true,P.day=2,P.cars=["citadine"],P.objective="cash",P.storyI=1,P.deliveries=4,P.cash=3200,G.mission=null,destBeacon.visible=false,G.gpsDest=null,G.gpsUser=0,storyStart(),0)'); await step(1.2); await st('dealer sans argent'); await shot('fil4' + T);
  await step(6); await st('+6 s (commande auto)');
  await E('(G.mission=null,destBeacon.visible=false,P.cash=16000,0)'); await step(1); await st('dealer avec argent'); await shot('fil5' + T); await step(20); await st('+20 s sans bouger');
  await E('filTouche()'); await step(.5); await st('touché');
  // Concession sans argent
  await E('(G.mission=null,destBeacon.visible=false,P.cash=900,G.car.x=LM.shop.x-2,G.car.z=LM.shop.z,G.car.v=0,0)'); await step(1); await p.evaluate(() => document.querySelector('[data-id="coupe"]').click()); await step(.3); await shot('fil6' + T); await st('trop cher'); await p.evaluate(() => document.querySelector('[data-id="coupe"]').click()); await step(.6); await st('dépôt');
  // jet-ski jour 2
  await E('(G.mission=null,destBeacon.visible=false,P.cash=30000,P.veh=[],G.gpsDest=null,G.gpsUser=0,G.car.x=LM.marine.x-2,G.car.z=LM.marine.z,G.car.v=0,0)'); await step(1); await st('agence J2'); await p.evaluate(() => document.querySelector('[data-v="jetski"]').click()); await step(2.5); await st('jet-ski'); await shot('fil7' + T);
  await step(10); await st('jet-ski +10');
  // action : le GPS suit
  await E('(actGps(100,100),ACT.on=true,0)'); await step(.3); await st('actGps'); await E('(actClean&&0,ACT.on=false,G.gpsDest=null,0)');
};
