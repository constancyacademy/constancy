// CAMS=[[x,y,z,tx,ty,tz,fov],...] NOM= HEURE= : images fixes du jeu à des caméras données
module.exports=async o=>{const {p,log,ev}=o; const fs=require('fs');
 await p.waitForTimeout(6000); log(await ev("({on:LR1.on,ok:LR1.ok,ph:PHONE})"));
 fs.writeFileSync('/home/user/t/quads.json',JSON.stringify(await p.evaluate(()=>window.__SR||[])));
 if(process.env.HEURE) await ev(`(P.nightStart=false,window.__W().creatorSetHour(${process.env.HEURE}),1)`);
 let C=JSON.parse(process.env.CAMS||'[]');
 if(process.env.AUTRE){ const B=await p.evaluate(()=>window.__BB||[]); log('bandes',B.length,'basses',B.filter(b=>b[5]<4).length);
  const f=(h,n)=>B.filter(b=>b[5]===h).sort((a,b)=>Math.hypot(a[0]-28,a[1]-28)-Math.hypot(b[0]-28,b[1]-28)).slice(n,n+1)[0];
  C=[f(3.2,1),f(3.2,6),f(5,2),f(5,5)].filter(Boolean).map(b=>{const x=b[0]-b[2]/2,z=b[1];return [x-5,b[4]+1.7,z+4,x,b[4]+1.8,z,64]}); log(JSON.stringify(C)); } let i=0;
 for(const c of C){ await p.evaluate(c=>{window.__camK=()=>({p:[c[0],c[1],c[2]],t:[c[3],c[4],c[5]],fov:c[6]||60,roll:0,hideCar:true});},c);
  await p.waitForTimeout(i?1500:4000); const inf=await ev("({c:renderer.info.render.calls,t:renderer.info.render.triangles,ok:LR1.ok})");
  await p.screenshot({path:`/home/user/t/${process.env.NOM||'v'}_${i}.png`,timeout:60000}); log(i,inf); i++; }
};
