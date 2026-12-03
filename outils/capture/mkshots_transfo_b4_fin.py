exec(open('/root/w/tf/lib.py').read())
X,Z=84,-11.35; R=0
PRE="{const W9=window.__W();if(W9.TF.on&&!W9.TF.boom&&Math.random()<0.55)W9.tfSpark(2,4.5,1.0);}"
# fumée claire qui monte (gris moyen à clair, jamais noire), étincelles qui retombent encore
def BOOMS(col="0xaeb0b8",omax=0.6,rise=2.6,nk=16,spread=1.6,keep=False):
  return ("{const W9=window.__W();const TF=W9.TF;if(TF.on&&TF.boom&&!window.__xb){window.__xb=1;"
   +("" if keep else "TF.sp.forEach(p=>{p.q.parent&&p.q.parent.remove(p.q);});TF.sp.length=0;")+
   "for(let k=0;k<%d;k++){if(!window.__SMT){const cv=document.createElement('canvas');cv.width=cv.height=128;const g=cv.getContext('2d');const gr=g.createRadialGradient(64,64,4,64,64,62);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(0.45,'rgba(255,255,255,0.55)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,128,128);window.__SMT=new THREE.CanvasTexture(cv);}const q=new THREE.Sprite(new THREE.SpriteMaterial({map:window.__SMT,transparent:true,depthWrite:false,fog:false}));q.material.color.setHex(%s);q.frustumCulled=false;q.position.copy(TF.c);q.material.opacity=0;TF.g.parent.add(q);window.__XS=window.__XS||[];window.__XS.push({q,d:k*0.11,ox:(Math.random()-0.5)*%f,oz:(Math.random()-0.5)*%f,w:Math.random()*6.28});}}"
   "if(TF.flash){TF.flash.visible=false;}"
   "if(window.__XS&&TF.c){const tt=TF.t;window.__XS.forEach(p=>{let u=(tt-2.5-p.d)%%1.8;if(tt-2.5-p.d<0){p.q.material.opacity=0;return;}p.q.position.set(TF.c.x+p.ox*(1+u*0.5)+0.3*Math.sin(u*2+p.w),TF.c.y+0.2+u*%f,TF.c.z+p.oz*(1+u*0.5));const s0=1.8+u*2.6;p.q.scale.set(s0,s0,1);p.q.material.opacity=%f*Math.min(1,u*3)*Math.max(0,1-u/1.8);});}}")%(nk,col,spread,spread,rise,omax)
SPK="{const W9=window.__W();const TF=W9.TF;if(TF.on&&TF.boom&&Math.random()<0.10)W9.tfSpark(3,3.5,0.9);}"
S={}
# C : boîtier noirci net, fumée claire qui monte devant les vitrines éclairées, caméra plus loin
S["C2"]=(BOOMS()+SPK+L(("%f+(4.5-0.35*T)"%X,2.6,"%f+10.5"%Z),(X,8.0,Z),46),3.4,90,60,"")
S["C3"]=(BOOMS()+SPK+L(("%f+(-4+0.35*T)"%X,3.2,"%f+11"%Z),(X,8.3,Z),44),3.4,90,60,"")
# D : travelling bas, fumée très légère et basse (rien près de la question)
S["C4"]=(BOOMS(col="0x9a9aa6",omax=0.55,rise=2.2,nk=28,spread=1.2)+SPK+L(("%f+(-4+0.35*T)"%X,3.2,"%f+11"%Z),(X,8.3,Z),44),3.4,90,60,"")
S["D2"]=(BOOMS(omax=0.0,nk=1)+L(("%f+(-26+12*T)"%X,"0.7+0.2*T","%f+5"%Z),(X,6.4,Z),56),5.2,96,60,"")
names=sys.argv[2].split(',')
shots=[]
for k in names:
  b,t0,n,fps,_=S[k]; sh=MKT(k,b,X,Z,R,t0,rain=float(os.environ.get("RAIN","1.0"))); sh["js"]+=";window.__xb=0;(window.__XS||[]).forEach(p=>{p.q.parent&&p.q.parent.remove(p.q);});window.__XS=[];"; sh["fps"]=fps; sh["n"]=int(os.environ.get("NN",n)); shots.append(sh)
print(run(shots,sys.argv[1],w=1080,h=1920,wait=False,name=os.environ.get("JN")))
