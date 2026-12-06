exec(open('/root/w/lx/plans.py').read())
F=FL("0x5a5560","0.05")
S=[SHX("xs",L(("0","400","0"),("0","0","-100"),60),1,pre=2,car=False,wait=4000)]
S.append(SHX("E",F+"const u=Math.min(1,Math.max(0,T-0.517)/2.2),e=u*u*(3-2*u),s=Math.max(0,(e-0.30)/0.70);"+LLT(("0","1.6-3.6*e","-3+30*e"),("0","1.2-170*s*s","10+40*e"),66),150,car=False))
S.append(SHX("C4",F+LLT(("8.9-0.9*T","0.75","1.3+0.4*T"),("8.6-0.9*T","0.3","14"),62),66,car=False))
S.append(SHX("A4",CH("T",x0=-194,back=10,h=1.9,ty=85),234))
run(S,"/root/w/lx/finb2",1080,1920,name="lxfinb2",wait=False); print("queued")
