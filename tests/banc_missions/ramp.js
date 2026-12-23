module.exports={run:async({p,ev,W,shot,T,PH})=>{
 await ev('window.__rr=renderer.render.bind(renderer);window.__off=1;renderer.render=(a,b)=>{ if(!window.__off) window.__rr(a,b); };0'); const pic=async n=>{ await ev('window.__rk=[RAL.k,RAL.t,RAL.v];RAL.k=1e-6;RAL.v=1e-6;RAL.t=99;window.__off=0;0'); await W(1500); await shot(n+(PH?'-tel':'')); await ev('window.__off=1;[RAL.k,RAL.t,RAL.v]=window.__rk;0'); };
 for(let i=0;i<30&&!await ev('!!G.mission&&!G.onFoot&&cvReady()');i++) await W(500);
 await ev('G.car.x=G.mission.dx;G.car.z=G.mission.dz-14;G.car.v=9;window.__auto=()=>({fwd:0.3,side:0,brake:false});0');
 for(let i=0;i<60&&await ev('CV.on')!==1;i++) await W(100); await pic('r-iris');
 for(let i=0;i<80&&await ev('CV.on')!==2;i++) await W(100);
 await ev('traffic.forEach(a=>{if(a.mesh)a.mesh.visible=false;a.x=9999});G.car.x=CV.R.x;G.car.z=CV.R.z-14;G.car.v=36;window.__auto=()=>({fwd:1,side:0,brake:false});0'); await pic('r-avant');
 await ev('window.__lg=[];window.__it=setInterval(()=>__lg.push([+(performance.now()/1000).toFixed(2),+G.car.z.toFixed(1),+G.car.jy.toFixed(2),+(G.car.air||0).toFixed(2),+RAL.k.toFixed(2)]),50);0');
 for(let i=0;i<100;i++){ if(await ev('(G.car.air||0)>0.18')) break; await W(20);} await pic('r-saut'); await W(900); console.log(JSON.stringify(await ev('__lg.filter(a=>a[2]>0||a[4]<1)').then(a=>a.slice(0,60)))); console.log(await ev('JSON.stringify([CV.jump,CV.slow,CV.M&&CV.M.cvN,P.bestJump,G.bumps])'));
 await ev('G.car.z=CV.R.z+30;G.car.v=5;window.__auto=()=>({fwd:0,side:0,brake:true});G.bumps=(G.bumps||0)+1;0'); await W(600); console.log('choc',await ev('CV.M.cvN')); await ev('$("viewBtn").click()'); await W(700); await pic('r-fpv'); console.log(await ev('JSON.stringify([G.fpv,G.ride.kind,renderer.info.render.calls])')); }};
