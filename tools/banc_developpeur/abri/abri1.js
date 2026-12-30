// partie depuis zéro, pilote · une image à l'approche puis toutes les PAS s après la 1re paie
module.exports=async({p,E,step,shot,log})=>{ const T=process.env.T||'a',PAS=+(process.env.PAS||.35),N=+(process.env.N||14);
  await p.evaluate(() => __EV(`window.__pil=()=>{const c=G.car;if(G.mode!=='play'||G.onFoot||!carMesh||G.entering)return;const t=gpsTarget();if(!t||t.x==null)return;let q=[t.x,t.z];const r=gpsRoute(),d=Math.hypot(t.x-c.x,t.z-c.z);if(d>16&&r&&r.pts){for(let i=0;i<r.pts.length;i++){const a=r.pts[i];if(Math.hypot(a[0]-c.x,a[1]-c.z)>13){q=a;break}}}
    let a=Math.atan2(q[0]-c.x,q[1]-c.z);let g=a-c.h;g=Math.atan2(Math.sin(g),Math.cos(g));const m=1.9/30;c.h+=Math.max(-m,Math.min(m,g*0.16));const vm=Math.abs(g)>0.5?6:d<14?6:17;c.v+=Math.max(-0.7,Math.min(0.28,vm-c.v));};0`));
  const pil=`()=>{__EV('__pil()')}`, st=`(()=>{const a=ABR.a||{},o=ABR.o,m=ABR.hote();const v=o?o.position.clone().project(camera):0;return {st:a.st,act:a.act,t:+(a.t||0).toFixed(2),vu:!!o&&o.visible,ec:o?[+v.x.toFixed(2),+v.y.toFixed(2)]:0,d:m&&o?+Math.hypot(o.position.x-m.position.x,o.position.z-m.position.z).toFixed(1):0,mode:G.mode,liv:P.deliveries,v:+G.car.v.toFixed(1),err:ABR.err}})()`;
  let t=0; for(;t<30;t+=.25){await step(.25,30,pil);const s=await E(st);if(t%1===0||s.liv)log(t.toFixed(2),s);if(s.st==='att'&&!global.x1&&s.d<14){global.x1=1;await shot(T+'_00')}if(s.liv>0)break;}
  for(let k=1;k<=N;k++){await shot(T+'_'+String(k).padStart(2,'0'));log(k,await E(st));await step(PAS,30,pil);}
  log(await E(`window.__stats.filter(x=>/abri|livraison/.test(x))`));
};
