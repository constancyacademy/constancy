module.exports=async({p,log,ev})=>{ await ev("(()=>{const g=document.getElementById('guide');if(g)g.remove();G.mode='play';G.mission=null;G.started=true;P.dream=0;P.day=3;P.deliveries=1;chestDue=()=>true;retBack=()=>false;return 1})()");
 const n=()=>ev("({chest:!!document.getElementById('chestGo'),tmw:!!document.querySelector('.tmwc'),mode:G.mode,on:ACT.on})");
 await ev("(ACT.on=true,G.chestTT=0,chestToast(),TMW.seen={},tmwWant('6min'),tmwTick(),1)"); log('mission en cours',await n());
 await ev("(ACT.on=false,MIS.rk=null,G.chestTT=0,chestToast(),1)"); {await ev("(()=>{const t=document.querySelector(\".tmwc\");if(t)t.remove();TMW.el=null;TMW.want=\"\";return 1})()");} log("sans mission",await n());
 await ev("(ACT.on=true,chestToast(),1)"); await p.waitForTimeout(1500); log('mission qui commence',await n()); await ev("(ACT.on=false,1)");
 await ev("(()=>{G.mode='play';ACT.k='rouge';ACT.t=20;misEnd(true);P.goal.done=false;P.goal.base=-1e9;P.earned=(P.earned||0);checkGoal();return 1})()"); log('médaille à l écran',await n(),await ev("[!!MIS.end,goalProgress().k,P.goal.done||0]")); await p.waitForTimeout(6000); log('ensuite',await n(),await ev("[!!MIS.end,P.goal.done||0]")); };
