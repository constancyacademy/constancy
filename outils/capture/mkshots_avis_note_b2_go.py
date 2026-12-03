exec(open('/root/w/an/lib3.py').read())
mk,cj=CARS3(CS)
Q={"A":(REL(20,32,6.3,-0.2,3.35,0,4.15,0,48),EXS,128),
"B":(cj+LV(("4","9+1.5*T","-220-6*T"),("6","10+1.2*T","-260-6*T"),58),NOSTAR+mk,114),
"C":(LV(("152-1.5*T","9","-2650-1.2*T"),("124","2.0","-2690"),36),NOSTAR,114),
"D":(REL(95,-14,7.5,0,3.2,0,2.4,0,50),EXS,84),
"E":(RELP(60,28,2.0,0.25,(0.95,0.4,1.4),50),EXS,84)}
shots=[shot("x",Q["A"][0],n=1,wait=4000,js=EXS)]; shots[0]["fps"]=60
for k,(v,js,n) in Q.items():
  sh=shot(k,v,n=n,wait=3000,js=js); sh["fps"]=60; shots.append(sh)
print(run(shots,"/root/w/an/r2",w=1080,h=1920,wait=False))
