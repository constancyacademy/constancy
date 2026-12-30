// STAT=1 : chaque geste de la boutique part une fois, même après rechargement · g01-auto n'est pas compté
module.exports=async({p,E,step,log})=>{ const R=[];p.on('request',r=>{const m=/action=ev&e=([a-z0-9-]+)&s=([a-z]*)/.exec(r.url());if(m&&/boutique/.test(m[1]))R.push(m[1]+'@'+m[2])}); const vp=p.viewportSize(),PH=!!process.env.PHONE;
 const G=`(()=>{for(let i=0;i<2;i++){shopStat('boutique_vue');shopStat('gadget_essai','g01-auto-x');shopStat('gadget_essai','g07');shopStat('gadget_apercu','g07');shopStat('gadget_achete','g07');shopStat('clic_packs','p1');shopStat('paiement_ouvert','p1');shopStat('paiement_stripe','p1')}})()`;
 await step(1); await E(G); await p.waitForTimeout(500); log('ouverture 1',R.splice(0)); await p.evaluate(()=>{window.__virt(false)}); await p.reload();
 for(let k=0;k<60;k++){await p.waitForTimeout(600);const s=await p.evaluate(()=>{try{return __EV('G.mode+"|"+!!P+"|"+!!G.started')}catch(e){return''}});if(/^play\|true\|true/.test(s)&&!(await p.$('#plLoad')))break;await(PH?p.touchscreen.tap(vp.width/2,vp.height*.67):p.mouse.click(vp.width/2,vp.height*.67)).catch(()=>{})}
 await E(G); await p.waitForTimeout(500); log('ouverture 2',R.splice(0)); };
