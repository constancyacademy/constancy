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
P=dict(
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
out=sys.argv[1]; fps=int(sys.argv[2]); W=int(sys.argv[3]); ns=[int(x) for x in sys.argv[4].split(',')]; which=sys.argv[5].split(',')
S=[AS("x",P["A"](),1,pre=7,extra=LEAFOFF)]
for k,n in zip(which,ns):
  s=AS(k,P[k](),n,pre=7,extra=LEAFOFF+PTOFF); s["fps"]=fps; S.append(s)
print(run(S,out,W,W*16//9,name=os.path.basename(out)))
