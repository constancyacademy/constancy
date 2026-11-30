exec(open('/root/w/de/lib2.py').read())
import sys
which=sys.argv[1].split(','); out=sys.argv[2]
NOPED=("{const W6=window.__W();W6.scene.traverse(o=>{const u=o.userData;if(u&&(u.q||u.lL||u.headB)&&o!==W6.meMesh&&o!==W6.VOIS.man&&!o.__hp){let p=o.parent,keep=false;while(p){if(p===W6.meMesh||p===W6.VOIS.man)keep=true;p=p.parent;}if(!keep){o.__hp=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}}});}")
MXs,MLs=SB+2.2,-4.4
S={}
S["P1d"]=(C(R("3.4","-1.5-0.3*T","1.5-0.05*T"),R("0","-0.4","1.3"),58),SETUP(carry=1,pile=1,placed=2,ms=-9,fwd=0.1),0.5,138)
S["P2d"]=(C(Wd("1.6","-0.95","0.45"),("me.x+DX*0.6","my+1.05","me.z+DZ*0.6"),62),SETUP(carry=1,pile=1,placed=2,ms=-6.5,fwd=0.1),0.5,96)
S["P4b"]=(C(Wd("%f+4.6*Math.cos(0.35+0.32*T)"%MXs,"0.6+1.0*T*0","%f-4.6*Math.sin(0.35+0.32*T)"%MLs).__class__((Wd("%f+4.6*Math.cos(0.35+0.32*T)"%MXs,"%f+4.6*Math.sin(0.35+0.32*T)"%MLs,"1.15"))),Wd("%f"%MXs,"%f"%MLs,"0.7"),50),SETUP(carry=0,pile=0,placed=4,ms=SB-0.8,fwd=0,moto=1),0.3,96)
S["P5e"]=(C(Wd("%f-0.5-0.2*T"%SB,"-7.4+0.3*T","1.75"),Wd("%f-0.2"%SB,"-1.4","0.95"),64),SETUP(carry=0,pile=0,placed=4,ms=SB-1.6,ml=-2.3,mh=HME+0.35,fwd=0),0.3,96)
S["P2e"]=(C(Wd("1.6","-0.95","0.45"),("me.x+DX*0.6","my+1.05","me.z+DZ*0.6"),62),SETUP(carry=1,pile=1,placed=2,ms=-6.5,fwd=0.1)+NOPED,0.5,96)
S["P5f"]=(C(Wd("%f-1.2-0.15*T"%SB,"-4.4+0.2*T","1.35"),Wd("%f-0.6"%SB,"-1.0","0.85"),58),SETUP(carry=0,pile=0,placed=4,ms=SB-2.0,ml=-2.6,mh=HME+0.35,fwd=0,vs=SB+0.6,vl=-1.5),0.3,96)
S["P3d"]=(C(R("-3.5","-1.3","2.3-0.3*T"),R("2.5","0.2","0.9"),58),SETUP(carry=1,pile=1,placed=2,ms=-1.5,fwd=0.1,stop=1.25)+NOPED,0.3,90)
sh=[MKD("X",S["P5e"][0],S["P5e"][1],n=1,o=0.2,fps=60)]
for k in which:
  b,st,o,n=S[k]; sh.append(MKD(k,b,st,n=n,o=o,pre=3,fps=60))
print(run(sh,out,w=1080,h=1920,wait=False))
