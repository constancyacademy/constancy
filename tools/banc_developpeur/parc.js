module.exports=async({p,log,ev,PH})=>{ const n=process.env.NOM; await p.waitForTimeout(5000);
 await ev("(()=>{const g=document.getElementById('guide');if(g)g.remove();BWS.lim=900;if(G.mode!=='play')G.mode='play';if(G.onFoot){G.inside=false;finishEnter({own:true});}G.car.x=300;G.car.z=-2300;G.car.h=3.1;G.car.v=0;})()");
 const V=[[300,-2300,3.1],[120,-2700,3.1],[300,-2850,1.6],[-60,-2800,-1.6],[300,-2300,3.1]];
 const mes=async()=>{let C=[],T=[];for(let i=0;i<4;i++){await p.waitForTimeout(400);const r=JSON.parse(await ev("({c:renderer.info.render.calls,t:renderer.info.render.triangles/1000|0})"));C.push(r.c);T.push(r.t);}return Math.min(...C)+' / '+Math.min(...T);};
 for(let k=0;k<14;k++){ await p.waitForTimeout(6000); if(await ev("(typeof PK2!=='undefined'&&JUNGLE.fence)?'ok':(JUNGLE.fence?'ok':'')")==='"ok"'||k===13)break; }
 log('zone',await ev("({f:!!JUNGLE.fence,s:JUNGLE.sauro.length,pk:typeof PK2!=='undefined'?[PK2.on,PK2.err||0]:0})"));
 for(let i=0;i<V.length-1;i++){ const v=V[i]; await ev(`(()=>{G.car.x=${v[0]};G.car.z=${v[1]};G.car.h=${v[2]};G.car.v=0;})()`); await p.waitForTimeout(5000); log(n,v.join(),await mes()); if(i<3)await p.screenshot({path:`/home/user/t/${n}_p${i}.jpg`,type:'jpeg',quality:75,timeout:60000}); } };
