// État de la préchauffe seconde par seconde, voiture à l'arrêt sur l'avenue du trajet
module.exports=async({p,log,ev,PH})=>{ await p.waitForTimeout(6000);
 await ev("(()=>{const g=document.getElementById('guide');if(g)g.remove();if(G.mode!=='play')G.mode='play';if(G.onFoot){G.inside=false;finishEnter({own:true});} window.__virtOn=true; G.viewK=1; noirTest=function(){}; G.car.x=4;G.car.z=385;G.car.h=Math.PI;G.car.v=0;G.snapCam=true;window.__auto=()=>({fwd:0,side:0,brake:true}); return 1;})()");
 for(let i=0;i<+(process.env.N||10);i++){ await p.waitForTimeout(1000);
  const r=await ev("(()=>{const rt=renderer.getRenderTarget(),c=window.__chauffe();return JSON.stringify({o:c.objets,p:c.programmes,ec:c.enCours,f:c.file,s:c.sauts,e:c.erreur,enc:CHF.enc,rt:rt?rt.texture.encoding:'nul',oe:renderer.outputEncoding,L:CHF.lights?CHF.lights.length:-1,w:CHF.wantL,ext:!!CHF.ext,ne:CHF.ne,sc:JAN.scans,st:G.started?1:0,m:G.mode,fr:renderer.info.render.frame,dp:window.__delP,np:renderer.info.programs.length,dt:window.__delT.slice(-3)});})()");
  log(i+' '+r); } };
