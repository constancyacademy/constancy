import os,sys,json,math
exec(open('/root/w/nj/dawn.py').read().split('\nif __name__')[0])
KIND=os.environ.get("KIND","bateau")
_JSET2=JSET2
def JSET2(side=0.0): return _JSET2(side).replace("'jetski'",repr(KIND)).replace("kind:'jetski'","kind:"+repr(KIND))
NOFX="{const W=window.__W();try{const F=W.FX;const o=F&&(F.pts||F.points||F.mesh);if(o&&!o.__h){o.__h=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}}catch(e){}}"

V=float(os.environ.get("V","24"))
def KIN(pre):
  # jet-ski posé à chaque image sur une droite (x0,z0,h), vitesse V, U = temps du plan
  return ("const W=window.__W(),g=W.G,mm=window.__JM[0];const U=T-(%f);const hh=%f;const fx=Math.sin(hh),fz=Math.cos(hh),sx=Math.cos(hh),sz=-Math.sin(hh);"
          "const X=%f+fx*%f*U,Z=%f+fz*%f*U;const ddx=X-mm.position.x,ddz=Z-mm.position.z;mm.position.x+=ddx;mm.position.z+=ddz;"
          "if(W.meMesh){W.meMesh.position.x+=ddx;W.meMesh.position.z+=ddz;}g.car.x=X;g.car.z=Z;g.car.h=hh;g.car.v=(window.__SPV||%f);mm.rotation.y=hh;"
          "const cx=X,cz=Z,ch=hh;")%((pre+1)/60.0,H0,X0,V,Z0,V,V)
def RJ(fwd,side,up,tf,tside,tup,fov):
  return "return {p:[cx+fx*(%s)+sx*(%s),%s,cz+fz*(%s)+sz*(%s)],t:[cx+fx*(%s)+sx*(%s),%s,cz+fz*(%s)+sz*(%s)],fov:%s};"%(fwd,side,up,fwd,side,tf,tside,tup,tf,tside,fov)
# caméra fixe : point P0 = départ + fx*a + sx*b
def RF(a,b,up,ta,tb,tup,fov):
  return ("const PX=%f+fx*(%s)+sx*(%s),PZ=%f+fz*(%s)+sz*(%s);const TX=%f+fx*(%s)+sx*(%s),TZ=%f+fz*(%s)+sz*(%s);return {p:[PX,%s,PZ],t:[TX,%s,TZ],fov:%s};")%(X0,a,b,Z0,a,b,X0,ta,tb,Z0,ta,tb,up,tup,fov)
KC={
 "A":RJ("-6.5+0.5*U","-1.7","1.25","30","0","3.2","60"),
 "A2":RJ("-5.5","-2.2","0.9","30","1","3.6","62"),
 "A3":RJ("-7.5+0.6*U","-1.0","2.1","30","0.6","2.6","58"),
 "A4":RJ("-7.0+0.6*U","-0.6","1.7","30","0.9","3.0","56"),
 "D2":RJ("-16-4*U","-5","6+4.5*U","60","0","-4","62"),
 "BA":RJ("-14+0.8*U","-2.2","3.0","40","0","3.2","58"),
 "BS":RJ("-6+1.2*U","7","1.6","22","-1","2.6","60"),
 "BD":RJ("-24-4*U","-6","8+4*U","70","0","-1","62"),
 "S":RF("V*1.6+6","9","1.0","V*1.6-40","-8","2.2","54"),
 "D":RJ("-16-4*U","-5","6+4.5*U","60","0","2","62"),
}
for k in KC: KC[k]=KC[k].replace("V*",str(V)+"*")
if __name__=="__main__":
  sel=sys.argv[1].split(','); n=int(sys.argv[3]); every=int(os.environ.get("EVERY","1")); pre=int(os.environ.get("PRE","60"))
  dws=json.loads(os.environ.get("DWS","{}"))
  sh=[JD("x",CAMS["F"],1,10,[2.6,2.6,1])]
  for k in sel:
    sh.append(JD("x",CAMS["F"],1,10,[2.6,2.6,1]))
    dw=dws.get(k,[2.6,1.0,3.5])
    hw="if(mm.userData.wake){mm.userData.wake.visible=false;}" if k in os.environ.get("HIDEWAKE","").split(",") else ""
    s=JD(k,KIN(pre)+hw+KC[k],n,pre,dw); s["every"]=every; s["js"]=s["js"].replace("({fwd:1,","({fwd:0,")+(NOFX if os.environ.get("NOFX") else "")+("window.__SPV=%s;"%os.environ.get("SPV_"+k,"0")); sh.append(s)
  print(run(sh,sys.argv[2],w=int(os.environ.get("WW","540")),h=int(os.environ.get("HH","960")),name=os.path.basename(sys.argv[2])))
