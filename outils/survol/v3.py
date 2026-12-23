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
V3["rexv"]=lambda n,ev:L_("rexv",(60,-2720),("-23-7*T","46-1.5*T","-2743-7*T"),(-44,18,-2866),48,n,ev,js=VOLJS+RXP.replace("x=-58","x=-77"),wait=16000)
def FEU(n,ev):
  # 5 s de jeu avant la prise, sans dessiner, pour que le vrai spectacle de la plage soit lancé
  os.environ.update(VXZ="394.4,-133",VF="52",VC="390,0.42,38",VT="401.5,5.8,16"); s=S("V",n,ev); s["name"]="feu"
  s["js"]=s["js"]+NOFLY+NOB+"{const R=window.__W().renderer;if(!R.__r0){R.__r0=R.render.bind(R);R.render=function(a,b){if(window.__SKP&&window.__T0&&window.__iT!==window.__T0)return;return R.__r0(a,b);};}window.__SKP=1;}"
  a="if(window.__T0&&window.__iT!==window.__T0){window.__iT=window.__T0;window.__INIT();}"; assert s["camjs"].count(a)==1
  s["camjs"]=s["camjs"].replace(a,"if(window.__T0&&window.__iT!==window.__T0&&performance.now()-window.__T0>5000){window.__T0=performance.now();window.__iT=window.__T0;window.__SKP=0;window.__INIT();}")
  s["pre"]=305; return s
V3["feu"]=FEU
V3["palmair"]=lambda n,ev:L_("palmair",(-1000,340),("-900-26*T","190-10*T","470-6*T"),(-1430,0,360),52,n,ev)
V3["palmav"]=lambda n,ev:L_("palmav",(-1000,340),("-980-34*T","95","385"),(-1500,0,345),56,n,ev,js=FLY("avion",-996,"92",378,-PI/2-0.03,34,0,0.15))
V3["tour"]=lambda n,ev:L_("tour",(62,130),("60-1*T","1.2","92-10*T"),("38","46+34*T",-40),66,n,ev,side=[["or",58.6,80,PI,15]])
V3["phare"]=lambda n,ev:L_("phare",(1500,-2300),("q[0]+60*Math.cos(2.4+0.1*T)","q[1]-8","q[2]+60*Math.sin(2.4+0.1*T)"),("q[0]","q[1]-6","q[2]"),52,n,ev,pre="const q=window.__W().POI.lh||[0,0,0];")
V3["holly2"]=lambda n,ev:L_("holly2",(-60,-1500),("-95+34*T","96+22*T","-1530-46*T"),("0+4*T","147","-1900"),42,n,ev,js=FLY("M:heli",-62,"107+22*T",-1556,PI-0.62,57.2,0.1,0))
V3["palmav"]=lambda n,ev:L_("palmav",(-1000,340),("-960-34*T","118","452-4*T"),("-1420-10*T","20","350"),54,n,ev,js=FLY("avion",-977,"113.6",444,-PI/2-0.12,34.2,0,0.16))
# T-Rex laissé au jeu (sa marche ou son rugissement), caméra de haut
def RXN(act): return "{const E6=window.__EX;window.__ra=null;window.__EX=()=>{E6&&E6();const W=window.__W(),d=W.REX.d;d.esc=false;try{W.REXE.on=false;}catch(e){}d.cx=-43;d.cz=-2856;if(window.__T0&&window.__ra!==window.__T0){window.__ra=window.__T0;d.a=%s;d.roarT=performance.now()/1000;d.roarU=%s;W.playModelAnim(d.mi,'%s');}d.g.visible=true;d.g.rotation.y=%s;};}"%("-0.4","performance.now()/1000+4.6" if act=="Roar" else "0",act,"1.2")
for a in ("Roar","Walk"):
  V3["rex"+a[0]]=(lambda a:lambda n,ev:L_("rex"+a[0],(60,-2720),("-23-7*T","46-1.5*T","-2743-7*T"),(-44,18,-2866),48,n,ev,js=VOLJS+RXN(a),wait=16000))(a)
