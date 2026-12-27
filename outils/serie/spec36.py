import json
G=""  # violet gardé (Thomas 23.12 15h27)
def spec(n,segs,texts,p,**k):
  json.dump(dict(id=f"livraison{n}",ver=V.get(n,"b1"),segs=segs,grade=G,texts=texts,audio=f"/root/w/n36/m/a{n}.wav",cy=0.80,fsz=56,**k),open(f"spec{n}.json","w"),ensure_ascii=False)
  json.dump(p,open(f"p{n}.json","w")); D=round(sum(b-a for _,a,b,*r in segs),2); open(f"d{n}.txt","w").write(str(D)); print(n,D)
V={}
def cut(L): # bornes cumulées
  o=[0]
  for x in L: o.append(round(o[-1]+x,3))
  return o
# 15 · 7h : le T-Rex attend au feu rouge
d=[3.0,2.3,2.2,2.0,2.8,2.2,2.4]; a,b,c,e,f,g,h,z=cut(d)
spec(15,[["l15_%s"%k,.1,.1+x]+(["crop=900:1600:180:320"] if k=="F" else []) for k,x in zip("ABCDEFG",d)],
 [[0,b-.1,"Il attend que le feu\npasse au vert.",0.835],[b+.1,c-.1,"Moi aussi."],[c+1.15,e-.02,"C’est vert."],[e+.1,f-.1,"Il ne démarre pas."],[f+.15,f+1.9,"J’ai klaxonné."],[h+.1,z,"Je vais passer\npar une autre rue.",0.835]],
 {"v":[[0,0],[h,0],[h+.1,5],[z,11]],"moteur":[[0,.3],[f,.3],[h-.02,.3],[h+.05,1.2],[z,1.3]],"vent":[[0,.45],[z,.45]],"neige":[[0,.6],[z,1]],
  "ev":[[1.1,"geant",.8],[c+1.37,"geant",1.2],[c+.85,"clic",.3],[f+.1,"klaxon",.95],[f+.55,"klaxon",.95],[f+1.2,"geant",1.5],[f+2.0,"geant",1.8],[g+.05,"rex",2.6],[h+.4,"geant",1.5],[h+1.2,"geant",1.5],[h+2.0,"geant",1.4]]})
# 16 · 12h : les routes sont fermées, il livre en avion
d=[3.05,2.6,3.0,1.85,2.35,2.6]; a,b,c,e,f,g,z=cut(d)
spec(16,[["l16_%s"%k,.05,round(.05+x,3)] for k,x in zip("ABCDEF",d)],
 [[0,b-.1,"Toutes les routes\nsont fermées."],[b+.1,c-.1,"Personne n’a rien dit\npour l’avion."],[c+.1,e-.1,"Livraison dans\ndeux minutes."],[e+.1,f-.1,"C’est la bonne rue."],[f+.1,g-.1,"Livré à l’heure."],[g+.1,z,"Je suis juste\nun peu mal garé."]],
 {"v":[[0,0],[z,0]],"moteur":[[0,0],[z,0]],"neige":[[0,0]],"vent":[[0,.35],[c-.05,.6],[c+.05,.8],[e,.6],[f-.05,.5],[f,.4],[z,.4]],
  "avion":[[0,.55],[b-.02,.8],[b+.02,.9],[c,.8],[c+.05,.6],[e-.02,.6],[e,.4],[f-.1,.75],[f-.02,.6],[f+.02,.22],[f+.9,.0],[z,.0]],"avionf":[[0,62],[b,78],[c,98],[c+.05,92],[e,90],[e+.02,72],[f,58],[f+1,36],[z,36]],
  "ev":[[e+1.13,"accroc",.7],[e+1.18,"frein",.35],[f+1.3,"pas",.25],[g+.35,"klaxon",.55,-.2],[g+1.15,"klaxon",.7,-.2],[g+1.6,"klaxon",.7,-.2]]})
# 17 · 17h : la voiture de prêt est un tracteur
d=[3.0,2.4,2.4,2.6,3.0,2.6]; a,b,c,e,f,g,z=cut(d)
spec(17,[["l17_%s"%k,.1,.1+x] for k,x in zip("ABCDEF",d)],
 [[0,b-.1,"Ma voiture est au garage.\nIls m’ont prêté ça."],[b+.1,c-.1,"Livraison prévue\nà 21 h."],[c+.1,e-.1,"Il est 22 h 40."],[e+.1,f-.1,"C’était une pizza."],[f+.1,g-.1,"Le lendemain,\nils ont fait un effort."],[g+.1,z,"Plus personne\nne me double."]],
 {"v":[[0,4],[b,4],[e,4],[e+.02,0],[f,0],[f+.02,6],[z,6]],"moteur":[[0,1.5],[e,1.5],[e+.02,.55],[f-.02,.5],[f+.02,1.3],[z,1.3]],"neige":[[0,1],[e,1],[e+.02,0],[f,.4],[z,.5]],"vent":[[0,.3],[b+.4,.35],[b+1.0,.95],[b+1.7,.5],[c,.3],[z,.35]],
  "chenille":[[0,0],[f-.02,0],[f+.02,.8],[z,.75]],"ev":[[b+.5,"klaxon",.35,.2]]+[[c+.35+k*.36,"pas",.3] for k in range(6)]+[[e+1.0,"alerte",.0]]})
# 18 · 21h : le yéti fait du stop
d=[3.1,2.4,2.3,2.15,2.05,3.03]; s0=[.05,.05,.05,.1,.77,.04]; a,b,c,e,f,g,z=cut(d)
spec(18,[["l18_%s"%k,o,round(o+x,3)] for k,x,o in zip("ABCDEF",d,s0)],
 [[0,b-.1,"Moins 8. Quelqu’un\nfait du stop."],[b+.1,c-.1,"Il n’a même pas\nde manteau."],[c+.15,e-.1,"Ah. Si."],[e+.1,f-.1,"Il ne rentrait pas\ndans la voiture."],[f+.1,g-.1,"Il court plus vite\nque moi."],[g+.15,z,"Personne ne va me croire.",0.22]],
 {"v":[[0,5],[b,4],[b+.1,0],[e,0],[e+.02,13],[g-.02,13],[g,0],[z,0]],"moteur":[[0,.8],[b,.7],[b+.1,.3],[e-.02,.3],[e+.02,1.2],[g-.02,1.3],[g+.02,0],[z,0]],"neige":[[0,1],[g,1],[g+.02,0]],"vent":[[0,.4],[g-.02,.45],[g+.05,1.0],[z,1.0]],
  "ev":[[b+.05,"frein",.3]]+[[e+.1+k*.27,"pas",.6,.3] for k in range(int((g-e)/.27))]})
