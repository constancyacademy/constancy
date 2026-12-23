module.exports=async({p,log,ev,PH})=>{ const n=process.env.NOM;
 const s=()=>ev("({on:FXR.on,fix:NOIR.fix,s:NOIR.s,gll:GLL.on,b:Array.from(NOIR.px).join()})");
 await p.waitForTimeout(6000); await ev("(()=>{const g=document.getElementById('guide');if(g)g.remove();window.__virtOn=true;FXR.on=true;NOIR.vrai=noirTest;})()"); await p.waitForTimeout(9000); log('lecture réelle',await s());
 await ev("(()=>{NOIR.px.fill(90);NOIR.px[0]=NOIR.px[1]=NOIR.px[2]=0;for(let i=0;i<9;i++)noirJuge();})()"); log('un objet noir, 9 lectures',await s());
 await ev("(()=>{NOIR.px.fill(0);noirJuge();noirJuge();})()"); log('tout noir 2 fois',await s()); await ev("(()=>{NOIR.px.fill(90);noirJuge();})()"); log('image revenue',await s());
 // effet de vitesse : conduite réelle
 for(let i=0;i<2;i++){ await ev(`(()=>{FXR.on=${i===0};G.car.x=0;G.car.z=0;G.car.h=0;G.car.v=0;window.__auto=()=>({fwd:1,side:0,brake:0});})()`); let m=0; for(let k=0;k<8;k++){ await p.waitForTimeout(900); const r=JSON.parse(await ev("({k:+SPD.k.toFixed(3),v:+G.car.v.toFixed(1),e:VIT.err,c:VIT.cut})")); m=Math.max(m,r.k); if(k===7)log(i===0?'halo allumé':'halo éteint','effet max',m,JSON.stringify(r)); } await p.screenshot({path:`/home/user/t/${n}_v${i}.jpg`,type:'jpeg',quality:80,timeout:60000}); } };