def RXS(mode): return "{const E6=window.__EX;window.__ra=null;window.__EX=()=>{E6&&E6();const W=window.__W(),d=W.REX.d,R=d.g;d.esc=true;try{W.REXE.on=false;}catch(e){}const T=window.__T0?(performance.now()-window.__T0)/1000:0;if(window.__T0&&window.__ra!==window.__T0){window.__ra=window.__T0;%s}const h=1.25;R.visible=true;R.traverse(o=>{o.frustumCulled=false;});R.position.set(-46,W.GH(-46,-2866)-0.15,-2868);R.rotation.y=h;R.updateMatrixWorld(true);};}"%("W.playModelAnim(d.mi,'Roar');" if mode=="Roar" else "if(d.mi.userData.mixer)d.mi.userData.mixer.stopAllAction();d.mi.traverse(o=>{if(o.isSkinnedMesh)o.skeleton.pose();});")
for a in ("Roar","Pose"):
  V3["rx"+a[0]]=(lambda a:lambda n,ev:L_("rx"+a[0],(60,-2720),("-23-7*T","46-1.5*T","-2743-7*T"),(-44,18,-2866),48,n,ev,js=VOLJS+RXS(a),wait=16000))(a)
V3["rexb"]=lambda n,ev:L_("rexb",(60,-2720),("-25-7*T","27-0.6*T","-2752-7*T"),(-44,24,-2866),48,n,ev,js=VOLJS+RXP.replace("x=-58","x=-73").replace("d.pw&&","d.pw&&!1&&"),wait=16000)
V3["holly2"]=lambda n,ev:L_("holly2",(-60,-1500),("-95+34*T","96+22*T","-1530-46*T"),("-8+16*T","143+4*T","-1900"),42,n,ev,js=FLY("gyro",-90.5,"97.4+22*T",-1545,PI-0.64,57.2,-0.08,-0.1))
V3["holly2"]=lambda n,ev:L_("holly2",(-60,-1500),("-95+34*T","96+22*T","-1530-46*T"),("-8+16*T","143+4*T","-1900"),40,n,ev)
V3["rexb"]=lambda n,ev:L_("rexb",(60,-2720),("-25-7*T","27-0.6*T","-2752-7*T"),("-44","24","-2866"),48,n,ev,js=VOLJS+"window.__W().playModelAnim(window.__W().REX.d.mi,'Walk');"+RXP.replace("x=-58","x=-73"),wait=16000)
V3["volc2"]=lambda n,ev:L_("volc2",(60,-2720),("%f+170-34*T"%VX,"44+3*T","%f+190-38*T"%VZ),(VX,88,VZ),50,n,ev,js=VOLJS,wait=19000)
V3["parcv"]=lambda n,ev:L_("parcv",(60,-2720),("60-22*T","40+4*T","-2650-18*T"),(VX+40,60,VZ),44,n,ev,js=VOLJS+"setTimeout(()=>{const R=window.__W().REX;},10);",wait=17000)
V3["volc3"]=lambda n,ev:L_("volc3",(60,-2720),("%f+120-26*T"%VX,"9+2*T","%f+150-30*T"%VZ),(VX,72,VZ),58,n,ev,js=VOLJS,wait=19000)
# dinosaure du parc suivi de profil avant : espece, rang, angle, distance, hauteurs
def DINO(nm,sp,rg,ang,D,yc,yt,fov,tr=3):
  V3[nm]=lambda n,ev:L_(nm,(60,-2720),("X.x+sx*D+cx*(%g*T)"%tr,"gy+%g"%yc,"X.z+cx*D-sx*(%g*T)"%tr),("X.x","gy+%g"%yt,"X.z"),fov,n,ev,wait=14000,
    pre="const L7=window.__W().JUNGLE.dinos.filter(d=>d.sp==='%s'),g7=L7[%d].g,X=g7.position,a7=g7.rotation.y+(%g),sx=Math.sin(a7),cx=Math.cos(a7),D=%g,gy=window.__W().GH(X.x+sx*D,X.z+cx*D);"%(sp,rg,ang,D))
