# Vidéo de présentation [V3] : tous les lieux · caméra libre, joueur garé derrière la caméra
import sys,os
exec(open('/root/w/n24/hv.py').read().split('\nif __name__')[0])
NOEV="window.__R7=1;"
def L_(k,me,p,t,fov,n,ev=1,side=None,js="",wait=9000,cid="citadine",pre="",dt=840,h=0):
  s=D(k,(me[0],me[1],h),0,[[me[0],me[1]+1]],pre+K(p,t,fov),n,ev,side=side,vt=0.01,cid=cid,wait=wait,js=NOEV+js)
  s["dayT"]=dt; return s
MTX,MTZ=0,-2050
V3={}
V3["holly"]=lambda n,ev:L_("holly",(8,-1500),("-60+14*T","120+4*T","-1560"),(0,150,-1900),40,n,ev)
V3["parc"]=lambda n,ev:L_("parc",(130,-2600),("130+6*T","9","-2590-8*T"),(130,9,-2705),50,n,ev)
V3["rex"]=lambda n,ev:L_("rex",(60,-2760),("X.x+dx*D+dz*(12-4*T)","gy+4","X.z+dz*D-dx*(12-4*T)"),("X.x","gy+11","X.z"),44,n,ev,pre="const R7=window.__W().REX,X=R7.d?R7.d.g.position:{x:-43,z:-2856};let dx=60-X.x,dz=-2760-X.z;const dl=Math.hypot(dx,dz)||1;dx/=dl;dz/=dl;const D=34;const gy=window.__W().GH(X.x,X.z);")
V3["sapin"]=lambda n,ev:L_("sapin",(118,2),("122+8*T",1.2,"-2+3*T"),(140,11,28),52,n,ev)
V3["stade"]=lambda n,ev:L_("stade",(-60,900),("-60-10*T","60","860"),(-175,8,985),50,n,ev)
V3["mall"]=lambda n,ev:L_("mall",(330,980),("300+8*T","8","985"),(330,9,1082),50,n,ev)
V3["club"]=lambda n,ev:L_("club",(-84,-140),("-84+5*T","1.7","-143"),(-84,4,-125),55,n,ev)
V3["cross"]=lambda n,ev:L_("cross",(190,-1370),("190+6*T","5","-1360"),(190,3,-1405),50,n,ev)
V3["temple"]=lambda n,ev:L_("temple",(860,-1850),("864+6*T","14","-1856"),(874,12,-1914),50,n,ev)
V3["ville"]=lambda n,ev:L_("ville",(200,230),("230-30*T","150","260-20*T"),(20,70,-20),50,n,ev)
VX,VZ=-39.6485,-3332.4706
V3["club"]=lambda n,ev:L_("club",(-84,-108),("-90+5*T","1.6","-104"),(-84,4.5,-125),52,n,ev)
V3["allee"]=lambda n,ev:L_("allee",(-20,-2668),("-24+2*T","3.2","-2666-9*T"),(12,7,-2760),50,n,ev)
V3["rex"]=lambda n,ev:L_("rex",(60,-2760),("X.x+sx*D+cx*(8-6*T)","gy+3","X.z+cx*D-sx*(8-6*T)"),("X.x","gy+9","X.z"),46,n,ev,pre="const R7=window.__W().REX,X=R7.d?R7.d.g.position:{x:-43,z:-2856},a7=R7.d.g.rotation.y+0.35,sx=Math.sin(a7),cx=Math.cos(a7),D=42;const gy=window.__W().GH(X.x,X.z);")
V3["dino"]=lambda n,ev:L_("dino",(330,-2740),("300+7*T","3.5","-2760"),(335,4,-2805),44,n,ev)
V3["volcan"]=lambda n,ev:L_("volcan",(200,-2960),("%f+340-30*T"%VX,"60","%f+330-30*T"%VZ),(VX,95,VZ),52,n,ev,js="setTimeout(()=>{try{window.__W().volStart(true);}catch(e){console.log('LOG vol '+e.message);}},3000);",wait=17000)
V3["express"]=lambda n,ev:L_("express",(640,170),("600+16*T","30","150+16*T"),(800,16,330),52,n,ev)
V3["port"]=lambda n,ev:L_("port",(394,-60),("393","2.2","-70+7*T"),(410,3,-20),50,n,ev)
V3["dome"]=lambda n,ev:L_("dome",(130,-2620),("150-10*T","24","-2600-10*T"),(130,10,-2705),46,n,ev)
V3["ciel"]=lambda n,ev:L_("ciel",(60,150),("90-14*T","95-4*T","190-34*T"),(10,95,-60),58,n,ev)
VOLJS="setTimeout(()=>{try{window.__W().volStart(true);}catch(e){}},2500);"
# engin volant ou roulant (makeRide du jeu) : FLY(genre, x, y, z, cap, vitesse, tangage)
def FLY(kind,x,y,z,h,v,pitch=0,roll=0): return ("{const W=window.__W();window.__FL=window.__FL||{};let g=window.__FL['%s'];{let nm=0;if(g)g.traverse(o=>{if(o.isMesh)nm++;});if(g&&nm<3){W.scene.remove(g);g=null;}}if(!g){g='%s'.startsWith('M:')?W.modelInstance('%s'.slice(2)):W.makeRide('%s');W.scene.add(g);window.__FL['%s']=g;}window.__FN='%s';const E5=window.__EX;window.__EX=()=>{E5&&E5();const T=window.__T0?(performance.now()-window.__T0)/1000:0;for(const k in window.__FL)window.__FL[k].visible=(k===window.__FN);g.position.set(%s,%s,%s);g.rotation.order='YXZ';g.rotation.set(%f,%f,%f);g.updateMatrixWorld(true);const pr=g.userData&&g.userData.prop;if(pr)pr.rotation.z=T*40;};}"%(kind,kind,kind,kind,kind,kind,"%f+%f*T"%(x,v*math.sin(h)),y,"%f+%f*T"%(z,v*math.cos(h)),pitch,h,roll))
NOFLY="window.__FN=null;if(window.__FL)for(const k in window.__FL)window.__FL[k].visible=false;"
_L=L_
def L_(k,me,p,t,fov,n,ev=1,**kw): kw['js']=NOFLY+kw.get('js',''); return _L(k,me,p,t,fov,n,ev,**kw)
V3["club"]=lambda n,ev:L_("club",(-130,-112),("-93+4*T","1.5","-113"),(-84.6,5.2,-125),50,n,ev)
V3["allee"]=lambda n,ev:L_("allee",(-26,-2640),("-11+1.2*T","3","-2694-9*T"),(28,9,-2790),52,n,ev)
V3["rexv"]=lambda n,ev:L_("rexv",(40,-2500),("X.x+ux*D+uz*4*T","gy+2.2","X.z+uz*D-ux*4*T"),("X.x-uz*9-ux*20","gy+15","X.z+ux*9-uz*20"),46,n,ev,js=VOLJS,wait=16000,pre="const X=window.__W().REX.d.g.position;let ux=X.x-(%f),uz=X.z-(%f);const ul=Math.hypot(ux,uz);ux/=ul;uz/=ul;const D=62,gy=window.__W().GH(X.x+ux*D,X.z+uz*D);"%(VX,VZ))
V3["volcan"]=lambda n,ev:L_("volcan",(60,-3000),("%f+260-40*T"%VX,"38","%f+300-40*T"%VZ),(VX,100,VZ),56,n,ev,js=VOLJS,wait=17000)
V3["ciel"]=lambda n,ev:L_("ciel",(60,150),("96-3*T","100","196-34*T"),(18,96,-40),58,n,ev,js=FLY("avion",84,"97",168,math.atan2(-3,-34),34,0,0.12))
V3["raptor"]=lambda n,ev:L_("raptor",(-424,-2700),("X.x+9-3*T","gy+1.3","X.z+9"),("X.x","gy+2","X.z"),48,n,ev,pre="const L7=window.__W().JUNGLE.dinos.filter(d=>/raptor/.test(d.k||d.n||d.sp)),X=(L7[0].g||L7[0].m).position,gy=window.__W().GH(X.x,X.z);")
V3["club"]=lambda n,ev:L_("club",(-140,-110),("-91+3*T","1.3","-104.5"),(-84.4,5.0,-125),46,n,ev,side=[["minuit",-79,-114.4,-PI/2,11]])
V3["allee"]=lambda n,ev:L_("allee",(-60,-2640),("-13+2.4*T","2.4","-2700-14*T"),("20+2.4*T","13","-2790-14*T"),48,n,ev)
RXF="{const E6=window.__EX;window.__rl=null;window.__EX=()=>{E6&&E6();const W=window.__W(),d=W.REX.d,R=d.g;const T=window.__T0?(performance.now()-window.__T0)/1000:0;const z=-2866+5.4*T;R.visible=true;R.traverse(o=>{o.frustumCulled=false;});R.position.set(-46,W.GH(-46,z)-0.15,z);R.rotation.y=0.25;if(d.pw&&window.__rl!=null&&T>window.__rl)W.rexStep(d,(5.4/6.5)/2.4*(T-window.__rl));window.__rl=T;R.updateMatrixWorld(true);};}"
V3["rexv"]=lambda n,ev:L_("rexv",(60,-2760),("-36-2*T","window.__W().GH(-36,-2812)+2.0","-2812"),(-44,15,-2866),52,n,ev,js=VOLJS+RXF,wait=16000)
V3["volcan"]=lambda n,ev:L_("volcan",(200,-2960),("%f+250-30*T"%VX,"34","%f+290-34*T"%VZ),(VX,96,VZ),50,n,ev,js=VOLJS,wait=19000)
V3["ciel"]=lambda n,ev:L_("ciel",(60,150),("96-3.4*T","101","200-40*T"),("80-3.4*T","95.5","168-40*T"),58,n,ev,js=FLY("chasse",87.5,"97.5",180,math.pi+math.atan2(3.4,40),40,0,0.18))
V3["sapin"]=lambda n,ev:L_("sapin",(90,-54),("122+7*T",1.0,"-4+2*T"),("139+1.5*T",11,28),54,n,ev,side=[["givre",119,2.4,PI/2,13]])
V3["arches"]=lambda n,ev:D("arches",(-4.2,-170,0),26,[[-4.2,-150],[-1.7,-125],[-1.7,-60],[-3.2,-30],[-3.2,400]],K(("c.x-vx*6.2-vz*1.1","cy+1.35","c.z-vz*6.2+vx*1.1"),("c.x+vx*9","cy+1.5","c.z+vz*9"),68),n,ev,vt=30,wait=12000,cid="nacre",js=NOFLY,side=[["or",-6.0,-141,0,15],["coupe",-6.0,-106,0,15],["minuit",3.4,-60,PI,14],["suv",3.4,0,PI,14]])
NOB="{const H=window.__W().HYPE;if(H){H.on=false;if(H.im)H.im.visible=false;}}"
_L2=L_
def L_(k,me,p,t,fov,n,ev=1,**kw): kw['js']=NOB+kw.get('js',''); return _L2(k,me,p,t,fov,n,ev,**kw)
V3["fete"]=lambda n,ev:L_("fete",(-452,-50),("-480-9*T","5+0.5*T","-53"),(-575,31,-56),58,n,ev)
V3["palme"]=lambda n,ev:L_("palme",(-1190,335),("-1240-11*T","5","331"),("-1500-11*T",14,330),52,n,ev,side=[["gt",-1246,327.5,-PI/2,19]])
V3["village"]=lambda n,ev:L_("village",(-150,-1000),("-147+3*T","window.__W().GH(-150,-1056)+3.4","-1056-3*T"),(-160,15,-1125),50,n,ev)
V3["mer"]=lambda n,ev:L_("mer",(400,60),("556-6*T","5","-18"),(380,38,-88),50,n,ev)
V3["tour"]=lambda n,ev:L_("tour",(62,215),("62-2*T","1.4","170-12*T"),("42","66+16*T",-60),60,n,ev,side=[["or",58.6,150,PI,16]])
V3["aero"]=lambda n,ev:L_("aero",(-90,1505),("-38+16*T","3","1532"),("5+52*T","9+4*T","1580"),52,n,ev,js=FLY("airbus",-10,"0.3+Math.max(0,3.2*T*T)",1580,PI/2,58,-0.13))
V3["arche"]=lambda n,ev:L_("arche",(1240,-640),("1290-6*T","window.__W().GH(1290,-690)+3.5","-690"),(1320,12,-760),52,n,ev)
V3["ciel"]=lambda n,ev:L_("ciel",(60,150),("96-3.4*T","101","200-40*T"),("80-3.4*T","95.5","168-40*T"),58,n,ev,js=FLY("chasse",87.5,"97.5",180,math.pi+math.atan2(3.4,40),40,0,0.18)+"try{window.__W().jetGear(window.__FL['chasse'],false);}catch(e){}")
V3["rexv"]=lambda n,ev:L_("rexv",(60,-2740),("-30-5*T","24","-2722-6*T"),(-43,22,-2866),50,n,ev,js=VOLJS+RXF.replace("5.4*T","4*T"),wait=16000)
V3["port"]=lambda n,ev:D("port",(394.4,-168,0),17,[[394.4,-150],[394.4,400]],K(("c.x-7","cy+1.2","c.z-9+1.5*T"),("c.x+5","cy+2.6","c.z+9"),52),n,ev,vt=18,wait=12000,cid="coupe",js=NOFLY+NOB)
V3["aero"]=lambda n,ev:L_("aero",(150,1530),("78+4*T","2.6","1557"),("-30+40*T","9+5*T","1582"),50,n,ev,js=FLY("airbus",-46,"0.3+Math.max(0,3.6*T*T)",1580,PI/2,52,-0.12))
V3["rexv"]=lambda n,ev:L_("rexv",(60,-2720),("-24-6*T","31-1.5*T","-2752-8*T"),(-43,21,-2866),50,n,ev,js=VOLJS+RXF.replace("5.4*T","3*T").replace("-2866","-2864"),wait=16000)
V3["village"]=lambda n,ev:L_("village",(-150,-1000),("-147+3*T","window.__W().GH(-150,-1056)+2.2","-1062-3*T"),(-152,14,-1125),46,n,ev,js=FLY("tracteur",-158,"window.__W().GH(-158+6*T,-1078)",-1078,PI/2,6))
LINER="{const W=window.__W();console.log('LOG liner '+!!W.MODELS.plane_liner);}"
V3["aero"]=lambda n,ev:L_("aero",(150,1530),("78+4*T","2.6","1557"),("-30+40*T","9+5*T","1582"),50,n,ev,js=LINER+FLY("airbus",-46,"0.3+Math.max(0,3.6*T*T)",1580,PI/2,52,-0.12))
V3["rexv"]=lambda n,ev:L_("rexv",(60,-2720),("-22-6*T","33-1.5*T","-2738-8*T"),(-43,19,-2866),48,n,ev,js=VOLJS+RXF.replace("5.4*T","2*T").replace("-2866","-2884"),wait=16000)
def CY(n,ev):
  a=math.atan2(1130-1160,-900+820)
  return L_("canyon",(1175,-770),("1166-8*T","window.__W().GH(1166-8*T,-806-22*T)+2.4","-806-22*T"),("1134-8*T","window.__W().GH(1130,-900)+7","-900-22*T"),56,n,ev,side=[["suv",1158.5,-822,a,23]])
