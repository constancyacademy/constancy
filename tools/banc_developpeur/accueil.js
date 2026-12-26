const { chromium } = require('/home/user/nm/node_modules/playwright-core');
(async()=>{const PH=!!process.env.PHONE,n=process.env.NOM; const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--mute-audio']});
const p=await (await b.newContext(PH?{viewport:{width:390,height:844},isMobile:true,hasTouch:true}:{viewport:{width:960,height:540}})).newPage(); let e=0;p.on('pageerror',x=>{e++;console.log(String(x).slice(0,200))}); await p.route(u=>!/^(localhost|127)/.test(u.hostname),r=>r.abort());
await p.goto('http://localhost:8765/t_neuf.html?nostat=1&lang=en'+(process.env.PARAMS||''),{waitUntil:'commit'});
let t0=Date.now(); for(let i=0;i<4;i++){ await p.waitForTimeout(i?6000:9000); await p.screenshot({path:`/home/user/t/${n}_a${i}.jpg`,type:'jpeg',quality:75,timeout:60000}); console.log(n,i,(Date.now()-t0)/1000|0,await p.evaluate(()=>{try{return __EV('G.mode+" "+(document.querySelector(".vnum")||{}).textContent')}catch(e){return ''+e}})); }
console.log(n,'ERREURS',e); await b.close();})();
