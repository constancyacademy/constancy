# « Le même test, en série » épisode 1 (31.12) : « Le même demi-tour. À fond. » · aéroport sous la neige, vraie physique et vraie glisse du jeu
exec(open('/root/rushes/outils/serie/ep38.py').read().split('\nif __name__')[0])
X1,Z1=float(E_("X1","-60")),float(E_("Z1","1545")); SD=float(E_("SD","1")) # départ, sens du virage (1 = vers la gauche)
AV={"citadine":0.10}
# départ à la vitesse max vers +x, volant à fond dès 0,12 s, volant droit quand la voiture est revenue
TURN=("window.__auto=(G)=>{const c=G.car;if(!window.__T0){c.v=0;return {fwd:0,side:0};}const T=(performance.now()-window.__T0)/1000;if(T<%s)return {fwd:1,side:0};"
 "if(window.__sT!==window.__T0){window.__sT=window.__T0;window.__dn=0;}let r=c.vh-Math.PI/2;r=Math.atan2(Math.sin(r),Math.cos(r));if(!window.__dn&&Math.abs(r)>3.02)window.__dn=1;"
 "if(!window.__dn)return {fwd:1,side:%s};let e=Math.atan2(Math.sin(c.h+Math.PI/2),Math.cos(c.h+Math.PI/2));return {fwd:1,side:Math.max(-1,Math.min(1,e*2.2))};};")%(E_("TS","0.12"),"%g"%-SD)
LOGT="if(window.__lT!==window.__T0){window.__lT=window.__T0;window.__LT=[];}if(window.__T0)window.__LT.push([+((performance.now()-window.__T0)/1000).toFixed(3),+c.x.toFixed(2),+c.z.toFixed(2),+c.v.toFixed(2),+c.h.toFixed(3),+(c.vh||0).toFixed(3)]);"
CAMT={"S":T_(E_("P","%g-6,2.6,%g+%g"%(X1,Z1,-SD*5)),E_("T","c.x,1.0,c.z"),E_("F","40")),
 "C":T_(E_("P","c.x-vx*6.6-rx*3.2,1.7,c.z-vz*6.6-rz*3.2"),E_("T","c.x+vx*1.5,2.5,c.z+vz*1.5"),E_("F","56")),
 "F":T_(E_("P","c.x+vx*6.8+rx*2.8,1.15,c.z+vz*6.8+rz*2.8"),E_("T","c.x-vx*0.5,2.3,c.z-vz*0.5"),E_("F","56"))}
PHC41="{const P={citadine:[0.89,1.84,0.75,0],coupe:[0.90,1.86,0.8,0.60],gt:[0.76,2.36,0.8,0.70]};for(const k in P){const m=window.__CARS[k];if(m&&!m.__phc2){m.__phc2=1;m.traverse(q=>{if(q.isSprite&&q.position.z>1){q.position.y=P[k][0];q.position.z=P[k][1];if(P[k][3])q.position.x=Math.sign(q.position.x)*P[k][3];q.scale.set(P[k][2],P[k][2]*0.8,1);q.material.color.setHex(0xffe2b8);}});}}}"
# [V2, refus du • Marketeur] : roulis presque nul (ombre à plat, roues posées), traînée, faisceaux et halo de la supercar masqués, habitacle de la 180 000 $ fermé par une vitre sombre
ROL="{const m=window.__CARS['%s'];if(m){m.rotation.z*=0.1;m.rotation.x*=0.3;m.updateMatrixWorld(true);const U=m.userData.nacre;m.traverse(q=>{const u=q.userData&&q.userData.nacre;if(u){if(u.trail)u.trail.mesh.material.visible=false;if(u.bm)u.bm.forEach(b=>{b.visible=false;});if(u.halo)u.halo.visible=false;if(u.pool)u.pool.visible=false;}});}}"
VIT="{const m=window.__CARS.hyper;if(m&&m.__vit!=='%s'){m.__vit='%s';if(window.__VIT)window.__VIT.parent.remove(window.__VIT);const W=window.__W(),T3=window.THREE||W.THREE;let src=null;m.traverse(q=>{if(!src&&q.isMesh)src=q;});const g=new T3.BoxGeometry(1.26,%s,1.5),M=new T3.Mesh(g,new T3.MeshBasicMaterial({color:%s}));M.position.set(0,%s,%s);M.rotation.x=%s;m.add(M);window.__VIT=M;}}"%((lambda a:("_".join(a),)*2+(a[0],a[4],a[1],a[2],a[3]))([E_("VH","0.5"),E_("VY","0.88"),E_("VZ","-0.5"),E_("VR","0"),E_("VC","0x241450")]))
# pneus de la 180 000 $ troués à l'intérieur dans le modèle : un cylindre noir les bouche (tournage seulement)
PNE="{const m=window.__CARS.hyper;if(m&&!m.__pne){m.__pne=1;const L=[];m.traverse(o=>{if(/^wheel/.test(o.name||''))L.push(o);});L.forEach(o=>{const b=new THREE.Box3();o.traverse(q=>{if(q.isMesh){q.geometry.computeBoundingBox();q.updateMatrix();let g=q.geometry.boundingBox.clone(),p=q;while(p!==o){p.updateMatrix();g.applyMatrix4(p.matrix);p=p.parent;}b.union(g);}});const c=b.getCenter(new THREE.Vector3()),s=b.getSize(new THREE.Vector3());window.__PNS=[s.x,s.y,s.z,c.x,c.y,c.z];const r=Math.min(s.y,s.z)/2*0.93,k=new THREE.Mesh(new THREE.CylinderGeometry(r,r,s.x*0.72,40),new THREE.MeshBasicMaterial({color:0x07060c}));k.rotation.z=Math.PI/2;k.position.copy(c);o.add(k);});}}"
CAMT["Z"]=T_(E_("P","%g+5.2-0.12*T,1.1,%g-3.6"%(X1,Z1)),E_("T","%g-0.6,2.5,%g+0.3"%(X1,Z1)),E_("F","54"))
def G41(k,cm_,n,ev,back):
  v=0 if cm_=="Z" else CARS9[k]; TURN_="window.__auto=(G)=>({fwd:0,side:0,brake:true});" if cm_=="Z" else TURN
  return DSHOT("8%s_%s"%(cm_,k),k,(X1-back,Z1,PI/2),v,[[9000,Z1]],LOGT+PHC41+(ROL%k if cm_!="Z" else "")+(VIT+PNE+"window.__CARS.hyper.traverse(o=>{if(/^wheel/.test(o.name||''))o.rotation.x=%s;});"%E_("WX","0") if k=="hyper" else "")+(CGT if k=="gt" else "")+CAMT[cm_],n,vt=999,wait=int(E_("W9","9000")),every=ev,extra=(CGT if k=="gt" else "")+OFF+KO+(DOUX if k=="nacre" and E_("DX","1")=="1" else "")+TURN_,pre=6,look=5)
if __name__=="__main__":
  import time
  O=sys.argv[1]; Wd,Hd=int(E_("W","1080")),int(E_("H","1920")); T9=lambda p:"zz_%s%d"%(p,time.time_ns())
  for a in sys.argv[2:]:
    k,cm_,n,ev,b=a.split(':'); run([G41(k,cm_,int(n),int(ev),float(b))],O,w=Wd,h=Hd)
    L=run([],O,w=Wd,h=Hd,ev="(()=>window.__LT)()",name=T9("l")); json.dump(L,open(O+"/lg_%s_%s.json"%(k,cm_),"w"))
    print(k,len(L),L[0],L[-1],'largeur',round(max(abs(q[2]-Z1) for q in L),1),flush=True)