V3["canyon"]=CY
RXP="{const E6=window.__EX;window.__rl=null;window.__EX=()=>{E6&&E6();const W=window.__W(),d=W.REX.d,R=d.g;const T=window.__T0?(performance.now()-window.__T0)/1000:0;const h=1.25,x=-58+3.2*Math.sin(h)*T,z=-2868+3.2*Math.cos(h)*T;R.visible=true;R.traverse(o=>{o.frustumCulled=false;});R.position.set(x,W.GH(-46,-2866)-0.15,z);R.rotation.y=h;if(d.pw&&window.__rl!=null&&T>window.__rl)W.rexStep(d,(3.2/6.5)/2.4*(T-window.__rl));window.__rl=T;R.updateMatrixWorld(true);};}"
V3["rexv"]=lambda n,ev:L_("rexv",(60,-2720),("-26-6*T","30-1.0*T","-2756-7*T"),(-42,22,-2866),48,n,ev,js=VOLJS+RXP,wait=16000)
def CY(n,ev):
  a=math.atan2(-30,-80)
  return L_("canyon",(1175,-770),("1163.5-8*T","window.__W().GH(1163-8*T,-808-22*T)+1.7","-808-22*T"),("1138-8*T","window.__W().GH(1130,-900)+8","-900-22*T"),50,n,ev,side=[["coupe",1159,-818.5,a,23.4]])
