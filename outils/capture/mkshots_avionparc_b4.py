import sys,time,os
exec(open('/root/w/vj/av2.py').read())
def ins(b,extra): i=b.rfind('const sh='); return b[:i]+extra+b[i:]
# E : preuve du pilotage, caméra derrière l'avion en vol au-dessus de l'enclos (avion gros, dinosaures en bas sur le côté)
def E3(k=0,off=-20,alt=26,v=30,tc=1.0,back=13,up=3.2,ahead=50,down=7,fov=60,side=0.0,bank=0.0):
  b=DREF("brachio_real",k)
  b+=("const px=P0.x+ux*(%f)+vx*%f*(U-%f),pz=P0.z+uz*(%f)+vz*%f*(U-%f),py=gy+%f;"%(off,v,tc,off,v,tc,alt))
  b+=PSPOS("px","py","pz","vx","vz","%f"%bank)
  b+=("const cx=px-vx*(%s)+ux*(%s),cz=pz-vz*(%s)+uz*(%s),cy=py+(%s);"%(back,side,back,side,up))
  b+=HL(("cx","cy","cz"),("px+vx*%f","py-%f","pz+vz*%f"),fov).replace("%f","%s")%( ahead,down,ahead) if False else ""
  b+=SHK+L(("cx","cy","cz"),("px+vx*%f"%ahead,"py-(%f)"%down,"pz+vz*%f"%ahead),fov)
  return b
# C : fin, avion PROCHE de la caméra (entre la caméra et le dinosaure), haut dans le ciel, entre par le bord droit, vire et grossit
def C3(k=1,dist=34,h=1.6,near=16,alt=17,v=-14,tc=2.6,fov=62,rot=0.5,ty=13,bank=0.25,cv=0.02,pan=0.35):
  b=DREF("brachio_real",k)
  b+=("const ca=Math.cos(%f),sa=Math.sin(%f);{const ux2=ux*ca-uz*sa,uz2=ux*sa+uz*ca;ux=ux2;uz=uz2;}const vx2=-uz,vz2=ux;"%(rot,rot))
  b+=("const cx=P0.x-ux*%f,cz=P0.z-uz*%f,cy=W8.GH(cx,cz)+%f;"%(dist,dist,h))
  b+=("const lat=(%f)*(U-%f);const al=%f+%f*lat*lat;const px=cx+ux*al+vx2*lat,pz=cz+uz*al+vz2*lat,py=cy+%f;"%(v,tc,near,cv,alt))
  b+=("const hx=vx2*(%f)+ux*2*%f*lat*(%f),hz=vz2*(%f)+uz*2*%f*lat*(%f);"%(v,cv,v,v,cv,v))
  b+=PSPOS("px","py","pz","hx","hz","%f"%bank)
  b+=("const s=%s;const dtx=P0.x,dty=gy+%f,dtz=P0.z;"%(SM(0.0,2.6),ty))
  b+=HL(("cx","cy","cz"),("dtx+(px-dtx)*%f*s"%pan,"dty+(py-dty)*0.25*s","dtz+(pz-dtz)*%f*s"%pan),fov)
  return b
