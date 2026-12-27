// BORDS1 : écran plus grand que la page, comme l'application installée sur iPhone après une rotation
module.exports=async o=>{const {p,log,ev}=o;
await p.evaluate(()=>{window.__st=[];const q=window.stat;});
log('normal',await ev('JSON.stringify([BRD.on,BRD.app,brdManque(),screen.width,screen.height,innerWidth,innerHeight,document.documentElement.className])'));
await p.evaluate(()=>{for(const [k,v] of [['width',440],['height',956]])Object.defineProperty(window.screen,k,{get:()=>v,configurable:true});window.__m=[];new MutationObserver(l=>l.forEach(e=>window.__m.push(e.target.content))).observe(document.querySelector('meta[name=viewport]'),{attributes:true});});
await ev('(BRD.app=true,window.dispatchEvent(new Event("orientationchange")),1)');await p.waitForTimeout(9000);
log('bande',await ev('JSON.stringify([brdManque(),BRD.n,BRD.dit,document.documentElement.className,getComputedStyle(document.body).backgroundColor,document.querySelector("meta[name=viewport]").content])'),await p.evaluate(()=>window.__m.length));
await p.evaluate(()=>Object.defineProperty(window.screen,'width',{get:()=>innerHeight,configurable:true}));await ev('(window.dispatchEvent(new Event("orientationchange")),1)');await p.waitForTimeout(4000);
log('réparé',await ev('JSON.stringify([brdManque(),document.documentElement.className])'));
await p.setViewportSize({width:440,height:796});await p.waitForTimeout(4000);log('vertical',await ev('JSON.stringify([brdManque(),camera.aspect.toFixed(3),(innerWidth/innerHeight).toFixed(3),document.documentElement.className])'));};
