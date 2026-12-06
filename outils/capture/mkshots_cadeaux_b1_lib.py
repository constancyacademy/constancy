exec(open('/root/w/sa/plans.py').read())
SAP8="{const W6=window.__W();const X=W6.XM;if(X){X.off=false;if(X.day!==8){X.day=8;if(X.g){W6.scene.remove(X.g);X.g=null;}X.built=false;}if(!X.built){try{W6.xmasBuild();}catch(e){console.log('LOG xm '+e.message);}}if(!X.lampsDone){try{W6.xmasLamps();}catch(e){}}}}"
def SC(name,body,n,dt=690,cid=None,pre=30,extra=""):
  ex=SAP8+NOME+NOCAR2+(CARJ(cid) if cid else NOSUV)+extra
  return SHF(name,SAP8+(NOCAR2 if cid else "")+body,n,pre=pre,dt=dt,me=(60,200),people=False,extra=ex)
def CS(tx,x0=-75,v=14,z=115.5,back=7,side=-2.5,h=1.6,tgt=("-28","2.2","133"),fov=60):
  x="(%s+%s*(%s))"%(x0,v,tx)
  return ("const W7=window.__W();const g=window.__SUVG;const cx=%s,cz=%s;g.position.set(cx,W7.GH(cx,cz),cz);g.rotation.order='YXZ';g.rotation.y=Math.PI/2;"%(x,z)
          +"if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,%s,0,T-window.__lt);}window.__lt=T;"%v
          +L(("cx-%s"%back,"%s"%h,"cz+(%s)"%side),tgt,fov))
def CARXT(x0,v,z,ry="Math.PI/2"):
  return ("const W7=window.__W();const g=window.__SUVG;const cx=(%s)+(%s)*T,cz=%s;g.position.set(cx,W7.GH(cx,cz),cz);g.rotation.order='YXZ';g.rotation.y=%s;"
          "if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,%s,0,T-window.__lt);}window.__lt=T;")%(x0,v,z,ry,abs(v))
# A : caméra basse entre les cadeaux, vers la rue sud, la voiture passe derrière
A=lambda t0=0: CARXT("-62+%s"%(16*t0),16,115.5)+L(("-25.5","0.75","138.5-0.6*T"),("-24","1.2","110"),62)
C=lambda: CARXT("-48",14,115.5)+L(("-30+0.5*T","1.3","106.5"),("-28","4.5","140"),62)
D=lambda: CARXT("-20",14,115.5)+L(("-38+9*T","1.5","113.0"),("cx+30","2.5","121"),58)
def AD(): # drone qui plonge vers les cadeaux côté nord, la voiture passe dans la rue nord
  return (CARXT("8",-16,164.25,"-Math.PI/2")+"const k=Math.min(1,T/1.7),e=1-(1-k)*(1-k);"
          +L(("-6-12*e","24-20.5*e","176-22*e"),("-28+2*e","1.0+1.5*e","142+5*e"),60))
def GO(a0="2.05",w="0.22",r="12.0",h="1.1",fov=56):
  return "const a=%s-%s*T;"%(a0,w)+L(("-28+%s*Math.cos(a)"%r,h,"140+%s*Math.sin(a)"%r),("-28+9*Math.cos(a-0.12)","1.5","140+9*Math.sin(a-0.12)"),fov)
