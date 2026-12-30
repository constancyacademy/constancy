// 1re paie, puis la page est rechargée JOURS=0,1,30 jours plus tard (vraie date avancée) · images toutes les PAS s
module.exports=async({p,E,step,shot,log})=>{ const T=process.env.T||'j',PAS=+(process.env.PAS||.5),N=+(process.env.N||12),J=(process.env.JOURS||'1').split(',').map(Number),PH=!!process.env.PHONE;
 await p.addInitScript(()=>{const k=+(localStorage.getItem('dj')||0)*864e5;if(!k)return;const D=Date,n=D.now.bind(D);class X extends D{constructor(...a){a.length?super(...a):super(n()+k)}static now(){return n()+k}}window.Date=X;});
 await step(1); await E(`(P.chat={d:todayStr(),j:todayStr()},P.deliveries=1,ABR.a=null,ABR.fait=1,${process.env.AVANT||0},saveNow(),0)`); await p.evaluate(()=>{window.__virt(false)});
 let tot=0; for(const j of J){ tot=j; await p.evaluate(j=>localStorage.setItem('dj',j),tot); await p.reload(); let ok=false; const vp=p.viewportSize();
  for(let k=0;k<60;k++){await p.waitForTimeout(700);const s=await p.evaluate(()=>{try{return __EV('G.mode+"|"+!!P+"|"+!!G.started')}catch(e){return''}});if(/^play\|true\|true/.test(s)&&!(await p.$('#plLoad'))){ok=true;break}await(PH?p.touchscreen.tap(vp.width/2,vp.height*.67):p.mouse.click(vp.width/2,vp.height*.67)).catch(()=>{})}
  await p.evaluate(()=>{window.__virtOn=true;__virt(true)}); log('jour +'+j,ok,await E('[todayStr(),P.chat,P.day,!!G.onFoot,G.mode]'));
  await step(.1);await p.waitForTimeout(1200);
  for(let k=0;k<N;k++){await step(PAS,30,process.env.ROULE&&k>2?`()=>{__EV("G.car.v=Math.min(14,G.car.v+.3)")}`:null);await shot(T+j+'_'+String(k).padStart(2,'0'));log(k,await E(`(()=>{const a=ABR.a||{},o=ABR.o;return [a.st,a.act,+(a.t||0).toFixed(1),!!o&&o.visible,o&&o.position.toArray().map(v=>+v.toFixed(1)),[G.car.x,G.car.z].map(v=>+v.toFixed(1)),G.mode,ABR.err,!!document.querySelector('.chestc')]})()`));}
  log(await E(`[window.__stats.filter(x=>/abri/.test(x)),P.chat]`)); await p.evaluate(()=>{window.__virt(false)}); } };
