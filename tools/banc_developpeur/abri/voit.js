// CARS=citadine,coupe ACTS=salut,route,dort · vue du jeu, vue proche derrière, vue intérieure
module.exports=async({p,E,step,shot,log})=>{ const T=process.env.T||'q', CA=(process.env.CARS||'citadine').split(','), AC=(process.env.ACTS||'salut,route,dort').split(',');
 await step(1); await E(`(P.chat={d:'2026-01-01',j:todayStr()},ABR.a=null,0)`); await step(1); await p.waitForTimeout(1500); await step(.5);
 for(const car of CA){ await E(`(P.cars.includes('${car}')||P.cars.push('${car}'),P.car='${car}',setCar('${car}'),0)`); await step(1.5); await E('(G.snapCam=true,0)');
  for(const ac of AC){ await E(`(ABR.a.act='${ac}',ABR.a.pt=${ac==='salut'?1.5:1},0)`); await step(1.6,30,`()=>{__EV("G.car.v=0")}`);
   await shot(T+'_'+car+'_'+ac+'_jeu');
   if(!process.env.JEU){ await E(`(()=>{window.__R0=window.__R0||renderer.render.bind(renderer);renderer.render=(S,C)=>{if(C===camera){const c=G.car,s=Math.sin(c.h),k=Math.cos(c.h),y=carMesh.position.y,f=(a,b,d)=>[c.x+a*k+d*s,y+b,c.z-a*s+d*k];camera.position.set(...f(.5,2.0,-4));camera.lookAt(...f(0,1.3,-1));camera.updateMatrixWorld()}return __R0(S,C)}})()`); await shot(T+'_'+car+'_'+ac+'_pres'); await E('(renderer.render=__R0,0)'); }
   if(!process.env.NOINT){ await E(`(G.camView=3,G.fpv=true,G.snapCam=true,0)`);await step(.9);await shot(T+'_'+car+'_'+ac+'_int');log(car,ac,await E('[HAB.id,ABR.err,ABR.o.visible,ABR.a.st,ABR.a.act]'));await E(`(G.camView=0,G.fpv=false,G.snapCam=true,0)`);await step(.4);} } } };
