# vacances6_b3 : plan 2 = le Constancy Club (intérieur) la nuit : piste qui clignote, DJ, mur LED, danseurs
import sys,os,math,json,time; sys.path.insert(0,'/root/cap')
from h import *
NOPAN="{const e=document.getElementById('screen');if(e){e.classList.add('hidden');e.innerHTML='';}}"
CLJS="{const W8=window.__W();const C=W8.CLUBI;if(W8.HQ&&W8.HQ.clips&&W8.HQ.clips.m&&C&&!C.g){W8.buildClubInterior();}if(C&&C.g){W8.G.inside='club';C.g.visible=true;C.ppl.forEach(h=>{if(!h.__cv){h.__cv=1;Object.defineProperty(h,'visible',{configurable:true,get:()=>true,set:()=>{}});}});window.LOGCL=C.ppl.length;if(!C.__mv&&C.ppl.length>19){C.__mv=1;C.ppl[17].position.set(2994.7,0.02,422.4);C.ppl[19].position.set(2996.6,0.02,416.6);}}console.log('LOG club '+(C&&C.g?1:0)+' ppl '+(C&&C.ppl?C.ppl.length:-1)+' hq '+!!(W8.HQ&&W8.HQ.clips&&W8.HQ.clips.m));}"
KEEP="{const W8=window.__W();if(W8.CLUBI&&W8.CLUBI.g)W8.G.inside='club';const D=W8.DBILL;W8.scene.children.forEach(o=>{if(!o.__hb&&(o.name==='hypeBillets'||o.name==='billetsRoute'||o.name==='billetsReve'||(D&&D.mat&&o.material===D.mat))){o.__hb=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
X0,Z0=3000,420
def CL(p,t,fov):
  return KEEP+"return {p:[%d+(%s),%s,%d+(%s)],t:[%d+(%s),%s,%d+(%s)],fov:%s};"%(X0,p[0],p[1],Z0,p[2],X0,t[0],t[1],Z0,t[2],fov)
Q={}
Q["K1"]=CL(("-0.8+0.5*T","2.6","8.2-0.9*T"),("0","2.4","-8"),58)
Q["K2"]=CL(("-0.5+0.4*T","1.7","7.0-0.8*T"),("0","2.0","-8"),62)
Q["K3"]=CL(("-6+1.0*T","3.2","6.5-0.5*T"),("1","1.6","-5"),60)
Q["K4"]=CL(("0.5","4.5-0.3*T","7.5-0.8*T"),("0","1.4","-6"),60)
Q["K3b"]=CL(("-6+1.0*T","3.6","7.0-0.5*T"),("1","1.3","-5"),58)
Q["K5"]=CL(("-1.2+0.6*T","1.6","5.6-0.6*T"),("0","2.3","-8"),55)
if __name__=="__main__":
  sel=sys.argv[1].split(','); out=sys.argv[2]
  ts=[float(x) for x in (sys.argv[3] if len(sys.argv)>3 else "0.2,1.2").split(',')]
  n=int(sys.argv[4]) if len(sys.argv)>4 else 0; w=int(sys.argv[5]) if len(sys.argv)>5 else 540
  for k in sel:
    if n:
      s=shot("j6_"+k,Q[k],dayT=840,n=n,wait=6000,js=notraf+NOPAN+CLJS); s["fps"]=60; s["pre"]=20
      print(run([s],out,w=1080,h=1920,wait=False)); time.sleep(1.2)
    else:
      shots=[shot("%s_t%02d"%(k,int(t*10)),Q[k],dayT=840,toff=t,wait=3000,js=notraf+NOPAN+CLJS) for t in ts]
      print(run(shots,out,w=w,h=w*16//9,wait=False)); time.sleep(1.2)
