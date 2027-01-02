# « Le même test, en série » épisode 4 (03.01 · 7h) : « Reste dans le cercle. » · Place des Milliardaires (La Palme), autour de la fontaine, à fond, vraie physique du jeu
exec(open('/root/rushes/outils/serie/ep42.py').read().split('\nif __name__')[0])
CX_,CZ_=-1500.0,330.0; RT=float(E_("RT","22"))   # rayon visé ; cercle d'or du jeu : 32 m
# départ arrêté sur le cercle (à droite de la fontaine), plein gaz, le volant suit le cercle tant que les pneus le permettent
CIRC=("window.__auto=(G)=>{const c=G.car;if(!window.__T0){c.v=0;return {fwd:0,side:0};}const T=(performance.now()-window.__T0)/1000;if(T<%s)return {fwd:0,side:0};"
 "const dx=c.x-(%g),dz=c.z-(%g),r=Math.hypot(dx,dz),a=Math.atan2(dx,dz);const la=Math.min(0.9,0.28+c.v*0.010),b=a+la;const X=%g+Math.sin(b)*%g,Z=%g+Math.cos(b)*%g;"
 "const q=Math.atan2(X-c.x,Z-c.z);let d=Math.atan2(Math.sin(q-c.h),Math.cos(q-c.h));return {fwd:1,side:Math.max(-1,Math.min(1,-d*3.2))};};")%(E_("TD","0"),CX_,CZ_,CX_,RT,CZ_,RT)
LOG46="if(window.__lT!==window.__T0){window.__lT=window.__T0;window.__LT=[];}if(window.__T0)window.__LT.push([+((performance.now()-window.__T0)/1000).toFixed(4),+c.x.toFixed(3),+c.z.toFixed(3),+c.v.toFixed(2),+c.h.toFixed(3),+Math.hypot(c.x-(%g),c.z-(%g)).toFixed(2),c.offRoad?1:0]);"%(CX_,CZ_)
NOW="{const W9=window.__W();if(!window.__PAS){window.__PAS=[];W9.scene.traverse(o=>{if(o.isInstancedMesh||o.isGroup||o.isMesh){const n=(o.name||'')+(o.userData&&o.userData.walkers?'w':'');}});}}"
TS="const T_=(performance.now()-(window.__T0||performance.now()))/1000;"
CAMR={"H":TS+T_(E_("HP","%g+Math.sin(%s+T_*.05)*44,%s-T_*.9,%g+Math.cos(%s+T_*.05)*44"%(CX_,E_("HA","-0.2"),E_("HH","96"),CZ_,E_("HA","-0.2"))),E_("HT","%g,0,%g"%(CX_,CZ_+4)),E_("HF","60")),
 "X":T_(E_("XP","%g,%s,%g"%(CX_+float(E_("XX","30")),E_("XY","3.6"),CZ_+float(E_("XZ","30")))),E_("XT","c.x,%s,c.z"%E_("XL","2.6")),E_("XF","60")),
 "O":T_(E_("OP","%g,30,%g"%(CX_,CZ_+52)),E_("OT","%g,0,%g"%(CX_,CZ_)),E_("OF","56")),
 # tourne avec la voiture, dehors, au-dessus de la ligne d'or : la marge qui reste se voit
 "R":"const a_=Math.atan2(c.x-(%g),c.z-(%g))-%s,RR_=%s;"%(CX_,CZ_,E_("RA","0.16"),E_("RR","35"))+T_("%g+Math.sin(a_)*RR_,%s,%g+Math.cos(a_)*RR_"%(CX_,E_("RH","4.4"),CZ_),E_("RTG","c.x*0.86+(%g)*0.14+vx*2,1.6,c.z*0.86+(%g)*0.14+vz*2"%(CX_,CZ_)),E_("RF","58")),
 "C":T_(E_("CP","c.x-vx*7-rx*2,cy+2.6,c.z-vz*7-rz*2"),E_("CT","c.x+vx*4,cy+1,c.z+vz*4"),E_("CF","58"))}
