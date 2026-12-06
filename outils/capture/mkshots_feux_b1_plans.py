exec(open('/root/w/fe/lib.py').read()); exec(open('/root/w/fe/pol.py').read())
P={}
SZ=3.2
P["A"]=lambda n: SHF("A",BW([(-580,98,-62,-0.2,"__b1",PK,GD,180,44,SZ),(-556,114,-44,0.5,"__b2",CY,VI,180,44,SZ),(-596,90,-72,1.0,"__b3",GD,PK,180,44,SZ),(-566,122,-82,1.55,"__b4",RD,GD,180,44,SZ)])
    +L(("-500-4*U","4+0.8*U","-44-5*U"),("-575","66+3*U","-56"),58),n,extra=NOPOL)
P["B"]=lambda n: SHF("B",BW([(-560,95,-62,-0.3,"__b1",PK,GD,180,44,SZ),(-586,108,-44,0.45,"__b2",CY,PK,180,44,SZ),(-545,88,-78,1.1,"__b3",GD,VI,180,44,SZ),(-575,118,-58,1.7,"__b4",PK,CY,180,44,SZ)])
    +L(("-417-2.5*U","4.4","-55.5"),("-500-2.5*U","24","-57"),62),n,me=(-450,-56),extra=NOPOL)
P["C"]=lambda n: SHF("C",BW([(-575,100,-56,-0.2,"__b1",PK,GD,210,46,3.4),(-555,118,-75,0.05,"__b2",GD,PK,210,46,3.4),(-598,92,-38,0.25,"__b3",PK,GD,210,46,3.4),(-570,130,-60,0.45,"__b4",GD,PK,210,46,3.4),(-590,112,-78,0.65,"__b5",PK,GD,210,46,3.4),(-552,96,-42,0.85,"__b6",GD,PK,210,46,3.4),(-582,140,-48,1.05,"__b7",PK,GD,210,46,3.4)])
    +L(("-515","3+5*U","-30"),("-575","72+8*U","-56"),64),n,extra=NOPOL)
P["D"]=lambda n: SHF("D",POLX(-52,10,-52.4)+"const ccx=-52+10*T;"+L(("-47+8*T","1.15","-60.2"),("ccx-0.5","1.0","-52.4"),50),n,me=(-30,-62),extra=POL)
P["A2"]=lambda n: SHF("A2",BW([(-580,112,-66,0.1,"__b4",VI,GD,190,44,SZ),(-575,94,-56,0.55,"__b1",PK,GD,230,46,3.4),(-560,108,-40,1.25,"__b2",CY,PK,200,44,SZ),(-590,100,-74,1.75,"__b3",GD,RD,200,44,SZ)])
    +L(("-505-4*U","5+0.6*U","-49-3*U"),("-575","66+2*U","-56"),58),n,extra=NOPOL)
HNEAR="{const W6=window.__W(),F=W6.FAIR;[...(F.people||[]),...(F.walkers||[])].forEach(p=>{const o=p.h||p.mesh||p.m||p;if(o&&o.position&&o.position.x>-446&&!o.__hn){o.__hn=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
P["B2"]=lambda n: SHF("B2",BW([(-560,95,-62,-0.3,"__b1",PK,GD,180,44,SZ),(-586,108,-44,0.45,"__b2",CY,PK,180,44,SZ),(-545,88,-78,1.1,"__b3",GD,VI,180,44,SZ),(-575,118,-58,1.7,"__b4",PK,CY,180,44,SZ)])
    +L(("-417-2.5*U","4.4","-55.5"),("-500-2.5*U","24","-57"),62),n,me=(-450,-56),extra=NOPOL+HNEAR)
if __name__=="__main__":
  names=sys.argv[1].split(','); out=sys.argv[2]; ns=[int(v) for v in sys.argv[3].split(',')]; w=int(sys.argv[4]) if len(sys.argv)>4 else 1080
  S=[P[nm](n) for nm,n in zip(names,ns)]
  run(S,out,w,w*16//9,wait=False)
  print("job envoyé")
