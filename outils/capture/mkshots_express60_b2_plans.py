import sys,math,json
exec(open('/root/w/ex/ex.py').read())
PI=math.pi
def SHT(name,body,n,tt=0.0,**k):
  s=SH(name,body,n,**k); s["camjs"]=cam(body,tt); s["toff"]=0; return s
# A : x=-112, cap +z, voie x=-115.6, voiture lancée, caméra de poursuite basse (image 1 de la b1 à T=1,455)
PA={"x":-115.6,"z":-286.7,"r":0,"g":[["L",500]]}
SA=lambda n,tt=0: SHT("A",CARP(PA,"20+17*T","17")+CHASE(PA,"20+17*T","6.8","1.75","7","0.95",62),n,tt)
# B : rue z=-280 (voie cap +x z=-276.4), caméra de côté qui suit, plus lente que la voiture
PB={"x":-200.0,"z":-276.4,"r":PI/2,"g":[["L",500]]}
def SBx(cz,h,ahead,vc,ty,fov,name="B"):
  return lambda n,tt=0: SHT(name,CARP(PB,"18*T","18")+L(("(-200+%s+%s*T)"%(ahead,vc),"cy+%s"%h,"%s"%cz),("cx","cy+%s"%ty,"cz"),fov),n,tt)
SB=SBx(-283.5,1.1,8.0,13.0,1.6,50)
SB2=SBx(-284.5,1.6,10.0,12.0,2.4,46,"B2")
# B3 : poursuite haute 3/4 arrière, façades qui défilent
SB3=lambda n,tt=0: SHT("B3",CARP(PB,"18*T","18")+"return {p:[cx-7.5,cy+3.2,cz-3.2],t:[cx+14,cy+3.0,cz+1.5],fov:58};",n,tt)
# C : x=56, cap +z, voie x=52.4, ligne droite à pleine vitesse, drone qui suit de haut
PC={"x":52.4,"z":-120.0,"r":0,"g":[["L",500]]}
SC=lambda n,tt=0: SHT("C",CARP(PC,"22*T","22")+"return {p:[cx-2.0,cy+11-1.5*T,cz-9.0],t:[cx,cy,cz+5],fov:55};",n,tt)
SC2=lambda n,tt=0: SHT("C2",CARP(PC,"22*T","22")+"return {p:[cx+1.2,cy+0.7,cz+6.5],t:[cx,cy+0.9,cz],fov:52};",n,tt)
# D : z=112, cap +x, voie z=115.6, freinage jusqu'à l'arrêt devant le point violet et la cliente, cadré serré
XS=-27.0; V0=16.0; A0=10.0; TS=V0/A0; X0=XS-V0*TS/2
PD={"x":X0,"z":115.6,"r":PI/2,"g":[["L",400]]}
SEXP="(T<%f?(%f*T-0.5*%f*T*T):%f)"%(TS,V0,A0,V0*TS/2)
VEXP="(T<%f?(%f-%f*T):0)"%(TS,V0,A0)
CX=XS+3.6
BEA="{const W5b=window.__W();const b=W5b.destBeacon;if(b){b.position.set(%f,0,%f);delete b.visible;b.visible=true;}}"%(XS+0.6,115.6)
CLI=("{const W5c=window.__W();if(!window.__CLI){const h=W5c.makeHuman({shirt:0x34e0ff,pants:0x1d1d24,skin:0xc68a5e,hair:0x111111,female:true});W5c.scene.add(h);window.__CLI=h;h.traverse(o=>{o.__keep=1;o.__h=1;});}window.__CLc=null;const h=window.__CLI;h.position.set(window.__CLX||%f,0.25,121.6);h.rotation.y=Math.PI;delete h.visible;h.visible=true;}")%CX
# la cliente s'avance de 1,2 m vers la voiture pendant le freinage, puis parle (gestes)
WK0=0.9; WK1=1.9
MIX=("{const h=window.__CLI;const W5e=window.__W();const want=(T>=%f&&T<%f)?'Walk_Loop':'Idle_Talking_Loop';if(window.__CLc!==want){try{W5e.setClip(h,want,1,window.__CLc?0.22:0);}catch(e){}window.__CLc=want;}"
     "const u=Math.min(1,Math.max(0,(T-%f)/(%f-%f)));h.position.z=121.6-1.2*(u*u*(3-2*u));"
     "if(h.userData.mixer){if(window.__ml!=null&&T>window.__ml)h.userData.mixer.update(T-window.__ml);window.__ml=T;}}")%(WK0,WK1,WK0,WK1,WK0)
BRK="try{W7.brakeLights(g,T<%f+0.4);}catch(e){}"%TS
def SDx(cam,name="D"):
  return lambda n,tt=0: SHT(name,"window.__ml=(T<0.02?null:window.__ml);"+CARP(PD,SEXP,VEXP)+BRK+MIX+cam,n,tt,extra=BEA+CLI)
SD=SDx(L(("%f+4.6-0.35*T"%XS,"1.55","107.5"),("%f+2.2"%XS,"1.55","119.5"),40))
SD2=SDx(L(("%f+7.0-0.4*T"%XS,"1.3","110.0"),("%f+2.4"%XS,"1.6","120.0"),36),"D2")
SB4=SBx(-283.5,1.1,8.0,13.0,2.4,50,"B4")
SD3=SDx(L(("%f+9.0-0.5*T"%XS,"1.5","112.0+0.2*T"),("%f+2.5"%XS,"1.4","119.0"),40),"D3")
SD4=SDx(L(("%f+8.0-0.5*T"%XS,"1.25","110.5+0.2*T"),("%f+2.0"%XS,"1.6","118.5"),46),"D4")
def SDy(cam,name,clx):
  return lambda n,tt=0: SHT(name,"window.__ml=(T<0.02?null:window.__ml);"+CARP(PD,SEXP,VEXP)+BRK+MIX+cam,n,tt,extra=("window.__CLX=%f;"%clx)+BEA+CLI)
SD5=SDy(L(("%f+1.0"%XS,"2.2","109.0+0.4*T"),("%f+1.0"%XS,"1.45","120.0"),36),"D5",XS+2.0)
SD6=SDy(L(("%f+1.3"%XS,"1.9","108.0+0.4*T"),("%f+1.2"%XS,"1.5","120.0"),40),"D6",XS+2.3)
if __name__=="__main__":
  out=sys.argv[1]; sel=sys.argv[2].split(','); n=int(sys.argv[3]); Wd=int(sys.argv[4]); tts=[float(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else [0]
  sh=[SH("warm",L((0,3,-60),(50,3,-60),60),1,pre=3)]
  for k in sel:
    for tt in tts:
      s=globals()["S"+k](n,tt); s["name"]=s["name"]+("" if len(tts)==1 else "t%02d"%int(tt*10)); sh.append(s)
  print(run(sh,out,w=Wd,h=Wd*16//9))
