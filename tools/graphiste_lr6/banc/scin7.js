// scintillement : heure des vitrines figée, caméra avancée de 3 cm en 3 cm, second écart d'une image à l'autre dans le bas du cadre
module.exports=async o=>{const {p,log,ev}=o; await p.waitForTimeout(7000);
 for(const [n,a] of [['pres',[9.3,2,-76,13.3,2.2,-82,50]],['rue',[2.5,2,-60,13,2.2,-82,40]],['loin',[-1,2,-45,13,2.2,-82,30]]]){
 await p.evaluate(a=>{window.__A=a;window.__D=0;window.__camK=()=>({p:[a[0],a[1],a[2]-window.__D],t:[a[3],a[4],a[5]-window.__D],fov:a[6],roll:0,hideCar:true});},a); await p.waitForTimeout(2500);
 const r=await p.evaluate(()=>{const E=window.__EV,R=E('renderer'),gl=R.getContext(),L1=E('LR1'),cam=E('camera');R.setPixelRatio(1.3);R.setSize(innerWidth,innerHeight,false);const W=gl.drawingBufferWidth,H=gl.drawingBufferHeight,A=window.__A;
  const pn=performance.now,N0=pn.call(performance);const S=[];performance.now=()=>N0;let e;try{for(let i=0;i<8;i++){const d=i*0.03;cam.position.set(A[0],A[1],A[2]-d);cam.lookAt(A[3],A[4],A[5]-d);cam.updateMatrixWorld();E('renderFrame0()');const b=new Uint8Array(W*H*4);gl.readPixels(0,0,W,H,gl.RGBA,gl.UNSIGNED_BYTE,b);S.push(b);}}catch(x){e=x.message}performance.now=pn;
  let s=0,c=0;for(let i=2;i<S.length;i++)for(let y=H*.35|0;y<H*.62;y++)for(let x=W*.3|0;x<W*.7;x++){const k=(y*W+x)*4+1;s+=Math.abs(S[i][k]-2*S[i-1][k]+S[i-2][k]);c++;}return [e||'',(s/c).toFixed(2)];}); log(n,JSON.stringify(r)); } };
