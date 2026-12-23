module.exports={run:async({p,ev,W,shot,T,PH})=>{ const s=PH?'-tel':''; await ev('window.__rr=renderer.render.bind(renderer);window.__off=1;renderer.render=(a,b)=>{if(!__off)__rr(a,b)};0');
 for(let i=0;i<60&&!await ev('!!(G.mission&&G.mission.r3)');i++) await W(150); await W(300);
 await ev('G.mission=null;try{J1S.done=1;J1S.on=false}catch(e){};P.day=2;P.deliveries=5;P.cash=5000;P.morningOffer=2;G.j1Arm=0;G.offerT=-600;G.vtcT=G.voisT=900;TX.on=false;P.tx={day:2};setInterval(()=>document.querySelectorAll(".chestc,#lookCard").forEach(e=>e.remove()),50);window.__auto=()=>({fwd:0,side:0,brake:true});SB.end=performance.now()+1e6;0');
 const st=()=>ev('JSON.stringify({s:PLX.s,max:PLX.max,heat:Math.round(PLX.heat),hid:+PLX.hid.toFixed(1),seen:PLX.seen,can:plxCan(),stop:+PLX.stop.toFixed(1),cash:P.cash,cops:PLX.cops.map(a=>Math.round(Math.hypot(a.x-G.car.x,a.z-G.car.z))),w:!!PLX.w,bar:PLX.el&&PLX.el.textContent,froz:traffic.filter(a=>a.frozen).length,polices:traffic.filter(a=>a.police).length})');
 console.log('avant 5 min',await ev('plxCan()'),await st()); await ev('PLX.b=null;G.playT0=performance.now()-400000;0'); await W(200);
 for(let k=0;k<5;k++){ await ev('G.bumps=(G.bumps||0)+1;0'); await W(1400);} console.log('5 chocs',await st());
 for(let i=0;i<80;i++){ if(!await ev('PLX.s')) break; await W(200);} console.log('à l\'arrêt',await st());
 }};