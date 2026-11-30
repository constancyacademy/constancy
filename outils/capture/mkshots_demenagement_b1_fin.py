exec(open('/root/w/de/lib2.py').read())
import sys
which=sys.argv[1].split(','); out=sys.argv[2]
S={}
S["P1"]=(C(R("4.0","-2.3-0.35*T","0.95-0.1*T"),R("0","-0.5","1.5"),60),SETUP(carry=1,pile=1,placed=2,ms=-9,fwd=0.1),0.5,138)
S["P1c"]=(C(R("3.4","-1.5-0.3*T","1.5-0.05*T"),R("0","-0.4","1.3"),58),SETUP(carry=1,pile=1,placed=2,ms=-9,fwd=0.1),0.5,138)
S["P2c"]=(C(Wd("1.6","-0.95","0.45"),("me.x+DX*0.6","my+1.05","me.z+DZ*0.6"),62),SETUP(carry=1,pile=1,placed=2,ms=-6.5,fwd=0.1),0.5,96)
S["P5b"]=(C(Wd("%f+0.2-0.25*T"%SB,"-6.6+0.35*T","1.7"),Wd("%f+0.1"%SB,"-1.3","1.0"),50),SETUP(carry=0,pile=0,placed=4,ms=SB-1.1,ml=-2.1,fwd=0),0.3,96)
S["P5c"]=(C(Wd("%f-0.4-0.25*T"%SB,"-6.4+0.35*T","1.65"),Wd("%f-0.25"%SB,"-1.4","1.0"),56),SETUP(carry=0,pile=0,placed=4,ms=SB-1.2,ml=-2.2,mh=HME+0.35,fwd=0),0.3,96)
S["P5d"]=(C(Wd("%f-0.2-0.2*T"%SB,"-7.0+0.3*T","1.65"),Wd("%f+0.1"%SB,"-1.4","1.0"),64),SETUP(carry=0,pile=0,placed=4,ms=SB-1.2,ml=-2.2,mh=HME+0.35,fwd=0),0.3,96)
S["P2"]=(C(R("0.8+0.2*T","-3.4","1.25"),R("1.6","0","1.15"),54),SETUP(carry=1,pile=1,placed=2,ms=-5,fwd=0.1),0.5,90)
S["P3"]=(C(R("-3.5","-1.3","2.3-0.3*T"),R("2.5","0.2","0.9"),58),SETUP(carry=1,pile=1,placed=2,ms=-1.5,fwd=0.1,stop=1.25),0.3,90)
S["P4"]=(C(Wd("%f+6.2-0.9*T"%SB,"-3.0-0.35*T","1.05"),Wd("%f+2.2"%SB,"-4.4","0.75"),52),SETUP(carry=0,pile=0,placed=4,ms=SB-0.8,fwd=0,moto=1),0.3,96)
S["P5"]=(C(Wd("%f-3.6+0.45*T"%SB,"-3.4+0.2*T","1.55"),Wd("%f+0.4"%SB,"-0.9","0.95"),56),SETUP(carry=0,pile=0,placed=4,ms=SB-0.9,ml=-1.9,fwd=0),0.3,96)
sh=[MKD("X",S["P5"][0],S["P5"][1],n=1,o=0.2,fps=60)]
for k in which:
  b,st,o,n=S[k]; sh.append(MKD(k,b,st,n=n,o=o,pre=3,fps=60))
print(run(sh,out,w=1080,h=1920,wait=False))
