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
 // 1. préchauffe coupée : PASSES passes de 15 images (une image, 20 pas du gardien, 200 ms de temps libre). Les trois dernières captures donnent le bruit de fond : l'image bouge toute seule (envois du gardien, lointains construits sur le temps libre)
 const PASSES=+(process.env.PASSES||6), pas=async n=>{ for(let j=0;j<n;j++){ await ev("(()=>{ renderFrame(); for(let k=0;k<20;k++) janTick(); return 1; })()"); await p.waitForTimeout(200); } };
 log('avant '+await etat());
 for(let i=0;i<PASSES;i++){ await pas(15); if(i>=PASSES-3) await shot('a'+(i-PASSES+3)); const e=JSON.parse(await etat()); log('préchauffe coupée, passe '+i+' · programmes '+e.np+' pièces '+e.pieces+' attente '+e.attente); }
 // DIRECT=1 : la preuve la plus nette. Aucune image dessinée entre les captures, seule la préchauffe travaille entre c2 et c3
 if(process.env.DIRECT){ const c0=await shot('c0'); await p.waitForTimeout(3000); const c1=await shot('c1'); /* c0 porte encore la trace des images dessinées à l'horloge réelle : on ne s'en sert pas */
  await p.waitForTimeout(+(process.env.TT||12)*1000); const cT=await shot('cT'); /* témoin : 12 s sans rien faire, aucune image dessinée, préchauffe coupée */
  await ev("(()=>{ CHF.on=true; JAN.scanT=0; janTick(); return 1; })()"); for(let i=0;i<60;i++){ await p.waitForTimeout(500); if(await ev("JAN.bz?0:1")) break; } /* le parcours remplit la file */
  const c2=await shot('c2'); log('file prête '+await etat());
  for(let i=0;i<80;i++){ await ev("(()=>{ for(let k=0;k<30;k++) chfTick(performance.now()); return 1; })()"); await p.waitForTimeout(300); const c=JSON.parse(await etat()); if(c.file===0&&c.enCours===0&&i>3) break; }
  const c3=await shot('c3'), c4=await shot('c4'); log('préchauffe passée '+await etat());
  log('témoin 12 s sans rien (c1=cT) '+c1.equals(cT)+' · parcours seul (cT=c2) '+cT.equals(c2)+' · PRÉCHAUFFE SEULE (c2=c3) '+c2.equals(c3)+' · deux captures de suite (c3=c4) '+c3.equals(c4)); return; }
 // 2. deux passes de plus, préchauffe allumée (ou coupée si TEMOIN=1) sur la même page figée
 if(!process.env.TEMOIN) await ev("(()=>{ CHF.on=true; JAN.scanT=0; return 1; })()");
 await pas(30); log('phase 2 '+await etat());
 const b1=await shot('b1'), b2=await shot('b2'); log('après '+await etat());
 log('après stable '+b1.equals(b2)+' · octets '+b1.length); };
