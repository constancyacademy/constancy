await ev(`(()=>{if(G.onFoot){G.entering=null;finishEnter({own:true});}window.__norender=false;deferGateOk=()=>true;const c=G.car;const a=0.6;c.x=SCOPE.x+Math.cos(a)*14;c.z=SCOPE.z+Math.sin(a)*14;c.h=Math.atan2(SCOPE.x-c.x,SCOPE.z-c.z);c.v=0;G.snapCam=true;return 1})()`);
await p.waitForTimeout(15000);await p.screenshot({path:'/home/user/t/mt1.jpg',type:'jpeg',quality:75,timeout:100000});
await ev("(!G.onFoot&&toggleCar(),1)");await p.waitForTimeout(5000);
await ev("(G.me.x=SCOPE.x+1,G.me.z=SCOPE.z+1,1)");await p.waitForTimeout(5000);
const h=await ev("$('help').innerText.slice(0,200)");await p.screenshot({path:'/home/user/t/mt2.jpg',type:'jpeg',quality:75,timeout:100000});
return JSON.stringify({s:await ev("SCOPE"),mt:await ev("({x:MT.x,z:MT.z,h:mtnH(MT.x,MT.z)})"),h,e:await ev("__err")});
