const boot=require('./boot.js');const fs=require('fs');
const OUT=process.argv[2]||'/root/gp/probe'; const NF=+(process.argv[3]||600); const EVERY=+(process.argv[4]||15); const FULL=process.argv[5]==='full';
fs.mkdirSync(OUT,{recursive:true});
(async()=>{const {b,ctx,p}=await boot();const t0=Date.now();
await p.waitForSelector('#quick',{timeout:300000});await p.waitForTimeout(3000);await p.tap('#quick',{timeout:600000});
for(let i=0;i<40;i++){await p.waitForTimeout(3000);
 const s=await p.evaluate(()=>{try{const G=window.__W().G;return {st:G.started,mode:G.mode,foot:G.onFoot};}catch(e){return {};}});
 if(s.st&&s.mode==='play'&&s.foot){console.log('onfoot',(Date.now()-t0)/1000);break;}
 for(const sel of ['#ok','.choice','#gSkip','#cont','#next']){const e=await p.$(sel);if(e&&await e.isVisible()){await e.tap().catch(()=>{});console.log('tap',sel);break;}}
 const cm=await p.$('text=C\'est moi');if(cm&&await cm.isVisible()){await cm.tap().catch(()=>{});console.log('tap cestmoi');}
}
await p.waitForTimeout(4000);
await p.addStyleTag({content:'#__fg{position:fixed;width:58px;height:58px;margin:-29px 0 0 -29px;border-radius:50%;background:rgba(255,255,255,.55);border:3px solid rgba(255,255,255,.95);box-shadow:0 0 18px rgba(0,0,0,.45),0 0 0 6px rgba(255,79,163,.35);z-index:2147483647;pointer-events:none;display:none;transition:none}#__fg.dn,#__fg2.dn{transform:scale(.86)}#__fg2{position:fixed;width:58px;height:58px;margin:-29px 0 0 -29px;border-radius:50%;background:rgba(255,255,255,.55);border:3px solid rgba(255,255,255,.95);box-shadow:0 0 18px rgba(0,0,0,.45),0 0 0 6px rgba(255,79,163,.35);z-index:2147483647;pointer-events:none;display:none}'});
await p.evaluate(()=>{const d=document.createElement('div');d.id='__fg';document.body.appendChild(d);const d2=d.cloneNode();d2.id='__fg2';document.body.appendChild(d2);window.__fg2S=(x,y,on)=>{d2.style.left=x+'px';d2.style.top=y+'px';d2.style.display=on?'block':'none';d2.classList.toggle('dn',!!on);};window.__fgS=(x,y,on,dn)=>{d.style.left=x+'px';d.style.top=y+'px';d.style.display=on?'block':'none';d.classList.toggle('dn',!!dn);};});
const cdp=await ctx.newCDPSession(p);
let T2=null;const pts=(x,y)=>{const a=[{x,y,id:1}];if(T2)a.push({x:T2[0],y:T2[1],id:2});return a;};const touch=async(type,x,y)=>{await cdp.send('Input.dispatchTouchEvent',{type,touchPoints:type==='touchEnd'?(T2?[{x:T2[0],y:T2[1],id:2}]:[]):pts(x,y)});};let TB0=+(process.env.TB0||-1),TB1=+(process.env.TB1||-1);const TBL=TB1-TB0;let tbGo=false;let tbb=null;
await p.evaluate(()=>window.__freeze());
const mb=await p.evaluate(()=>{const e=[...document.querySelectorAll('button,div')].find(x=>x.offsetParent&&/^\s*(MONTER|GET IN)\s*$/i.test(x.textContent)&&x.children.length<2);if(!e)return null;const r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2];});
console.log('monter',mb);
await p.evaluate(j=>{(0,eval)('(()=>{'+j+'})()');},fs.readFileSync(__dirname+'/ride.js','utf8'));await p.addStyleTag({content:'#help,#toast,#notif{opacity:0!important}'});let ph='enter',jx=0,jy=0,fx=0,fy=0,k0=-44;
for(let f=0;f<NF;f++){
 const s=await p.evaluate(()=>{const G=window.__W().G;const c=G.car||{};const m=G.mission||{};return {tb:G.tbOn,nitro:G.nitro|0,foot:G.onFoot,mode:G.mode,x:c.x,z:c.z,h:c.h,v:c.v,dx:m.dx,dz:m.dz,gx:G.gpsDest?G.gpsDest.x:null,gz:G.gpsDest?G.gpsDest.z:null};});
 if(ph==='idle'&&f>=40&&mb){ph='tap';k0=f;fx=mb[0];fy=mb[1];await p.evaluate(([x,y])=>window.__fgS(x,y,1,0),[fx,fy]);}
 if(ph==='tap'&&f===k0+8){await touch('touchStart',fx,fy);await p.evaluate(([x,y])=>window.__fgS(x,y,1,1),[fx,fy]);}
 if(ph==='tap'&&f===k0+14){await touch('touchEnd');await p.evaluate(()=>window.__fgS(0,0,0,0));ph='wait';}
 if(ph==='wait'&&s.foot===false&&s.mode==='play'){ph='enter';k0=f;}
 if(ph==='enter'&&f===k0+50){ph='drive';jx=216;jy=640;fx=jx;fy=jy;await touch('touchStart',fx,fy);k0=f;}
 if(ph==='drive'){const LX=+(process.env.LX||-0.6);const LA=Math.max(14,(s.v||0)*0.9);const des=Math.atan2(LX-s.x,LA);let e=des-(s.h||0);while(e>Math.PI)e-=2*Math.PI;while(e<-Math.PI)e+=2*Math.PI;let st=-Math.max(-1,Math.min(1,e*2.6));if(Math.abs(st)>0.01)st=Math.sign(st)*Math.min(1,0.2+0.8*Math.abs(st));
  if(TB0>0&&!tbGo&&f>=TB0&&Math.abs(s.h||0)<0.06){tbGo=true;TB0=f;TB1=f+TBL;console.log('TURBO',f);tbb=await p.evaluate(()=>{const r=document.getElementById('turboBtn').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2];});await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});await p.evaluate(()=>window.__fgS(0,0,0,0));await p.evaluate(([x,y])=>window.__fg2S(x,y,1),tbb);await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:tbb[0],y:tbb[1],id:3}]});}
  if(tbGo&&f===TB1&&tbb){await cdp.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});await p.evaluate(()=>window.__fg2S(0,0,0));tbb=null;fx=jx;fy=jy;await cdp.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:jx,y:jy,id:1}]});k0=f-20;}
  if(tbGo&&f>=TB0&&f<TB1){ }else{const VT=+(process.env.VT||34);const up=Math.min(1,(f-k0)/20)*(s.v>VT?0.02:s.v>VT-3?0.5:1);const nx=jx+38*st, ny=jy-52*up; fx+= (nx-fx)*0.35; fy+=(ny-fy)*0.35; await touch('touchMove',fx,fy); await p.evaluate(([x,y])=>window.__fgS(x,y,1,1),[fx,fy]);}}
 if(process.env.DOUX&&f>=+process.env.DOUX){const k=Math.min(1,(f-process.env.DOUX)/26);await p.evaluate(k=>{const W=window.__W();if(!window.__LS){window.__LS=[];W.scene.traverse(o=>{if(o.isLight&&(o.isPointLight||o.isSpotLight))window.__LS.push(o);});const r=W.scene.onBeforeRender;W.scene.onBeforeRender=function(){const m=window.__LK;window.__LS.forEach(o=>{if(o.intensity>m)o.intensity=m;});if(r)r.apply(this,arguments);};}window.__LK=0.38+2.6*Math.pow(1-k,2);},k);}
 await p.evaluate(()=>window.__step(1000/60));
 if(f%EVERY===0&&f>=+(process.env.F0||0)){ if(FULL) await p.screenshot({path:OUT+'/f_'+String(f).padStart(4,'0')+'.jpg',type:'jpeg',quality:92}); else await p.screenshot({path:OUT+'/f_'+String(f).padStart(4,'0')+'.jpg',type:'jpeg',quality:80,scale:'css'});}
 if(f%30===0)console.log(f,ph,JSON.stringify(s),(Date.now()-t0)/1000|0);
}
await b.close();})();
