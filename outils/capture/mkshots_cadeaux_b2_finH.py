import sys,json
exec(open('/root/cap/h.py').read())
exec(open('/root/w/ca/lib.py').read())
exec(open('/root/w/ca2/common.py').read())
S=[SC("xs",L(("0","200","0"),("0","0","-100"),60),1,pre=2,cid="hyper")]
MIX="const cpx=-122+20.5*UU,cpy=1.1,cpz=113.8;const n=(a,b,c)=>{const l=Math.hypot(a,b,c);return [a/l,b/l,c/l];};const d1=n(cx+2-cpx,1.0-cpy,115.5-cpz),d2=n(-28-cpx,7-cpy,140-cpz);const dd=[d1[0]*0.5+d2[0]*0.5,d1[1]*0.35+d2[1]*0.65+0.05,d1[2]*0.5+d2[2]*0.5];"
S.append(SC("H",UU(0.15)+CARU("-112",22,115.5)+MIX+L(("cpx","cpy","cpz"),("cpx+dd[0]*30","cpy+dd[1]*30","cpz+dd[2]*30"),52),160,cid="hyper"))
run(S,"/root/w/ca2/finH",1080,1920,name="ca2finH",wait=True); print("done")
