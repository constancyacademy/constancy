import sys,math,json
exec(open('/root/w/ex/ex.py').read())
PI=math.pi
def SHT(name,body,n,tt=0.0,**k):
  s=SH(name,body,n,**k); s["camjs"]=cam(body,tt); s["toff"]=0; return s
# A : x=-112, cap +z, voie x=-115.6, voiture lancée, caméra de poursuite basse
PA={"x":-115.6,"z":-262.0,"r":0,"g":[["L",400]]}
SA=lambda n,tt=0: SHT("A",CARP(PA,"20+17*T","17")+CHASE(PA,"20+17*T","6.8","1.75","7","0.95",62),n,tt)
# B : z=112, cap +x, voie z=115.6, travelling de 3/4 avant bas, sapins
PB={"x":-160.0,"z":-276.4,"r":PI/2,"g":[["L",400]]}
SB=lambda n,tt=0: SHT("B",CARP(PB,"18*T","18")+L(("cx+10-4*T","1.0","-283.0"),("cx-1.5","cy+0.75","cz"),56),n,tt)
# C : x=56, cap +z, voie x=52.4, virage serré à droite vers -x (voie z=52.4)
R=5.5
PC={"x":52.4,"z":20.0,"r":0,"g":[["L",52.4-R-20.0],["A",R,-1,PI/2],["L",80]]}
SC=lambda n,tt=0: SHT("C",CARP(PC,"22.0+9*T","9","(T>0.5&&T<1.5)?0.45:0")+L(("62-0.6*T","8.5-0.6*T","62.5"),("49.0","0.6","50.5"),50),n,tt)
# D : z=-224, cap +x, voie z=-220.4, freinage jusqu'à l'arrêt devant le point violet et le client
XS=-27.0; V0=16.0; A0=10.0; TS=V0/A0; X0=XS-V0*TS/2
PD={"x":X0,"z":115.6,"r":PI/2,"g":[["L",400]]}
SEXP="(T<%f?(%f*T-0.5*%f*T*T):%f)"%(TS,V0,A0,V0*TS/2)
VEXP="(T<%f?(%f-%f*T):0)"%(TS,V0,A0)
BEA="{const W5b=window.__W();const b=W5b.destBeacon;if(b){b.position.set(%f,0,%f);delete b.visible;b.visible=true;}}"%(XS+0.6,115.6)
CLI=("{const W5c=window.__W();if(!window.__CLI){const h=W5c.makeHuman({shirt:0x34e0ff,pants:0x1d1d24,skin:0xc68a5e,hair:0x111111,female:true});W5c.scene.add(h);window.__CLI=h;h.traverse(o=>{o.__keep=1;o.__h=1;});try{W5c.setClip(h,'Idle_Talking_Loop');}catch(e){}}const h=window.__CLI;h.position.set(%f,0.25,%f);h.rotation.y=Math.PI;delete h.visible;h.visible=true;}")%(XS+2.6,121.0)
MIX="if(window.__CLI&&window.__CLI.userData.mixer){if(window.__ml!=null&&T>window.__ml)window.__CLI.userData.mixer.update(T-window.__ml);window.__ml=T;}"
BRK="try{W7.brakeLights(g,T<%f+0.4);}catch(e){}"%TS
SD=lambda n,tt=0: SHT("D","window.__ml=(T<0.02?null:window.__ml);"+CARP(PD,SEXP,VEXP)+BRK+MIX+L(("%f+1.5-0.25*T"%XS,"1.5+0.05*T","104.0"),("%f+0.8"%XS,"1.9","121.0"),56),n,tt,extra=BEA+CLI)
if __name__=="__main__":
  out=sys.argv[1]; sel=sys.argv[2].split(','); n=int(sys.argv[3]); Wd=int(sys.argv[4]); tts=[float(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else [0]
  sh=[SH("warm",L((0,3,-60),(50,3,-60),60),1,pre=3)]
  for k in sel:
    for tt in tts:
      s=globals()["S"+k](n,tt); s["name"]=s["name"]+("" if len(tts)==1 else "t%02d"%int(tt*10)); sh.append(s)
  print(run(sh,out,w=Wd,h=Wd*16//9))
