exec(open('/root/w/dc/lib.py').read())
import sys
which=sys.argv[1].split(','); out=sys.argv[2]
X,Z=-426.0,-20.0
Z1=float(os.environ.get("Z1","-2"))
HIDEX="{const W6=window.__W();const hid=o=>{if(o&&!o.__hh){o.__hh=1;Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}};[window.__SC,window.__BAG,window.__MOTO,window.__TX2,window.__PC].forEach(hid);window.__CK=null;}"
S={}
S["D1b"]=(C(R("4.6-0.25*T","1.2+0.35*T","1.05"),R("0","0","1.35"),52),RUN(X,Z1,0.0)+HIDEX,0.5,138)
S["D1c"]=(C(R("4.6-0.25*T","-1.2-0.35*T","1.05"),R("0","0","1.35"),52),RUN(-431.0,-34.0,0.0)+HIDEX,0.5,138)
S["D2b"]=(C(R("0.3","-6.2","1.5"),R("0.4","0","1.3"),56),RUN(X,Z+12,0.0)+HIDEX,0.5,84)
S["D2c"]=(C(R("0.3","-6.2","1.5"),R("0.4","0","1.3"),56),RUN(X,40.0,0.0)+HIDEX,0.5,84)
S["D2d"]=(C(R("3.8-0.2*T","-2.6","1.7"),R("0","0","1.3"),54),RUN(-431.0,-45.0,0.0)+HIDEX,0.5,84)
S["D3c"]=(C(R("-5.2-0.2*T","0.9","2.4+0.1*T"),R("3.5","0","1.2"),56),RUN(X+1.0,Z+20,0.0)+HIDEX,0.5,108)
S["D3d"]=(C(R("-5.2-0.2*T","0.9","2.4+0.1*T"),R("3.5","0","1.2"),56),RUN(-430.0,-36.0,0.0)+HIDEX,0.5,108)
S["D3b"]=(C(R("-5.2-0.2*T","0.9","2.4+0.1*T"),R("3.5","0","1.2"),56),RUN(X,Z+20,0.0)+HIDEX,0.5,108)
sh=[]
for k in which:
  k,_,nn=k.partition(":"); b,st,o,n=S[k]; n=int(nn) if nn else n
  sh.append(MKC(k,b,st,n=n,o=o,pre=3,fps=60))
print(run(sh,out,w=1080,h=1920,wait=True))
