{const g=window.__TXI;if(g&&!g.__b4){g.__b4=1;
const fr=(o,v)=>Object.defineProperty(o,'visible',{configurable:true,get:()=>v,set:()=>{}});
const mT=new THREE.MeshLambertMaterial({color:0x1b1b22}),mI=new THREE.MeshLambertMaterial({color:0x2c2c36}),mS=new THREE.MeshLambertMaterial({color:0xc4c7d4});
const wh=[];g.traverse(o=>{if((o.name==='wheelF'||o.name==='wheelB')&&o.userData.rr)wh.push(o);});
wh.forEach(o=>{o.children.slice().forEach(c=>fr(c,false));if(o.isMesh){o.material=new THREE.MeshBasicMaterial({visible:false});}
const R=o.userData.rr,w=0.046;const P=[[0.60,-0.46],[0.92,-0.5],[0.985,-0.40],[1,-0.26],[1,0.26],[0.985,0.40],[0.92,0.5],[0.60,0.46]].map(q=>new THREE.Vector2(q[0]*R,q[1]*w));
const ty=new THREE.Mesh(new THREE.LatheGeometry(P,40),mT);ty.material.side=THREE.DoubleSide;ty.rotation.z=Math.PI/2;o.add(ty);
const ri=new THREE.Mesh(new THREE.CylinderGeometry(R*0.64,R*0.64,w*0.74,36),mI);ri.rotation.z=Math.PI/2;o.add(ri);
const tr=new THREE.TorusGeometry(R*0.61,R*0.035,8,36);
[-1,1].forEach(s=>{const t=new THREE.Mesh(tr,mS);t.rotation.y=Math.PI/2;t.position.x=s*w*0.45;o.add(t);const h=new THREE.Mesh(new THREE.CylinderGeometry(R*0.13,R*0.13,w*0.12,18),mS);h.rotation.z=Math.PI/2;h.position.x=s*w*0.42;o.add(h);
for(let k=0;k<5;k++){const b=new THREE.Mesh(new THREE.BoxGeometry(w*0.10,R*0.50,R*0.13),mS);const a=k*Math.PI*2/5;b.position.set(s*w*0.41,Math.cos(a)*R*0.36,Math.sin(a)*R*0.36);b.rotation.x=a;o.add(b);}});});
const c=document.createElement('canvas');c.width=512;c.height=160;const x=c.getContext('2d');x.fillStyle='#ffe9a6';x.fillRect(0,0,512,160);x.fillStyle='#15151b';x.font='900 138px Arial, "Liberation Sans", sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('TAXI',256,88);
const tx=new THREE.CanvasTexture(c);tx.anisotropy=8;if('colorSpace' in tx&&THREE.SRGBColorSpace)tx.colorSpace=THREE.SRGBColorSpace;
const mF=new THREE.MeshBasicMaterial({map:tx}),mB=new THREE.MeshBasicMaterial({color:0xf2b430});
const sg=new THREE.Mesh(new THREE.BoxGeometry(0.72,0.225,0.20),[mB,mB,mB,mB,mF,mF]);sg.position.set(0,1.765,-0.285);g.add(sg);
const bs=new THREE.Mesh(new THREE.BoxGeometry(0.78,0.05,0.25),new THREE.MeshLambertMaterial({color:0x1b1b22}));bs.position.set(0,1.645,-0.285);g.add(bs);}
[window.__TXI,window.__ME].forEach(g=>{if(!g||g.__sh)return;const c=document.createElement('canvas');c.width=128;c.height=256;const x=c.getContext('2d');const im=x.createImageData(128,256);for(let j=0;j<256;j++)for(let i=0;i<128;i++){const u=Math.abs(i-63.5)/63.5,v=Math.abs(j-127.5)/127.5;const r=Math.pow(Math.pow(u,3.2)+Math.pow(v,3.2),1/3.2);const a=Math.min(1,Math.max(0,(1-r)/0.42));im.data[(j*128+i)*4+3]=255*a*a*(3-2*a);}x.putImageData(im,0,0);const t=new THREE.CanvasTexture(c);
const m=new THREE.Mesh(new THREE.PlaneGeometry(2.5,5.7),new THREE.MeshBasicMaterial({map:t,color:0x000000,transparent:true,opacity:0.62,depthWrite:false,fog:false,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4}));m.rotation.x=-Math.PI/2;m.position.y=0.045;m.renderOrder=3;g.add(m);g.__sh=m;});}
