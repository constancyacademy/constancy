# 30.12 · 17h : la tornade qui suit la voiture, plans de ep40.py (vraie tornade du jeu, V310.324)
import json
def cut(L):
  o=[0]
  for x in L: o.append(round(o[-1]+x,3))
  return o
d=[3.2,3.0,2.85,3.2,3.5]; a,b,c,e,f,z=cut(d); st=[.03,.52,0,.03,.05]
T=[[0,1.55,"Elle me suit."],[1.65,b-.1,"Depuis trois rues."],[b+.05,b+1.4,"Je tourne."],[b+1.5,c-.1,"Elle tourne."],[c+.05,c+1.5,"Je m’arrête."],[c+1.6,e-.1,"Elle s’arrête."],[e+.05,e+1.5,"Je recule."],[e+1.6,f-.1,"Elle recule."],[f+.1,z,"Elle garde\nses distances."]]
json.dump(dict(id="tornade",ver="b2",segs=[["l23_"+k,s,round(s+x,3)] for k,s,x in zip(("A","B2","C","D","E"),st,d)],grade="",texts=[t+[0.215] for t in T],audio="/root/w/n40/m/a.wav",cy=0.215,fsz=74),open("spec40.json","w"),ensure_ascii=False)
json.dump({"v":[[0,8],[b,8],[b+.02,7.5],[c-.02,7.5],[c,8],[c+.9,8],[c+2.0,0],[e,0],[e+.3,3],[f-.02,3.2],[f,0],[f+1.9,0],[z,8]],"moteur":[[0,.75],[c+1.0,.75],[c+2.,.4],[e,.4],[e+.4,.6],[f,.4],[f+1.9,.4],[f+2.3,.9],[z,.9]],"neige":[[0,.8],[z,.8]],
 "vent":[[0,1.1],[b,1.0],[c,1.1],[e,1.2],[z,1.15]],
 "ev":[[.12,"boum",.55,.2],[b+1.6,"boum",.45,-.2],[c+.75,"frein",.5],[c+1.7,"boum",.5],[e+2.1,"boum",.5],[f+1.3,"boum",.5]]},open("p40.json","w")); print(z)
