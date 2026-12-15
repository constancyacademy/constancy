import os,sys,json,math
exec(open('/root/w/cr/ex.py').read())
DT=int(os.environ.get("DT","840"))
CX,CZ=-43.0,-2856.0
# joueur : loin (MEX,MEZ) puis près à partir de U >= TR (rugissement)
def ME(far,near,tr,pre):
  return ("{const Wm=window.__W(),Gm=Wm.G;const U=T-(%f);const q=(U>=%f)?[%f,%f]:[%f,%f];Gm.me.x=q[0];Gm.me.z=q[1];Gm.me.v=0;if(Wm.meMesh)Wm.meMesh.visible=false;}")%((pre+1)/60.0,tr,near[0],near[1],far[0],far[1])
REXV=("const W7=window.__W();const d=W7.REX.d;const R=d.g;if(Math.abs(R.position.z)<1){return {p:[-43,20,-2760],t:[-43,20,-2856],fov:60};}R.updateMatrixWorld(true);const ry=R.rotation.y;"
      "const bone=n=>{const b=d.mi.getObjectByName(n);b.updateWorldMatrix(true,false);return new THREE.Vector3().setFromMatrixPosition(b.matrixWorld);};"
      "const H=bone('Head'),Fo=bone('L_Foot'),Pv=bone('Pelvis');const rx=R.position.x,rz=R.position.z,gy=W7.GH(rx,rz);"
      "const fx=-Math.sin(d.a),fz=Math.cos(d.a),sx=fz,sz=-fx;"
      "if(Math.round(T*60)%20==0)console.log('LOG rx '+[T.toFixed(2),rx.toFixed(1),rz.toFixed(1),H.y.toFixed(1),Fo.y.toFixed(1),Pv.y.toFixed(1),(d.roarU||0).toFixed(1)].join(' '));")
# caméra relative au Rex : a = devant (m), b = côté (m), h = hauteur au-dessus du sol, visée : point entre tête et bassin (k), décalage vertical
def RC(a,b,h,k,dy,fov):
  return REXV+("const U2=T;const px=Pv.x+fx*(%s)+sx*(%s),pz=Pv.z+fz*(%s)+sz*(%s);const tx=Pv.x+(H.x-Pv.x)*(%s),ty=Pv.y+(H.y-Pv.y)*(%s)+(%s),tz=Pv.z+(H.z-Pv.z)*(%s);"
               "return {p:[px,gy+(%s),pz],t:[tx,ty,tz],fov:%s};")%(a,b,a,b,k,k,dy,k,h,fov)
def MK(name,body,n,pre,far,near,tr,every=1):
  js=NO+NOPLANE+HB+UNFPV+notraf+HYP+NOSNOW+SETME(far[0],far[1])+LTJ(os.environ.get("LTI","0"))
  s=shot(name,ME(far,near,tr,pre)+body,dayT=DT,n=n,toff=0,wait=2500,js=js); s["far"]=20000; s["fps"]=60; s["pre"]=pre; s["every"]=every
  return s
NOSNOW="{const X=window.__W().XM;if(X&&X.snow&&!X.snow.__h){X.snow.__h=1;Object.defineProperty(X.snow,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
# caméra relative à la position du Rex (R.position) : a devant, b côté, h hauteur, k visée tête/bassin
def RP(a,b,h,k,dy,fov):
  return REXV+("const px=rx+fx*(%s)+sx*(%s),pz=rz+fz*(%s)+sz*(%s);const tx=Pv.x+(H.x-Pv.x)*(%s),ty=Pv.y+(H.y-Pv.y)*(%s)+(%s),tz=Pv.z+(H.z-Pv.z)*(%s);"
               "return {p:[px,gy+(%s),pz],t:[tx,ty,tz],fov:%s};")%(a,b,a,b,k,k,dy,k,h,fov)
CAMS={
 "F1":RC("70","-30","4","0.85","0","58"),
 "F2":RC("50","-20","2","0.9","-2","66"),
 "S1":RC("10","-60","6","0.6","0","60"),
 "B1":RC("-50","15","10","0.6","0","60"),
 "U1":RC("25","-12","1.5","0.95","0","78"),
}
def LTJ(i): return "{const W6=window.__W();if(!window.__LT){window.__LT=new THREE.PointLight(0xffe6f2,0,260,1.0);W6.scene.add(window.__LT);}window.__LT.intensity=%s;}"%i
def LC(body,dy=8,fwd=0):
  return body.replace("return {p:[px,","window.__LT&&window.__LT.position.set(px,gy+%s,pz);return {p:[px,"%dy)
CAMS.update({
 "W1":LC(RP("12","-58","4","0.9","0","56")),
 "W2":LC(RP("18","-45-10*U2","2.5","0.95","0","62").replace("const px=","const U2=Math.max(0,T-1.0);const px=")),
 "W3":LC(RP("40","-95","14","0.7","0","58"),14),
 "W4":LC(RP("-20","-60","5","0.9","0","58")),
})
CAMS.update({
 "Y1":LC(RP("25","-75","3","0.75","0","60"),25),
 "Y2":LC(RP("55","-45","2","0.8","0","62"),25),
})
CAMS.update({"Q1":RP("35","-12","2","0.9","0","62"),"Q2":RP("35","-12","2","0.9","0","62"),"Q3":RP("60","25","12","0.6","0","62")})
if __name__=="__main__":
  sel=sys.argv[1].split(','); n=int(sys.argv[3]); every=int(os.environ.get("EVERY","1")); pre=int(os.environ.get("PRE","60"))
  far=(CX,CZ+220); near=json.loads(os.environ.get("NEAR","[%f,%f]"%(CX,CZ+40))); tr=float(os.environ.get("TR","99"))
  sh=[MK("x",CAMS["F1"],1,5,far,far,99)]
  trs=json.loads(os.environ.get("TRS","{}"))
  for k in sel:
    q=MK(k,CAMS[k],n,pre,far,near,trs.get(k,tr),every)
    if os.environ.get("WAITR"): q["wait"]=int(os.environ["WAITR"])
    sh.append(q)
  print(run(sh,sys.argv[2],w=int(os.environ.get("WW","540")),h=int(os.environ.get("HH","960")),name=os.path.basename(sys.argv[2])))
