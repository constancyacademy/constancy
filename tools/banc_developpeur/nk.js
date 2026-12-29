// montée : 20, 35, 50, 58, 62 m · FARW forcé
module.exports=async o=>{const {p,log,ev}=o;await ev("(P.dayT=280,creatorSetHour(4.67),SNOW.ok=true,1)").catch(()=>{});await ev("(runDeferred('all',0),1)");await p.waitForTimeout(30000);
for(const [i,y] of [12,12,35,48,58,62].entries()){if(i==1)await ev("(FARQ.q.length=0,DEFER.done=true,FARW.dirty=true,FARW.tB=0,1)");await ev(`(G.car.x=0,G.car.z=-600,G.car.v=0,window.__camK=()=>({p:[0,${y},-600],t:[0,${y}-30,-900],fov:60}),1)`);await p.waitForTimeout(8000);
log(i,y,await ev('JSON.stringify([SOLN.m&&SOLN.m.visible,SOLN.u.value,SOLN.f.value,FARW.on,FARW.mT&&FARW.mT.visible,RGNL.done,camera.far,renderer.info.render.calls])'));await p.screenshot({path:`/home/user/t/nk${process.env.T||''}_${i}.jpg`,type:'jpeg',quality:80,timeout:120000});}
};
