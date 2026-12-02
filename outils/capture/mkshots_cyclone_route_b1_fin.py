exec(open('/root/w/cy/lib.py').read())
exec(open('/home/claude/rushes/outils/capture/mkshots_cyclone_b1_plans.py').read())
DTS={}
CAR="CARX(30,1.8,18,0,1)"
S["V8"]=TOR("-40+4*T","0")+CARX(30,1.8,18,0,1)+L(("cx+9","cy+0.9","cz-1.0"),("cx-10","cy+3.5","cz"),60)
S["V9"]=TOR("-40+4*T","0")+CARX(30,1.8,18,0,1)+L(("cx+1.5","cy+0.6","cz-6"),("cx-3","cy+2","cz"),58)
S["P4"]=TOR("-40+4*T","0")+CARX(30,1.8,18,0,1)+L(("58","W7.GH(58,-1.2)+0.9","-1.2"),("cx","cy+0.8","cz"),56)
S["W6"]=TOR("-40+4*T","0")+CARX(30,1.8,18,0,1)+L(("95","W7.GH(95,-8)+6","-8"),("-40","25","0"),56)
S["V10"]=TOR("-40+4*T","0")+CARX(30,1.8,18,0,1)+L(("cx+14","cy+8","cz-3"),("cx-30","cy+7","cz"),60)
F={"V10":80,"V8":100,"V9":80,"P4":100,"W6":100}; O={"V10":0.8,"V8":0,"V9":0.3,"P4":0.6,"W6":0}
for k in F: JS[k]=HY
names=sys.argv[2].split(',')
sh=[]
for k in names:
  s=MK(k,S[k],o=O[k]); s["fps"]=60; s["n"]=F[k]; s["dayT"]=380; sh.append(s)
print(run(sh,sys.argv[1],w=1080,h=1920,wait=False))
