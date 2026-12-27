// plantage à l'horizontale, application installée : mémoire de la carte graphique (pic compris) en ville, puis rotations avec les tailles fausses d'iOS
module.exports=async({p,log,ev})=>{const cdp=await p.context().newCDPSession(p);await ev("(runDeferred('all',0),1)");await p.waitForTimeout(35000);
await p.evaluate(()=>{window.__pic=0;window.__rs=0;const M=window.__mem;setInterval(()=>{const t=M.tex+M.buf+M.rb;if(t>window.__pic)window.__pic=t;},5);const E=window.__EV,r=E('renderer'),o=r.setSize;r.setSize=function(){window.__rs++;return o.apply(this,arguments);};window.__cr=0;const W=WebGL2RenderingContext.prototype,a=W.texImage2D,b=W.renderbufferStorage;W.texImage2D=function(...x){if(x.length>6&&x[3]>200&&!x[8])window.__cr+=x[3]*x[4]*(x[2]===0x881A?8:4);return a.apply(this,x)};W.renderbufferStorage=function(...x){window.__cr+=x[2]*x[3]*4;return b.apply(this,x)};});
const m=async k=>{const h=await cdp.send('Runtime.getHeapUsage');log(k,await p.evaluate(()=>JSON.stringify({tex:__mem.tex/1e6|0,buf:__mem.buf/1e6|0,rb:__mem.rb/1e6|0,pic:__pic/1e6|0,setSize:__rs,recree:__cr/1e6|0})),'js',(h.usedSize/1e6|0)+'+'+((h.backingStorageSize||0)/1e6|0));await p.evaluate(()=>{window.__pic=0;window.__cr=0;window.__rs=0;});};
await m('ville');log(await ev('JSON.stringify([innerWidth,innerHeight,renderer.getPixelRatio(),renderer.domElement.width,renderer.domElement.height])'));
const S=[[440,956],[440,894],[956,440],[956,378],[956,440],[832,440],[956,440]];
for(const [w,h] of S){await p.setViewportSize({width:w,height:h});await p.waitForTimeout(3000);await m(w+'x'+h);}
for(let i=0;i<6;i++){await p.evaluate(()=>window.dispatchEvent(new Event('resize')));await p.waitForTimeout(600);}await m('6 resize sans changement');
};
