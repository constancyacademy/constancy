exec(open('/root/w/sa/plans.py').read())
NACRE=CARJ("nacre")+"{const g=window.__SUVG;const n=g.userData.nacre;if(n&&!g.__nc){g.__nc=1;n.em=[];const H=o=>{if(o&&o.isObject3D)Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});};['pool','beams','halo','haloS','under'].forEach(k=>{const o=n[k];if(Array.isArray(o))o.forEach(H);else H(o);});}}"
RT="window.__RT=(()=>{const W=window.__W();const P=W.NAT.slice().reverse().filter(q=>q[1]>-1000);const L=[0];for(let i=1;i<P.length;i++)L.push(L[i-1]+Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));return {P,L};})();window.__RTat=(s,o)=>{const R=window.__RT;let i=1;while(i<R.L.length-1&&R.L[i]<s)i++;const a=R.P[i-1],b=R.P[i];const t=(s-R.L[i-1])/(R.L[i]-R.L[i-1]);const x=a[0]+(b[0]-a[0])*t,z=a[1]+(b[1]-a[1])*t;const h=Math.atan2(b[0]-a[0],b[1]-a[1]);return [x-Math.cos(h)*o,z+Math.sin(h)*o,h];};"
def CART(s0,v,o=3.2):
  # voiture sur la nationale vers la ville, abscisse s0 + v*T
  return ("const W7=window.__W();const g=window.__SUVG;const s=(%s)+(%s)*T;const q=window.__RTat(s,%s);const cx=q[0],cz=q[1],ry=q[2];const cy=W7.GH(cx,cz);g.position.set(cx,cy,cz);g.rotation.order='YXZ';g.rotation.y=ry;"
          "if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,%s,0,T-window.__lt);}window.__lt=T;const fx=Math.sin(ry),fz=Math.cos(ry);")%(s0,v,o,abs(v))
V={}
def SHV(name,body,n,dt=840,me=(60,200),extra="",people=False,wait=2500):
  s=SHF(name,body,n,dt=dt,me=me,people=people,extra=extra,wait=wait); return s
V["P1"]=lambda n: SHV("P1",CART(300,22)+"const qc=window.__RTat(s-8.5,2.6),qa=window.__RTat(s+45,0);"+L(("qc[0]","cy+1.9","qc[1]"),("qa[0]","cy+5.5","qa[1]"),50),n,me=(40,-600),extra=RT+NACRE+NOME+NOCAR2)
FOVA=lambda h,v: "(window.innerWidth>window.innerHeight?%s:%s)"%(h,v)
V["P1"]=lambda n: SHV("P1",CART(250,20)+"const qc=window.__RTat(s-8.5,2.4),qa=window.__RTat(s+45,0);"+L(("qc[0]","cy+1.9","qc[1]"),("qa[0]","cy+6.5","qa[1]"),FOVA(50,64)),n,me=(40,-600),extra=RT+NACRE+NOME+NOCAR2)
V["P1"]=lambda n: SHV("P1",CART(250,21)+"const qc=window.__RTat(s-8.5,3.1),qa=window.__RTat(s+45,0.5);"+L(("qc[0]","cy+1.9","qc[1]"),("qa[0]","cy+6.5","qa[1]"),FOVA(50,64)),n,me=(40,-600),extra=RT+NACRE+NOME+NOCAR2)
# forêt : piste de la jungle autour du Mont
def CARJT(a0,v):
  return ("const W7=window.__W();const g=window.__SUVG;const M=W7.MT,R=M.R*0.97;const a=(%s)+(%s)*T/R;const cx=M.x+Math.cos(a)*R,cz=M.z+Math.sin(a)*R;const ry=Math.atan2(-Math.sin(a),Math.cos(a));const cy=W7.GH(cx,cz);g.position.set(cx,cy,cz);g.rotation.order='YXZ';g.rotation.y=ry;"
          "if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,%s,0,T-window.__lt);}window.__lt=T;const fx=Math.sin(ry),fz=Math.cos(ry);")%(a0,v,abs(v))
