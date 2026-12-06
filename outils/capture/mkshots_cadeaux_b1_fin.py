exec(open('/root/w/ca/lib.py').read())
S=[SC("xs",L(("0","200","0"),("0","0","-100"),60),1,pre=2)]
S.append(SC("A3","const TT=Math.max(0,T-0.517)*0.42;const k=Math.min(1,TT/2.3),e=1-(1-k)*(1-k)*(1-k);"+L(("-2-11*e","21-17.5*e","138+3*e"),("-28+1*e","1.0+1.4*e","140+1*e"),60),108))
S.append(SC("B2","const a=-0.2+0.33*Math.max(0,T-0.517);"+L(("-28+15*Math.cos(a)","14","140+15*Math.sin(a)"),("-28","0.5","140"),55),100))
run(S,"/root/w/ca/finA3",1080,1920,name="cafinA3",wait=True); print("done")
exec(open('/root/w/ca/lib.py').read())
S=[SC("xs",L(("0","200","0"),("0","0","-100"),60),1,pre=2)]
S.append(SC("B3",L(("-47+2.2*T","1.4","124.5+1.6*T"),("-28","4.2","140"),58),90))
run(S,"/root/w/ca/finB3",1080,1920,name="cafinB3",wait=True); print("done")
exec(open('/root/w/ca/lib.py').read())
S=[SC("xs",L(("0","200","0"),("0","0","-100"),60),1,pre=2,cid="minuit")]
S.append(SC("A",AD().replace('CARXT("8"','CARXT("-2"') if False else CARXT("-2",-16,164.25,"-Math.PI/2")+AD().split("const k=")[0][len(CARXT("8",-16,164.25,"-Math.PI/2")):]+"const k=Math.min(1,T/1.7),e=1-(1-k)*(1-k);"+L(("-6-12*e","24-20.5*e","176-22*e"),("-28+2*e","1.0+1.5*e","142+5*e"),60),132,cid="minuit"))
S.append(SC("B",GO(a0="0.95",w="0.25",r="15",h="1.5",fov=52),96))
S.append(SC("C",C(),204,cid="minuit"))
run(S,"/root/w/ca/fin",1080,1920,name="cafin",wait=False); print("queued")
