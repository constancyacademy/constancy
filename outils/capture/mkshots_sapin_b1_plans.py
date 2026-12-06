exec(open('/root/w/fe/lib.py').read())
# sapin : W.XM, W.xmasBuild, W.xmasLamps, W.GH
SAP="{const W6=window.__W();const X=W6.XM;if(X){X.off=false;X.day=7;if(!X.built){try{W6.xmasBuild();}catch(e){console.log('LOG xm '+e.message);}}if(!X.lampsDone){try{W6.xmasLamps();}catch(e){}}}}"
def CARX(x0,v,z,ry):
  return ("const W7=window.__W();const g=window.__SUVG;const cx=(%s)+(%s)*T,cz=%s;g.position.set(cx,W7.GH(cx,cz),cz);g.rotation.order='YXZ';g.rotation.y=%s;"
          "if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,%s,0,T-window.__lt);}window.__lt=T;")%(x0,v,z,ry,abs(v))
NOSUV="{const g=window.__SUVG;if(g){delete g.visible;g.visible=false;}}"
NOME="{const W6=window.__W();const m=W6.meMesh;if(m&&!m.__nm){m.__nm=1;Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}try{const r=W6.AURA&&W6.AURA.ring;if(r&&!r.__nm){r.__nm=1;Object.defineProperty(r,'visible',{configurable:true,get:()=>false,set:()=>{}});}}catch(e){}}"
P={}
# A : voiture qui fonce vers le sapin (route z 167,85, voie -x z 164,25)
P["A"]=lambda n: SHF("A",CARX(40,-14,164.25,"-Math.PI/2")+L(("cx+8.5","2.3","166.2"),("cx-22","5.5","152"),56),n,me=(60,200),extra=CARJ("hyper")+NOME)
P["A2"]=lambda n: SHF("A2",CARX(40,-14,164.25,"-Math.PI/2")+L(("cx+7","1.6","167.5"),("cx-25","8","150"),58),n,me=(60,200),extra=CARJ("hyper")+NOME)
# B : drone qui tourne autour du sapin
P["B"]=lambda n: SHF("B","const a=1.2+0.35*U;"+L(("-28+30*Math.cos(a)","9+3*U","140+30*Math.sin(a)"),("-28","12","140"),56),n,me=(60,200),extra=NOSUV+NOME)
P["B2"]=lambda n: SHF("B2","const a=1.9-0.3*U;"+L(("-28+16*Math.cos(a)","3+6*U","140+16*Math.sin(a)"),("-28","17","140"),62),n,me=(60,200),extra=NOSUV+NOME)
# C : la voiture passe devant le sapin (le cadeau à moins de 27 m)
P["C"]=lambda n: SHF("C",CARX(-8,-12,164.25,"-Math.PI/2")+L(("-40","2.0","170"),("cx","2.5","150"),60),n,me=(60,200),extra=CARJ("hyper")+NOME)
P["C2"]=lambda n: SHF("C2",CARX(-4,-12,164.25,"-Math.PI/2")+L(("-38+0.8*T","1.5","171.5"),("-24","8.5","140"),62),n,me=(60,200),people=False,extra=CARJ("hyper")+NOME)
P["C3"]=lambda n: SHF("C3",CARX(-4,-12,164.25,"-Math.PI/2")+L(("cx+6.5","1.3","169"),("cx-6","4.5","146"),60),n,me=(60,200),people=False,extra=CARJ("hyper")+NOME)
P["D"]=lambda n: SHF("D",L(("-75+4*U","3.5","171"),("-30+4*U","9","142"),55),n,me=(60,200),people=False,extra=NOSUV+NOME)
P["D2"]=lambda n: SHF("D2",L(("-6-3*U","1.8","176"),("-28","10","140"),50),n,me=(60,200),people=False,extra=NOSUV+NOME)
P["C4"]=lambda n: SHF("C4",CARX(-13,-9,164.25,"-Math.PI/2")+L(("-38+0.8*T","1.5","171.5"),("-24","8.5","140"),62),n,me=(60,200),people=False,extra=CARJ("hyper")+NOME)
P["C5"]=lambda n: SHF("C5",CARX(-14,-12,164.25,"-Math.PI/2")+L(("-64+1.5*T","1.7","167.8"),("-22","7","153"),50),n,me=(60,200),people=False,extra=CARJ("hyper")+NOME)
P["C6"]=lambda n: SHF("C6",CARX(-17,-8,164.25,"-Math.PI/2")+L(("-38+0.8*T","1.5","171.5"),("-24","8.5","140"),62),n,me=(60,200),people=False,extra=CARJ("hyper")+NOME)
NOCAR2="{const W5d=window.__W();W5d.scene.traverse(o=>{if(o.userData&&o.userData.isCar&&o!==window.__SUVG&&!o.__hid){o.__hid=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});(W5d.traffic||[]).forEach(a=>{const m=a&&a.mesh;if(m&&m!==window.__SUVG&&!m.__hid){m.__hid=1;Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
P["A3"]=lambda n: SHF("A3",NOCAR2+CARX(40,-14,164.25,"-Math.PI/2")+L(("cx+7","1.6","167.5"),("cx-25","8","150"),58),n,me=(60,200),extra=CARJ("hyper")+NOME+NOCAR2)
P["C7"]=lambda n: SHF("C7",NOCAR2+CARX(-24.5,-8,164.25,"-Math.PI/2")+L(("-38+0.8*T","1.5","171.5"),("-24","8.5","140"),62),n,me=(60,200),people=False,extra=CARJ("hyper")+NOME+NOCAR2)
