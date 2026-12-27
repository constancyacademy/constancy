// CAMS=[[x,y,z,tx,ty,tz,fov],...] NOM= HEURE= : images fixes du jeu à des caméras données
module.exports=async o=>{const {p,log,ev}=o; const fs=require('fs');
 await p.waitForTimeout(6000); log(await ev("({on:LR1.on,ok:LR1.ok,ph:PHONE})"));
 fs.writeFileSync('/home/user/t/quads.json',JSON.stringify(await p.evaluate(()=>window.__SR||[])));
 if(process.env.HEURE) await ev(`(P.nightStart=false,window.__W().creatorSetHour(${process.env.HEURE}),1)`);
 const C=JSON.parse(process.env.CAMS||'[]'); let i=0;
 for(const c of C){ await p.evaluate(c=>{window.__camK=()=>({p:[c[0],c[1],c[2]],t:[c[3],c[4],c[5]],fov:c[6]||60,roll:0,hideCar:true});},c);
  await p.waitForTimeout(i?1200:3500); await ev("(renderer.setPixelRatio(2),renderer.setSize(innerWidth,innerHeight,false),1)"); if(!i) await p.addStyleTag({content:"body *:not(#game):not(:has(#game)){visibility:hidden!important}"}); await p.evaluate(()=>{window.__EV("(typeof fxSize===\"function\"?fxSize():0,1)")}); await p.waitForTimeout(900); const inf=await ev("({c:renderer.info.render.calls,t:renderer.info.render.triangles,ok:LR1.ok})");
  {const u=await p.evaluate(()=>{window.__EV("renderFrame0()");return document.querySelector("#game").toDataURL("image/jpeg",0.95)});fs.writeFileSync(`/home/user/t/${process.env.NOM}_${i}.jpg`,Buffer.from(u.split(",")[1],"base64"))}; log(i,inf); i++; }
};