NET="{const K=window.__W().SKID;if(K)for(const q of [K.dirt,K.mesh,K.me,K.m]){if(q&&q.isInstancedMesh){const m=new THREE.Matrix4().makeTranslation(0,-99,0);for(let i=0;i<q.count;i++)q.setMatrixAt(i,m);q.instanceMatrix.needsUpdate=true;}}}"
# la dalle claire de l'île passe de 5 à 10 cm au-dessus du sol lu par la physique : elle cachait l'ombre et les traces (défaut du jeu signalé, baissée pour la prise seulement)
DAL="window.__W().scene.traverse(o=>{if(o.isMesh&&o.parent&&o.parent.name==='archipel'&&o.material.color&&o.material.color.getHexString()==='ece5d6')o.position.y=-0.22;});"
# aucun passant sur la place (refus du • Marketeur, V1 : un piéton traversé par la voiture à 180 000 $)
PIE0="window.__PI=null;"
PIE="{const W9=window.__W();if(!window.__PI){const S=new Set();W9.scene.traverse(o=>{if(!o.isSkinnedMesh)return;let q=o;while(q.parent&&q.parent!==W9.scene&&!(q.userData&&q.userData.manual!==undefined))q=q.parent;if(q===W9.meMesh||q===window.__DG2||q===W9.me)return;const p=new THREE.Vector3();q.getWorldPosition(p);if(Math.hypot(p.x-(%g),p.z-(%g))<85)S.add(q);});window.__PI=[...S];}window.__PI.forEach(q=>{q.scale.setScalar(0.0001);});}"%(CX_,CZ_)
# décor figé dès la première image filmée : le jeu cachait trois rangées de voitures garées en cours de plan (refus du • Marketeur, V2)
def FRZ(): return "{const W9=window.__W(),T=window.__T0?(performance.now()-window.__T0)/1000:0;if(window.__fT!==window.__T0){window.__fT=window.__T0;window.__FR=null;}if(!window.__FR&&T>=%.4f){window.__FR=[];W9.scene.traverse(o=>{if(o.visible&&(o.isMesh||o.isGroup||o.type==='Object3D')&&!o.isSkinnedMesh)window.__FR.push([o,o.isInstancedMesh?o.count:-1,(o.isInstancedMesh&&o.parent===W9.scene&&(()=>{const A=o.instanceMatrix.array;let n=0;for(let i=0;i<o.count;i++){const d=Math.hypot(A[16*i+12]+1500,A[16*i+14]-330);if(d<43)return false;if(d<130)n++;}return n>0;})())?o.instanceMatrix.array.slice():null,(o.isInstancedMesh&&o.instanceColor)?o.instanceColor.array.slice():null]);});}if(window.__FR)for(const q of window.__FR){if(!q[0].visible)q[0].visible=true;if(q[1]>0&&q[2]){q[0].count=q[1];q[0].frustumCulled=false;if(q[0].instanceMatrix.array.length===q[2].length){q[0].instanceMatrix.array.set(q[2]);q[0].instanceMatrix.needsUpdate=true;}if(q[3]&&q[0].instanceColor&&q[0].instanceColor.array.length===q[3].length){q[0].instanceColor.array.set(q[3]);q[0].instanceColor.needsUpdate=true;}}else if(q[1]>0&&q[0].count<q[1])q[0].count=q[1];}}"%((int(E_("FZ",E_("PRE","6")))+1)/60-.004)
def G46(k,cm_,n,ev,a0=0.0,v0=0.0):
  x,z=CX_+RT*math.sin(a0),CZ_+RT*math.cos(a0); h=a0+PI/2
  return DSHOT("6%s_%s"%(cm_,k),k,(x,z,h),v0,[[x+900*math.sin(h),z+900*math.cos(h)]],LOG46+FRZ()+PIE+("" if k=="gt" else "if(window.__DG2)window.__DG2.scale.setScalar(0.0001);")+PHC41+(ROL%k)+((MIR+PNE) if k=="hyper" else "")+(CGT if k=="gt" else "")+CAMR[cm_],n,vt=999,wait=int(E_("W9","9000")),every=ev,extra=(CGT+"window.__DG2.scale.setScalar(1);" if k=="gt" else "")+OFF+KO+(DOUX if k=="nacre" else "")+PIE0+NET+DAL+CIRC,pre=int(E_("PRE","6")),look=5)
if __name__=="__main__":
  O=sys.argv[1]; Wd,Hd=int(E_("W","1080")),int(E_("H","1920")); T9=lambda p:"zz_%s%d"%(p,time.time_ns())
  for a in sys.argv[2:]:
    q=a.split(':'); k,cm_,n,ev=q[0],q[1],int(q[2]),int(q[3]); a0=float(q[4]) if len(q)>4 else 0.0; v0=float(q[5]) if len(q)>5 else 0.0
    run([G46(k,cm_,n,ev,a0,v0)],O,w=Wd,h=Hd); L=run([],O,w=Wd,h=Hd,ev="(()=>window.__LT)()",name=T9("l")); json.dump(L,open(O+"/lg_%s_%s.json"%(k,cm_),"w"))
    f=[r for r in L if r[5]>=32]; print(k,cm_,len(L),"offroad",L[-1][6],"vmax",max(r[3] for r in L),"rmin",min(r[5] for r in L[5:]),"rmax",max(r[5] for r in L),"sort a",f and f[0][:4],"fin",L[-1],flush=True)