# C4 : fin, l'avion tourne autour de la caméra au sol, HAUT dans le ciel (élévation 50-56°), entre par le bord droit, se rapproche, la caméra le suit en panoramique
def C4(k=1,dist=34,h=1.6,R0=27,dR=2.0,el=0.88,a0=0.55,w=0.30,c0=0.36,tilt=0.72,fov=62,bank=0.35,tf=1.4,out=False,cfix=None):
  b=DREF("brachio_real",k)+("ux=-ux;uz=-uz;" if out else "")
  b+=("const cx=P0.x-ux*%f,cz=P0.z-uz*%f,cy=W8.GH(cx,cz)+%f;const rx=-uz,rz=ux;"%(dist,dist,h))
  b+=("const ap=%f-%f*U,R=%f-%f*U;const dpx=ux*Math.cos(ap)+rx*Math.sin(ap),dpz=uz*Math.cos(ap)+rz*Math.sin(ap);"%(a0,w,R0,dR))
  b+=("const px=cx+dpx*R,pz=cz+dpz*R,py=cy+R*Math.tan(%f);"%el)
  b+=("const tx=-(ux*Math.sin(ap)*(-1)+rx*Math.cos(ap)*(-1))*0,hx=-(-ux*Math.sin(ap)+rx*Math.cos(ap)),hz=-(-uz*Math.sin(ap)+rz*Math.cos(ap));")
  b+=PSPOS("px","py","pz","hx","hz","%f"%bank)
  acx=("ap-(%f)*(1-s)+0.06*s"%c0) if cfix is None else ("(%f)"%cfix)
  b+=("const s=%s;const ac=%s;const dcx=ux*Math.cos(ac)+rx*Math.sin(ac),dcz=uz*Math.cos(ac)+rz*Math.sin(ac);"%(SM(0.0,"%f"%tf),acx))
  b+=HL(("cx","cy","cz"),("cx+dcx*40","cy+40*Math.tan(%f)"%tilt,"cz+dcz*40"),fov)
  return b
PTOFF="{const W6=window.__W();[...(W6.JUNGLE.ptero||[]),...((W6.JW&&W6.JW.ptero)||[])].forEach(p=>{const g=p.g;if(g&&!g.__pt){g.__pt=1;Object.defineProperty(g,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
# E4 : derrière l'avion, il passe à côté d'un brachiosaure (U = tc) puis vire (inclinaison visible) à partir de tt
def E4(k=1,off=-16,alt=30,v=30,tc=1.8,tt=2.3,wmax=0.32,ramp=0.45,back=24,up=-2,ahead=70,down=-6,fov=58,side=0.0,bk=0.95,sg=1):
  b=DREF("brachio_real",k)
  b+=("const A0x=P0.x+ux*(%f)-vx*%f*%f,A0z=P0.z+uz*(%f)-vz*%f*%f;"%(off,v,tc,off,v,tc))
  b+=("let ps=0,qx=A0x,qz=A0z;const NS=Math.max(1,Math.ceil(U/0.01)),du=U/NS;for(let i=0;i<NS;i++){const uu=(i+0.5)*du;const r=Math.min(1,Math.max(0,(uu-%f)/%f));const w=%f*%d*r*r*(3-2*r);ps+=w*du;qx+=(vx*Math.cos(ps)+ux*Math.sin(ps))*%f*du;qz+=(vz*Math.cos(ps)+uz*Math.sin(ps))*%f*du;}"%(tt,ramp,wmax,sg,v,v))
  b+=("const r1=Math.min(1,Math.max(0,(U-%f)/%f));const wn=%f*%d*r1*r1*(3-2*r1);const hx=vx*Math.cos(ps)+ux*Math.sin(ps),hz=vz*Math.cos(ps)+uz*Math.sin(ps);const px=qx,pz=qz,py=gy+%f;"%(tt,ramp,wmax,sg,alt))
  b+=PSPOS("px","py","pz","hx","hz","(-%f*wn)"%bk)
  b+=("const sx=-hz,sz=hx;const cx=px-hx*(%s)+sx*(%s),cz=pz-hz*(%s)+sz*(%s),cy=py+(%s);"%(back,side,back,side,up))
  b+=SHK+L(("cx","cy","cz"),("px+hx*%f"%ahead,"py-(%f)"%down,"pz+hz*%f"%ahead),fov)
  return b
