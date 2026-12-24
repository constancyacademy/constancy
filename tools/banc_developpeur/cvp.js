module.exports={run:async({p,ev,W,T})=>{ await ev('window.__rr=renderer.render.bind(renderer);renderer.render=()=>{};0');
 await p.evaluate(()=>{window.__ac=[];const E=window.__EV;E('(()=>{const f=addCash;addCash=function(n,g){const a=P.cash;f(n,g);__ac.push([n,!!g,P.cash-a,P.xp,(new Error()).stack.split("\\n").slice(2,4).map(x=>x.trim().split(" ")[1]).join("<")]);};return 1})()');});
 if(process.env.SEC) await ev('CV.off=1;0');
 for(let i=0;i<30&&!await ev('!!G.mission&&!G.onFoot');i++) await W(500);
 const c0=await ev('P.cash'); await ev('G.car.x=G.mission.dx;G.car.z=G.mission.dz-14;G.car.v=9;window.__auto=()=>({fwd:0.3,side:0,brake:false});0');
 let vu=0; for(let i=0;i<300;i++){ await W(150); const s=JSON.parse(await ev('JSON.stringify({on:CV.on,d:P.deliveries,cash:P.cash,m:!!G.mission,n:CV.jump})')); if(s.on===2&&!vu){vu=1;await ev('window.__auto=()=>({fwd:1,side:Math.max(-.3,Math.min(.3,(G.car.x-(CV.M?CV.M.dx:G.car.x))*0.06+Math.sin(G.car.h)*1.2)),brake:false});0');} if(s.on===3)await ev('window.__auto=()=>({fwd:0,side:0,brake:true});0'); if(vu&&s.on===0){await W(2500);break;}
  if(process.env.SEC&&s.d>=2){await W(2500);break;} if(process.env.SEC&&!s.on&&s.m&&i%20===10) await ev('G.car.x=G.mission.dx;G.car.z=G.mission.dz-14;G.car.v=9;0'); }
 console.log(T(),'départ',c0,'fin',await ev('P.cash'),'livraisons',await ev('P.deliveries'),JSON.stringify(await p.evaluate(()=>window.__ac))); }};
