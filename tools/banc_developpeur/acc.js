// Écran des accessoires (voiture, camion de pompier, voiture garée loin), fumée de l'ancienne voiture, garage payant
module.exports=async({p,log,ev})=>{
const fs=require('fs');
await ev("(()=>{G.mode='play';G.mission=null;if(G.onFoot){G.inside=false;finishEnter({own:true});}P.cars=CARS.map(c=>c.id);P.day=3;P.cash=50000;P.neons=5000;P.car='hyper';setCar('hyper');noirTest=function(){};return 1})()");
await p.waitForTimeout(8000);
const shot=async n=>{await ev("shopDetail('g22')");await p.waitForTimeout(3500);fs.writeFileSync(`/home/user/t/acc_${n}.png`,Buffer.from((await p.evaluate(()=>document.getElementById('gCv').toDataURL())).split(',')[1],'base64'));};
const vue=async n=>p.screenshot({path:`/home/user/t/acc_${n}.jpg`,type:'jpeg',quality:82,timeout:90000});
const retour=async()=>{await ev("resume()");await p.waitForTimeout(500);};
const camion=(x,z)=>ev(`(()=>{const c=G.car;if(G.ride.kind==='own'){G.parked={mesh:carMesh,x:c.x,z:c.z,h:c.h};}const m=makeCar({id:'trafic',color:0xc01020},{model:'firetruck'});scene.add(m);m.position.set(${x},0,${z});finishEnter({r:{mesh:m,x:${x},z:${z},h:0},kind:'voiture'});return 1})()`);
const fum=()=>ev("JSON.stringify({fum:DMG.smk.filter(q=>q.t<q.life&&q.s.visible).length,pneus:TSMK.pool.filter(q=>q.visible).length,ride:G.ride.kind,lv:+dmgLevel().toFixed(2),cash:P.cash,mode:G.mode,h2:(document.querySelector('#screen h2')||{}).textContent||'',b:[...document.querySelectorAll('#screen .btn')].map(b=>b.textContent).join('|')})");
await shot('a');await vue('e');await retour();
await camion('G.car.x+6','G.car.z+2');await p.waitForTimeout(4000);await shot('b');await retour();
await ev("(()=>{G.car.x+=400;G.car.z+=300;return 1})()");await p.waitForTimeout(6000);await shot('c');await retour();
await ev("(()=>{const m=carMesh;scene.remove(m);finishEnter({own:true});P.dmgs={hyper:[[1,0,.5,1],[1,.5,.5,1],[-1,0,.5,1]]};DMG.dirty=true;return 1})()");await p.waitForTimeout(3000);log('abimee, conduite',await fum());
await camion('G.car.x+3','G.car.z+1');await p.waitForTimeout(400);log('camion pris, 0,4 s',await fum());await p.waitForTimeout(2500);log('camion pris, 3 s',await fum());
await ev("(()=>{const m=carMesh;scene.remove(m);finishEnter({own:true});P.cash=100;G.car.x=GARAGE.x;G.car.z=GARAGE.z+3;G.car.v=0;GARAGE.cool=0;return 1})()");await p.waitForTimeout(3000);log('garage, 100 $',await fum());await vue('f');
await ev("(document.getElementById('repNon').click(),P.cash=5000,GARAGE.cool=0,1)");await p.waitForTimeout(2500);log('garage, 5000 $',await fum());await vue('g');
await ev("(document.getElementById('repOk').click(),1)");await p.waitForTimeout(1500);log('reparee',await fum());
};
