# 01.01 17h « Ils reculent tous. » · python3 spec43.py [A2] : écrit spec43.json et p43.json
import json,sys
O=sys.argv[1] if len(sys.argv)>1 else 'A2'; SG=[('A2',.02,2.03),('A',.02,2.6),('B',.05,2.3),('C',.05,2.65),('D',.03,3.0),('E',0,3.55)]
if O=='A': SG[0],SG[1]=SG[1],SG[0]
o=[0]
for q in SG: o.append(round(o[-1]+q[2],3))
a,m,b,c,e,f,z=o; t2,t1=(a,m) if O=='A2' else (m,a)   # t2 = début de A2, t1 = début de A
segs=[["l43_%s"%k,s,round(s+x,3)] for k,s,x in SG]
T=[[0,b-.08,"Ils reculent tous."],[b+.08,c-.08,"Même la police."],[c+.08,e-.08,"Moi, j’avance."],[e+.08,f-.08,"Eux, ils courent."],[f+.1,f+1.75,"J’aurais dû reculer."],[f+1.9,z,"La suite demain matin."]]
json.dump(dict(id="recule",ver="b1",segs=segs,grade="",texts=T,audio="/root/w/t43/a43.wav",cy=0.205,fsz=66),open('/root/w/t43/spec43.json','w'),ensure_ascii=False)
pas=[f+k/1.35-.117 for k in range(1,5) if k/1.35-.117<3.5]
json.dump(dict(v=[[0,8],[b-.02,8],[b,9],[c-.02,9],[c,7],[e-.02,7],[e,7],[e+.95,7],[e+1.6,0],[z,0]],moteur=[[0,.7],[b-.02,.8],[b,.7],[c-.02,.7],[c,.95],[e+1.0,.9],[e+1.7,.35],[f,.3],[z,.3]],vent=[[0,.3],[e+1.6,.35],[f,.5],[z,.6]],neige=[[0,.9],[e+1.0,.9],[e+1.7,0],[z,0]],
 ev=[[t2+.3,'klaxon',.8,-.3],[t2+.95,'pouf',.9,-.3],[t2+1.35,'pouf',.6,-.3],[t1+.75,'klaxon',.7,-.2],[t1+.95,'pouf',.8,-.3],[t1+1.5,'pouf',.7,.1],[t1+2.0,'klaxon',.5,.2],[b+.45,'klaxon',.8,-.2],[b+.9,'pouf',.9,-.2],[b+1.95,'pouf',.7,-.2],[c+1.0,'klaxon',.6,.3],[e+1.0,'frein',.9]]+[[e+.3+k*.17,'pas',.35,-.2] for k in range(15)]+[[e+1.75,'geant',.35],[e+2.5,'geant',.5]]+[[t,'geant',.6+.14*i] for i,t in enumerate([f+.02]+pas)]),open('/root/w/t43/p43.json','w'))
print(o)