V3["canyon"]=CY
V3["aero"]=lambda n,ev:L_("aero",(150,1530),("84+3*T","2.4","1560"),("20+40*T","8+6*T","1581"),50,n,ev,js=FLY("airbus",2,"0.3+Math.max(0,4.2*T*T)",1580,PI/2,48,-0.12))
V3["rexv"]=lambda n,ev:L_("rexv",(60,-2720),("-14-7*T","47-1.5*T","-2742-7*T"),(-40,17,-2866),50,n,ev,js=VOLJS+RXP.replace("x=-58","x=-70"),wait=16000)
V3["fete2"]=lambda n,ev:L_("fete2",(-470,-40),("-509-7*T","4.6+0.4*T","-54"),("-575-2*T",25,"-56"),60,n,ev)
def FEU(n,ev):
  os.environ.update(VXZ="394.4,-133",VF="52",VC="390,0.42,38",VT="401.5,5.8,16"); s=S("V",n,ev); s["name"]="feu"; s["js"]=s["js"]+NOFLY+NOB; return s
V3["feu"]=FEU
V3["yacht"]=lambda n,ev:L_("yacht",(-520,-40),("-668-2*T","4.5","74"),("-600-7*T","15","-30"),50,n,ev,js=FLY("M:yacht_lux",-628,"-0.2",18,-PI/2,9))
if __name__=="__main__":
  out=sys.argv[1]
  run([V3[a.split(':')[0]](int(a.split(':')[1]),int((a.split(':')+['1'])[2])) for a in sys.argv[2:]],out,w=int(os.environ.get("W",1920)),h=int(os.environ.get("H",1620)))
