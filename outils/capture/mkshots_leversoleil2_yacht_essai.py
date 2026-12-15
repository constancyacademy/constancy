import os,sys,json,math
exec(open('/root/w/nj/dawn.py').read().split('\nif __name__')[0])
V=float(os.environ.get("V","14")); KIND=os.environ.get("KIND","yacht_lux")
YSET=("{const W7=window.__W();const g=W7.G;g.mode='play';if(!g.onFoot){try{W7.toggleCar();}catch(e){} g.onFoot=true;g.ride={kind:'none'};}"
 "g.me.x=-1500;g.me.z=600;if(W7.meMesh)W7.meMesh.visible=false;window.__auto=(G)=>({fwd:0,side:0});"
 "if(!window.__YM){let m=null;try{m=W7.makeRide(%s);}catch(e){console.log('LOG yerr '+e.message);}if(m){W7.scene.add(m);window.__YM=m;}}"
 "const m=window.__YM;if(m){m.visible=true;const B=new THREE.Box3().setFromObject(m);console.log('LOG ybox '+B.min.toArray().map(v=>v.toFixed(1))+' / '+B.max.toArray().map(v=>v.toFixed(1)));}}")%repr(KIND)
def KY(pre):
  return ("const W=window.__W(),mm=window.__YM;const U=T-(%f);const hh=%f;const fx=Math.sin(hh),fz=Math.cos(hh),sx=Math.cos(hh),sz=-Math.sin(hh);"
          "const X=%f+fx*%f*U,Z=%f+fz*%f*U;mm.position.set(X,%s,Z);mm.rotation.set(0,hh,0);"
          "if(mm.userData.wake){mm.userData.wake.visible=true;mm.userData.wake.scale.set(1,1,1.4);}const cx=X,cz=Z;")%((pre+1)/60.0,H0,X0,V,Z0,V,os.environ.get("YY","0"))
def RJ(fwd,side,up,tf,tside,tup,fov):
  return "return {p:[cx+fx*(%s)+sx*(%s),%s,cz+fz*(%s)+sz*(%s)],t:[cx+fx*(%s)+sx*(%s),%s,cz+fz*(%s)+sz*(%s)],fov:%s};"%(fwd,side,up,fwd,side,tf,tside,tup,tf,tside,fov)
KC={
 "YA":RJ("-45+1.5*U","-10","9","40","0","4","56"),
 "YB":RJ("-10+2*U","28","3","30","-4","5","58"),
 "YC":RJ("-70-5*U","-20","18+5*U","90","0","-3","60"),
 "YL":RJ("10","-22","2.5","-5","0","5","60"),
}
def JY(name,body,n,pre,dw):
  js=NO+NOPLANE+HB+UNFPV+notraf+HYP+NOSTAR+NOSNOW+BEAM+YSET
  s=shot(name,DAWN(dw[0],dw[1],dw[2],pre)+body,dayT=1,n=n,toff=0,wait=2500,js=js); s["far"]=20000; s["fps"]=60; s["pre"]=pre
  return s
if __name__=="__main__":
  sel=sys.argv[1].split(','); n=int(sys.argv[3]); every=int(os.environ.get("EVERY","1")); pre=int(os.environ.get("PRE","40"))
  dws=json.loads(os.environ.get("DWS","{}"))
  sh=[]
  for k in sel:
    s=JY(k,KY(pre)+KC[k],n,pre,dws.get(k,[2.6,1.0,3.5])); s["every"]=every; sh.append(s)
  print(run(sh,sys.argv[2],w=int(os.environ.get("WW","540")),h=int(os.environ.get("HH","960")),name=os.path.basename(sys.argv[2])))
