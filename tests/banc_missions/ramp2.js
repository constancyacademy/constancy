module.exports={run:async({p,ev,W,shot,T,PH})=>{
 await ev('window.__rr=renderer.render.bind(renderer);window.__off=1;renderer.render=(a,b)=>{ if(!window.__off) window.__rr(a,b); };0'); const pic=async n=>{ await ev('window.__off=0;0'); await W(1700); await shot(n+(PH?'-tel':'')); await ev('window.__off=1;0'); };
 for(let i=0;i<30&&!await ev('!!G.mission&&!G.onFoot&&cvReady()');i++) await W(500);
 await ev('G.car.x=G.mission.dx;G.car.z=G.mission.dz-14;G.car.v=9;window.__auto=()=>({fwd:0.3,side:0,brake:false});0');
 for(let i=0;i<60&&await ev('CV.on')!==1;i++) await W(100); await ev('G.car.v=0;window.__auto=()=>({fwd:0,side:0,brake:true});0'); await W(500); await pic('r2-iris'); await ev('window.__auto=()=>({fwd:0.5,side:0,brake:false});0');
 for(let i=0;i<80&&await ev('CV.on')!==2;i++) await W(100);
 await ev('traffic.forEach(a=>{if(a.mesh)a.mesh.visible=false;a.x=9999});G.car.x=CV.R.x+3;G.car.z=CV.R.z-12;G.car.v=0;G.snapCam=true;window.__auto=()=>({fwd:0,side:0,brake:true});0'); await W(1500); await pic('r2-avant');
 await ev('G.fpv=true;0'); await W(500); await pic('r2-fpv'); console.log(await ev('JSON.stringify([G.fpv,G.ride.kind,CV.on])')); }};
