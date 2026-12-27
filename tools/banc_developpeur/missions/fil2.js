module.exports = async ({ E, step, shot, txt, log }) => { 
  await E('(G.j1Arm=0,J1S.done=true,P.day=2,P.cars=["citadine"],P.objective="cash",P.storyI=1,P.deliveries=4,P.cash=3200,G.mission=null,destBeacon.visible=false,G.gpsDest=null,G.gpsUser=0,storyStart(),0)'); await step(1.2); await shot('g1'); await step(6); log(await txt()); await shot('g2');
  await E('(G.mission=null,destBeacon.visible=false,P.cash=16000,G.car.x=-100,G.car.z=0,toggleCar(),0)'); await step(3); await E('(G.me.x=-30,G.me.z=60,0)'); await step(1); log(await txt()); await shot('g3'); };