P=dict(
 K4=lambda: UNDH()+ins(E4(k=0,off=-14,alt=34,v=30,tc=2.2,tt=1.7,down=9,sg=1,side=-3),DHIDE(32).replace('(d!==DD)&&','')),
 K3=lambda: UNDH()+ins(E4(k=0,off=-14,alt=34,v=30,tc=2.2,tt=1.7,down=9,sg=-1,side=3),DHIDE(30)),
 K1=lambda: UNDH()+E4(k=0,off=-14,alt=34,v=30,tc=2.4,tt=2.4,down=9,sg=-1,side=3),
 K2=lambda: UNDH()+E4(k=0,off=-14,alt=34,v=-30,tc=2.4,tt=2.4,down=9,sg=1,side=-3),
 H1=lambda: UNDH()+E4(off=-8,alt=34,v=-30,tc=2.6,tt=2.4,down=8,sg=1),
 H2=lambda: UNDH()+E4(off=-8,alt=34,v=30,tc=2.6,tt=2.4,down=8,sg=-1),
 G1=lambda: UNDH()+E4(),
 G2=lambda: UNDH()+E4(off=-20,sg=-1),
 F3=lambda: UNDH()+E3(k=1,off=-14,alt=30,v=30,tc=1.0,back="25-0.6*U",side="-5+1.1*U",up=-2,ahead=70,down=-6,fov=58),
 F2=lambda: UNDH()+E3(k=1,off=-14,alt=30,v=30,tc=1.0,back="18-0.5*U",side="-7+1.5*U",up=-3,ahead=70,down=-10,fov=58),
 B6=lambda: UNDH()+E3(k=1,off=-14,alt=30,v=30,tc=1.0,back=1.0,side=-15,up=-1.5,ahead=6,down=-1,fov=58),
 F1=lambda: UNDH()+E3(k=1,off=-14,alt=30,v=30,tc=2.0,back="18-0.6*U",side="-11+2.6*U",up=-3,ahead=70,down=-10,fov=58),
 C11=lambda: ins(C4(k=0,R0=22,dR=2.0,el=0.9,a0=0.46,w=0.15,c0=0,tf=1.3,tilt=0.66,out=True,cfix=0.06),DHIDE(40)),
 C12=lambda: ins(C4(k=0,R0=22,dR=2.0,el=0.95,a0=0.46,w=0.15,c0=0,tf=1.3,tilt=0.72,out=True,cfix=0.12,bank=0.5),DHIDE(40)),
 E9=lambda: UNDH()+E3(k=1,off=-14,alt=30,v=30,back=18,up=-3,ahead=70,down=-10,fov=58),
 C9=lambda: ins(C4(R0=20,dR=1.5,el=0.86,c0=0.75,tf=1.3,tilt=0.62,out=True),DHIDE(40)),
 C10=lambda: ins(C4(k=0,R0=20,dR=1.5,el=0.86,c0=0.75,tf=1.3,tilt=0.62,out=True),DHIDE(40)),
 E7=lambda: UNDH()+E3(off=-12,alt=30,v=-30,back=18,up=-3,ahead=70,down=-5,fov=58),
 E8=lambda: UNDH()+E3(k=1,off=-14,alt=30,v=30,back=18,up=-3,ahead=70,down=-5,fov=58),
 C8=lambda: ins(C4(R0=20,dR=1.5,el=0.86,c0=0.75,tf=1.3,tilt=0.62),DHIDE(40)),
 E5=lambda: UNDH()+E3(off=-12,alt=30,back=26,up=-1.0,ahead=70,down=-3,fov=58),
 E6=lambda: UNDH()+E3(off=-30,alt=26,back=22,up=0.5,ahead=70,down=-2,fov=58,side=-5),
 C6=lambda: ins(C4(R0=20,dR=1.5,el=0.86,c0=0.55,tf=1.2,tilt=0.62),DHIDE(22)),
 C7=lambda: ins(C4(R0=19,dR=1.5,el=0.80,c0=0.55,tf=1.2,tilt=0.55,bank=0.5),DHIDE(22)),
 E3=lambda: UNDH()+E3(off=-12,alt=30,back=30,up=5,ahead=60,down=12,fov=58),
 E4=lambda: UNDH()+E3(off=-12,alt=30,back=24,up=7,ahead=60,down=16,fov=58,side=-6),
 C4=lambda: ins(C4(),DHIDE(22)),
 C5=lambda: ins(C4(el=0.95,tilt=0.78,R0=25),DHIDE(22)),
 A=lambda: ins(A2(behind=25,alt=40,ty=14,v=28,tc=1.25,pan=0.4),DHIDE(22)),
 A5=lambda: ins(A2(behind=25,alt=46,ty=16,v=28,tc=1.2,pan=0.4),DHIDE(22)),
 E=lambda: UNDH()+E3(),
 E2=lambda: UNDH()+E3(off=-26,alt=22,back=11,up=2.5,down=6),
 C=lambda: ins(C3(),DHIDE(22)),
 C2=lambda: ins(C3(near=10,alt=14,v=-12,tc=2.8),DHIDE(22)),
)

