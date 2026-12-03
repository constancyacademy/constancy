import json
FL=json.load(open('/root/w/vg/flows1.json'))
# coulées : [chemin, fraction de la tête à T=0 (>=1 = entière jusqu'à la mer), vitesse en points/s]
FLOWS=[[FL["10"],0.50,11],[FL["30"],1.2,0],[FL["50"],0.42,12],[FL["70"],0.62,10],[FL["-15"],1.2,0]]
VFXP=json.dumps({"fl":FLOWS})
VFX=r"""{const W6=window.__W();const v=W6.SAVANE.volc;
if(v&&!window.__VCLIP){let I=null;W6.scene.traverse(o=>{if(o.isInstancedMesh&&o.count==1&&o.geometry&&o.geometry.attributes.position.count==8958)I=o;});if(I){window.__VCLIP=1;const m=I.material.clone();m.clippingPlanes=[new THREE.Plane(new THREE.Vector3(0,-1,0),146)];I.material=m;W6.renderer.localClippingEnabled=true;}}
try{const VG=W6.VOL&&W6.VOL.grp;if(VG&&!VG.__h){VG.__h=1;Object.defineProperty(VG,'visible',{configurable:true,get:()=>false,set:()=>{}});}}catch(e){}
try{if(v&&v.sp&&!v.sp.__h){v.sp.__h=1;Object.defineProperty(v.sp,'visible',{configurable:true,get:()=>false,set:()=>{}});}}catch(e){}
if(!window.__VFX4&&v){const g=new THREE.Group();window.__VFXD=JSON.parse(window.__VFXS);const D=window.__VFXD;
let s=77;const R=()=>{s=(s*16807)%2147483647;return s/2147483647;};
const mkT=(f)=>{const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');f(x);return new THREE.CanvasTexture(c);};
const tG=mkT(x=>{const r=x.createRadialGradient(64,64,1,64,64,62);r.addColorStop(0,'rgba(255,255,235,1)');r.addColorStop(0.18,'rgba(255,230,140,1)');r.addColorStop(0.45,'rgba(255,130,30,.55)');r.addColorStop(1,'rgba(255,60,0,0)');x.fillStyle=r;x.fillRect(0,0,128,128);});
const tH=mkT(x=>{const r=x.createRadialGradient(64,64,1,64,64,62);r.addColorStop(0,'rgba(255,255,255,.9)');r.addColorStop(0.5,'rgba(255,255,255,.35)');r.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=r;x.fillRect(0,0,128,128);});
const tS=mkT(x=>{for(let k=0;k<14;k++){const cx=30+R()*68,cy=30+R()*68,rr=16+R()*26;const r=x.createRadialGradient(cx-rr*0.25,cy+rr*0.3,1,cx,cy,rr);r.addColorStop(0,'rgba(255,255,255,.95)');r.addColorStop(0.55,'rgba(150,150,150,.8)');r.addColorStop(0.85,'rgba(90,90,90,.45)');r.addColorStop(1,'rgba(60,60,60,0)');x.fillStyle=r;x.fillRect(0,0,128,128);}});
const tF=mkT(x=>{const r=x.createRadialGradient(64,64,1,64,64,62);r.addColorStop(0,'rgba(255,245,190,1)');r.addColorStop(0.3,'rgba(255,175,60,.95)');r.addColorStop(0.65,'rgba(255,90,10,.4)');r.addColorStop(1,'rgba(255,40,0,0)');x.fillStyle=r;x.fillRect(0,0,128,128);});
const SP=(t,add,ro,col)=>{const q=new THREE.Sprite(new THREE.SpriteMaterial({map:t,transparent:true,depthWrite:false,fog:false,blending:add?THREE.AdditiveBlending:THREE.NormalBlending,color:col||0xffffff}));q.frustumCulled=false;q.renderOrder=ro;g.add(q);return q;};
const U={bomb:[],trail:[],fo:[],lake:[],fl:[],flh:[],smk:[],rg:[],st:[]};
for(let i=0;i<34;i++){U.bomb.push(SP(tG,true,7));const tr=[];for(let k=0;k<16;k++)tr.push(SP(tG,true,6));U.trail.push(tr);}
for(let i=0;i<140;i++)U.fo.push(SP(tG,true,6));
for(let i=0;i<14;i++)U.lake.push(SP(tH,true,5,0xff7a20));
D.fl.forEach(f=>{const a=[],b=[];f[0].forEach((p,k)=>{a.push(SP(tF,true,6));if(k%6==0)b.push(SP(tH,true,5,0xff5010));});U.fl.push(a);U.flh.push(b);});
for(let i=0;i<300;i++)U.smk.push(SP(tS,false,4));
for(let i=0;i<8;i++)U.rg.push(SP(tH,true,5,0xff3a0c));
for(let i=0;i<70;i++)U.st.push(SP(tS,false,4));
const L=new THREE.PointLight(0xff5a1a,2.6,520,1.0);g.add(L);U.L=L;
g.userData=U;W6.scene.add(g);window.__VFX4=g;}
window.__VFU=(TT)=>{const g=window.__VFX4;if(!g)return;const U=g.userData,D=window.__VFXD;const VX=v.x,VZ=v.z,Y0=134;
 const h=(i,k)=>{const x=Math.sin(i*127.1+k*311.7)*43758.5453;return x-Math.floor(x);};
 const PR=[[0,137],[40,137],[60,107],[80,79],[100,52],[120,35],[140,19],[160,9],[180,4],[200,0],[400,0]];
 const gy=(r)=>{for(let k=1;k<PR.length;k++)if(r<=PR[k][0]){const a=PR[k-1],b=PR[k];return a[1]+(b[1]-a[1])*(r-a[0])/(b[0]-a[0]);}return 0;};
 const G=26;
 U.bomb.forEach((q,i)=>{const P=5.5+h(i,1)*3.5,ph=h(i,2)*P;const n=Math.floor((TT+ph)/P),age=(TT+ph)-n*P;const az=h(i,n*7+3)*6.283,hs=10+h(i,n*7+4)*30,vy=48+h(i,n*7+5)*36,S=10+h(i,n*7+6)*9;
  const pos=(a)=>{const r=4+hs*a;return [VX+Math.cos(az)*r,Y0+vy*a-0.5*G*a*a,VZ+Math.sin(az)*r,r];};
  let tl=0;for(let a=0.2;a<12;a+=0.05){const p=pos(a);if(p[1]<gy(p[3])+1){tl=a;break;}}
  const tr=U.trail[i];
  if(age>tl+1.6){q.visible=false;tr.forEach(o=>o.visible=false);return;}
  if(age<=tl){const p=pos(age);q.visible=true;q.position.set(p[0],p[1],p[2]);q.scale.setScalar(S*(0.92+0.16*Math.sin(TT*31+i)));q.material.opacity=1;q.material.color.setRGB(1,0.92,0.7);
   tr.forEach((o,k)=>{const a=age-(k+1)*0.045;if(a<0){o.visible=false;return;}const p2=pos(a);const u=(k+1)/17;o.visible=true;o.position.set(p2[0],p2[1],p2[2]);o.scale.setScalar(S*(0.85-0.6*u));o.material.opacity=(1-u)*0.85;o.material.color.setRGB(1,0.62-0.4*u,0.22-0.2*u);});}
  else{const p=pos(tl),u=(age-tl)/1.6;q.visible=true;q.position.set(p[0],gy(p[3])+2+u*0.5,p[2]);q.scale.setScalar(S*(1.5+u*1.2));q.material.opacity=(1-u)*0.9;q.material.color.setRGB(1,0.55-0.3*u,0.15);tr.forEach((o,k)=>{if(k<5){o.visible=true;const r=p[3]+(k+1)*2.2*u;o.position.set(VX+Math.cos(az)*r,gy(r)+1.5,VZ+Math.sin(az)*r);o.scale.setScalar(S*0.7);o.material.opacity=(1-u)*0.6;o.material.color.setRGB(1,0.4,0.1);}else o.visible=false;});}});
 U.fo.forEach((q,i)=>{const life=0.9+h(i,11)*1.0,ph=h(i,12)*life;const n=Math.floor((TT+ph)/life),a=(TT+ph)-n*life;const az=h(i,n*5+13)*6.283,hs=2+h(i,n*5+14)*9,vy=26+h(i,n*5+15)*22,r=h(i,16)*7+hs*a;const y=Y0-2+vy*a-0.5*G*a*a;if(y<Y0-4){q.visible=false;return;}q.visible=true;q.position.set(VX+Math.cos(az)*r,y,VZ+Math.sin(az)*r);const u=a/life;q.scale.setScalar(5+h(i,17)*7);q.material.opacity=0.95*(1-u*u);q.material.color.setRGB(1,0.85-0.45*u,0.45-0.4*u);});
 U.lake.forEach((q,i)=>{const a=h(i,21)*6.283,r=h(i,22)*24;q.position.set(VX+Math.cos(a)*r,Y0-1,VZ+Math.sin(a)*r);q.scale.setScalar(30+h(i,23)*26);q.material.opacity=0.55+0.3*Math.sin(TT*(3+h(i,24)*4)+i);});
 D.fl.forEach((f,j)=>{const pts=f[0],N=pts.length;const head=Math.min(N-1,f[1]*N+f[2]*TT);
  U.fl[j].forEach((q,k)=>{if(k>head){q.visible=false;return;}const p=pts[k];q.visible=true;q.position.set(p[0],p[1]+0.6,p[2]);const dh=head-k;const fr=0.78+0.22*Math.sin(k*0.28-TT*7+j);const near=Math.max(0,1-dh/12);q.scale.setScalar((4.6+1.2*Math.sin(k*0.9+j))*(1+near*0.6));q.material.opacity=Math.min(1,0.7+0.3*fr);q.material.color.setRGB(1,(0.5+0.25*fr)+near*0.3,0.12+near*0.4);});
  U.flh[j].forEach((q,k)=>{const kk=k*6;if(kk>head){q.visible=false;return;}const p=pts[kk];q.visible=true;q.position.set(p[0],p[1]+2,p[2]);q.scale.setScalar(20);q.material.opacity=0.32+0.08*Math.sin(TT*5+k);});});
 // vapeur où la lave touche la mer (coulées entières)
 let si=0;D.fl.forEach((f,j)=>{if(f[1]<1)return;const p=f[0][f[0].length-1];for(let m=0;m<35&&si<U.st.length;m++,si++){const q=U.st[si];const life=3+h(si,31)*2,a=(TT+h(si,32)*life)%life,u=a/life;q.visible=true;q.position.set(p[0]+(h(si,33)-0.5)*14+a*2,1+a*(9+h(si,34)*6),p[2]+(h(si,35)-0.5)*14+a*1.5);q.scale.setScalar(8+a*7);q.material.rotation=h(si,36)*6+a*0.5;const hot=Math.max(0,1-a/1.6);q.material.color.setRGB(0.78+0.2*hot,0.62+0.05*hot,0.6-0.25*hot);q.material.opacity=Math.min(1,a/0.25)*(1-u)*0.75;}});for(;si<U.st.length;si++)U.st[si].visible=false;
 U.smk.forEach((q,i)=>{const life=13+h(i,41)*5,a=(TT+30+h(i,42)*life)%life,u=a/life;const az=h(i,43)*6.283,sp=4+a*(2.6+h(i,44)*2.2);const y=140+a*(24-0.55*a)+h(i,45)*6;
  q.visible=true;q.position.set(VX+Math.cos(az)*sp-3.6*a+Math.sin(a*0.8+i)*5,y,VZ+Math.sin(az)*sp-2.2*a+Math.cos(a*0.7+i)*5);q.scale.setScalar(24+a*(8+h(i,46)*5));q.material.rotation=h(i,47)*6.28+a*(h(i,48)-0.5)*0.7;
  const hot=Math.max(0,1-(y-140)/140);const gr=0.16+0.10*h(i,49)+0.06*Math.min(1,a/10);q.material.color.setRGB(gr+0.85*hot*hot,gr*0.92+0.16*hot*hot,gr*0.9+0.02*hot);q.material.opacity=Math.min(1,a/0.5)*(1-u*u)*0.97;});
 U.rg.forEach((q,i)=>{q.position.set(VX+(h(i,51)-0.5)*30-4*i,150+i*9,VZ+(h(i,52)-0.5)*30-2.5*i);q.scale.setScalar(70+i*12);q.material.opacity=(0.32-0.025*i)*(0.85+0.15*Math.sin(TT*9+i*2));});
 U.L.position.set(VX,175,VZ);U.L.intensity=2.6*(0.85+0.15*Math.sin(TT*11)*Math.sin(TT*4.3));};}"""
