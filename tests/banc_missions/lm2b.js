module.exports={run:async({p,ev,W,shot,T,PH})=>{ const s=PH?'-tel':''; await ev('window.__rr=renderer.render.bind(renderer);window.__off=1;renderer.render=(a,b)=>{if(!__off)__rr(a,b)};0');
 for(let i=0;i<40&&await ev('!!document.getElementById("plLoad")');i++) await W(400);
 const pic=async n=>{ await ev('__off=0;0'); await W(700); await shot(n+s); await ev('__off=1;0'); };
 const lane=()=>ev('(MSGL.el||document.getElementById("lane")).innerText.replace(/\\n+/g," | ")');
 // hors Jour 1 : la suite est finie
 await ev('G.mission=null;try{J1S.done=1}catch(e){};G.j1Arm=0;P.day=2;P.deliveries=5;setInterval(()=>document.querySelectorAll(".chestc").forEach(e=>e.remove()),100);window.__auto=()=>({fwd:0,side:0,brake:true});ACT.cool=0;Object.defineProperty(G,"mission",{get:()=>null,set(){},configurable:true});0');
 const go=async k=>{ for(let i=0;i<20;i++){ await ev('G.mission=null;G.j1Arm=0;TX.on=false;(document.getElementById("lookCard")||{remove(){}}).remove();document.querySelectorAll(".chestc").forEach(e=>e.remove());0'); if(await ev('actEligible()')) break; await W(200);} await ev(`G.mission=null;ACT.cool=0;G.crForce=true;window.__o=actStart("${k}");G.crForce=false;0`); return ev('[__o,ACT.on,ACT.rot]'); };
 console.log('départ',await go('panne')); await W(200); console.log(await lane()); await ev('MIS.t=9;0'); await pic('lm2-carte');
 await ev('MIS.t=0.2;0'); await W(900); console.log('carte partie',await ev('!document.getElementById("misCard")'));
 // victoire en argent, puis en or
 await ev('ACT.t=20;actEnd(true);0'); await W(60); await ev('__off=0;0'); await W(450); await shot('lm2-fin'+s); await ev('__off=1;0'); console.log(await ev('JSON.stringify(P.mis)'), (await ev('(document.getElementById("misEnd")||{innerText:"-"}).innerText')).replace(/\n/g,' | '));
 await W(1500); console.log('repart',await go('panne'),(await lane())); await ev('ACT.t=40;actEnd(true);0'); await W(250); console.log((await ev('(document.getElementById("misEnd")||{innerText:"-"}).innerText')).replace(/\n/g,' | '));
 for(const k of ['fourgon','rouge','paparazzi','crew']){ await W(200); const g=await go(k); await W(250); const l=await lane(); if(k==='fourgon') await ev('ACT.t=41;ACT.near=6;ACT.van.x=G.car.x+3;ACT.van.z=G.car.z;0'),await W(250); await ev('actEnd(true);0'); console.log(k,g[1],l.slice(0,150),await ev(`JSON.stringify(P.mis.${k})`)); }
 await W(300); await ev('G.mission=null;openPhone();0'); await W(500); await shot('lm2-phone'+s); await p.click('[data-app=trophies]'); await W(500); await shot('lm2-trophees'+s); console.log((await ev('document.querySelector(".phone").innerText')).replace(/\n+/g,' | ')); await ev('resume();saveNow();0'); console.log(await ev('JSON.stringify(store.load().mis)')); }};
