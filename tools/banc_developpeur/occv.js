// pourquoi le tri par les immeubles s'arrête : raisons relevées toutes les 6 s, même trajet que vide.js
module.exports=async o=>{const {p,log,ev}=o; process.env.OCCD=''; process.env.DUR='0'; await require('./vide.js')(o);
 for(let i=0;i<(+process.env.N||30);i++){await p.waitForTimeout(6000);log(await ev("JSON.stringify({on:OCC.on,n:OCC.n,B:OCC.B.length,L:OCC.L&&OCC.L.length,zz:Math.round(OCC.zz-performance.now()),ms:+OCC.ms.toFixed(2),av:+OCC.avN.toFixed(1),bits:OCC.lb,cy:+camera.position.y.toFixed(1),x:G.car.x|0,z:G.car.z|0,foot:!!G.onFoot,m:G.mode,ins:!!G.inside,cine:CINE.on,mir:typeof MIR!=='undefined'&&MIR.on,dr:DREAM.on,err:OCC.err,d:renderer.info.render.calls})"));}
};
