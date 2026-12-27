// captures de l'entrée au vrai dessin : touchez pour entrer, flash, accueil
const {chromium}=require('/home/user/nm/node_modules/playwright-core');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--mute-audio']});
const c=await b.newContext({viewport:{width:956,height:390},deviceScaleFactor:1,isMobile:true,hasTouch:true,userAgent:'Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.0 Mobile/15E148 Safari/604.1'}),p=await c.newPage(),errs=[];p.on('pageerror',e=>errs.push(e.message.slice(0,200)));
await c.route(u=>!/^(localhost|127)/.test(u.hostname),r=>r.abort());await c.addInitScript(()=>Object.defineProperty(Navigator.prototype,'webdriver',{get:()=>false}));
await p.goto('http://localhost:8765/'+process.argv[2]+'?nostat=1&lang=en'+(process.env.PARAMS||''),{waitUntil:'commit'});
await p.waitForFunction(()=>!!document.querySelector('.ready'),null,{timeout:90000,polling:100});await p.waitForTimeout(5000);await p.screenshot({path:'/home/user/t/as_0.jpg',type:'jpeg'});await p.evaluate(()=>window.__bootGo());let i=1;for(const w of [1500,6000,6000]){await p.waitForTimeout(w);await p.screenshot({path:'/home/user/t/as_'+(i++)+'.jpg',type:'jpeg',timeout:60000});}
console.log(JSON.stringify(await p.evaluate(()=>window.__acp&&window.__acp())),'ERREURS',errs.length,errs[0]||'');await b.close();})().catch(e=>{console.log('ERR',e.message.slice(0,300));process.exit(1)});
