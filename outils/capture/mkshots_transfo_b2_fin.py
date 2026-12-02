exec(open('/root/w/tf/lib.py').read())
X,Z=84,-11.35; R=0
XS="const W9=window.__W();if(W9.TF.on&&!W9.TF.boom&&Math.random()<0.5)W9.tfSpark(2,4.5,1.2);if(W9.TF.on&&W9.TF.boom&&!window.__xb){window.__xb=1;W9.tfSpark(80,15,2.2);}"
S={}
S["S1"]=(L(("%f+(-6.5+0.5*T)"%X,2.0,"%f+2.5"%Z),(X,8.0,Z),44),1.0,100,60)
S["K2"]=(L(("%f+(-11+1.0*T)"%X,1.0,"%f+4"%Z),(X,7.3,Z),50),2.25,150,120)
S["L2"]=(L(("%f+(-26+12*T)"%X,"0.7+0.2*T","%f+5"%Z),(X,6.0,Z),56),6.0,90,60)
S["L1"]=(L(("%f+(-26+12*T)"%X,"0.7+0.2*T","%f+5"%Z),(X,6.0,Z),56),6.0,100,60)
names=sys.argv[2].split(',')
shots=[]
for k in names:
  b,t0,n,fps=S[k]; sh=MKT(k,(XS if k!="L2" else "")+b,X,Z,R,t0); sh["js"]+=";window.__xb=0;"; sh["fps"]=fps; sh["n"]=n; shots.append(sh)
print(run(shots,sys.argv[1],w=1080,h=1920,wait=False))
