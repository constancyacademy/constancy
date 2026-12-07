import sys
exec(open('/root/w/zp/j4.py').read().split('if __name__')[0])
exec(open('/root/w/zp/ct.py').read())
NOPL="{if(window.__PL){const m=window.__PL.mesh;Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
NOLN="{const m=window.__LN;if(m)Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}"
NOFW="{const F=window.__FW;if(F&&F.pts)F.pts.visible=false;}"
# flaque qui s'étale sous l'arrière une fois arrêtée + nez qui plonge au freinage
PB=("{const X5=window.__X();if(!window.__PB){const m=new THREE.Mesh(new THREE.CircleGeometry(1,28),new THREE.MeshBasicMaterial({color:0x6b5a3a,transparent:true,opacity:0.6,depthWrite:false}));m.rotation.x=-Math.PI/2;m.renderOrder=1;X5.scene.add(m);window.__PB=m;}}")
def CTPOS2(*a,**k):
  s=CTPOS(*a,**k)
  s+=("{const _e=Tc-_TS;let pa=0;if(_e>0&&_e<=_DB){pa=0.032*Math.min(1,_e/0.15);}else if(_e>_DB){const r=_e-_DB;pa=0.032*Math.exp(-r*5)*Math.cos(r*13);}gC.rotation.x=pa;"
      "const pb=window.__PB;const ps=_e<=0?0:Math.min(3.2,0.5+1.3*Math.max(0,_e-0.2));if(ps<=0){pb.visible=false;}else{pb.visible=true;const bx=tx-_D*3.6;pb.position.set(bx,W8c.GH(bx,tz)+0.05,tz+0.2);pb.scale.set(ps,ps*0.75,1);}}")
  return s
Z=-52.4; RY="Math.PI/2"
EX=CARJ("gt")+CTB+PB+NOLN+NOPL+NOME
P={}
# C1 : image 1, citerne de 3/4 arrière (cuve + cabine), GT derrière, caméra côté voie d'en face
P["C1"]=lambda n: SHF("C1",NOFW+CTPOS2(-150,13,Z,RY,TE="U+1.5")+GTPOS(-150-9,13,Z-2.2,TE="U+1.5")+L(("cx-6.5","2.4","cz-3.2"),("tx-1","3.0","-53.4"),56),n,dt=840,me=(-170,-70),extra=EX)
# C2 : au ras du sol, roues arrière et étincelles, caméra qui vise haut
P["C2"]=lambda n: SHF("C2",NOFW+CTPOS2(-150,13,Z,RY,TE="U+3")+GTPOS(-150-11,13,Z,TE="U+3")+L(("tx-9+0.8*U","0.5","cz-3.6"),("tx-1.5","3.8","cz"),62),n,dt=840,me=(-170,-70),extra=EX)
# C3 : derrière la GT, décalé : la GT se rapproche, cuve vue de biais
P["C3"]=lambda n: SHF("C3",NOFW+CTPOS2(-140,13,Z,RY,TE="U+2")+GTPOS(-140-17-2*4,17,Z,TE="U+2")+L(("cx-6","2.4","cz-1.0"),("tx-2","1.2","cz+0.3"),54),n,dt=840,me=(-170,-70),extra=EX)
# C4 : freinage vu de côté (caméra qui accompagne), nez qui plonge, étincelles qui s'arrêtent
P["C4"]=lambda n: SHF("C4",NOFW+CTPOS2(-150,13,Z,RY,TS=3.6,DB=0.9,TE="U+3.1")+GTPOS(-150-11,13,Z,TS=3.7,DB=1.0,TE="U+3.1")+L(("tx-5.5","1.3","cz-10.5"),("tx+0.3","3.2","cz"),66),n,dt=840,me=(-170,-70),extra=EX)
# C5 : citerne arrêtée, flaque qui s'étale, lente orbite de 3/4 avant vers le côté, GT garée derrière
P["C5"]=lambda n: SHF("C5",NOFW+CTPOS2(-150,13,Z,RY,TS=3.6,DB=0.9,TE="U+4.6")+GTPOS(-150-11,13,Z,TS=3.7,DB=1.0,TE="U+4.6")+"const an=0.42+0.10*U;"+L(("tx+17*Math.cos(an)","2.6","cz-17*Math.sin(an)"),("tx-0.6","1.4","cz"),52),n,dt=840,me=(-170,-70),extra=EX)
P["C4b"]=lambda n: SHF("C4b",NOFW+CTPOS2(-150,13,Z,RY,TS=3.6,DB=0.9,TE="U+3.1")+GTPOS(-150-11,13,Z,TS=3.7,DB=1.0,TE="U+3.1")+L(("tx-4.5","1.4","cz-10.5"),("tx+0.2","3.0","cz"),80),n,dt=840,me=(-170,-70),extra=EX)
P["C5b"]=lambda n: SHF("C5b",NOFW+CTPOS2(-150,13,Z,RY,TS=3.6,DB=0.9,TE="U+4.6")+GTPOS(-150-11,13,Z,TS=3.7,DB=1.0,TE="U+4.6")+"const an=0.50+0.04*U;"+L(("tx+14*Math.cos(an)","2.0","cz-14*Math.sin(an)"),("tx-1.2","1.9","cz"),54),n,dt=840,me=(-170,-70),extra=EX)
if __name__=="__main__":
  names=sys.argv[1].split(','); out=sys.argv[2]; ns=[int(v) for v in sys.argv[3].split(',')]; w=int(sys.argv[4]); fps=int(sys.argv[5]) if len(sys.argv)>5 else 60
  S=[P[nm](n) for nm,n in zip(names,ns)]
  if fps!=60:
    for s in S: s["fps"]=fps; s["pre"]=1
  run(S,out,w,w*16//9,wait=False,name='j_'+out.split('/')[-1])
  print("ok")
