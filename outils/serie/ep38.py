# TikTok 29.12 18h : « Le même saut. Avec des taxis dessous. » · Stunt Park, vraie physique, une rangée de taxis garés sous le saut
exec(open('/root/rushes/outils/serie/ep34.py').read().split('\nif __name__')[0])
NT={"citadine":7,"coupe":11,"gt":18,"hyper":27,"nacre":42}; Z0T,PT=-926.6,2.25
TAX=lambda n,x:("{const W=window.__W();if(!window.__TXR){const g=new THREE.Group(),A=[];for(let i=0;i<44;i++){const m=W.makeCar({id:'trafic',color:0xffffff},{model:'car_taxi3',keepPaint:true});m.rotation.y=(i%%2?1:-1)*Math.PI/2;g.add(m);A.push(m);}W.scene.add(g);g.traverse(o=>{o.frustumCulled=false;});g.__A=A;window.__TXR=g;}"
 "const g=window.__TXR;g.__hid=1;delete g.visible;g.visible=true;if(!g.parent)W.scene.add(g);g.__A.forEach((m,i)=>{const z=%f+%f*i;m.__hid=1;delete m.visible;m.visible=i<%d;m.position.set(%f,W.GH(%f,z),z);});}")%(Z0T,PT,n,x,x)
CAM9["R"]="const g0=Math.min(window.__W().GH(c.x,c.z),3),hh=cy-g0;"+T_("c.x+6.6,g0+3.6+0.62*hh,c.z-9.5","c.x-0.6,g0+1.2+0.86*hh,c.z+2","60")
CAM9["V"]="const zz=-914+0.86*(c.z+929),yy=window.__W().GH(-452,zz)+4.4;"+T_("-453,yy,zz","c.x,Math.max(cy,yy-4.4)*0.8+0.9,c.z-1",E_("FV","52"))
CAM9["A"]="const ze=__ZE__;"+T_("c.x+6.2,3.4,ze","c.x+0.4,0.8+0.62*cy,Math.min(c.z,ze-6)","58")
LIV=[l for l in open('/root/rushes/outils/serie/ep35.py') if l.startswith('LIV=')][0].split('"')[1]
# le jeu cache le conducteur dans la berline alors que ses vitres sont claires : le même homme y est assis, enfant de la voiture
CGT="{const W=window.__W(),q=window.__CARS.gt;if(!window.__DG2){if(window.__DGT&&window.__DGT.parent)window.__DGT.parent.remove(window.__DGT);const h=W.makeHuman(%s);W.scene.add(h);h.userData.manual=true;h.traverse(o=>{o.frustumCulled=false;});window.__DG2=h;h.__th=[];h.traverse(o=>{if(o.isBone&&/^thigh/.test(o.name))h.__th.push(o);});}const h=window.__DG2;if(!h.parent)W.scene.add(h);W.setClip(h,'Driving_Loop',1);h.__hid=1;delete h.visible;h.visible=true;if(!W.scene.__ob){W.scene.__ob=W.scene.onBeforeRender||(()=>{});W.scene.onBeforeRender=function(){W.scene.__ob.apply(this,arguments);const h=window.__DG2,q=window.__CARS.gt;if(h&&h.visible&&q.parent){q.updateMatrixWorld(true);h.position.set(%s,%s,%s);q.localToWorld(h.position);h.quaternion.copy(q.quaternion);h.__th.forEach(b=>b.scale.setScalar(0.01));h.traverse(o=>{const a=o.material&&o.material.userData&&o.material.userData.u;if(a&&a.cCut)a.cCut.value.w=1;});W.meMesh.visible=false;h.updateMatrixWorld(true);}};}}"%(LIV,E_("DGX","0.4"),E_("DGY","-0.27"),E_("DGZ","0.15"))
def G38(k,cm_,n,ev,back):
  x={"nacre":-467.8}.get(k,-470); v=CARS9[k]*.6
  return DSHOT("9%s_%s"%(cm_,k),k,(x,ZL-16-back,0),v,[[x,400]],LOG+(CGT if k=="gt" else "")+CAM9[cm_].replace("__ZE__",str(Z0T+PT*(NT[k]-1)+8+v*.5)),n,vt=999,wait=int(E_("W9","9000")),every=ev,extra=(CGT if k=="gt" else "")+OFF+KO+TAX(NT[k],x)+(DOUX if k=="nacre" else ""),pre=6,look=5)
if __name__=="__main__":
  O=sys.argv[1]; Wd,Hd=int(E_("W","1080")),int(E_("H","1920")); import time; T9=lambda p:"zz_%s%d"%(p,time.time_ns())
  for a in sys.argv[2:]:
    k,cm_,n,ev,b=a.split(':'); run([G38(k,cm_,int(n),int(ev),float(b))],O,w=Wd,h=Hd)
    L=run([],O,w=Wd,h=Hd,ev="(()=>window.__LG)()",name=T9("l")); json.dump(L,open(O+"/lg_%s_%s.json"%(k,cm_),"w"))
    g=[q for q in L if q[0]>0 and q[1]>-929.6 and q[2]>q[4]+.04]; print(k,len(L),g and (g[0],g[-1],round(g[-1][1]-g[0][1],1)),"passe",[round(min(abs(q[1]-(Z0T+PT*(NT[k]-1)+s)) for q in L),2) for s in (-1,1)],"haut au dernier taxi",[q[2]-q[4] for q in L if q[1]>=Z0T+PT*(NT[k]-1)+3][:1],flush=True)