V["P2"]=lambda n: SHV("P2",CARJT(2.3,20)+L(("cx-fx*8+fz*2.5","cy+1.6","cz-fz*8-fx*2.5"),("cx+fx*20","cy+1.8","cz+fz*20"),FOVA(52,66)),n,dt=600,me=(-400,-1700),extra=CARJ("hyper")+NOME+NOCAR2)
V["P3"]=lambda n: SHV("P3","const a=0.6+0.12*U;"+L(("-43+46*Math.cos(a)","7+U","-2856+46*Math.sin(a)"),("-43","7","-2856"),FOVA(50,62)),n,dt=690,me=(40,-2760),extra=NOSUV+NOME)
V["P4"]=lambda n: SHV("P4",CART(60,20)+"const qa=window.__RTat(s+2,0);"+L(("cx-fz*9+fx*2","cy+1.4","cz+fx*9+fz*2"),("qa[0]","cy+1.2","qa[1]"),FOVA(46,60)),n,dt=650,me=(40,-900),extra=RT+CARJ("gt")+NOME+NOCAR2)
V["P5"]=lambda n: SHV("P5",CARX(-60,16,-52.4,"Math.PI/2")+L(("cx-8+1.5*T","1.3","-54.2"),("cx+18","1.8","-50.5"),FOVA(52,66)),n,me=(-80,-40),extra=CARJ("coupe")+NOME+NOCAR2)
V["P6"]=lambda n: SHV("P6",L(("-560-30*U","85-6*U","395"),("-1150","0","330"),FOVA(50,62)),n,dt=690,me=(-540,330),extra=NOSUV+NOME)
V["P7"]=lambda n: SHV("P7",L(("70","20+24*U","140"),("28","78+18*U","-28"),FOVA(58,62)),n,me=(60,120),extra=NOSUV+NOME)
V["P3"]=lambda n: SHV("P3","const a=0.6+0.05*U;"+L(("-43+95*Math.cos(a)","14","-2856+95*Math.sin(a)"),("-43","9","-2856"),FOVA(40,50)),n,dt=690,me=(60,-2740),extra=NOSUV+NOME)
V["P4"]=lambda n: SHV("P4",CART(60,20)+L(("cx+fx*10-fz*5","cy+1.3","cz+fz*10+fx*5"),("cx","cy+0.9","cz"),FOVA(40,52)),n,dt=650,me=(40,-900),extra=RT+CARJ("gt")+NOME+NOCAR2)
V["P5"]=lambda n: SHV("P5",CARX(-60,16,-52.4,"Math.PI/2")+L(("cx-7.5+1.0*T","1.2","-54.6"),("cx+18","1.6","-50.5"),FOVA(52,66)),n,me=(-80,-40),extra=CARJ("or")+NOME+NOCAR2)
V["P3"]=lambda n: SHV("P3","const W7=window.__W();const R=W7.REX.d.g.position;let dx=-43-R.x,dz=-2856-R.z;const dl=Math.hypot(dx,dz)||1;dx/=dl;dz/=dl;const gy=W7.GH(R.x,R.z);"+L(("R.x+dx*40+dz*(12-4*U)","gy+4+1.5*U","R.z+dz*40-dx*(12-4*U)"),("R.x","gy+13","R.z"),FOVA(52,64)),n,dt=690,me=(60,-2740),extra=NOSUV+NOME)
V["P3"]=lambda n: SHV("P3","const W7=window.__W();const R=W7.REX.d.g.position;let dx=-43-R.x,dz=-2856-R.z;const dl=Math.hypot(dx,dz)||1;dx/=dl;dz/=dl;const gy=W7.GH(R.x,R.z);const D=(window.innerWidth>window.innerHeight?40:60);"+L(("R.x+dx*D+dz*(12-4*U)","gy+4+1.5*U","R.z+dz*D-dx*(12-4*U)"),("R.x","gy+(window.innerWidth>window.innerHeight?13:12)","R.z"),FOVA(52,64)),n,dt=690,me=(60,-2740),extra=NOSUV+NOME)
V["P1b"]=lambda n: SHV("P1b",CART(342.75,21)+"const qc=window.__RTat(s-8.5,3.1),qa=window.__RTat(s+45,0.5);"+L(("qc[0]","cy+1.9","qc[1]"),("qa[0]","cy+6.5","qa[1]"),FOVA(50,64)),n,me=(40,-600),extra=RT+NACRE+NOME+NOCAR2)
