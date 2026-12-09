# devineprix_b3 : A3 = montée le long de la façade (garder), V8 = vue sur la mer depuis la baie (garder, V6/V7 avaient des montants qui passent)
exec(open('/root/w/dp/lib.py').read())
S=[EXT("A3",L(("0","40+55*T","20"),("28","110+55*T","-28"),72),n=102,t="T"),
   INT("V6",LLT(("-7+3.2*T","1.8","9.55"),("-150+20*T","-60","200"),64),n=80,t="T")]
run(S,"/root/w/dp/fin",1080,1920,name="dpfin3",wait=False); print('ok')
exec(open('/root/w/dp/lib.py').read())
S=[INT("V8",LLT(("-1.75+0.9*T","1.9","9.5"),("-150+30*T","-50","200"),62),n=80,t="T")]
run(S,"/root/w/dp/fin",1080,1920,name="dpfin5",wait=False); print('ok')
