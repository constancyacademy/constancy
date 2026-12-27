// les personnages d'histoire hors scène, nuit puis jour, même page avec et sans ?vis2=0
module.exports = async ({ p, E, step, shot, log }) => { const T = process.env.T || 'h', K = (process.env.KS || 'client_repartitrice,client_josette,client_chefcrew,client_responsable').split(',');
  await step(2); await E('(G.mission=null,G.j1Arm=0,J1S.off=1,destBeacon.visible=false,G.car.v=0,0)'); await E(`(${JSON.stringify(K)}.forEach(k=>lcsWant(k)),0)`); for (let i = 0; i < 40; i++) { await p.waitForTimeout(400); if (await E(`${JSON.stringify(K)}.every(k=>LCS.src[k]&&LCS.src[k].sc)`)) break; }
  await E('(G.onFoot||toggleCar(),0)'); await step(2.5);
  await E(`(()=>{const c=G.me,h=c.h;meMesh.scale.setScalar(0.001);window.__A=${JSON.stringify(K)}.map((k,i)=>{const q=cvsPt(c,h,-0.9,(i-(${K.length}-1)/2)*0.8-.1);const A=lcsActor(k,q[0],q[1],"idle");A.w.rotation.y=h+Math.PI;return A});return 0})()`);
  await step(0.6); await shot('hors_' + T); await E('(applySky=(f=>h=>f(13))(applySky),0)'); await step(1.5); await shot('hors_' + T + 'j'); log(await E('({scn:SCN.on,prog:renderer.info.programs.length})')); };
