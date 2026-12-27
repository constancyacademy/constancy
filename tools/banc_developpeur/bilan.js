module.exports=async o=>{const {p,log,ev}=o; process.env.PR='1.6'; await require('./prep_haut.js')(o); await p.waitForTimeout(6000);
 await ev("(endDay(),1)"); await p.waitForTimeout(3000);
 const q=()=>ev("(()=>{const c=getComputedStyle(screen);return JSON.stringify([G.mode,screen.className,document.body.className,c.backdropFilter,c.webkitBackdropFilter,c.backgroundColor,c.backgroundImage.slice(0,200),VOILE.ok,VOILE.sk])})()");
 for(let i=0;i<3;i++){log(await q());await p.waitForTimeout(2000);} await p.screenshot({path:'/home/user/t/bilan.png'});
 log(await ev("[...document.querySelectorAll('#screen button')].map(b=>b.id+':'+b.textContent).join(' | ')"));
};
