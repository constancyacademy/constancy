const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{ const OUT=process.argv[2]; fs.mkdirSync(OUT,{recursive:true});
 const b=await chromium.launch({args:['--allow-file-access-from-files','--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--mute-audio']});
 const ctx=await b.newContext({viewport:{width:405,height:720},deviceScaleFactor:2.6667,isMobile:true,hasTouch:true,userAgent:'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1'});
 const VD='/root/vendor'; const MAP={}; for(const l of fs.readFileSync(VD+'/map.txt','utf8').trim().split('\n')){const [u,f]=l.split(' ');MAP[u]=VD+'/'+f;} MAP['https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js']=VD+'/three.min.js';
 await ctx.route(/^https?:/,r=>{const u=r.request().url(); if(MAP[u]) return r.fulfill({path:MAP[u],contentType:'application/javascript'}); return r.abort();});
 const p=await ctx.newPage(); p.on('pageerror',e=>console.log('PAGEERR',e.message.slice(0,200)));
 const t0=Date.now(); p.goto('file:///home/claude/constancy/index.html?nostat=1').catch(e=>console.log('goto',e.message));
 let k=0; const S=async(n)=>{await p.screenshot({path:`${OUT}/${String(k++).padStart(2,'0')}_${n}.png`}).catch(e=>console.log('shot',e.message));};
 await p.waitForSelector('#quick',{timeout:400000}); console.log('quick',(Date.now()-t0)/1000);
 for(let i=0;i<6;i++){await p.waitForTimeout(2500); await S('home');}
 const bq=await p.evaluate(()=>{const r=document.getElementById('quick').getBoundingClientRect();return [r.x,r.y,r.width,r.height];}); console.log('quickbb',bq);
 fs.writeFileSync(OUT+'/quick.json',JSON.stringify(bq));
 await p.touchscreen.tap(bq[0]+bq[2]/2,bq[1]+bq[3]/2); const t1=Date.now(); console.log('tap1');
 for(let i=0;i<60;i++){ await p.waitForTimeout(2000); await S('load'); const txt=await p.evaluate(()=>{const q=document.querySelector('.bgT');return q?q.textContent:'-';}).catch(()=>'?'); console.log('L',i,(Date.now()-t1)/1000,txt); if(/Touchez/.test(txt)) break; }
 await p.waitForTimeout(1500); await S('touchez');
 const bb=await p.evaluate(()=>{const e=document.querySelector('.bgT');const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height];}); fs.writeFileSync(OUT+'/touchez.json',JSON.stringify(bb)); console.log('bgT',bb);
 await p.touchscreen.tap(bb[0]+bb[2]/2,bb[1]+bb[3]/2); const t2=Date.now();
 for(let i=0;i<25;i++){ await p.waitForTimeout(2500); await S('after'); const st=await p.evaluate(()=>{try{const W=window.__W();return JSON.stringify({mode:W.G.mode,started:W.G.started,onFoot:W.G.onFoot,ok:!!document.querySelector('#ok'),choice:!!document.querySelector('.choice'),skip:!!document.querySelector('#gSkip')});}catch(e){return 'x '+e.message}}).catch(()=>'?'); console.log('A',i,(Date.now()-t2)/1000,st); }
 await b.close(); })();
