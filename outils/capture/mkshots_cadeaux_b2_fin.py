import sys,json
exec(open('/root/cap/h.py').read())
exec(open('/root/w/ca/lib.py').read())
exec(open('/root/w/ca2/common.py').read())
S=[SC("xs",L(("0","200","0"),("0","0","-100"),60),1,pre=2,cid="hyper")]
S.append(SC("G",UU(0)+CARU("-112",22,115.5)+L(("-122+20.5*UU","1.1","113.8"),("cx+40","6","125"),52),100,cid="hyper"))
PAN="const kk0=Math.min(1,Math.max(0,(UU-2.0)/1.1)),kk=kk0*kk0*(3-2*kk0);const tx=px+0.6+kk*(cx-px-0.6)*0.75,ty=9-2*kk,tz=135-6*kk;"
S.append(SC("C",UU(0.95)+CARU("-52",14,115.5)+CAMX+PAN+L(("px","0.9","106.0"),("tx","ty","tz"),60),190,cid="hyper"))
run(S,"/root/w/ca2/fin",1080,1920,name="ca2fin",wait=True); print("done")
