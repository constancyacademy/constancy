exec(open('/home/claude/rushes/outils/capture/mkshots_milliardaires_b1.py').read())
b=ring(90,0,0)+L(("%f+Math.cos(0.9-0.12*T)*(150-6*T)"%CX,"W7.GH(%f,%f)+30-3*T"%(CX,CZ),"%f+Math.sin(0.9-0.12*T)*(150-6*T)"%CZ),("%f"%CX,"W7.GH(%f,%f)+4"%(CX,CZ),"%f"%CZ),58)
s0=MK("x",b); s0["fps"]=60
s=MK("PL",b,n=108); s["fps"]=60
print(run([s0,s],'/root/w/jo/fin',w=1080,h=1920,name='zz2_jofinP',wait=False))
