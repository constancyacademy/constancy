module.exports={run:async({p,ev,W,shot,T,PH})=>{ const st=()=>ev('JSON.stringify({on:CV.on,why:CV.why,t:+CV.t.toFixed(1),x:+G.car.x.toFixed(1),z:+G.car.z.toFixed(1),v:+G.car.v.toFixed(1),jy:+(G.car.jy||0).toFixed(2),air:+(G.car.air||0).toFixed(2),n:CV.M&&CV.M.cvN,ral:+RAL.k.toFixed(2),R:CV.R&&[CV.R.x,CV.R.z,CV.R.y0],own:G.ride.kind,d:P.deliveries,cash:P.cash,m:G.mission&&[G.mission.dx,G.mission.dz,G.mission.cv,G.mission.chain],calls:renderer.info.render.calls,arm:!!G.j1Arm})');
 // accélère : rendu coupé sauf pour les images
 await ev('window.__rr=renderer.render.bind(renderer);window.__off=1;renderer.render=(a,b)=>{ if(!window.__off) window.__rr(a,b); };0'); const pic=async n=>{ await ev('window.__off=0'); await W(1800); await shot(n+(PH?'-tel':'')); await ev('window.__off=1'); };
 for(let i=0;i<40&&!await ev('cvReady()');i++) await W(1000); console.log(T(),'modèle',await ev('cvReady()'));
 for(let i=0;i<30&&!await ev('!!G.mission&&!G.onFoot');i++) await W(500); await ev('G.car.x=G.mission.dx;G.car.z=G.mission.dz-14;G.car.v=9;window.__auto=()=>({fwd:0.3,side:0,brake:false});0'); let last='',pics={};
 for(let i=0;i<130;i++){ await W(150); const s=JSON.parse(await st()); const k=s.on+'|'+(s.air>0?'a':'')+(s.m&&s.m[3]); if(k!==last||i%12===0){ console.log(T(),JSON.stringify(s)); last=k; }
  const MO=process.env.MODE; if(s.on===2&&s.t>1.5&&MO&&!pics.m){pics.m=1; if(MO==='abandon'){await ev('endMission(false)');} if(MO==='sortie'){await ev('window.__auto=()=>({fwd:0,side:0,brake:true});toggleCar()');} if(MO==='choc'){await ev('G.bumps=(G.bumps||0)+1;0');} if(MO==='fpv'){await ev('$("viewBtn").click()');await W(1200);await pic('cvfpv');await ev('$("viewBtn").click()');} await W(4000);await pic('cv-'+MO);console.log(MO,await st(),await ev('JSON.stringify({pied:G.onFoot,parked:!!G.parked,car:!!carMesh,m:G.mission&&G.mission.type,ram:RAMPS.length,mesh:!!CV.mesh})'));if(MO!=='choc'&&MO!=='fpv')break;}
  if(s.on===2&&s.R&&!pics.r&&s.z>s.R[1]-26&&s.z<s.R[1]){pics.r=1;await pic('cvr');}
  if(s.on===1&&!pics.a&&s.t>0.4){pics.a=1;await pic('cv1');}
  if(s.on===2&&!pics.b){pics.b=1;await ev('window.__auto=()=>({fwd:1,side:Math.max(-.3,Math.min(.3,(G.car.x-(CV.M?CV.M.dx:G.car.x))*0.06+Math.sin(G.car.h)*1.2)),brake:false});0');await W(900);await pic('cv2');}
  if(s.on===2&&s.air>0.12&&!pics.c){pics.c=1;await pic('cv3');}
  if(s.on===3&&!pics.d){pics.d=1;await ev('window.__auto=()=>({fwd:0,side:0,brake:true});0');await pic('cv4');}
  if(pics.d&&s.on===0&&!pics.e){pics.e=1;await pic('cv5');console.log(await st());break;} }
 console.log('fin',await st(), await ev('RAMPS.length+" "+P.car+" "+P.bestJump+" "+(G.idle||0)')); }};