NOSNOW="{const W6=window.__W();const s=W6.XM&&W6.XM.snow;if(s&&!s.__h){s.__h=1;Object.defineProperty(s,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
P.update(dict(
 X1=lambda: UNDH()+E4(k=0,off=-35,alt=70,v=-30,tc=2.0,tt=1.3,back=40,up=8,ahead=70,down=30,side=-2,fov=60,sg=-1),
 X2=lambda: UNDH()+E4(k=0,off=-35,alt=70,v=-30,tc=2.0,tt=1.3,back=40,up=8,ahead=70,down=30,side=-2,fov=60,sg=1),
 X3=lambda: UNDH()+E4(k=0,off=-35,alt=70,v=-30,tc=2.0,tt=1.3,wmax=0.25,back=40,up=8,ahead=70,down=24,side=-2,fov=60,sg=-1),
 W5=lambda: UNDH()+E4(k=0,off=-35,alt=70,v=-30,tc=3.5,tt=2.5,back=40,up=8,ahead=70,down=30,side=-2,fov=60,sg=-1),
 W6=lambda: UNDH()+E4(k=0,off=-35,alt=70,v=-30,tc=3.1,tt=2.5,back=40,up=8,ahead=70,down=30,side=-2,fov=60,sg=-1),
 W7=lambda: UNDH()+E4(k=0,off=-45,alt=70,v=-30,tc=3.1,tt=2.5,back=40,up=8,ahead=70,down=30,side=-2,fov=60,sg=-1),
 W1=lambda: UNDH()+E4(k=0,off=-35,alt=70,v=-30,tc=2.0,tt=2.0,back=40,up=8,ahead=70,down=30,side=-2,fov=60,sg=-1),
 W2=lambda: UNDH()+E4(k=0,off=35,alt=70,v=-30,tc=2.0,tt=2.0,back=40,up=8,ahead=70,down=30,side=2,fov=60,sg=1),
 W3=lambda: UNDH()+E4(k=1,off=-30,alt=70,v=-30,tc=2.0,tt=2.0,back=40,up=8,ahead=70,down=30,side=-2,fov=60,sg=-1),
 W4=lambda: UNDH()+E4(k=0,off=-25,alt=70,v=-30,tc=1.6,tt=2.0,back=40,up=8,ahead=70,down=30,side=-2,fov=60,sg=-1),
 V1=lambda: UNDH()+E4(k=0,off=-35,alt=50,v=-30,tc=2.0,tt=2.0,back=25,up=5,ahead=70,down=22,side=-2,fov=62,sg=-1),
 V2=lambda: UNDH()+E4(k=0,off=35,alt=50,v=-30,tc=2.0,tt=2.0,back=25,up=5,ahead=70,down=22,side=2,fov=62,sg=1),
 V3=lambda: UNDH()+E4(k=0,off=-35,alt=55,v=-30,tc=1.6,tt=2.0,back=25,up=5,ahead=70,down=24,side=-2,fov=62,sg=1),
 V4=lambda: UNDH()+E4(k=0,off=35,alt=55,v=-30,tc=1.6,tt=2.0,back=25,up=5,ahead=70,down=24,side=2,fov=62,sg=-1),
 T1=lambda: UNDH()+E4(k=0,off=-20,alt=45,v=-30,tc=1.8,tt=2.0,back=25,up=5,ahead=70,down=20,side=-2,fov=62,sg=-1),
 T2=lambda: UNDH()+E4(k=0,off=-20,alt=45,v=-30,tc=1.2,tt=2.0,back=25,up=5,ahead=70,down=20,side=-2,fov=62,sg=-1),
 T3=lambda: UNDH()+E4(k=0,off=-20,alt=50,v=-30,tc=1.2,tt=2.0,back=25,up=5,ahead=70,down=24,side=-2,fov=62,sg=-1),
 S1=lambda: UNDH()+E4(k=0,off=-20,alt=45,v=-30,tc=1.8,tt=2.0,back=25,up=5,ahead=70,down=20,side=4,sg=1),
 S2=lambda: UNDH()+E4(k=0,off=-20,alt=45,v=-30,tc=1.8,tt=2.0,back=25,up=5,ahead=70,down=20,side=4,sg=-1),
 S3=lambda: UNDH()+E4(k=0,off=20,alt=45,v=-30,tc=1.8,tt=2.0,back=25,up=5,ahead=70,down=20,side=-4,sg=1),
 S4=lambda: UNDH()+E4(k=0,off=20,alt=45,v=30,tc=1.8,tt=2.0,back=25,up=5,ahead=70,down=20,side=-4,sg=1),
 R1=lambda: UNDH()+E4(k=1,off=-14,alt=30,v=30,tc=1.9,tt=2.0,wmax=0.32,ramp=0.45,back=25,up=4,ahead=70,down=10,side=-5,sg=1),
 R2=lambda: UNDH()+E4(k=1,off=-14,alt=30,v=30,tc=1.9,tt=2.0,wmax=0.32,ramp=0.45,back=25,up=6,ahead=70,down=14,side=-5,sg=1),
 R3=lambda: UNDH()+E4(k=1,off=-18,alt=32,v=30,tc=1.7,tt=2.0,wmax=0.32,ramp=0.45,back=25,up=5,ahead=70,down=12,side=-5,sg=1),
 R4=lambda: UNDH()+E4(k=1,off=-14,alt=30,v=30,tc=1.9,tt=2.0,wmax=0.32,ramp=0.45,back=25,up=4,ahead=70,down=10,side=-5,sg=-1),
 Q1=lambda: UNDH()+E4(k=1,off=20,alt=32,v=30,tc=2.6,tt=2.0,wmax=0.32,ramp=0.45,back=24,up=3,ahead=70,down=12,sg=1),
 Q2=lambda: UNDH()+E4(k=1,off=20,alt=32,v=30,tc=2.6,tt=2.0,wmax=0.32,ramp=0.45,back=24,up=3,ahead=70,down=12,sg=-1),
 Q3=lambda: UNDH()+E4(k=0,off=20,alt=32,v=30,tc=2.6,tt=2.0,wmax=0.32,ramp=0.45,back=24,up=3,ahead=70,down=12,sg=1),
 Q4=lambda: UNDH()+E4(k=1,off=-20,alt=32,v=30,tc=2.6,tt=2.0,wmax=0.32,ramp=0.45,back=24,up=3,ahead=70,down=12,sg=1),
 Q5=lambda: UNDH()+E4(k=0,off=-20,alt=32,v=-30,tc=2.6,tt=2.0,wmax=0.32,ramp=0.45,back=24,up=3,ahead=70,down=12,sg=1),
 Q6=lambda: UNDH()+E4(k=1,off=20,alt=32,v=-30,tc=2.6,tt=2.0,wmax=0.32,ramp=0.45,back=24,up=3,ahead=70,down=12,sg=1),
))
out=sys.argv[1]; fps=int(sys.argv[2]); W=int(sys.argv[3]); ns=[int(x) for x in sys.argv[4].split(',')]; which=sys.argv[5].split(',')
S=[AS("x",P["A"](),1,pre=7,extra=LEAFOFF)]
for k,n in zip(which,ns):
  s=AS(k,P[k](),n,pre=int(os.environ.get("PRE","7")),extra=LEAFOFF+PTOFF+NOSNOW); s["fps"]=fps; S.append(s)
print(run(S,out,W,W*16//9,name=os.path.basename(out)))
