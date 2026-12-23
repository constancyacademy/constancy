// profil du calcul : ville en roulant · NOM, SEC
module.exports=async({p,log,ev,PH})=>{ const fs=require('fs'); await p.waitForTimeout(6000);
 await ev("(()=>{const g=document.getElementById('guide');if(g)g.remove();if(G.mode!=='play')G.mode='play';if(G.onFoot){G.inside=false;finishEnter({own:true});}})()"); await p.waitForTimeout(3000);
 await ev("(()=>{G.car.x=0;G.car.z=40;G.car.h=0;G.car.v=0;})()"); await p.waitForTimeout(45000);
 await ev("(()=>{window.__fc=0;const r=renderFrame;})()");
 await p.keyboard.down('ArrowUp'); const c=await p.context().newCDPSession(p); await c.send('Profiler.enable'); await c.send('Profiler.setSamplingInterval',{interval:500}); const n0=await ev("G6.fn"); await c.send('Profiler.start'); await p.waitForTimeout((process.env.SEC||12)*1000); const {profile:pr}=await c.send('Profiler.stop'); const n1=await ev("G6.fn"); await p.keyboard.up('ArrowUp');
 const N=new Map(pr.nodes.map(n=>[n.id,n])), self=new Map(), par=new Map(); pr.nodes.forEach(n=>(n.children||[]).forEach(k=>par.set(k,n.id)));
 const nm=n=>n.callFrame.functionName+':'+(n.callFrame.lineNumber+1); const S={},T={}; let tot=0;
 pr.samples.forEach((id,i)=>{const d=(pr.timeDeltas[i+1]||0)/1000; const n=N.get(id), k=nm(n); if(/idle|program/.test(k))return; tot+=d; S[k]=(S[k]||0)+d; const seen=new Set(); let q=id; while(q!=null){const kk=nm(N.get(q)); if(!seen.has(kk)){seen.add(kk);T[kk]=(T[kk]||0)+d;} q=par.get(q);} });
 const f=n1-n0; log(process.env.NOM,'images',f,'calcul/image',(tot/f).toFixed(1),'pos',await ev("[G.car.x|0,G.car.z|0,G.car.v|0,renderer.info.render.calls,loop.cpu]"));
 const out=o=>Object.entries(o).sort((a,b)=>b[1]-a[1]).slice(0,220).map(([k,v])=>(v/f).toFixed(2)+' '+k).join('\n'); console.log('--- PROPRE\n'+out(S)+'\n--- TOTAL\n'+out(T)); };
