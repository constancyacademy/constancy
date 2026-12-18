const boot=require('./boot.js');const fs=require('fs');
const OUT=process.argv[2]||'/root/gp/probe'; const NF=+(process.argv[3]||600); const EVERY=+(process.argv[4]||15); const FULL=process.argv[5]==='full';
fs.mkdirSync(OUT,{recursive:true});
(async()=>{const {b,ctx,p}=await boot();const t0=Date.now();
await p.waitForSelector('#quick',{timeout:300000});await p.waitForTimeout(3000);await p.tap('#quick');
for(let i=0;i<40;i++){await p.waitForTimeout(3000);
 const s=await p.evaluate(()=>{try{const G=window.__W().G;return {st:G.started,mode:G.mode,foot:G.onFoot};}catch(e){return {};}});
 if(s.st&&s.mode==='play'&&s.foot){console.log('onfoot',(Date.now()-t0)/1000);break;}
 for(const sel of ['#ok','.choice','#gSkip','#cont','#next']){const e=await p.$(sel);if(e&&await e.isVisible()){await e.tap().catch(()=>{});console.log('tap',sel);break;}}
 const cm=await p.$('text=C\'est moi');if(cm&&await cm.isVisible()){await cm.tap().catch(()=>{});console.log('tap cestmoi');}
}
await p.waitForTimeout(4000);
await p.addStyleTag({content:'#__fg{position:fixed;width:58px;height:58px;margin:-29px 0 0 -29px;border-radius:50%;background:rgba(255,255,255,.55);border:3px solid rgba(255,255,255,.95);box-shadow:0 0 18px rgba(0,0,0,.45),0 0 0 6px rgba(255,79,163,.35);z-index:2147483647;pointer-events:none;display:none;transition:none}#__fg.dn{transform:scale(.86)}'});
await p.evaluate(()=>{const d=document.createElement('div');d.id='__fg';document.body.appendChild(d);window.__fgS=(x,y,on,dn)=>{d.style.left=x+'px';d.style.top=y+'px';d.style.display=on?'block':'none';d.classList.toggle('dn',!!dn);};});
const cdp=await ctx.newCDPSession(p);
const touch=async(type,x,y)=>{await cdp.send('Input.dispatchTouchEvent',{type,touchPoints:type==='touchEnd'?[]:[{x,y,id:1}]});};
await p.evaluate(()=>window.__freeze());
const mb=await p.evaluate(()=>{const e=[...document.querySelectorAll('button,div')].find(x=>x.offsetParent&&/^\s*MONTER\s*$/i.test(x.textContent)&&x.children.length<2);if(!e)return null;const r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2];});
console.log('monter',mb);
let ph='idle',jx=0,jy=0,fx=0,fy=0,k0=0;
for(let f=0;f<NF;f++){
 const s=await p.evaluate(()=>{const G=window.__W().G;const c=G.car||{};const m=G.mission||{};return {foot:G.onFoot,mode:G.mode,x:c.x,z:c.z,h:c.h,v:c.v,dx:m.dx,dz:m.dz,gx:G.gpsDest?G.gpsDest.x:null,gz:G.gpsDest?G.gpsDest.z:null};});
 if(ph==='idle'&&f>=40&&mb){ph='tap';k0=f;fx=mb[0];fy=mb[1];await p.evaluate(([x,y])=>window.__fgS(x,y,1,0),[fx,fy]);}
 if(ph==='tap'&&f===k0+8){await touch('touchStart',fx,fy);await p.evaluate(([x,y])=>window.__fgS(x,y,1,1),[fx,fy]);}
 if(ph==='tap'&&f===k0+14){await touch('touchEnd');await p.evaluate(()=>window.__fgS(0,0,0,0));ph='wait';}
 if(ph==='wait'&&s.foot===false&&s.mode==='play'){ph='enter';k0=f;}
 if(ph==='enter'&&f===k0+50){ph='drive';jx=216;jy=640;fx=jx;fy=jy;await touch('touchStart',fx,fy);k0=f;}
 if(ph==='drive'){const LX=+(process.env.LX||-0.6);const des=Math.atan2(LX-s.x,14);let e=des-(s.h||0);while(e>Math.PI)e-=2*Math.PI;while(e<-Math.PI)e+=2*Math.PI;let st=-Math.max(-1,Math.min(1,e*2.2));
  const up=Math.min(1,(f-k0)/20);const nx=jx+38*st, ny=jy-52*up; fx+= (nx-fx)*0.35; fy+=(ny-fy)*0.35; await touch('touchMove',fx,fy); await p.evaluate(([x,y])=>window.__fgS(x,y,1,1),[fx,fy]);}
 await p.evaluate(()=>window.__step(1000/60));
 if(f%EVERY===0){ if(FULL) await p.screenshot({path:OUT+'/f_'+String(f).padStart(4,'0')+'.jpg',type:'jpeg',quality:92}); else await p.screenshot({path:OUT+'/f_'+String(f).padStart(4,'0')+'.jpg',type:'jpeg',quality:80,scale:'css'});}
 if(f%30===0)console.log(f,ph,JSON.stringify(s),(Date.now()-t0)/1000|0);
}
await b.close();})();
