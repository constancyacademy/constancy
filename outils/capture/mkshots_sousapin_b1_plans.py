exec(open('/root/w/sp/lib.py').read())
import math
# voiture : 20 m/s jusqu'à TB, freinage linéaire DB s, arrêt à XS (voie -x de la rue nord z 164,25)
def CARS_(t="U",TB=1.0,DB=1.4,V=20.0,XS=-32.0):
  x0=XS+V*TB+V*DB/2
  return ("const W7=window.__W();const g=window.__SUVG;const _t=Math.max(0,%s);const TB=%f,DB=%f,V=%f,X0=%f;let sx,vv,bk;"
   "if(_t<TB){sx=V*_t;vv=V;bk=0;}else if(_t<TB+DB){const q=_t-TB;sx=V*TB+V*q-V/(2*DB)*q*q;vv=V*(1-q/DB);bk=1;}else{sx=V*TB+V*DB/2;vv=0;bk=0;}"
   "const cx=X0-sx,cz=164.25;g.position.set(cx,W7.GH(cx,cz),cz);g.rotation.order='YXZ';g.rotation.y=-Math.PI/2;"
   "const dip=(_t>=TB&&_t<TB+DB+0.35)?0.022*Math.sin(Math.PI*Math.min(1,(_t-TB)/(DB+0.35))):0;g.rotation.x=dip;"
   "if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,vv,0,T-window.__lt);}window.__lt=T;")%(t,TB,DB,V,x0)
def AB(a0=60,a1=128,dur=3.6,R=10.0,h=3.0,ty=5.5,fov=62,t="U"):
  return CARS_(t)+("const _k=Math.min(1,Math.max(0,%s)/%f);const a=(%f+(%f)*_k)*Math.PI/180;"
    "const px=cx+%f*Math.cos(a),pz=164.25+%f*Math.sin(a);")%(t,dur,a0,a1-a0,R,R)+L(("px","%f"%h,"pz"),("cx*0.6-28*0.4","%f"%ty,"156"),fov)
PARK=CARS_("9")
def CC(t="U",d=1.6):
  return PARK+("const k=Math.min(1,Math.max(0,%s)/%f),e=k*(2-k);")%(t,d)+L(("-39.5+1.6*e","0.6+0.35*e","169-1.2*e"),("-30.5","4.8+0.6*e","152"),60)
def DD(t="U",d=2.9):
  return PARK+("const k=Math.min(1,Math.max(0,%s)/%f),e=k*k*(3-2*k);")%(t,d)+L(("-31.5+1.5*e","3.5+12*e","179"),("-31+2*e","2.2+10*e","164-24*e"),60)
def CC2(t="U",d=1.5):
  return PARK+("const k=Math.min(1,Math.max(0,%s)/%f),e=k*(2-k);")%(t,d)+L(("-40+1.4*e","0.75+0.2*e","176-2.4*e"),("-31.2","5.0","158"),60)
NOBEAM="{const g=window.__SUVG;const U=g&&g.userData&&g.userData.nacre;if(U&&U.beams){U.beams.forEach(b=>{if(!b.__nb){b.__nb=1;Object.defineProperty(b,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}}"
def CC3(t="U",d=1.6):
  return PARK+NOBEAM+("const k=Math.min(1,Math.max(0,%s)/%f),e=k*(2-k);")%(t,d)+L(("-38+1.2*e","0.95-0.1*e","175-2.6*e"),("-28.9","5.6","157.2"),64)

def CC4(t="U",d=1.6):
  return PARK+NOBEAM+("const k=Math.min(1,Math.max(0,%s)/%f),e=k*(2-k);")%(t,d)+L(("-38.5+1.2*e","0.9-0.1*e","174-2.4*e"),("-32.2","6.4","157"),66)

def CC5(t="U",d=1.6):
  return PARK+NOBEAM+("const k=Math.min(1,Math.max(0,%s)/%f),e=k*(2-k);")%(t,d)+L(("-39.8+1.2*e","0.9-0.1*e","176.5-2.4*e"),("-30.6","6.0","157"),64)

def CC6(t="U",d=1.6):
  return PARK+NOBEAM+("const k=Math.min(1,Math.max(0,%s)/%f),e=k*(2-k);")%(t,d)+L(("-39.8+1.2*e","0.9-0.1*e","176.5-2.4*e"),("-29.8","6.6","157"),72)

def BB(t="U",a0=118,a1=142,dur=1.95,R=8.5,h=2.0,fov=64):
  return PARK+NOBEAM+("const _k=Math.min(1,Math.max(0,%s)/%f);const a=(%f+(%f)*_k)*Math.PI/180;const px=cx+%f*Math.cos(a),pz=164.25+%f*Math.sin(a);")%(t,dur,a0,a1-a0,R,R)+L(("px","%f"%h,"pz"),("-30.1","5.2","157"),fov)
# ---- b2
def AP(t="U",cam=("-40","0.55","176"),fin=("-30.5","5.4","156"),fov=66,TB=1.0,DB=1.0,V=16.0):
  s=CARS_(t,TB=TB,DB=DB,V=V)+NOBEAM
  s+=("const ws=Math.min(1,Math.max(0,(_t-%f)/%f)),w=ws*ws*(3-2*ws);")%(TB-0.25,DB+0.45)
  s+="const ax=(cx-2.5)*(1-w)+(%s)*w,ay=1.0*(1-w)+(%s)*w,az=164.25*(1-w)+(%s)*w;"%fin
  s+=L(cam,("ax","ay","az"),fov)
  return s
def BB2(t="U",a0=124,a1=140,dur=1.7,R=12.0,h=2.2,fov=62,tg=("-30.4","5.0","156")):
  return PARK+NOBEAM+("const _k=Math.min(1,Math.max(0,%s)/%f);const a=(%f+(%f)*_k)*Math.PI/180;const px=cx+%f*Math.cos(a),pz=164.25+%f*Math.sin(a);")%(t,dur,a0,a1-a0,R,R)+L(("px","%f"%h,"pz"),tg,fov)
def DD2(t="U",d=3.2):
  return PARK+NOBEAM+("const k=Math.min(1,Math.max(0,%s)/%f),e=k*k*(3-2*k);")%(t,d)+L(("-33+1.5*e","3.0+8*e","180-1.5*e"),("-31+1.5*e","2.0+4.5*e","163-11*e"),62)
def DD3(t="U",d=3.2):
  return PARK+NOBEAM+("const k=Math.min(1,Math.max(0,%s)/%f),e=k*k*(3-2*k);")%(t,d)+L(("-33.5+1.2*e","2.4+5.6*e","175.5-0.5*e"),("-31.2+0.8*e","1.6+4.2*e","163-9*e"),64)
