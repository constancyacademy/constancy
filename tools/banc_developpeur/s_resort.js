const o=[];
for(const [lx,lz] of [[0,127],[-20,122],[22,126]]){
await ev(`(()=>{if(G.onFoot){G.entering=null;finishEnter({own:true});}window.__norender=true;const b=resLocal(${lx},${lz}),a=resLocal(0,${lx?118:20});const t=G.car;t.x=b[0];t.z=b[1];t.h=Math.atan2(a[0]-b[0],a[1]-b[1]);t.v=0;keys.clear();return 1})()`);
await p.waitForTimeout(400); const tr=[];
for(let k=0;k<45;k++){await ev(`(()=>{const t=G.car,l=resLocalInv(t.x,t.z),q=l[1]>114?resLocal(0,l[1]-9):resLocal(0,20);let d=Math.atan2(q[0]-t.x,q[1]-t.z)-t.h;d=Math.atan2(Math.sin(d),Math.cos(d));keys.clear();if(Math.abs(t.v)<9)keys.add('ArrowUp');if(d>0.06)keys.add('ArrowLeft');else if(d<-0.06)keys.add('ArrowRight');return 1})()`);await p.waitForTimeout(250);if(k%4==0)tr.push(JSON.stringify(await ev("(()=>{const t=G.car,l=resLocalInv(t.x,t.z);return [l[0]|0,l[1]|0,+GH(t.x,t.z).toFixed(1),t.v|0]})()")));const z=await ev("resLocalInv(G.car.x,G.car.z)[1]");if(z<85)break;}
await ev("(keys.clear(),1)");o.push([lx,lz]+': '+tr.join(' '));}
return o.join('\n')+JSON.stringify(await ev("({e:__err})"));
