// recensement à l'arrêt, milieu de la première avenue : objets de la scène, rendus par image, dessins par famille, envois par image
module.exports=async({p,log,ev,PH})=>{ const X=+(process.env.X||4), Z=+(process.env.Z||100);
 await p.waitForTimeout(6000);
 await ev("(()=>{const g=document.getElementById('guide');if(g)g.remove();if(G.mode!=='play')G.mode='play';if(G.onFoot){G.inside=false;finishEnter({own:true});} window.__virtOn=true; G.viewK=1; noirTest=function(){}; window.__auto=()=>({fwd:0,side:0,brake:true}); G.car.x="+X+";G.car.z="+Z+";G.car.h=Math.PI;G.car.v=0;G.snapCam=true; return 1;})()");
 await p.waitForTimeout(+(process.env.ATT||30)*1000);
 const r=await p.evaluate(async()=>{ const E=window.__EV, R=E('renderer'), scene=E('scene'), out={};
  const nextFrame=()=>new Promise(r=>requestAnimationFrame(()=>setTimeout(r,0)));
  // 1. objets : total, visibles (tous les parents visibles), par type
  let tot=0, vis=0; const ty={}, snap=new Map();
  (function w(o,v){ tot++; v=v&&o.visible!==false; if(v){ vis++; const k=(o.isBone?'Bone':o.isSkinnedMesh?'SkinnedMesh':o.isInstancedMesh?'InstancedMesh':o.type)+(o.matrixAutoUpdate?'':'·fixe'); ty[k]=(ty[k]||0)+1; snap.set(o,o.matrix.elements.slice()); } for(const c of o.children) w(c,v); })(scene,true);
  out.objets={tot,vis,ty};
  // 2. combien bougent vraiment sur 30 images
  const moved=new Set(); for(let i=0;i<30;i++){ await nextFrame(); for(const [o,m] of snap){ const e=o.matrix.elements; for(let k=0;k<16;k++) if(e[k]!==m[k]){ moved.add(o); break; } } }
  const mv={}; for(const o of moved){ const k=o.isBone?'Bone':o.isSkinnedMesh?'SkinnedMesh':o.type; mv[k]=(mv[k]||0)+1; } out.bougent={n:moved.size,mv};
  // 3. rendus d'une image : scène, caméra, cible, dessins
  const gl=R.getContext(); let d=0; const wrap=k=>{const o=gl[k];gl[k]=function(){d++;return o.apply(gl,arguments);};return()=>{gl[k]=o;};}; const un=['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced'].map(wrap);
  const r0=R.render, calls=[]; let umw=0; const u0=scene.updateMatrixWorld; scene.updateMatrixWorld=function(f){umw++;return u0.call(this,f);};
  R.render=function(s,c){ const d0=d, t0=performance.now(); const rt=R.getRenderTarget(); const x=r0.apply(this,arguments); calls.push([s===scene?'scene':(s.children.length+' enf'), c.type.slice(0,5), rt?rt.width+'x'+rt.height:'ecran', d-d0, +(performance.now()-t0).toFixed(1)]); return x; };
  await nextFrame(); calls.length=0; umw=0; await nextFrame(); out.rendus=calls.slice(); out.umw=umw; R.render=r0; scene.updateMatrixWorld=u0; un.forEach(f=>f());
  // 4. listes de rendu de la scène : dessins par famille de matière
  const rl=R.renderLists.get(scene,0), fam={}; let nm=new Set(), np=new Set();
  for(const [L,nomL] of [[rl.opaque,'opaque'],[rl.transparent,'transp']]) for(const it of L){ const o=it.object, m=it.material; nm.add(m.id); const k=nomL+' '+(o.isSkinnedMesh?'peau':o.isInstancedMesh?'serie':o.isPoints?'points':o.isLine?'ligne':o.isSprite?'sprite':'maille')+' '+m.type.replace('Mesh','').replace('Material',''); fam[k]=(fam[k]||0)+1; }
  out.liste={opaque:rl.opaque.length,transp:rl.transparent.length,matieres:nm.size,fam};
  // 5. envois de tampons et de textures par image : tailles
  const bs={}, ts={}; const b1=gl.bufferData, b2=gl.bufferSubData, t1=gl.texImage2D, t2=gl.texSubImage2D;
  gl.bufferData=function(a,s){ const n=typeof s==='number'?s:s.byteLength; bs['D'+n]=(bs['D'+n]||0)+1; return b1.apply(gl,arguments); }; gl.bufferSubData=function(a,o,s){ const n=s.byteLength; bs['S'+n]=(bs['S'+n]||0)+1; return b2.apply(gl,arguments); };
  gl.texImage2D=function(){ const a=arguments; const k='I'+(a.length>=9?a[3]+'x'+a[4]:(a[5]&&(a[5].width+'x'+a[5].height))); ts[k]=(ts[k]||0)+1; return t1.apply(gl,a); }; gl.texSubImage2D=function(){ const a=arguments; const k='S'+(a.length>=9?a[4]+'x'+a[5]:(a[6]&&(a[6].width+'x'+a[6].height))); ts[k]=(ts[k]||0)+1; return t2.apply(gl,a); };
  for(let i=0;i<10;i++) await nextFrame(); gl.bufferData=b1; gl.bufferSubData=b2; gl.texImage2D=t1; gl.texSubImage2D=t2;
  const top=o=>Object.entries(o).map(([k,v])=>[k,v/10]).sort((a,b)=>b[1]*parseInt(b[0].slice(1))-a[1]*parseInt(a[0].slice(1))).slice(0,14); out.tampons=top(bs); out.textures=Object.entries(ts).map(([k,v])=>[k,v/10]).sort((a,b)=>b[1]-a[1]).slice(0,10);
  return out; });
 console.log(JSON.stringify(r)); };
