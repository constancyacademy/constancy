module.exports={run:async({p,ev,W,shot,T,PH})=>{ const vis=()=>p.evaluate(()=>['menuBtn','viewBtn','shopBtn','money','clock','lvlBadge','mainGoal','feedBtn','photoBtn','radioBtn','minimap','turboBtn','exitBtn','quitBtn','joyHint','mission','r3Ban'].filter(i=>{const e=document.getElementById(i);if(!e)return false;const r=e.getBoundingClientRect(),c=getComputedStyle(e);return r.width>2&&c.visibility!=='hidden'&&+c.opacity>.05}).join(' '));
 await W(5000); console.log(T(),'début:',await vis()); await shot('v1-debut'+(PH?'-tel':''));
 await ev('P.deliveries=2'); for(let i=0;i<9;i++){ await W(2600); console.log(T(),await ev('M18.k+" "+M18.t.toFixed(1)'),await vis()); if(await ev('M18.done'))break; } await W(1500); console.log('fin',await vis(), await ev('document.body.className')); await shot('v1-fin'+(PH?'-tel':''));
 // PR14
 await ev('G.mission=null;G.j1Arm=0;G.j1Live=0;G.r3Goal=null;G.car.v=0;G.idle=59.8;J1S.done=true;0'); await W(4000); console.log('60s',await ev('JSON.stringify([G.idle,G.stars,G.m14,TALKIE.card&&TALKIE.card.className,TALKIE.card&&TALKIE.card.innerText])')); await shot('v1-talkie'+(PH?'-tel':''));
 await ev('G.mission=null;G.idle=179.8;0'); await W(4000); console.log('180s',await ev('JSON.stringify([G.idle,G.stars,$("help").innerText])')); await shot('v1-police'+(PH?'-tel':''));
 await ev('G.idle=200;0'); await W(2500); console.log('200s',await ev('G.stars'));
 console.log('rex', await ev('(()=>{const o=j1sCan;const r=[];for(let k=0;k<8;k++){J1S.k=k;G.onFoot=false;r.push(k+":"+j1sPick(performance.now()))}return r.join(" ")+" gate "+!!JUNGLE.gate+" "+!!(REX.d&&REX.d.g)})()'));
}};
