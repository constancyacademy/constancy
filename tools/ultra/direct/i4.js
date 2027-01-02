return await p.evaluate(() => { const D=window.__ULTRAD,UL=window.__ULTRA,R=window.__T().renderer,P=R.properties,gl=R.getContext(); window.__coupe=true;
 // appels GL par image
 const C={}, old={}; const proto=WebGL2RenderingContext.prototype; for(const k of Object.getOwnPropertyNames(proto)){ let f; try{f=gl[k];}catch(e){continue;} if(typeof f!=='function') continue; old[k]=1; gl[k]=function(){C[k]=(C[k]||0)+1; return f.apply(gl,arguments);}; }
 for(let i=0;i<10;i++) D.image(1/60); for(const k in old) delete gl[k]; const calls=Object.entries(C).map(([k,n])=>[k,n/10]).sort((a,b)=>b[1]-a[1]).slice(0,28);
 const h=[0,0,0,0,0,0,0]; const lim=[100,500,2000,6000,20000,90000,1e12]; const S=new Map(); window.__T().scene.traverse(o=>{ const L=o.__uuE; if(L) for(const e of L) if(!S.has(e)) S.set(e,o); });
 const tv=[0,0,0,0,0,0,0]; for(const [e] of S){ const n=e.g.index?e.g.index.count:e.g.attributes.position.count; const q=lim.findIndex(x=>n<=x); h[q]++; tv[q]+=Math.min(e.g.attributes.position.count,n); }
 return {calls,h,tv,total:S.size}; });
