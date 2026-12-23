// zip GamePix servi en local avec un faux SDK : son mesuré avant, pendant et après pub, pause, soundOff
const { chromium } = require('/home/user/nm/node_modules/playwright-core'), PH=!!process.env.PHONE, page=process.argv[2];
const SDK=`(function(){var L={};window.__L=[];window.GamePix={lang:function(){return"en"},happyMoment:function(){},events:{on:function(k,f){(L[k]=L[k]||[]).push(f);}},lifecycle:{loading:function(){},loaded:function(){return Promise.resolve()},gameStart:function(){}},ads:{interstitial:function(){window.__ad=1;return new Promise(function(r){window.__adEnd=function(){window.__ad=0;r({success:true})}})},rewardVideo:function(){return Promise.resolve({success:false})}}};window.__emit=function(k){(L[k]||[]).forEach(function(f){f()})};window.__noms=function(){return Object.keys(L)}})();`;
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--mute-audio']});
const p=await (await b.newContext(PH?{viewport:{width:844,height:390},isMobile:true,hasTouch:true}:{viewport:{width:960,height:540}})).newPage(); let err=0; const ext={}; p.on('pageerror',e=>{err++;console.log('ERR',String(e).slice(0,160))});
await p.route(u=>!/^(localhost|127)/.test(u.hostname),r=>{const u=r.request().url(); if(/gamepix.sdk/.test(u))return r.fulfill({contentType:'text/javascript',body:SDK}); if(/gamemonetize/.test(u))return r.fulfill({contentType:'text/javascript',body:''}); const h=new URL(u).hostname; ext[h]=(ext[h]||0)+1; return r.abort();});
await p.goto('http://localhost:8765/'+page,{waitUntil:'commit'}); const t0=Date.now(), S=()=>((Date.now()-t0)/1000|0)+'s', log=(...a)=>console.log(PH?'tel':'ordi',S(),...a);
let ok=0; for(let i=0;i<45;i++){await p.waitForTimeout(2000); await p.mouse.click(480,300).catch(()=>{}); ok=await p.evaluate(()=>(window.__stats||[]).includes('partie-lancee')).catch(()=>0); if(ok)break;} log('partie lancée',!!ok,'noms',await p.evaluate(()=>window.__noms&&__noms().join()));
if(process.env.RESEAU)await p.waitForTimeout(60000);
if(!process.env.RESEAU){
const et=()=>p.evaluate(()=>(window.__M?__M():'')+' '+JSON.stringify(__gxSon.etat())), T=()=>p.evaluate(()=>JSON.stringify([...(window.__stats||[])].slice(-3)));
await p.waitForTimeout(3000); 
await p.evaluate(()=>{window.__a=new Audio('assets/mus_theme.mp3');__a.loop=true;__a.play();}); await p.waitForTimeout(1500);
const lec=async(q)=>{const a=await p.evaluate(()=>__a.currentTime); await p.waitForTimeout(1200); const c=await p.evaluate(()=>__a.currentTime); log(q,await et(),'musique avance',(c-a).toFixed(2));};
await lec('1 en jeu');
for(const [on,offf] of [['soundOff','soundOn'],['pause','resume']]){ await p.evaluate(k=>__emit(k),on); await p.waitForTimeout(400); await p.mouse.click(480,300); await p.evaluate(()=>{window.__b=new Audio('assets/voix/reveil.mp3');__b.play();window.__c=new AudioContext();__c.resume();}); await lec('2 '+on+' puis toucher et nouveau son'); await p.evaluate(k=>__emit(k),offf); await p.waitForTimeout(500); await lec('3 '+offf);}
await p.evaluate(()=>{gxInterTest&&gxInterTest()}).catch(()=>{});
await p.evaluate(()=>{const s=document.createElement('script');s.textContent='try{gxInter()}catch(e){window.__e=String(e)}';document.body.appendChild(s);}); await p.waitForTimeout(300); log('pub demandée',await p.evaluate(()=>[window.__ad,window.__e].join())); await p.mouse.click(480,300); await lec('4 pub à l’écran, toucher'); 
await p.evaluate(()=>__emit('resume')); await lec('5 resume reçu avant la fin'); await p.waitForTimeout(42000); await lec('5b après 42 s de pub'); await p.evaluate(()=>__adEnd()); await p.waitForTimeout(700); await lec('6 pub finie'); await p.waitForTimeout(3000); await lec('7 plus tard'); }
console.log('requêtes externes',JSON.stringify(ext),'ERREURS',err); await b.close();})();
