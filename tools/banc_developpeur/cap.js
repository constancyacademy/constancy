// Même image figée, dessinée avant puis après le passage de la préchauffe : elle ne doit pas changer d'un pixel
// PARAMS='&chauffe=0' NOM=cap node hb.js cap.js page.html · la préchauffe est coupée au départ, puis allumée sur la page figée
module.exports=async({p,log,ev,PH})=>{ const fs=require('fs'), NOM=process.env.NOM||'cap', X=+(process.env.X||4), Z=+(process.env.Z||200);
 await p.waitForTimeout(6000);
 await ev("(()=>{const g=document.getElementById('guide');if(g)g.remove();if(G.mode!=='play')G.mode='play';if(G.onFoot){G.inside=false;finishEnter({own:true});} window.__virtOn=true; G.viewK=1; noirTest=function(){}; G.car.x="+X+";G.car.z="+Z+";G.car.h=Math.PI;G.car.v=0;G.snapCam=true;window.__auto=()=>({fwd:0,side:0,brake:true}); return 1;})()");
 await p.waitForTimeout(+(process.env.ATT||14)*1000);
 await p.evaluate(()=>{ window.requestAnimationFrame=()=>0; }); await p.waitForTimeout(2500);
 // horloge figée et hasard remis à la même graine pour chaque capture : flocons, scintillements et grain tombent au même endroit
 await p.evaluate(()=>{ const pn=performance.now.bind(performance), dn=Date.now, T=pn(), D=dn(), mr=Math.random; window.__gel=on=>{ if(on){ performance.now=()=>T; Date.now=()=>D; let s=0x1234567; Math.random=function(){ s|=0; s=s+0x6D2B79F5|0; let t=Math.imul(s^s>>>15,1|s); t=t+Math.imul(t^t>>>7,61|t)^t; return ((t^t>>>14)>>>0)/4294967296; }; } else { performance.now=pn; Date.now=dn; Math.random=mr; } }; });
 const shot=async n=>{ const u=await ev("(()=>{ window.__gel(1); try { renderFrame(); return renderer.domElement.toDataURL('image/png'); } finally { window.__gel(0); } })()"); const b=Buffer.from(u.split(',')[1],'base64'); fs.writeFileSync('/home/user/t/'+NOM+'_'+n+'.png',b); return b; };
 const etat=async()=>await ev("JSON.stringify(Object.assign({np:renderer.info.programs.length,scans:JAN.scans},window.__chauffe()))");
 // 1. préchauffe coupée : on laisse l'image se poser (envois du gardien, lointains, adaptation) jusqu'à deux captures identiques
 let a=await shot('a1'), stable=false; log('avant '+await etat());
 let np0=-1; for(let i=0;i<12&&!stable;i++){ for(let j=0;j<15;j++){ await ev("(()=>{ renderFrame(); for(let k=0;k<20;k++) janTick(); return 1; })()"); await p.waitForTimeout(200); } const s2=await shot('a2'), e=JSON.parse(await etat()); stable=s2.equals(a)&&e.np===np0&&i>1; a=s2; np0=e.np; log('préchauffe coupée, passe '+i+' · image et programmes stables '+stable+' · programmes '+e.np+' pièces '+e.pieces+' attente '+e.attente); } /* même rythme que la phase 2 : une image, 20 pas du gardien, 200 ms de temps libre */
 // 2. préchauffe allumée sur la même page figée
 await ev("(()=>{ CHF.on=true; JAN.scanT=0; return 1; })()");
 for(let i=0;i<120;i++){ await ev("(()=>{ renderFrame(); for(let k=0;k<20;k++) janTick(); return 1; })()"); await p.waitForTimeout(200); const c=JSON.parse(await etat()); if(i%10===0) log(i+' '+JSON.stringify(c)); if(c.objets>0&&c.file===0&&c.enCours===0&&i>24) break; }
 const b1=await shot('b1'), b2=await shot('b2'); log('après '+await etat());
 log('stable avant '+stable+' · avant=après '+a.equals(b1)+' · après stable '+b1.equals(b2)+' · octets '+a.length+' '+b1.length); };
