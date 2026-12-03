import sys,os
src=open('/home/claude/rushes/outils/capture/mkshots_joueurs_b2_sc.py').read().split('S={}')[0]
exec(src)
S={}
S["V1"]=(L(("%f-22+2.5*T"%HX,"3.2","%f+28"%HZ),(VX,190,VZ),50),(HX-10,HZ+40))
S["V2"]=(L(("%f-60+6*T"%HX,"9","%f+18"%HZ),(VX,160,VZ),55),(HX-50,HZ+30))
S["V3"]=(VC(75,300,25,230,64,dr=15,da=4),(VX+80,VZ+290))
S["V4"]=(L(("%f+40"%HX,"80+5*T","%f+120-10*T"%HZ),(VX,120,VZ),60),(HX+30,HZ+130))
S["P1"]=(L(("%f+26+4*T"%HX,"40+7*T","%f+66-10*T"%HZ),(VX,135,VZ),"30-1.5*T"),(HX+20,HZ+70))
S["P3"]=(VC(40,480,15,170,48,dr=18,da=2),(VX+380,VZ+300))
S["P2"]=(L(("%f+40"%HX,"80+5*T","%f+120-10*T"%HZ),(VX,120,VZ),60),(HX+30,HZ+130))
S["P4"]=(L(("%f-70+5*T"%HX,"14","%f+10"%HZ),(VX,150,VZ),42),(HX-50,HZ+30))
NN={"P1":100,"P2":95,"P3":90,"P4":100,"V1":100,"V2":90,"V3":90,"V4":100}
if __name__=="__main__":
  sel=sys.argv[2].split(','); n=int(sys.argv[3]); w=int(sys.argv[4])
  sh=[]
  for k in sel:
    b,me=S[k]; s=MK(k,b,n=(NN[k] if n>1 else 1),me=me); s["pre"]=3; sh.append(s)
  print(run(sh,sys.argv[1],w=w,h=w*16//9,wait=True))
