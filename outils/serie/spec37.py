import json
G=""  # violet gardé (Thomas 23.12 15h27)
def spec(n,segs,texts,p,**k):
  json.dump(dict(id=f"livraison{n}",ver=V.get(n,"b1"),segs=segs,grade=G,texts=texts,audio=f"/root/w/n37/m/a{n}.wav",cy=0.80,fsz=56,**k),open(f"spec{n}.json","w"),ensure_ascii=False)
  json.dump(p,open(f"p{n}.json","w")); D=round(sum(b-a for _,a,b,*r in segs),2); open(f"d{n}.txt","w").write(str(D)); print(n,D)
V={}
def cut(L): # bornes cumulées
  o=[0]
  for x in L: o.append(round(o[-1]+x,3))
  return o
# 19 · 17h : le colis oublié sur le toit
d=[3.0,2.4,2.4,2.5,2.5,2.7]; a,b,c,e,f,g,z=cut(d)
spec(19,[["l19_%s"%k,.05,round(.05+x,3)] for k,x in zip("ABCDEF",d)],
 [[0,b-.1,"Tout le monde\nme klaxonne."],[b+.1,c-.1,"Même le taxi."],[c+.1,e-.1,"Un joggeur m’a\ncouru après."],[e+.1,f-.1,"Puis un char."],[f+.1,g-.1,"J’ai vérifié mes phares.\nIls marchent."],[g+.15,z,"Ma cliente l’a vu\navant moi."]],
 {"v":[[0,7],[c-.02,7],[c,4],[e-.02,4],[e,6],[f-.02,6],[f,0],[z,0]],"moteur":[[0,.9],[f-.02,.9],[f+.02,.45],[g-.02,.45],[g+.02,0],[z,0]],"neige":[[0,1],[f-.02,1],[f+.02,0]],"vent":[[0,.35],[z,.4]],
  "chenille":[[0,0],[e-.02,0],[e+.02,.7],[f-.02,.7],[f+.02,0]],
  "ev":[[.05,"klaxon",.6],[1.0,"klaxon",.7],[2.1,"klaxon",.75],[b+.75,"klaxon",.95,-.4],[b+1.35,"klaxon",.95,-.4],[e+.1,"klaxon",.9],[e+1.25,"klaxon",.9]]+[[c+.12+k*.34,"pas",.45,-.3] for k in range(6)]+[[f+x,"clic",.5] for x in (.18,.58,.88,1.28,1.58,1.98)]})
# 20 · 21h : douze citadines identiques
d=[3.0,2.3,2.4,2.6,2.3,2.8]; a,b,c,e,f,g,z=cut(d)
spec(20,[["l20_%s"%k,.05,round(.05+x,3)] for k,x in zip("ABCDEF",d)],
 [[0,b-.1,"J’ai garé ma voiture ici."],[b+.1,c-.1,"Une petite citadine bleue.\nFacile à retrouver."],[c+.1,e-.1,"J’ai appuyé sur la clé."],[e+.1,f-.1,"Elles ont toutes répondu."],[f+.1,g-.1,"Douze. Je les ai comptées."],[g+.1,z,"Je suis rentré en taxi."]],
 {"v":[[0,0],[g-.02,0],[g,6],[z,9]],"moteur":[[0,0],[g-.02,0],[g+.02,.9],[z,.7]],"neige":[[0,0],[g,.4],[z,.3]],"vent":[[0,.45],[z,.45]],
  "ev":[[.2+k*.5,"pas",.5] for k in range(6)]+[[c+1.05,"clic",.7],[c+1.12,"alerte",.5]]+[[e+.02+k*.62,"clic",.8] for k in range(4)]+[[f+.02+k*.62,"clic",.7] for k in range(4)]})