DINO("brac","brachio_real",0,0.7,30,3,9,50)
DINO("trice","trice",0,0.7,15,2,3,46)
DINO("stego","stego",0,0.8,17,2,3.5,46)
DINO("brac2","brachio_real",0,-0.7,30,3,9,50)
# troupeau : camera dans l'enclos, du cote du centre
def HERD(nm,rot,D,yc,yt,fov,me=(60,-2720),tr=3):
  V3[nm]=lambda n,ev:L_(nm,me,("X.x+sx*D+cx*(%g*T)"%tr,"gy+%g"%yc,"X.z+cx*D-sx*(%g*T)"%tr),("X.x-sx*6","gy+%g"%yt,"X.z-cx*6"),fov,n,ev,wait=14000,
    pre="const d7=window.__W().JUNGLE.dinos.filter(d=>d.sp==='brachio_real')[0];if(!window.__H0||window.__H0.k!=='%s'||!T){const p=d7.g.position;window.__H0={k:'%s',x:p.x,z:p.z,a:Math.atan2(d7.cx-p.x,d7.cz-p.z)+(%g)};}const X=window.__H0,sx=Math.sin(X.a),cx=Math.cos(X.a),D=%g,gy=window.__W().GH(X.x+sx*D,X.z+cx*D);"%(nm,nm,rot,D))
HERD("hA",0,22,2.2,8.5,56)
HERD("hB",0.5,24,2.2,8.5,56)
HERD("hC",-0.5,24,2.2,8.5,56)
HERD("hD",0,22,2.2,8.5,56,me=(60,-2640))
HERD("hE",0.2,23,2.0,9,56)
HERD("hF",-0.12,20,2.0,9,56)
V3["ville2"]=lambda n,ev:L_("ville2",(200,230),("214-34*T","128-4*T","268-30*T"),("30-10*T",78,-40),52,n,ev,js=FLY("heli",176,"114",230,math.pi+math.atan2(34,30),45.3,0.06,0.1))
V3["tour2"]=lambda n,ev:L_("tour2",(62,190),("60.5-1.5*T","1.3","139-12*T"),("36","62+14*T",-60),58,n,ev,side=[["or",58.6,121,PI,16]])
# grand feu de minuit du jeu (24.12 et 31.12) : FW.party + __fwBig, le meme code que la fete
PARTY="{const W=window.__W();window.__fwBig=1;W.FW.party=900;}"
def PRER(s,sec):
  if '__SKP=1' not in s["js"]: s["js"]=s["js"]+"{const R=window.__W().renderer;if(!R.__r0){R.__r0=R.render.bind(R);R.render=function(a,b){if(window.__SKP&&window.__T0&&window.__iT!==window.__T0)return;return R.__r0(a,b);};}window.__SKP=1;}"
  a="if(window.__T0&&window.__iT!==window.__T0){window.__iT=window.__T0;window.__INIT();}"
  if s["camjs"].count(a)==1: s["camjs"]=s["camjs"].replace(a,"if(window.__T0&&window.__iT!==window.__T0&&performance.now()-window.__T0>%d){window.__T0=performance.now();window.__iT=window.__T0;window.__SKP=0;window.__INIT();}"%(sec*1000))
  else: print("PRER: pas de repere",s["camjs"].count(a))
  s["pre"]=int(sec*60)+5; return s
def FEUP(n,ev):
  s=FEU(n,ev); s["name"]="feup"; s["js"]+=PARTY; return s
V3["feup"]=FEUP
V3["cielf"]=lambda n,ev:PRER(L_("cielf",(40,60),("236-20*T","74+3*T","292-18*T"),("20-6*T","100+3*T",-40),58,n,ev,js=PARTY),7)
FWV="{const E8=window.__EX;window.__EX=()=>{E8&&E8();const F=window.__W().FW;if(F&&F.pts)F.pts.visible=true;};}"
V3["cielf"]=lambda n,ev:PRER(L_("cielf",(40,60),("252-22*T","70+3*T","318-20*T"),("10-4*T","118+3*T",-40),60,n,ev,js=FWON+PARTY+FWV),8)
if __name__=="__main__":
  out=sys.argv[1]
  run([V3[a.split(':')[0]](int(a.split(':')[1]),int((a.split(':')+['1'])[2])) for a in sys.argv[2:]],out,w=int(os.environ.get("W",1920)),h=int(os.environ.get("H",1620)))
