module.exports=async({p,log,ev,PH})=>{ await p.waitForTimeout(6000);
 await ev("(()=>{const g=document.getElementById('guide');if(g)g.remove();if(G.mode!=='play')G.mode='play';if(G.onFoot){G.inside=false;finishEnter({own:true});} window.__virtOn=true; noirTest=function(){}; window.__auto=()=>({fwd:0,side:0,brake:true}); return 1;})()");
 const T={};let nv=0; const V=(process.env.V?JSON.parse(process.env.V):[[4,250,Math.PI],[4,60,Math.PI],[4,-150,Math.PI],[60,200,Math.PI],[60,-50,Math.PI]]);
 for(const [X,Z,H] of V){ await ev(`(G.car.x=${X},G.car.z=${Z},G.car.h=${H},G.car.v=0,G.snapCam=true,1)`); await p.waitForTimeout(12000);
 const r=await p.evaluate(async()=>{ const E=window.__EV,scene=E('scene'),R=E('renderer'); const CH=new Set(E('CHUNKS')); const r0=R.renderBufferDirect,o={}; let c=0,on=0; const TR=new Set(E('traffic').map(a=>a.mesh)), HU=E('HUMANS');
  const nx=()=>new Promise(r=>requestAnimationFrame(()=>setTimeout(r,0)));
  R.renderBufferDirect=function(cam,fog,g,m,ob,gr){ if(on){ let top=ob,h=0; for(let q=ob;q&&q!==scene;q=q.parent){top=q;if(HU.has(q)||(q.userData&&q.userData.q))h=1;} const k=(CH.has(ob)?'CHUNK':h?'HUMAIN':TR.has(top)?'TRAFIC':top.userData.isCar?'VOITURE':ob.isInstancedMesh?'SERIE':top===ob?'seul:'+(ob.name||Object.keys(ob.userData).slice(0,3).join(',')||ob.type):'grp:'+(top.name||Object.keys(top.userData).slice(0,4).join(',')||'?'+top.children.length))+(m.transparent?' T':''); o[k]=(o[k]||0)+1; c++; } return r0.apply(this,arguments); };
  await nx(); on=1; await nx(); on=0; R.renderBufferDirect=r0; return {o,c}; });
 for(const k in r.o)T[k]=(T[k]||0)+r.o[k]; nv++; log(X,Z,r.c); }
 console.log(Object.entries(T).sort((a,b)=>b[1]-a[1]).slice(0,34).map(([k,v])=>(v/nv).toFixed(1)+' '+k).join(' | ')); };
