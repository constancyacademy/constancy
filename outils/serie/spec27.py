import json
G=""  # violet gardé (Thomas 23.12 15h27)
def spec(n,segs,texts,p,grade=G,**k):
  json.dump(dict(id=f"livraison{n}",ver="b1",segs=segs,grade=grade,texts=texts,audio=f"/root/w/n27/m/a{n}.wav",cy=0.795,fsz=54,**k),open(f"spec{n}.json","w"),ensure_ascii=False)
  json.dump(p,open(f"p{n}.json","w")); print(n,round(sum(b-a for _,a,b,*r in segs),2))
# 9 · la soucoupe du jeu emporte la citadine garée (6,6 s caméra 07, 2,3 s caméra du toit, 2,2 s caméra 07 au matin)
A,B,C=6.15,2.25,2.15
spec(9,[["l9_A",.3,.3+A],["l9_B",0,B],["l9_C",0,C,"crop=756:1344:115:507"]],
 [[0,1.9,"Caméra 07. 3 h 12."],[2.0,3.6,"Moi, je dors."],[3.75,5.9,"Ma voiture, non."],[A+.15,A+B-.1,"Elle avait le plein."],[A+B+.1,A+B+C,"Mon assurance\nne me croit pas."]],
 {"v":[[0,0],[12,0]],"moteur":[[0,0],[12,0]],"neige":[[0,0]],"vent":[[0,.5],[3,.35],[6.3,.5],[A+B,.55],[12,.55]],
  "ovni":[[0,0],[.3,.03],[2.3,.55],[2.8,.75],[5.0,.8],[5.4,.9],[A-.05,.35],[A,.75],[A+B-.1,.2],[A+B,0],[12,0]],"ovnif":[[0,980],[2.3,560],[3.1,520],[5.0,760],[5.6,900],[A,1500],[A+.01,620],[A+B,1300],[12,1300]],
  "ev":[[0.02,"parasite",.35],[2.72,"boum",.35],[3.15,"accroc",.5],[5.2,"siffle",.8],[A,"parasite",.7],[A+B,"parasite",.7],[A+B+.5,"pas",.25,-.2]]},
 cam=[[0,A,"CAMÉRA 07 · AVENUE","26.12","03:12:04"],[A,A+B,"CAMÉRA 12 · TOIT","26.12","03:12:11"],[A+B,A+B+C,"CAMÉRA 07 · AVENUE","26.12","07:02:51"]],parasites=[[1.88,.05],[4.08,.05],[A-.03,.1],[A+B-.03,.1]])
# 10 · grande roue : il cherche sa voiture d'en haut, la soucoupe la rapporte
a,b,c,d=3.1,2.1,1.6,3.9
spec(10,[["l10_A",.1,.1+a],["l10_B",0,b],["l10_C",0,c],["l10_D",0,d]],
 [[0,2.9,"Je suis monté pour voir\nsi elle était rentrée."],[a+.1,a+b-.1,"Toute la ville. Pas elle."],[a+b+.05,a+b+c-.1,"Ah."],[a+b+c+.1,a+b+c+2.1,"Ils l’ont ramenée."],[a+b+c+2.5,a+b+c+d,"Sans refaire le plein."]],
 {"v":[[0,0],[12,0]],"moteur":[[0,0],[12,0]],"neige":[[0,0]],"vent":[[0,.8],[a+b,.7],[a+b+c,.4],[12,.4]],
  "ovni":[[0,0],[a+b-.3,0],[a+b,.7],[a+b+c-.05,.6],[a+b+c,.8],[a+b+c+2.3,.7],[a+b+c+3,.5],[a+b+c+3.4,0],[12,0]],"ovnif":[[0,700],[a+b,900],[a+b+c,560],[a+b+c+2.3,560],[a+b+c+3.4,1500],[12,1500]],
  "ev":[[a+b+c+1.72,"boum",.6],[a+b+c+1.75,"accroc",.6],[a+b+c+2.5,"siffle",.7]]})
