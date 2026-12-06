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
NOME="{const W6=window.__W();const m=W6.meMesh;if(m&&!m.__nm){m.__nm=1;Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}try{const r=W6.AURA&&W6.AURA.ring;if(r&&!r.__nm){r.__nm=1;Object.defineProperty(r,'visible',{configurable:true,get:()=>false,set:()=>{}});}}catch(e){}}"
HNEAR2="{const W6=window.__W(),F=W6.FAIR;[...(F.people||[]),...(F.walkers||[])].forEach(p=>{const o=p.h||p.mesh||p.m||p;if(o&&o.position&&o.position.x>-475&&Math.abs(o.position.z+50)<5&&!o.__hn2){o.__hn2=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
P["A3"]=lambda n: SHF("A3",BW([(-555,118,-74,0.2,"__b1",CY,VI,200,46,3.2),(-596,98,-40,0.6,"__b2",GD,RD,200,46,3.2),(-578,104,-60,0.99,"__b3",PK,GD,240,50,3.5),(-560,112,-42,1.5,"__b4",VI,GD,200,46,3.2),(-592,120,-72,1.9,"__b5",CY,PK,200,46,3.2)])
    +L(("-498-5*U","66-1.5*U","-38-2*U"),("-575","70","-56"),55),n,extra=NOPOL+NOME)
P["B3"]=lambda n: SHF("B3",BW([(-575,105,-56,-0.3,"__b1",PK,GD,200,46,3.3),(-555,118,-75,0.35,"__b2",CY,VI,200,46,3.2),(-596,98,-40,0.95,"__b3",GD,PK,200,46,3.2)])
    +L(("-464-2*U","3.6","-50-0.3*U"),("-575","40","-58"),58),n,me=(-470,-56),extra=NOPOL+NOME+HNEAR2)
P["D2"]=lambda n: SHF("D2",BW([(-385,58,-62,-0.45,"__b1",PK,GD,220,48,3.4),(-365,72,-92,-0.3,"__b2",CY,VI,200,46,3.2),(-400,66,-30,0.5,"__b3",GD,RD,200,46,3.2),(-375,62,-75,1.1,"__b4",PK,CY,200,46,3.2)])
    +L(("-304-1.5*U","1.3+0.15*U","-52"),("-318","7.5","-44"),68),n,me=(-318,-50),extra=NOPOL+NOME)
P["A4"]=lambda n: SHF("A4","window.__UI=1.0;"+BW([(-560,96,-80,0.2,"__b1",CY,VI,190,46,3.0,0,8),(-590,92,-36,0.6,"__b2",GD,RD,190,46,3.0,0,8),(-566,90,-58,0.99,"__b3",PK,GD,210,50,3.3,0,9),(-552,98,-38,1.5,"__b4",VI,GD,190,46,3.0,0,8),(-588,100,-76,1.9,"__b5",CY,PK,190,46,3.0,0,8)])
    +L(("-508-4*U","75-1*U","-48-1.5*U"),("-575","66","-56"),56),n,extra=NOPOL+NOME)
if __name__=="__main__":
  names=sys.argv[1].split(','); out=sys.argv[2]; ns=[int(v) for v in sys.argv[3].split(',')]; w=int(sys.argv[4]) if len(sys.argv)>4 else 1080
  S=[P[nm](n) for nm,n in zip(names,ns)]
  run(S,out,w,w*16//9,wait=False,name='j_'+names[0]+'_'+str(len(names)))
  print("job envoyé")
