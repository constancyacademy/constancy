// node h.js <scenario.js> page.html · PHONE=1 PORT=1 PARAMS=
const { chromium } = require('/home/user/nm/node_modules/playwright-core');
(async()=>{ const page=process.argv[3], sc=require(process.argv[2]), PH=!!process.env.PHONE;
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--mute-audio']});
 const ctx=await b.newContext(PH?{viewport:process.env.PORT?{width:390,height:750}:{width:844,height:390},isMobile:true,hasTouch:true}:{viewport:{width:960,height:540}});
 await ctx.route(u=>!/^(localhost|127)/.test(u.hostname),r=>r.abort());
 await ctx.addInitScript(()=>{Object.defineProperty(Navigator.prototype,'webdriver',{get:()=>false});});
 if(process.env.HOOK)await ctx.addInitScript({path:process.env.HOOK});const p=await ctx.newPage(),errs=[]; p.on('pageerror',e=>errs.push(e.message.slice(0,300))); p.on('console',m=>{if(m.type()==='error'&&!/ERR_FAILED|Failed to load/.test(m.text()))errs.push('C '+m.text().slice(0,300))});
 p.on('response',r=>{if(r.status()>=400&&/8765/.test(r.url()))errs.push(r.status()+' '+r.url().slice(-80))});
 const t0=Date.now(), log=(...a)=>console.log(((Date.now()-t0)/1000|0)+'s',...a);
 await p.goto('http://localhost:8765/'+page+'?nostat=1&lang=en&noreve=1'+(process.env.NOPORT?'':'&portail=y8')+(process.env.PARAMS||''));
 let ok=0; for(let k=0;k<240;k++){ await p.waitForTimeout(1000); const st=await p.evaluate(()=>{try{const G=window.__EV('G'); const c=document.getElementById('cont'); if(c&&c.getClientRects().length&&!window.__c1){window.__c1=1;setTimeout(()=>c.click(),10);} const w=document.getElementById('wgo'); if(w)w.click(); if(G.mode!=='play'){const B=[...document.querySelectorAll('button,.btn,[role=button]')].filter(e=>e.getClientRects().length&&/play|start|continue|skip|let.s go|drive|next|enter/i.test(e.textContent)&&!/phone|computer|account/i.test(e.textContent)); if(B[0]&&(!window.__lb||Date.now()-window.__lb>2500)){window.__lb=Date.now();window.__txt=B[0].textContent.slice(0,40);const e=B[0];setTimeout(()=>e.click(),10);}} return G.mode+'|'+!!window.__zonesPretes+'|'+!!G.onFoot+'|'+(window.__txt||'');}catch(e){return 'x '+e.message.slice(0,60);}}); if(k%15===0)log(st); if(/^(play|guide)\|/.test(st)&&k>3){ok=1;log('pret',st);break;} }
 if(!ok) await p.screenshot({path:'/home/user/t/echec.png',timeout:200000});
 else await sc({p,log,ev:(s)=>p.evaluate(s=>{const r=window.__EV(s);return r&&typeof r==='object'?JSON.stringify(r):r;},s),PH});
 log('ERREURS',errs.length,[...new Set(errs)].slice(0,6).join('\n')); await b.close(); })().catch(e=>{console.log('ERREUR',e.message.slice(0,400));process.exit(1)});
