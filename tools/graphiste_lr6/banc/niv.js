module.exports=async o=>{const {p,log,ev}=o,fs=require('fs'); await p.waitForTimeout(6000); let i=0;
 for(const c of JSON.parse(process.env.CAMS)){ await p.evaluate(c=>{window.__camK=()=>({p:[c[0],c[1],c[2]],t:[c[3],c[4],c[5]],fov:c[6]||60,roll:0,hideCar:true});},c); await p.waitForTimeout(3000); await ev("(renderer.setPixelRatio(1.2),renderer.setSize(innerWidth,innerHeight,false),1)"); await p.waitForTimeout(400);
  const r=await p.evaluate(()=>{const E=window.__EV,K=E('LR6').K.value,R=E('renderer'),o=[];for(const [x,z] of [[0,.95],[1,.95],[1,1.2],[1,1.45],[1,1.7]]){K.x=x;K.z=z;E('renderFrame0()');o.push(R.domElement.toDataURL('image/jpeg',.92));}K.x=1;return o;});
  r.forEach((u,j)=>fs.writeFileSync(`n${i}_${j}.jpg`,Buffer.from(u.split(',')[1],'base64'))); i++; } log('ok'); };
