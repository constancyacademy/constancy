// à pied : le lendemain loin de la voiture, puis il monte avec le joueur
module.exports=async({p,E,step,shot,log})=>{ await step(1); await E(`(P.chat={d:'x',j:'2026-1-1'},0)`); const Z=await E('[G.car.x,G.car.z,G.car.h]');
 log(await E(`(()=>{G.parked={mesh:carMesh,x:G.car.x,z:G.car.z,h:G.car.h};carMesh=null;G.ride={kind:'none'};G.onFoot=true;meMesh.visible=true;resetPose();G.me.x=G.car.x-Math.cos(G.car.h)*3+Math.sin(G.car.h)*-7;G.me.z=G.car.z+Math.sin(G.car.h)*3-Math.cos(G.car.h)*7;G.me.h=G.car.h;G.snapCam=true;ABR.a=null;return 1})()`)); await step(.3); await p.waitForTimeout(1500);
 const st=`(()=>{const a=ABR.a,o=ABR.o;return [a&&a.st,a&&+a.t.toFixed(1),o&&o.visible,o&&+Math.hypot(o.position.x-G.me.x,o.position.z-G.me.z).toFixed(1),G.onFoot,ABR.err]})()`;
 for(let k=0;k<6;k++){await step(1.3);await shot('pi_0'+k);log(k,await E(st))}
 for(let k=6;k<9;k++){await step(1.2,30,`()=>{__EV("G.me.x+=Math.sin(G.me.h)*.1,G.me.z+=Math.cos(G.me.h)*.1")}`);await shot('pi_0'+k);log(k,await E(st))}
 log(await E(`(()=>{try{finishEnter({own:true,kind:'own'});return 'monte'}catch(e){return e.message}})()`)); for(let k=9;k<12;k++){await step(1);await shot('pi_'+(k<10?'0':'')+k);log(k,await E(st))} };
