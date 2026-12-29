module.exports=async o=>{const {p,log,ev}=o;await ev("(P.dayT=280,creatorSetHour(4.67),SNOW.ok=true,1)").catch(()=>{});await ev("(runDeferred('all',0),1)");await p.waitForTimeout(30000);
await ev("(()=>{const F=FARW;F.mT=new THREE.Mesh(farBuildLand(),farMat(1));F.mT.frustumCulled=false;scene.add(F.mT);F.ready=true;F.dirty=false;F.tB=1e9;return 1})()");
let n=0;for(const [x,y,z,a] of [[0,12,-600,3.14],[0,6,700,0.5]]){await ev(`(G.car.x=${x},G.car.z=${z},G.car.v=0,window.__camK=()=>({p:[${x},${y},${z}],t:[${x}+300*Math.sin(${a}),${y},${z}+300*Math.cos(${a})],fov:60}),1)`);for(const s of [false,true]){await ev(`(SOLN.on=${s},SOLN.m.visible=false,1)`);await p.waitForTimeout(6000);
log(n,s,await ev('JSON.stringify([SOLN.m.visible,FARW.on,FARW.mT.visible,SOLN.u.value,renderer.info.render.calls])'));await p.screenshot({path:`/home/user/t/ns_${n++}.jpg`,type:'jpeg',quality:80,timeout:120000});}}
};
