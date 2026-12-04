from base import *
E=NOHYPE
ux,uz=DEST[0]-X,DEST[1]-Z; Ln=math.hypot(ux,uz); ux/=Ln; uz/=Ln
PY="const py=(W6.meMesh?W6.meMesh.position.y:0);"
P={
 "A":(2.2,192,L("%f,7-0.3*T,%f-1.2*T"%(X-3,Z+31),"%f,21,%f"%(X,Z-20),60)),
 "B":(5.1,126,PY+L("%f+1.2*T,2+0.6*T,%f"%(X+3,Z+13),"%f,5+0.75*py,%f"%(X,Z),62)),
 "C":(20.3,108,L("M6.x-%f*(25-2*T),M6.y+6,M6.z-%f*(25-2*T)"%(ux,uz),"M6.x+%f*60,M6.y-28,M6.z+%f*60"%(ux,uz),62)),
 "C2":(19.8,120,L("M6.x-%f*(42-2*T)+%f*6,M6.y+13,M6.z-%f*(42-2*T)-%f*6"%(ux,uz,uz,ux),"M6.x+%f*45,M6.y-30,M6.z+%f*45"%(ux,uz),56)),
 "D":(40.2,144,L("%f,2.2+0.3*T,%f-1.0*T"%(DEST[0]-1.5,DEST[1]+21),"%f,9-0.5*T,%f"%DEST,62)),
}
sel=sys.argv[1].split(','); out=sys.argv[2]; W_=int(sys.argv[3]) if len(sys.argv)>3 else 1080
sh=[mk("warm",4.0,L("%f,3,%f"%(X,Z+20),"%f,10,%f"%(X,Z)),h=H,extra=E,dest=DEST)]
for k in sel:
  t0,n,body=P[k]; s=mk(k,t0,body,n=n,h=H,extra=E,dest=DEST,fps=60); sh.append(s)
run(sh,out,w=W_,h=W_*16//9)
