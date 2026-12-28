// A : partie neuve sur PAGE · 1re livraison faite d'office puis 2e commande observée · SUITE=page : recharge cette page pendant la 2e commande, même partie
module.exports=async({p,log,ev,ctx})=>{
 const et=async n=>log(n,await ev('JSON.stringify({v:GAME_V,off:CV.off,on:CV.on,d:P.deliveries,cash:P.cash,j1N:G.j1N||0,ride:G.ride&&G.ride.kind,car:P.car,foot:!!G.onFoot,m:G.mission&&{t:G.mission.type,cv:G.mission.cv||0,d:Math.round(Math.hypot(G.mission.dx-G.car.x,G.mission.dz-G.car.z)),d0:Math.round(G.mission.d0||0)},hud:((document.getElementById("mission")||{}).textContent||"").slice(0,60),apl:!!APL.el,mode:G.mode})'));
 await ev('window.__rr=renderer.render.bind(renderer);renderer.render=()=>{};noirTest=function(){};0');
 const W=t=>p.waitForTimeout(t);
 const livre=async()=>{ const d=await ev('P.deliveries||0'); for(let i=0;i<240;i++){ if(await ev('!!G.mission&&!G.onFoot')&&i%16===0) await ev('G.car.x=G.mission.dx;G.car.z=G.mission.dz-14;G.car.v=8;window.__auto=()=>({fwd:0.3,side:0,brake:false});0'); await W(150); if(await ev('P.deliveries||0')>d) return true; } return false; };
 for(let i=0;i<40&&!await ev('!!G.mission&&!G.onFoot');i++) await W(500);
 await et('1re'); log('livrée 1',await livre()); await ev('window.__auto=()=>({fwd:.25,side:0,brake:false});0');
 for(let i=0;i<40&&!await ev('!!G.mission');i++) await W(250);
 await et('2e'); await W(12000); await et('2e +12 s');
 if(process.env.SUITE){ await ev('saveNow();0'); log('sauvé',await ev('JSON.stringify(P.mePos)'));
  await p.goto('http://localhost:8765/'+process.env.SUITE+'?nostat=1&lang=en&noreve=1&portail=y8');
  for(let k=0;k<200;k++){ await W(1000); const st=await p.evaluate(()=>{try{const G=window.__EV('G');const c=document.getElementById('cont');if(c&&c.getClientRects().length&&!window.__c1){window.__c1=1;setTimeout(()=>c.click(),10);}const w=document.getElementById('wgo');if(w)w.click();if(G.mode!=='play'){const B=[...document.querySelectorAll('button,.btn,[role=button]')].filter(e=>e.getClientRects().length&&/play|start|continue|skip|let.s go|drive|next|enter/i.test(e.textContent)&&!/phone|computer|account|new/i.test(e.textContent));if(B[0]&&(!window.__lb||Date.now()-window.__lb>2500)){window.__lb=Date.now();const e=B[0];setTimeout(()=>e.click(),10);}}return G.mode+'|'+(window.__zonesPretes?1:0);}catch(e){return 'x';}}); if(/^play/.test(st)&&k>3){log('reprise',st);break;} }
  await ev('renderer.render=()=>{};noirTest=function(){};0'); await W(3000); await et('reprise'); for(let i=0;i<60&&!await ev('!!G.mission');i++) await W(500); await et('reprise, commande'); log('voiture à',await ev('G.parked?Math.round(Math.hypot(G.parked.x-G.me.x,G.parked.z-G.me.z)):"?"')); await ev('G.me.x=G.parked.x+2.2;G.me.z=G.parked.z;0'); await W(1500); await ev('typeof toggleCar==="function"&&toggleCar();0'); await W(5000); await et('remonté'); }
 log('livrée 2',await livre()); await ev('window.__auto=()=>({fwd:.2,side:0,brake:false});0'); await W(5000); await et('après la 2e'); for(let i=0;i<60&&!await ev('!!G.mission');i++) await W(500); await et('3e');
};
