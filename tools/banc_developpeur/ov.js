// points d'écran dessinés puis recouverts (opaques) · ordre du jeu, ordre du plus proche au plus loin, idéal = 1
module.exports=async o=>{const {p,log,ev}=o; process.env.PR='1'; await p.evaluate(()=>{const P=WebGL2RenderingContext.prototype;window.__DR=false;for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced']){const f=P[k];P[k]=function(){if(window.__DR)f.apply(this,arguments);};}}); await require('./prep_haut.js')(o);
await p.waitForTimeout(5000);await ev("(runDeferred('all',0),1)");await p.waitForTimeout(20000);
for(const [x,z,h] of [[4,150,3.14],[60,100,1.57],[4,-150,0],[4,1500,0]]){await ev(`(clearInterval(window.__go),window.__go=setInterval(()=>{const c=G.car;c.x=${x};c.z=${z};c.h=${h};c.v=0;},15),1)`);await p.waitForTimeout(8000);
log(x,z,await p.evaluate(()=>{const E=window.__EV,T=E('THREE'),R=E('renderer'),sc=E('scene'),cam=E('camera'),W=960,H=540,rt=new T.WebGLRenderTarget(W,H),old=R.getRenderTarget();window.__DR=true;R.shadowMap.autoUpdate=false;
const f0=R.renderBufferDirect,L=[];R.renderBufferDirect=function(c,s,g,m,ob,gr){if(c===cam)L.push([ob,m]);return f0.apply(R,arguments);};R.setRenderTarget(rt);R.clear();R.render(sc,cam);R.renderBufferDirect=f0;
const op=L.filter(l=>!l[1].transparent&&l[0].isMesh),rk=new Map();op.forEach((l,i)=>{if(!rk.has(l[0]))rk.set(l[0],i);});
const run=(mode)=>{const saved=[];const mats=new Map();sc.traverse(o=>{if(!o.material)return;if(!rk.has(o)){saved.push([o,o.layers.mask]);o.layers.mask=0;return;}});
 let uid=0;const mk=(sk,mo,side,df,inst)=>{const k=++uid;if(!mats.has(k))mats.set(k,new T.MeshBasicMaterial({color:0x080808,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneFactor,fog:false,side,depthFunc:df,skinning:sk,morphTargets:mo}));return mats.get(k);};
 const sv=[];for(const [ob] of rk){const m=ob.material;const a=Array.isArray(m)?m:[m];sv.push([ob,m]);const n=a.map(q=>q.transparent||q.visible===false?q:mk(!!q.skinning,!!q.morphTargets,q.side,q.depthFunc,0));ob.material=Array.isArray(m)?n:n[0];}
 R.setOpaqueSort(mode?((a,b)=>a.renderOrder-b.renderOrder||a.z-b.z):((a,b)=>(rk.get(a.object)||0)-(rk.get(b.object)||0)));
 const bg=sc.background;sc.background=null;const cc=R.getClearColor(new T.Color()).clone(),ca=R.getClearAlpha();R.setClearColor(0,0);R.setRenderTarget(rt);R.clear();const te=R.toneMapping;R.toneMapping=0;R.render(sc,cam);R.toneMapping=te;const a=new Uint8Array(W*H*4);R.readRenderTargetPixels(rt,0,0,W,H,a);
 sv.forEach(([ob,m])=>ob.material=m);saved.forEach(([ob,v])=>ob.layers.mask=v);sc.background=bg;R.setClearColor(cc,ca);R.setOpaqueSort(null);const h={};let s=0;for(let i=0;i<a.length;i+=4)s+=a[i];return +(s/8/(W*H)).toFixed(2);};
const r={opaques:rk.size,jeu:run(0),proche:run(1)};window.__DR=false;R.setRenderTarget(old);return JSON.stringify(r);}));}
};
