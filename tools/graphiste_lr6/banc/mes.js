// coût : même image figée, avec et sans LR6 (uniforme), dans la même page ; dessins, triangles, temps médian
module.exports=async o=>{const {p,log,ev}=o; await p.waitForTimeout(7000);
 for(const c of JSON.parse(process.env.CAMS)){ await p.evaluate(c=>{window.__camK=()=>({p:[c[0],c[1],c[2]],t:[c[3],c[4],c[5]],fov:c[6]||60,roll:0,hideCar:true});},c); await p.waitForTimeout(2500); await ev("(renderer.setPixelRatio(1.6),renderer.setSize(innerWidth,innerHeight,false),1)");
 const r=await p.evaluate(()=>{const E=window.__EV,R=E('renderer'),gl=R.getContext(),px=new Uint8Array(4),raf=window.requestAnimationFrame;const L6=E('typeof LR6!=="undefined"?LR6:null');
  const one=()=>{const t=performance.now();E('renderFrame0()');gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);return [performance.now()-t,R.info.render.calls,R.info.render.triangles];};
  const T={0:[],1:[]};let info={};for(let i=0;i<16;i++){const m=i%2;if(L6)L6.K.value.x=m;const q=one();if(i>1)T[m].push(q[0]);info[m]=[q[1],q[2]];} if(L6)L6.K.value.x=1;
  const med=a=>a.sort((x,y)=>x-y)[a.length>>1].toFixed(0);return {sans:med(T[0]),avec:med(T[1]),info,taille:R.domElement.width+'x'+R.domElement.height,prog:R.info.programs.length,tex:R.info.memory.textures};});
 log(JSON.stringify(r)); } };
