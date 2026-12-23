// Trajet en ville du • Testeur (__dr3 : avenues nord-sud x = 56k + 4, z de 385 à −385), position imposée à vitesse fixe.
// Dessins comptés sur la carte graphique puis envoyés vides (DESSIN=1 pour les envoyer vraiment) : on mesure le calcul, pas le remplissage.
// NOM, AV (nombre d'avenues, 3), VIT (m/s, 40), PROF=1 (profil par fonction et par image), ATT (s d'attente au départ, 30)
module.exports=async({p,log,ev,PH})=>{ const fs=require('fs'), NOM=process.env.NOM||'x', AV=+(process.env.AV||3), VIT=+(process.env.VIT||40), ATT=+(process.env.ATT||30);
 await p.waitForTimeout(6000);
 await ev("(()=>{const g=document.getElementById('guide');if(g)g.remove();if(G.mode!=='play')G.mode='play';if(G.onFoot){G.inside=false;finishEnter({own:true});} window.__virtOn=true; G.viewK=1; noirTest=function(){}; return 1;})()");
 await p.waitForTimeout(2000);
 await p.evaluate(({nodraw,ab})=>{ const E=window.__EV, R=E('renderer'), gl=R.getContext(), B=window.__B={nodraw,d:0,t:0,pg:0,tx:0,txp:0,bb:0,F:[],rec:0,fi:0,lt:[]};
  const T=(m,n)=>m===4?n/3:m===5||m===6?n-2:0;
  { const o=gl.drawElements.bind(gl); gl.drawElements=function(m,c,ty,of){B.d++;B.t+=T(m,c);return o(m,B.nodraw?0:c,ty,of);}; }
  { const o=gl.drawArrays.bind(gl); gl.drawArrays=function(m,f,c){B.d++;B.t+=T(m,c);return o(m,f,B.nodraw?0:c);}; }
  { const o=gl.drawElementsInstanced.bind(gl); gl.drawElementsInstanced=function(m,c,ty,of,n){B.d++;B.t+=T(m,c)*n;return o(m,B.nodraw?0:c,ty,of,n);}; }
  { const o=gl.drawArraysInstanced.bind(gl); gl.drawArraysInstanced=function(m,f,c,n){B.d++;B.t+=T(m,c)*n;return o(m,f,B.nodraw?0:c,n);}; }
  { const o=gl.linkProgram.bind(gl); gl.linkProgram=function(a){B.pg++;return o(a);}; }
  B.sy=0; B.wms=0; { const o=gl.getProgramInfoLog.bind(gl); gl.getProgramInfoLog=function(p){ const a=performance.now(); const r=o(p); B.wms+=performance.now()-a; B.sy++; return r; }; }
  { const o=gl.getProgramParameter.bind(gl); gl.getProgramParameter=function(p,k){ if(k!==35718) return o(p,k); const a=performance.now(); const r=o(p,k); B.wms+=performance.now()-a; return r; }; }
  for(const k of ['texImage2D','texSubImage2D','texStorage2D','compressedTexImage2D','texImage3D']){ const o=gl[k].bind(gl); gl[k]=function(){B.tx++; const a=arguments; let w=0,h=0; if(k==='texStorage2D'){w=a[3];h=a[4];} else if(a.length>=9||k==='compressedTexImage2D'){w=a[3];h=a[4];} else { const s=a[a.length-1]; if(s){w=s.videoWidth||s.width||0;h=s.videoHeight||s.height||0;} } B.txp+=(w*h)||0; return o.apply(null,a);}; }
  for(const k of ['bufferData','bufferSubData']){ const o=gl[k].bind(gl); gl[k]=function(){ const a=arguments, s=k==='bufferData'?a[1]:a[2]; B.bb+=typeof s==='number'?s:(s&&s.byteLength)||0; return o.apply(null,a);}; }
  // une image = tous les rappels d'un même instant · trois étages de fonctions nommées pour retrouver l'image dans le profil
  const mk=(L)=>Array.from({length:16},(_,i)=>(0,eval)('(function __'+L+'_'+i+'(f,t){return f(t)})')); const TA=mk('A'),TB=mk('B'),TC=mk('C');
  const RAF=window.requestAnimationFrame.bind(window); let cur=null;
  window.requestAnimationFrame=f=>RAF(t=>{ if(!cur||cur.t!==t){ cur={t,js:0,i:B.fi++,d0:B.d,t0:B.t,pg0:B.pg,tx0:B.tx,txp0:B.txp,bb0:B.bb,sy0:B.sy,w0:B.wms}; if(B.rec)B.F.push(cur); if(window.__AB){ const C=window.__ABC||(window.__ABC=E('typeof CHF!=="undefined"?CHF:null')); if(C){ C.on=((cur.i/window.__AB)|0)%2===0; cur.ab=C.on?1:0; } } } const i=cur.i, a=performance.now(); try{ TA[(i>>8)&15](t1=>TB[(i>>4)&15](t2=>TC[i&15](f,t2),t1),t); } finally { const c=cur; c.js+=performance.now()-a; c.d=B.d-c.d0;c.tr=B.t-c.t0;c.pg=B.pg-c.pg0;c.tx=B.tx-c.tx0;c.txp=B.txp-c.txp0;c.bb=B.bb-c.bb0;c.sy=B.sy-c.sy0;c.w=B.wms-c.w0; const I=R.info; c.np=I.programs?I.programs.length:0; c.ng=I.memory.geometries; c.nt=I.memory.textures; const G=E('G'); c.x=G.car.x; c.z=G.car.z; } });
  try{ new PerformanceObserver(l=>{ for(const e of l.getEntries()) B.lt.push([e.startTime,e.duration]); }).observe({entryTypes:['longtask']}); }catch(e){}
  window.__route=(X,v)=>{ const S=window.__R={k:0,put:1,done:0,tp:[]}; const G=E('G'); window.__auto=g=>{ const c=g.car; if(!c||g.onFoot) return {fwd:0,side:0,brake:false}; const n=performance.now();
    if(S.done){ c.v=0; return {fwd:0,side:0,brake:true}; }
    if(S.put){ S.put=0; S.zt=n; c.x=X[S.k]+4; c.z=385; c.h=Math.PI; c.v=v; g.snapCam=true; S.tp.push(n); }
    else { c.x=X[S.k]+4; c.z=385-v*(n-S.zt)/1000; c.h=Math.PI; c.v=v; }
    if(c.z<-385){ S.k++; if(S.k>=X.length){ S.done=1; S.k=X.length-1; c.v=0; } else S.put=1; }
    return {fwd:1,side:0,brake:false}; }; };
 window.__AB=ab||0; },{nodraw:!process.env.DESSIN,ab:+(process.env.AB||0)});
 // départ : voiture posée en haut de la première avenue, la ville se charge
 await ev("(()=>{G.car.x=4;G.car.z=385;G.car.h=Math.PI;G.car.v=0;G.snapCam=true;window.__auto=()=>({fwd:0,side:0,brake:true});})()"); await p.waitForTimeout(ATT*1000);
 const etal=await p.evaluate(()=>{ const o=[]; for(let i=0;i<4000;i++)o.push({x:i,z:i*2,h:i*0.001,v:1}); const a=new Float32Array(400000); let best=1e9,s=0; for(let r=0;r<9;r++){ const t=performance.now(); for(let k=0;k<40;k++)for(let i=0;i<4000;i++){const q=o[i];q.h+=0.01;q.x+=Math.sin(q.h)*q.v;q.z+=Math.cos(q.h)*q.v;s+=Math.hypot(q.x,q.z);} for(let i=0;i<400000;i++)a[i]=Math.sqrt(i)*0.5+s*1e-12; best=Math.min(best,performance.now()-t);} return +best.toFixed(1); });
 log(NOM,'etalon',etal,'depart',await ev("({m:G.mode,pied:!!G.onFoot,fx:!!FXR.on,vk:G.viewK,pr:renderer.getPixelRatio(),h:+hourNow().toFixed(2),np:renderer.info.programs.length,ng:renderer.info.memory.geometries,nt:renderer.info.memory.textures})"));
 let c=null; if(process.env.PROF){ c=await p.context().newCDPSession(p); await c.send('Profiler.enable'); await c.send('Profiler.setSamplingInterval',{interval:400}); await c.send('Profiler.start'); }
 const X=[0,56,-56,112,-112,168].slice(0,AV);
 await p.evaluate(({X,v})=>{ window.__B.F.length=0; window.__B.lt.length=0; window.__B.rec=1; window.__B.t00=performance.now(); window.__route(X,v); },{X,v:VIT});
 for(let k=0;k<400;k++){ await p.waitForTimeout(1000); if(await p.evaluate(()=>window.__R.done)) break; }
 await p.evaluate(()=>{window.__B.rec=0;});
 let prof=null; if(c){ prof=(await c.send('Profiler.stop')).profile; }
 const data=await p.evaluate(()=>({F:window.__B.F.map(f=>[f.i,+f.t.toFixed(2),+f.js.toFixed(2),f.d,Math.round(f.tr),f.pg,f.tx,f.txp,f.bb,f.np,f.ng,f.nt,+f.x.toFixed(1),+f.z.toFixed(1),f.sy,+f.w.toFixed(1),f.ab===undefined?-1:f.ab]),tp:window.__R.tp,lt:window.__B.lt,t00:window.__B.t00}));
 data.etal=etal; try{ data.chf=JSON.parse(await ev('window.__chauffe?window.__chauffe():null')); }catch(e){} data.fin=JSON.parse(await ev("({m:G.mode,pied:!!G.onFoot,fx:!!FXR.on,vk:G.viewK,pr:renderer.getPixelRatio(),h:+hourNow().toFixed(2),np:renderer.info.programs.length,ng:renderer.info.memory.geometries,nt:renderer.info.memory.textures})"));
 fs.writeFileSync(`/home/user/t/r_${NOM}.json`,JSON.stringify(data)); if(prof) fs.writeFileSync(`/home/user/t/p_${NOM}.json`,JSON.stringify(prof));
 log(NOM,'images',data.F.length,'fin',JSON.stringify(data.fin)); };
