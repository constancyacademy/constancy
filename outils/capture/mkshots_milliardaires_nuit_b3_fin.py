import sys,os,json,time,math
exec(open('/root/cap/lib212.py').read())
DT=int(os.environ.get("DT","960"))
CX,CZ=-1500.0,330.0
CARID=os.environ.get("CARID","or")
CAR="{const W9=window.__W();if(!window.__LX){const g=W9.makeCar(W9.CARS.find(c=>c.id=='%s'));if(g.userData.nacre)g.userData.nacre.em=[];W9.scene.add(g);window.__LX=g;}try{delete window.__LX.visible;}catch(e){}window.__LX.__hid=1;window.__LX.visible=true;window.__lt=null;}"%CARID
HYP="{const W9=window.__W();try{const H=W9.HYPE;if(H){H.on=false;H.done=true;if(H.im&&!H.im.__h){H.im.__h=1;Object.defineProperty(H.im,'visible',{configurable:true,get:()=>false,set:()=>{}});}}}catch(e){}}"
HC=("{const W9=window.__W();W9.scene.traverse(o=>{if(o.userData&&o.userData.isCar&&o!==window.__LX&&!o.__hid){o.__hid=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}")
RINGA=("const W7=window.__W();const g=window.__LX;const a=%f+(%f)*T;const x=%f+Math.cos(a)*%f,z=%f+Math.sin(a)*%f;const y=W7.GH(x,z);g.position.set(x,y,z);g.rotation.order='YXZ';"
 "const dx=-Math.sin(a)*Math.sign(%f),dz=Math.cos(a)*Math.sign(%f);g.rotation.y=Math.atan2(dx,dz);"
 "if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,%f,0,T-window.__lt);}window.__lt=T;const cx=x,cy=y,cz=z;")
def ringa(R,a0,w): return RINGA%(a0,w,CX,R,CZ,R,w,w,abs(w*R))
PARK="const W7=window.__W();const g=window.__LX;g.position.set(0,-50,0);"
def L(p,t,fov=60): return "return {p:[%s,%s,%s],t:[%s,%s,%s],fov:%s};"%(tuple(p)+tuple(t)+(fov,))
def MKM(name,body,n=1,o=0,wait=3000):
  s=shot(name,body,dayT=DT,n=n,toff=o,wait=wait,js=NO+NOPLANE+notraf+CAR+HC+HYP); s["far"]=20000; return s
def P(a,r,h): return ("%f+Math.cos(%s)*%s"%(CX,a,r),"W7.GH(%f+Math.cos(%s)*%s,%f+Math.sin(%s)*%s)+%s"%(CX,a,r,CZ,a,r,h),"%f+Math.sin(%s)*%s"%(CZ,a,r))
S={}
for nm,ac in (("N1",0.1),("N2",1.65),("N3",3.3)):
  S[nm]=ringa(88,ac+0.32,-0.2)+L(P("%f"%ac,"84.8","0.5"),("cx","cy+0.7","cz"),46)
S["C1"]=PARK+L(P("0.4+0.08*T","17","1.4"),P("0","0.01","9.5"),58)
S["C2"]=ringa(88,2.2,-0.2)+L(P("2.0-0.06*T","20","1.0"),P("2.0","0.01","8"),62)
S["R1"]=PARK+L(P("1.0+0.06*T","64","1.3"),P("1.0+0.06*T+0.35","64","1.0"),56)
S["E1"]=ringa(88,0.25,-0.2)+L((CX+128,"W7.GH(%f,%f)+3.2"%(CX+128,CZ),CZ+2),(CX+100,"W7.GH(%f,%f)+6"%(CX+100,CZ),CZ),50)

# voiture qui arrive vers le portail (sens -x), freine et s'arrête à CX+104
ARR=("const W7=window.__W();const g=window.__LX;const u=Math.min(1,T/2.6);const x=%f+104+26*(1-u)*(1-u);const z=%f;const y=W7.GH(x,z);g.position.set(x,y,z);g.rotation.order='YXZ';g.rotation.y=-Math.PI/2;"
 "if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,Math.max(0,52/2.6*(1-u)),0,T-window.__lt);}window.__lt=T;const cx=x,cy=y,cz=z;")%(CX,CZ)
