// lisibilité de nuit : même instant, tornade cachée puis montrée, décalages et éclair · node nuit.js <v> <tag>
const sim=require('./sim.js');(async()=>{const v=process.argv[2],t=process.argv[3];process.env.PRE='(()=>{window.__h0=1;return "ok"})()';const S=await sim('http://localhost:8766/'+v+'/t.html?nostat=1&defer=0&portail=y8&lang=en&tempete=1',t);const{L,run,p,shot}=S;
await L('(window.__auto=null,noirTest=function(){},P.nightStart=1,creatorSetHour(21.3),CV.off=true,1)');await run(7);
await p.addStyleTag({content:'body>*:not(canvas):not(:has(canvas)){visibility:hidden!important}'});
await L('(HOR.m.material.opacity=1,window.__hm=HOR.m.visible,HOR.on2=1,1)');
const pose=(b,f)=>L(`(()=>{TEMP1.but=${b};const o=target();HOR.x=o.x+Math.sin(${b})*950;HOR.z=o.z+Math.cos(${b})*950;HOR.ft=${f?0:9};HOR.fl=0;return 1})()`);
for(const [n,b,f] of [['a',0.03,0],['b',0.03,1],['c',-0.03,1],['d',0.0,1]]){await pose(b,f);await run(0.12);await shot(n)}
await L('(window.__sv=HOR.tick,HOR.tick=()=>{HOR.m.visible=false},1)');await run(0.1);await shot('z');console.log(S.errs.slice(0,3));await S.b.close()})().catch(e=>{console.log(e.message.slice(0,300));process.exit(1)});
