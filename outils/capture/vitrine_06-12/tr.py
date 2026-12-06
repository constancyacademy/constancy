import sys
exec(open('/root/w/vi/lib.py').read())
NOPOL=""
NOCAR2="{const W5d=window.__W();W5d.scene.traverse(o=>{if(o.userData&&o.userData.isCar&&o!==window.__SUVG&&!o.__hid){o.__hid=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});(W5d.traffic||[]).forEach(a=>{const m=a&&a.mesh;if(m&&m!==window.__SUVG&&!m.__hid){m.__hid=1;Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
NOME="{const W6=window.__W();const m=W6.meMesh;if(m&&!m.__nm){m.__nm=1;Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}try{const r=W6.AURA&&W6.AURA.ring;if(r&&!r.__nm){r.__nm=1;Object.defineProperty(r,'visible',{configurable:true,get:()=>false,set:()=>{}});}}catch(e){}}"
NOSUVA="{['__SUVG','__CN','__CO'].forEach(k=>{const g=window[k];if(g){g.visible=false;}});}"
def CARO(cid,key):
  return ("{const W9=window.__W();if(!window.%s){const g=W9.makeCar(W9.CARS.find(c=>c.id=='%s'));W9.scene.add(g);window.%s=g;}['__CN','__CO'].forEach(k=>{if(window[k]&&k!=='%s')window[k].visible=false;});const g=window.%s;if(!g.parent)W9.scene.add(g);delete g.visible;g.visible=true;window.__SUVG=g;window.__lt=null;}")%(key,cid,key,key,key)
def CARX(x0,v,z,ry):
  return ("const W7=window.__W();const g=window.__SUVG;const cx=(%s)+(%s)*U,cz=%s;g.position.set(cx,W7.GH(cx,cz),cz);g.rotation.order='YXZ';g.rotation.y=%s;"
          "if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,%s,0,T-window.__lt);}window.__lt=T;")%(x0,v,z,ry,abs(v))
REXPRE="const W6r=window.__W();const g6=W6r.REX.d.g;const P=(g6.position.lengthSq()>1)?g6.position:new THREE.Vector3(W6r.REX.d.cx,W6r.GH(W6r.REX.d.cx,W6r.REX.d.cz),W6r.REX.d.cz);"
def polp(a0,dphi,rad,h,ty,fov=55):
  return "W6r.REX.d.a=(%s)+W6r.REX.d.s*T;const d6=W6r.REX.d;const A=(%s)+(%s);const cxx=d6.cx+Math.cos(A)*(%s),czz=d6.cz+Math.sin(A)*(%s);return {p:[cxx,P.y+(%s),czz],t:[P.x,P.y+(%s),P.z],fov:%s};"%(a0,a0,dphi,rad,rad,h,ty,fov)
P={}
P["S1"]=lambda n: SHF("S1",CARNAT("94.6-24*U","24")+"const kq=Math.max(0,Math.min(1,(U-1.0)/1.3)),k2=kq*kq*(3-2*kq);const ax=cx+fx*40,ay=cy+5.5,az=cz+fz*40;return {p:[cx-fx*9,cy+1.7+1.0*U,cz-fz*9],t:[11.93*(1-k2)+ax*k2,8.2*(1-k2)+ay*k2,-676*(1-k2)+az*k2],fov:58};",n,pre=6,me=(40,-600),extra=NOSUVA+CARN()+NATJS+NOME+NOCAR2)
P["S2"]=lambda n: SHF("S2",NOCAR2+CARX(-68,-10,-115.5,"-Math.PI/2")+L(("cx-11.5+0.8*U","2.0","-112.6"),("cx","2.6","-115.5"),56),n,pre=6,me=(-70,-104),extra=NOSUVA+CARO("or","__CO")+NOME+NOCAR2)
P["S2b"]=lambda n: SHF("S2b",NOCAR2+CARX(-68,-10,-115.5,"-Math.PI/2")+L(("cx-7.2+0.5*U","1.35","-111.6"),("cx+0.5","1.5","-115.5"),56),n,pre=6,me=(-70,-104),extra=NOSUVA+CARO("or","__CO")+NOME+NOCAR2)
P["S8b"]=lambda n: SHF("S8b",NOCAR2+CARX(-75,22,-52.4,"Math.PI/2")+L(("-14","0.9","-54.8"),("-60","1.4","-52.8"),50),n,pre=6,me=(-30,-62),extra=NOSUVA+CARN()+NOME+NOCAR2)
P["S3"]=lambda n: SHF("S3","window.__UI=1.0;"+BW([(45,165,-5,-0.25,"__b1",PK,GD,260,58,6.0,0,11),(10,190,-40,0.4,"__b2",CY,VI,260,58,6.0,0,11),(70,150,-45,1.0,"__b3",GD,PK,270,60,6.2,0,11),(25,205,10,1.6,"__b4",VI,GD,260,58,6.0,0,11),(55,180,-20,2.1,"__b5",PK,CY,260,58,6.0,0,11)])
    +L(("110-6*U","70+16*U","170"),("30","120+8*U","-25"),60),n,pre=30,me=(60,120),extra=NOSUVA+NOME)
P["S4"]=lambda n: SHF("S4",L(("-880-25*U","118-3*U","-1480-30*U"),("-1180-25*U","40","-1800"),60),n,pre=6,dt=690,me=(-900,-1500),extra=NOSUVA+NOME)
P["S5"]=lambda n: SHF("S5",REXPRE+polp(1.0,0.97,60.5,9,23,74),n,pre=6,me=(-28,-2700),extra=NOSUVA+NOME)
P["S6"]=lambda n: SHF("S6",L(("-1150-40*U","135-8*U","345"),("-1480-40*U","0","330"),62),n,pre=6,me=(-1300,330),extra=NOSUVA+NOME)
P["S7"]=lambda n: SHF("S7","window.__UI=1.0;"+BW([(-560,96,-80,0.2,"__b1",CY,VI,190,46,3.0,0,8),(-590,92,-36,0.6,"__b2",GD,RD,190,46,3.0,0,8),(-566,90,-58,0.99,"__b3",PK,GD,210,50,3.3,0,9),(-552,98,-38,1.5,"__b4",VI,GD,190,46,3.0,0,8),(-588,100,-76,1.9,"__b5",CY,PK,190,46,3.0,0,8)])
    +L(("-490-4*U","70-1*U","-44-1.5*U"),("-575","62","-56"),58),n,pre=30,me=(-470,-56),extra=NOSUVA+NOME)
P["S8"]=lambda n: SHF("S8",NOCAR2+CARX(-88,18,-52.4,"Math.PI/2")+L(("-22","0.8","-50.2"),("-50","1.2","-53"),52),n,pre=6,me=(-30,-62),extra=NOSUVA+CARN()+NOME+NOCAR2)
names=sys.argv[1].split(','); ns=[int(x) for x in sys.argv[2].split(',')]; D=int(sys.argv[3]); out=sys.argv[4]
for nm,n in zip(names,ns):
  S=[SHF("x"+nm,L(("0","200","0"),("0","0","-100"),60),1,pre=2,me=(40,-600)),P[nm](n)]
  if nm=="S5": S.insert(1,P[nm](1)); S[1]["name"]="w5"
  run(S,out,D,D,name="tr_"+nm,wait=False)
print("queued")
