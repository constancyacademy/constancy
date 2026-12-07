// tests/early_cg_sim.js (Expert jeu, 7/12 · 205a + 205c) · script de démarrage exécuté dans node, localStorage, sessionStorage, fetch et SDK.data simulés
// Extraire d'abord le bloc <script> qui contient « action=pl » dans /tmp/p205/early.js, puis : node tests/early_cg_sim.js
const vm=require('vm'),fs=require('fs');const code=fs.readFileSync(process.argv[2]||'/tmp/p205/early.js','utf8');
function mkStore(init){const m=new Map(Object.entries(init||{}));return{getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k),_m:m};}
function run(name,{ls,sdkAt,sdkSave},check){return new Promise(res=>{
 const sent=[],handlers={};const ls0=mkStore(ls),ss=mkStore();
 const win={};
 const ctx={window:win,localStorage:ls0,sessionStorage:ss,location:{search:'',protocol:'https:',hostname:'x.crazygames.com'},URLSearchParams,
  document:{getElementById:()=>({style:{}}),},navigator:{userAgent:'Mozilla iPhone',maxTouchPoints:5},performance:{now:()=>1000},
  fetch:(u)=>{sent.push(decodeURIComponent(u.split('&id=')[1].split('&')[0])+' | '+decodeURIComponent((u.match(/&e=([^&]*)/)||[])[1]||''));return Promise.resolve();},
  addEventListener:(e,f)=>{handlers[e]=f;},setInterval,clearInterval,setTimeout,Date,JSON,Math,String,encodeURIComponent,console};
 win.matchMedia=()=>({matches:false});ctx.matchMedia=win.matchMedia;
 vm.createContext(ctx);
 ctx.CONSTANCY_PORTAIL='cg'; vm.runInContext('var window=this;',ctx);
 if(sdkAt!=null) setTimeout(()=>{ if(sdkSave) ls0.setItem('constancy-beta-v1',JSON.stringify(sdkSave)); ctx.__cgDataReady=1; },sdkAt);
 try{vm.runInContext(code,ctx);}catch(e){console.log(name,'ERREUR',e.message);}
 setTimeout(()=>{ if(handlers.pagehide) handlers.pagehide(); const r={sent,id:ls0.getItem('cst-pl-id'),tmp:ss.getItem('cst-pl-tmp')}; const ok=check(r); console.log((ok?'OK   ':'ROUGE')+' '+name+' → '+JSON.stringify(r)); res(ok);},2200);
});}
(async()=>{
 let a=[];
 a.push(await run('1 nouveau joueur, SDK prêt à 0,3 s',{ls:{},sdkAt:300},r=>r.sent.length===2&&r.sent[0].startsWith(r.id+' |')));
 a.push(await run('2 revient, localStorage vidé, SDK rend la partie (pid A) à 0,8 s',{ls:{},sdkAt:800,sdkSave:{day:3,pid:'aaaaaaaa1234'}},r=>r.sent.length===0&&r.id==='aaaaaaaa1234'&&!r.tmp));
 a.push(await run('3 revient, localStorage intact (rang)',{ls:{'cst-pl-rank':'6','cst-pl-id':'bbbbbbbb'},sdkAt:300},r=>r.sent.length===0&&r.id==='bbbbbbbb'));
 a.push(await run('4 SDK muet, nouveau joueur',{ls:{},sdkAt:null},r=>r.sent.length===2));
 a.push(await run('5 revient, partie déjà dans le localStorage sans identifiant',{ls:{'constancy-beta-v1':JSON.stringify({day:2,pid:'cccccccc'})},sdkAt:300},r=>r.sent.length===0&&r.id==='cccccccc'));
 console.log(a.every(x=>x)?'TOUT VERT':'ROUGE'); process.exit(a.every(x=>x)?0:1);
})();
