// temps d'une image entière (calcul + dessin attendu jusqu'au bout), scène figée, un réglage coupé à la fois · au cloud : rendu logiciel, sert à comparer les réglages entre eux
module.exports=async o=>{const {p,log,ev}=o; process.env.PR=process.env.PR||'1'; await p.evaluate(()=>{const P=WebGL2RenderingContext.prototype;window.__DR=false;for(const k of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced']){const f=P[k];P[k]=function(){if(window.__DR)f.apply(this,arguments);};}}); await require('./prep_haut.js')(o);
await p.waitForTimeout(5000);await ev("(runDeferred('all',0),1)");await p.waitForTimeout(22000);
for(const [x,z,h] of JSON.parse(process.env.PTS||'[[4,150,3.14]]')){await ev(`(clearInterval(window.__go),window.__go=setInterval(()=>{const c=G.car;c.x=${x};c.z=${z};c.h=${h};c.v=0;},15),1)`);await p.waitForTimeout(9000);
await p.evaluate(()=>{const E=window.__EV;window.__raf0=window.requestAnimationFrame;window.requestAnimationFrame=()=>0;window.__DR=true;const R=E('renderer'),gl=R.getContext(),b=new Uint8Array(4);window.__tm=(n)=>{const C=E('FXR').comp;const T=[];for(let i=0;i<n;i++){const t=performance.now();C.render(0.016);gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,b);T.push(performance.now()-t);}T.sort((a,b)=>a-b);return +T[n>>1].toFixed(0);};});
await p.waitForTimeout(800);
const N=+(process.env.N||5);const m=async(k,on,off)=>{const a=await p.evaluate(n=>__tm(n),N);await ev(on);await p.evaluate(()=>__tm(1));const b=await p.evaluate(n=>__tm(n),N);if(off)await ev(off);await p.evaluate(()=>__tm(1));log(x,z,k,a,'->',b,(100*(b/a-1)).toFixed(0)+' %');};
log('taille',await ev("[renderer.domElement.width,renderer.domElement.height,FXR.comp.renderTarget1.samples,renderer.info.render.calls].join()"));
await m('halo coupe',"(FXR.bloom.enabled=false,1)","(FXR.bloom.enabled=true,1)");
await m('lissage 2',"(msaaSet(2),1)","(msaaSet(4),1)");
await m('carte ombre non lue',"(scene.traverse(o=>{if(o.isMesh&&o.receiveShadow){o.receiveShadow=false;o.__rs=1}}),1)","(scene.traverse(o=>{if(o.__rs){o.receiveShadow=true;o.__rs=0}}),1)");
await m('transparents',"(window.__h=[],scene.traverse(o=>{if(o.material&&o.material.transparent&&o.layers.mask===1&&!o.isLight){o.layers.mask=0;__h.push(o)}}),1)","(__h.forEach(o=>o.layers.mask=1),1)");
await m('lumieres eteintes otees',process.env.LUM||"(window.__c0=[THREE.ShaderChunk.lights_lambert_vertex,THREE.ShaderChunk.lights_fragment_begin],lumChunks(),scene.traverse(o=>{const M=o.material;if(M)(Array.isArray(M)?M:[M]).forEach(m=>{m.needsUpdate=true})}),1)");
}};
