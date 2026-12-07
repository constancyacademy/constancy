import sys
exec(open('/root/w/zp/j4.py').read().split('if __name__')[0])
exec(open('/root/w/zp/ct.py').read())
NOPL="{if(window.__PL){const m=window.__PL.mesh;Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
NOLN="{const m=window.__LN;if(m)Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}"
NOFW="{const F=window.__FW;if(F&&F.pts)F.pts.visible=false;}"
Z=-52.4; RY="Math.PI/2"
EX=CARJ("gt")+CTB+NOLN+NOPL+NOME
P={}
# C1 : image 1, poursuite de nuit, caméra haute derrière la GT, citerne au 1/4
P["C1"]=lambda n: SHF("C1",NOFW+CTPOS(-150,13,Z,RY,TE="U+1.5")+GTPOS(-150-11,13,Z,TE="U+1.5")+L(("cx-7.5","3.5","cz+2.9"),("tx-0.5","1.3","cz-0.6"),50),n,dt=840,me=(-170,-70),extra=EX)
P["C1b"]=lambda n: SHF("C1b",NOFW+CTPOS(-150,13,Z,RY,TE="U+0.5")+GTPOS(-150-11,13,Z,TE="U+0.5")+L(("cx-7.5","3.5","cz+2.9"),("tx-0.5","1.3","cz-0.6"),50),n,dt=840,me=(-170,-70),extra=EX)
# C2 : au ras de la route, roues arrière, étincelles et flaques
P["C2"]=lambda n: SHF("C2",NOFW+CTPOS(-150,13,Z,RY,TE="U+3")+GTPOS(-150-11,13,Z,TE="U+3")+L(("tx-10.5+0.8*U","0.45","cz+3.6"),("tx-3.5","0.9","cz"),64),n,dt=840,me=(-170,-70),extra=EX)
# C3 : vue du capot, la GT se rapproche (16 m -> 10 m)
P["C3"]=lambda n: SHF("C3",NOFW+CTPOS(-140,13,Z,RY,TE="U+2")+GTPOS(-140-17-2*4,17,Z,TE="U+2")+L(("cx-6.5","1.9","cz+0.4"),("tx","1.5","cz"),54),n,dt=840,me=(-170,-70),extra=EX)
P["C3b"]=lambda n: SHF("C3b",NOFW+CTPOS(-140,13,Z,RY,TE="U+2")+GTPOS(-140-14-6*2,19,Z,TE="U+2")+L(("cx-6.5","3.1","cz-2.2"),("tx-2","1.5","cz+0.3"),50),n,dt=840,me=(-170,-70),extra=EX)
# C4 : la citerne pile, vue de devant à droite, la GT s'arrête derrière
P["C4"]=lambda n: SHF("C4",NOFW+CTPOS(-150,13,Z,RY,TS=3.6,DB=0.9,TE="U+3")+GTPOS(-150-11,13,Z,TS=3.7,DB=1.0,TE="U+3")+L(("-150+13*3.6+13*0.45+15-0.7*U","1.6","cz+3.4-0.2*U"),("tx-2.5","1.5","cz+0.6"),52),n,dt=840,me=(-170,-70),extra=EX)
P["C4b"]=lambda n: SHF("C4b",NOFW+CTPOS(-150,13,Z,RY,TS=3.6,DB=0.9,TE="U+3")+GTPOS(-150-11,13,Z,TS=3.7,DB=1.0,TE="U+3")+L(("-150+13*3.6+13*0.45+16-0.7*U","2.0","cz+2.6-0.2*U"),("tx+0.5","1.5","cz-0.6"),50),n,dt=840,me=(-170,-70),extra=EX)
if __name__=="__main__":
  names=sys.argv[1].split(','); out=sys.argv[2]; ns=[int(v) for v in sys.argv[3].split(',')]; w=int(sys.argv[4]); fps=int(sys.argv[5]) if len(sys.argv)>5 else 60
  S=[P[nm](n) for nm,n in zip(names,ns)]
  if fps!=60:
    for s in S: s["fps"]=fps; s["pre"]=1
  run(S,out,w,w*16//9,wait=(w<1000),name='j_'+out.split('/')[-1])
  print("ok")
