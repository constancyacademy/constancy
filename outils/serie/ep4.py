exec(open('/root/w/n24/nlib.py').read())
os.environ["DT"]="840"
exec(open('/home/claude/rushes/outils/capture/mkshots_povparachute_b1.py').read())
TX_,TZ_=140,28
CLEAN4=CLEAN+notraf+NOCAR+HL+"window.__W().G.dawn=0;if(window.__REN)window.__REN.visible=false;window.__EX=null;window.__PRE=function(){const W=window.__W();if(W.meMesh)W.meMesh.visible=true;if(window.__EX)window.__EX();};{const W=window.__W();const m=W.carMesh;if(m&&m.parent&&window.__CARS&&Object.values(window.__CARS).includes(m)){W.scene.remove(m);window.__SETCM(null);W.G.ride={kind:'none'};W.G.onFoot=true;}}"
# caméra derrière le perso, angle a, distance d, hauteur hg, visée : point entre perso et sapin
def BEH(a,d,hg,tx,ty,tz,fov): return ("const W=window.__W(),g=W.G;const al=g.para?g.para.alt:(g.onFoot?W.GH(g.me.x,g.me.z)+.25:g.car.alt);const X=g.onFoot?g.me:g.car;const H=X.h+(%s);return {p:[X.x-Math.sin(H)*(%s),al+(%s),X.z-Math.cos(H)*(%s)],t:[%s,%s,%s],fov:%s};")%(a,d,hg,d,tx,ty,tz,fov)
def P4(name,cam_,n,setup="",init="",ev=1,wait=5000,pre=1,extra=""):
  body="window.__W().G.dawn=0;window.__W().P.dayT=840;if(window.__T0&&window.__iT!==window.__T0){window.__iT=window.__T0;const G=window.__W().G;%s}"%init+cam_
  s=shot(name,body,dayT=840,n=n,toff=0,wait=wait,js=CLEAN4+setup+extra); s["camjs"]=cam(body,0); s["toff"]=0;s["far"]=20000;s["fps"]=60;s["pre"]=int(os.environ.get("PRE",pre)); s["every"]=ev
  if os.environ.get('SCOUT'): s['fps']=20;s['n']=(n-1)//3+1;s['every']=max(1,ev//3);s['pre']=1
  return s
def PARA(x,z,h,alt,fwd,vd=8): return "G.mode='play';G.onFoot=true;G.ride={kind:'none'};G.me.x=%f;G.me.z=%f;G.me.h=%f;G.me.v=0;G.para={alt:%f,open:1,vd:%f};{const p=window.__PM;if(p){p.visible=true;}}window.__auto=(g)=>({fwd:%s,side:0,brake:false});"%(x,z,h,alt,vd,fwd)
FWON="{const F=window.__W().FW;if(F){F.pts.visible=true;F.mat.visible=true;F.pts.material.visible=true;}}"
GIFT="{const W=window.__W();if(!window.__GF){window.__GF=W.giftBox(0xd7263d,0xf6c945,0.8);W.scene.add(window.__GF);}window.__GF.position.set(%f,W.GH(%f,%f)+0.34,%f);window.__GF.rotation.y=0.5;window.__GF.visible=true;}"
NOGIFT="if(window.__GF)window.__GF.visible=false;"
def S4(k,n,ev=1):
  h=math.atan2(TX_+60,TZ_+150)
  if k=="A": return P4("A4",BEH("0.45-0.05*T","8+0.7*T","4.6+0.5*T","X.x+Math.sin(X.h)*16","al-13","X.z+Math.cos(X.h)*16",66),n,setup=SETUP(-60,-150,h,270,0.35)+NOGIFT,ev=ev)
  if k=="B": return P4("B4",BEH("-0.75+0.10*T","15","6.5","X.x*0.45+140*0.55","al*0.5+3","X.z*0.45+28*0.55",60),n,setup=NOGIFT,init=PARA(88,-60,math.atan2(52,88),96,0.45,12),ev=ev)
  if k=="C": return P4("C4",BEH("0.25","9.5","2.6-0.2*T","136","al*0.55+5.5","22",66),n,setup=NOGIFT,init=PARA(114,-19,math.atan2(14,27),21,-0.35,6),ev=ev)
  if k=="D": return P4("D4","const W=window.__W(),g=W.G;g.me.x=127.9;g.me.z=6.2;g.me.h=0.45;return {p:[123.4,1.5,-2.8],t:[136,8.6+1.1*Math.max(0,Math.min(1,(T-1.6)/1.2)),21],fov:70};",n,setup=GIFT%(129.3,129.3,8.7,8.7)+FWON,init="G.mode='play';G.para=null;G.onFoot=true;G.me.v=0;window.__fwBig=0;window.__auto=(g)=>{const T=(performance.now()-window.__T0)/1000;const F=window.__W().FW;F.pts.visible=true;F.mat.visible=true;if(T>1.0){window.__fwBig=1;F.party=2;}else F.party=0;return {fwd:0,side:0};};",ev=ev)
if __name__=="__main__":
  out=sys.argv[1]; run([S4(a.split(':')[0],int(a.split(':')[1]),int((a.split(':')+['1'])[2])) for a in sys.argv[2:]],out,w=1080,h=1920)
