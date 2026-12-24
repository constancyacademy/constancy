module.exports={run:async({p,ev,W,shot,T,PH})=>{ const s=PH?'-tel':''; await ev('window.__rr=renderer.render.bind(renderer);window.__off=1;renderer.render=(a,b)=>{if(!__off)__rr(a,b)};0');
 for(let i=0;i<60&&!await ev('!!(G.mission&&G.mission.r3)');i++) await W(150); await W(300);
 await ev('G.mission=null;try{J1S.done=1;J1S.on=false}catch(e){};P.day=2;P.deliveries=5;P.morningOffer=2;G.j1Arm=0;G.offerT=-600;G.vtcT=G.voisT=900;setInterval(()=>document.querySelectorAll(".chestc,#lookCard").forEach(e=>e.remove()),50);window.__auto=()=>({fwd:0,side:0,brake:true});0');
 const st=()=>ev('JSON.stringify({lcs:P.lcs,arm:LCS.arm,run:LCS.run,m:G.mission&&[G.mission.lcs,G.mission.cmd],fin:LCS.fin&&LCS.fin.st,act:LCS.act.map(a=>a.k),src:Object.keys(LCS.src),card:APL.el&&APL.el.textContent.slice(0,40),put:!!document.getElementById("lcsPut")})');
 /* appel 9 : le quai du Dépôt, puis chez lui */
 await ev('P.lcs={i:8,d:"x"};lcsGo(8);0'); console.log('au quai',await st());
 await ev('G.car.x=G.mission.dx+3;G.car.z=G.mission.dz;G.car.v=0;0'); for(let i=0;i<60&&await ev('!!(G.mission&&G.mission.lcs===8)');i++) await W(100); console.log('livré',await st());
 for(let i=0;i<150&&!await ev('!!(G.mission&&G.mission.lcs===9)');i++) await W(100); console.log('colis remis',await st()); await W(5000);
 await ev('G.car.x=G.mission.dx+3;G.car.z=G.mission.dz;G.car.v=0;0'); for(let i=0;i<150&&!await ev('!!document.getElementById("lcsPut")');i++) await W(100); console.log('chez lui',await st());
 await ev('__off=0;0'); await W(900); await shot('lm9-timbre'+s); await ev('__off=1;document.getElementById("lcsPut").click();0'); for(let i=0;i<60&&await ev('LCS.fin.st')!==4;i++) await W(80); await W(300); await ev('__off=0;0'); await W(1300); await shot('lm9-fin'+s); console.log('ouvert',await st(),await ev('renderer.info.render.calls+" · tenue "+collOk(COLL.costume.find(q=>q.id==="depot"))')); }};
