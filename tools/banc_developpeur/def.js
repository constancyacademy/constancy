// même vue figée, trois réglages : image pour comparer
const fs=require('fs');
module.exports=async o=>{const {p,log,ev}=o; process.env.PR='1.6'; await p.evaluate(()=>{const P=WebGL2RenderingContext.prototype;window.__DR=false;for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced']){const f=P[k];P[k]=function(){if(window.__DR)f.apply(this,arguments);};}}); await require('./prep_haut.js')(o);
 await p.waitForTimeout(5000); await ev("(runDeferred('all',0),1)");await p.waitForTimeout(20000);
 await ev(`(clearInterval(window.__go),window.__go=setInterval(()=>{const c=G.car;c.x=4;c.z=150;c.h=Math.PI;c.v=0;},15),1)`);await p.waitForTimeout(3500);
 for(const pr of [1.6,1.3,1.0]){const d=await p.evaluate(pr=>{const E=window.__EV,N0=performance.now(),pn=performance.now;performance.now=()=>N0;window.__DR=true;let u;try{E('renderer').setPixelRatio(pr);E('fxSize()');E('renderFrame0()');E('renderFrame0()');u=E('renderer').domElement.toDataURL('image/png');}catch(e){u='E'+e;}window.__DR=false;performance.now=pn;return u;},pr);if(d[0]==='E'){log(d);continue;}fs.writeFileSync('/home/user/t/def'+pr+'.png',Buffer.from(d.split(',')[1],'base64'));log(pr,d.length);}
};
