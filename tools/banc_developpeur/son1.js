// la courbe de volume entendue, avec et sans l'envoi des ordres identiques (rendu hors ligne)
const { chromium } = require('/home/user/nm/node_modules/playwright-core');const fs=require('fs');
(async()=>{const h=fs.readFileSync('/home/user/wt/t/index.html','utf8'),i=h.indexOf('if (!/[?&]son1=0'),j=h.indexOf('console.warn("son", e); }',i)+25;const code=h.slice(i,j);
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});const p=await b.newPage();await p.goto('http://localhost:8765/ads.txt');
const run=()=>p.evaluate(async()=>{const c=new OfflineAudioContext(1,44100*6,44100),s=c.createConstantSource(),g=c.createGain();s.connect(g);g.connect(c.destination);s.start();let n=0;const st=1/60,pas=Math.ceil(st*44100/128)*128/44100;
const cible=t=>t<1?0.3:t<2?0.3+0.2*(t-1):t<3?0.5*(1+0.0004*Math.sin(t*9)):t<4?0:0.42;for(let t=pas;t<5.9;t+=pas){const T=t;c.suspend(T).then(()=>{if(Math.abs(T-4.5)<pas/2)g.gain.setValueAtTime(0.1,c.currentTime);if(Math.abs(T-5.2)<pas/2)g.gain.value=0.8;g.gain.setTargetAtTime(cible(T),c.currentTime,0.1);c.resume();});}
const r=await c.startRendering();return Array.from(r.getChannelData(0)).filter((v,i)=>i%32===0);});
const a=await run();await p.evaluate(code);const n0=await p.evaluate(()=>{const f=AudioParam.prototype.setTargetAtTime;return f.toString().includes('__cs')});const d=await run();let m=0;a.forEach((v,i)=>m=Math.max(m,Math.abs(v-d[i])));console.log('posé',n0,'écart le plus grand',m.toFixed(6),'échantillons',a.length,'max',Math.max(...a).toFixed(3));await b.close();})();
