// JOUR1, BEBE1, MAIL · constancy.fr (NOPO=1), envois coupés par le banc
module.exports=async({p,log,ev})=>{const S=n=>p.screenshot({path:'/home/user/t/tr_'+n+'.jpg',type:'jpeg',quality:82,timeout:90000}),W=t=>p.waitForTimeout(t);
await ev('(P.signed=true,saveNow(),1)');await p.goto('http://localhost:8765/t_c.html?nostat=1&lang=en&noreve=1');for(let i=0;i<60;i++){await W(1000);const q=await p.evaluate(()=>{try{const c=document.getElementById('cont');if(c&&c.getClientRects().length)c.click();return window.__EV('G.mode')}catch(e){return '?'}}).catch(()=>'..');if(i%8==0)log('entrée',q);if(q==='play')break;await p.touchscreen.tap(478,200).catch(()=>{});}
await p.evaluate(()=>{const o=window.__EV;o("(window.__st=[],stat=(q=>function(n){window.__st.push(n);return q.apply(this,arguments)})(stat),1)");});
const ecr=()=>ev("G.emailGate?($('screen').querySelector('.egh2')||{}).textContent:''");
log('départ',await ev("JSON.stringify([P.day,P.objective,!!PORTAL,P.playS,P.emA1,G.mode])"));
await ev("(G.mission=null,P.objective='cash',P.email='',P.playS=58,P.billetsN=1,1)");
await ev("(window.__roule=setInterval(()=>{if(!G.onFoot)G.car.v=12},30),1)");await W(9000);log('roule',await ecr(),await ev('P.playS'));
await ev("(clearInterval(window.__roule),window.__stop=setInterval(()=>{G.car.v=0;if(G.me)G.me.speed=0},30),1)");for(let i=0;i<20&&!(await ecr());i++)await W(700);log('arrêt',await ecr());await W(1500);await S('mail');
log('champ et Plus tard visibles',await p.evaluate(()=>['em','emLater'].map(i=>{const r=document.getElementById(i).getBoundingClientRect();return i+' '+Math.round(r.top)+'-'+Math.round(r.bottom)+'/'+innerHeight}).join(' · ')));
await p.evaluate(()=>document.getElementById('emLater').click());await W(2500);log('après',await ev("JSON.stringify([G.mode,P.emLaterJ,P.emJourN])"));
await ev("(P.deliveries=1,emailReask('coffre'),1)");await W(9000);log('1re livraison et coffre, même jour :',await ecr()||'rien');
await ev("(P.deliveries=3,1)");for(let i=0;i<14&&!(await ecr());i++)await W(700);log('3e livraison',await ecr());await p.evaluate(()=>{const b=document.getElementById('emLater');b&&b.click()});await W(2000);
await ev("(P.emReDay='',P.emLaterJ='hier',emailReask('coffre'),1)");await W(5000);log('3e demande du jour :',await ecr()||'rien');
log('stats',await p.evaluate(()=>window.__st.filter(n=>/mail/.test(n)).join(' ')));
// bébé
log('bébés',await ev("(()=>{const L=peds.filter(q=>q.baby);window.__bb=L[0];return JSON.stringify(L.map(q=>{const V=new THREE.Vector3(),m=q.mesh;m.updateMatrixWorld(true);q.baby.getWorldPosition(V);const dx=V.x-m.position.x,dz=V.z-m.position.z,a=m.rotation.y;return [+(dx*Math.sin(a)+dz*Math.cos(a)).toFixed(2),+(V.y-m.position.y).toFixed(2)]}))})()"));
await ev("(()=>{const q=window.__bb,m=q.mesh;G.car.x=m.position.x+14;G.car.z=m.position.z+14;q.nh=false;window.__camK=()=>{const a=m.rotation.y+(window.__cote||0.5);m.visible=true;return {p:[m.position.x+Math.sin(a)*2.6,m.position.y+1.5,m.position.z+Math.cos(a)*2.6],t:[m.position.x,m.position.y+1.0,m.position.z],fov:45}};return 1})()");
await W(4000);await S('bebe1');await ev("(window.__cote=1.57,1)");await W(1200);await S('bebe2');await ev("(window.__cote=3.0,1)");await W(1200);await S('bebe3');
log('bébés en marche',await ev("(()=>{const L=peds.filter(q=>q.baby);return JSON.stringify(L.map(q=>{const V=new THREE.Vector3(),m=q.mesh;m.updateMatrixWorld(true);q.baby.getWorldPosition(V);const dx=V.x-m.position.x,dz=V.z-m.position.z,a=m.rotation.y;return [+(dx*Math.sin(a)+dz*Math.cos(a)).toFixed(2),+(V.y-m.position.y).toFixed(2),+q.speed.toFixed(1)]}))})()"));
// Jour 1
await ev("(window.__camK=null,G.mode='play',P.day=1,P.objective='cash',P.counts={livraison:3},endDay(false),1)");await W(2500);log('bilan',await p.evaluate(()=>document.querySelector('#screen h2')?.textContent+' | '+document.querySelector('#screen .statline')?.textContent));await S('jour1');};
