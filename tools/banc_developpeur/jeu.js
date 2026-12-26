module.exports=async({p,log,ev,PH})=>{ const n=process.env.NOM||'x', shot=async k=>{await p.screenshot({path:`/home/user/t/${n}_${k}.jpg`,type:'jpeg',quality:80,timeout:200000});};
 const info=()=>ev("({x:Math.round(G.car.x),z:Math.round(G.car.z),pied:!!G.onFoot,calls:renderer.info.render.calls,tri:Math.round(renderer.info.render.triangles/1000),vk:G.viewK,im:GFIELD.im?GFIELD.im.count:0,far:GFIELD.far?GFIELD.far.count:0,rn:GFIELD.rn&&+GFIELD.rn.toFixed(1)})");
 await p.waitForTimeout(15000); await ev("(()=>{const g=document.getElementById('guide');if(g)g.remove();if(G.mode!=='play')G.mode='play';})()"); await shot('0'); log(await info());
 await ev("(()=>{if(G.onFoot){G.inside=false;finishEnter({own:true});}})()"); await p.waitForTimeout(4000);
 for(const [k,x,z,h,v] of [['avenue',null],['campagne',-60,-1100,2.6,28],['verger',-200,-985,-1.4,15],['cratere',607,-2450,3.1,8]]){
  if(x!=null) await ev(`(()=>{G.car.x=${x};G.car.z=${z};G.car.h=${h};G.car.v=0;})()`); await p.waitForTimeout(x==null?1000:14000); if(v) await ev(`G.car.v=${v}`); await p.waitForTimeout(3000); await shot(k); log(k,await info()); }
};