S["A1"]=ARR+L(("cx+7.5","cy+1.4","cz+0.6"),("cx-30","cy+4","cz"),55)
S["A2"]=ARR+L(("cx+6","cy+0.9","cz+2.4"),("cx-30","cy+5","cz-1"),52)
S["A3"]=ARR+L(("cx-1.2","cy+0.45","cz+2.6"),("cx-1.3","cy+0.4","cz"),50)
S["A4"]=ARR+L(("cx+1.6","cy+0.5","cz+2.5"),("cx-1.0","cy+0.35","cz+0.6"),48)
S["T1"]=PARK+L(("%f+Math.cos(0.3*T)*2"%CX,"W7.GH(%f,%f)+150"%(CX,CZ),"%f+Math.sin(0.3*T)*2"%CZ),("%f"%CX,"W7.GH(%f,%f)"%(CX,CZ),"%f"%CZ),60)
S["R2"]=PARK+L(P("1.0+0.05*T","64","3.0"),P("1.0+0.05*T+0.5","62","0.5"),56)
S["C3"]=PARK+L(P("0.6+0.07*T","22","2.2"),P("0","0.01","9.5"),54)
S["A5"]=ARR+L(("%f+109-0.8*T"%CX,"W7.GH(%f,%f)+1.2"%(CX+108,CZ+6),"%f+6.4"%CZ),("cx-1.5","cy+0.9","cz"),52)
S["A6"]=ARR+L(("%f+113-0.6*T"%CX,"W7.GH(%f,%f)+1.5"%(CX+112,CZ+5.5),"%f+5.8"%CZ),("%f+101"%CX,"W7.GH(%f,%f)+1.4"%(CX+101,CZ),"%f"%CZ),50)
S["B1"]=ARR+L(("%f+101"%CX,"W7.GH(%f,%f)+0.55"%(CX+101,CZ-3.4),"%f-3.4"%CZ),("cx","cy+0.55","cz"),50)
S["B2"]=ARR+L(("%f+110.5-0.5*T"%CX,"W7.GH(%f,%f)+1.3"%(CX+110,CZ+5.5),"%f+5.6"%CZ),("%f+103.6"%CX,"W7.GH(%f,%f)+0.8"%(CX+103.6,CZ),"%f"%CZ),60)
S["B4"]=PARK+L(P("0.5+0.10*T","26+22*T","1.5+26*T"),P("0","0.01","4+2*T"),62)
F2={"B1":115,"B2":80,"B4":100}; O2={"B1":0.75,"B2":2.75,"B4":0}
S["B1b"]=ARR+L(("%f+101"%CX,"W7.GH(%f,%f)+0.7"%(CX+101,CZ-3.4),"%f-3.4"%CZ),("cx","cy+1.35","cz"),50)
S["B5"]=ARR+"const oa=0.55+0.45*(T-2.7);"+L(("%f+104+Math.sin(oa)*7"%CX,"W7.GH(%f,%f)+1.25"%(CX+104,CZ),"%f+Math.cos(oa)*7"%CZ),("%f+103.5"%CX,"W7.GH(%f,%f)+1.0"%(CX+103.5,CZ),"%f"%CZ),56)
S["C4"]=PARK+L(P("0.6+0.16*T","21-2.5*T","1.8"),P("0","0.01","7.0"),58)
F2.update({"B1b":115,"B5":80,"C4":100}); O2.update({"B1b":0.75,"B5":2.7,"C4":0})
HIDEC="window.__LX.position.y-=60;"
S["B1p"]=S["B1b"].replace("const cx=x,cy=y,cz=z;","const cx=x,cy=y,cz=z;"+HIDEC)
S["B5p"]=S["B5"].replace("const cx=x,cy=y,cz=z;","const cx=x,cy=y,cz=z;"+HIDEC)
F2.update({"B1p":115,"B5p":80}); O2.update({"B1p":0.75,"B5p":2.7})
F={"A6":78,"A5":78,"A1":100,"A3":80,"A2":78,"C3":80,"T1":110}; O={"A2":1.5,"A6":1.5,"A5":1.5}
names=sys.argv[2].split(',')
shots=[]
for k in names:
  sh=MKM(k,S[k],o=O2.get(k,O.get(k,0))); sh["fps"]=60; sh["n"]=F2.get(k,F.get(k)); shots.append(sh)
print(run(shots,sys.argv[1],w=1080,h=1920,wait=False))
