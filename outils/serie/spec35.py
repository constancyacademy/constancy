import json
G=""  # violet gardé (Thomas 23.12 15h27)
def spec(n,segs,texts,p,**k):
  json.dump(dict(id=f"livraison{n}",ver="b1",segs=segs,grade=G,texts=texts,audio=f"/root/w/n35/m/a{n}.wav",cy=0.735,fsz=56,**k),open(f"spec{n}.json","w"),ensure_ascii=False)
  json.dump(p,open(f"p{n}.json","w")); D=round(sum(b-a for _,a,b,*r in segs),2); open(f"d{n}.txt","w").write(str(D)); print(n,D)
# 11 · 7h : il suit des traces, ce sont les siennes
a,b,c,d,e=3.2,2.6,3.0,2.6,4.6; B=a+b;C=B+c;D=C+d;E=D+e
spec(11,[["l11_A",0,a],["l11_B",0,b],["l11_C",0,c],["l11_D",0,d],["l11_E",0,e]],
 [[0,a-.1,"Quelqu’un est passé\navant moi."],[a+.1,B-.1,"Je suis ses traces."],[B+.1,C-.1,"Ils sont deux,\nmaintenant."],[C+.1,D-.1,"Quatre."],[D+.2,D+1.5,"Attends."],[D+2.3,E,"C’est moi.\nDepuis deux heures."]],
 {"v":[[0,9],[D+.6,9],[E,9]],"moteur":[[0,.9],[D+.6,.9],[D+2.4,.25],[E,.2]],"neige":[[0,1],[D+.6,1],[D+2.4,.25],[E,.2]],"vent":[[0,.3],[D+.8,.35],[D+2.6,.8],[E,.8]],"ev":[[a,"pas",.0],[D+.75,"siffle",.35]]})
# 12 · 12h : la piscine de la villa à 38, sous la neige
a,b,c,d,e,f=3.0,2.4,2.35,2.6,2.4,2.9; B=a+b;C=B+c;D=C+d;E=D+e;F=E+f
spec(12,[["l12_A",0,a],["l12_B",0,b],["l12_C",.2,.2+c,"crop=936:1664:40:0"],["l12_D",0,d],["l12_E",0,e],["l12_F",0,f]],
 [[0,a-.1,"Moins 2 dehors.\nDernière livraison."],[a+.1,B-.1,"Il n’y a personne."],[B+.1,C-.1,"Et la piscine est à 38."],[C+.1,D-.1,"Cinq minutes."],[D+.1,E-.1,"… Une heure."],[E+.2,F,"Elle est rentrée."]],
 {"v":[[0,12],[a,12],[a+.02,0],[F,0]],"moteur":[[0,.9],[a,.9],[a+.02,0],[F,0]],"neige":[[0,1],[a,1],[a+.02,0],[F,0]],"vent":[[0,.35],[a,.6],[F,.6]],"ev":[[a+.35,"accroc",.3],[B+.9,"pas",.25],[B+1.5,"pas",.25],[C+.02,"pouf",1.2],[C+.05,"boum",.18],[E+.1,"porte",1.0]]})
# 13 · 17h : en panne, personne ne s'arrête
a,b,c,d,e,f,g=3.2,1.7,1.7,2.2,3.0,2.9,2.4; B=a+b;C=B+c;D=C+d;E=D+e;F=E+f;H=F+g
hz=[[t,"clic",.22,-.2] for t in [.35+.74*k for k in range(int((F-.4)/.74)+1)]]
spec(13,[["l13_A",0,a],["l13_B",.1,.1+b],["l13_C",.1,.1+c],["l13_D",0,d],["l13_E",0,e],["l13_F",0,f],["l13_G",0,g]],
 [[0,a-.1,"Cette fois, c’est moi\nqui suis en panne."],[a+.08,B-.05,"Lui, non."],[B+.08,C-.05,"Elle non plus."],[C+.1,D-.1,"Même pas le tracteur."],[D+.4,E-.1,"Attends.\nElle m’a reconnu."],[E+.1,F-.1,"Je l’avais dépannée\nà Noël."],[F+.15,H,"On est quittes."]],
 {"v":[[0,0],[a,0],[a+.1,20],[B,20],[B+.05,13],[C,13],[C+.05,5],[D,5],[D+.05,18],[E-.8,2],[E-.7,0],[F,0],[F+.05,6],[H,11]],
  "moteur":[[0,.0],[a,.1],[a+1.0,.9],[B-.05,.6],[B+.05,.3],[B+1.0,1.3],[C-.05,.7],[C,1.0],[D-.05,1.2],[D,.25],[E-.9,.7],[E,.3],[F-.02,.3],[F+.05,1.1],[H,1.2]],
  "vent":[[0,.4],[a,.4],[a+1.1,.8],[B,.5],[B+1.0,.9],[C,.5],[F,.4],[H,.35]],"ev":hz+[[E-.95,"frein",.35],[E+.25,"porte",.5,.2]]})
# 14 · 21h : saut avec un colis
a,b,c,d,e,f=3.0,2.75,2.75,2.1,1.7,3.0; B=a+b;C=B+c;D=C+d;E=D+e;F=E+f
spec(14,[["l14_A",0,a],["l14_B",0,b],["l14_C",0,c],["l14_D",0,d],["l14_E",0,e],["l14_F",0,f]],
 [[0,a-.1,"Le GPS disait :\nTout droit."],[a+.1,B-.1,"Colis à livrer\ndans 40 secondes."],[B+.1,C-.1,"25."],[C+.1,D-.1,"10."],[D+.1,E-.1,"Livré à l’heure."],[E+.2,F,"Mauvaise plage."]],
 {"v":[[0,0],[F,0]],"moteur":[[0,0],[F,0]],"neige":[[0,0]],"vent":[[0,.7],[a-.05,.8],[a+.05,1.3],[C,1.1],[D,.9],[E-.2,.6],[E,.4],[F,.4]],"ev":[[a+.02,"voile",1.6],[D+1.6,"pas",.8],[D+1.68,"pouf",.6],[E+.6,"pas",.25],[E+1.2,"pas",.25]]})
