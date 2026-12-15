exec(open('/root/w/av/av.py').read().split('if __name__==')[0])
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a))))
V=float(os.environ.get("VV","66")); XA=-652.0; Z0=float(os.environ.get("Z0","695")); HF=2.49
X=[];Y=[];Z=[];H=[];K=[]
x,z,h=XA,Z0-V*1.0,0.0; dt=1/1200.
def yv(T): # altitude
  y=0.25+4.6*ss(0.05,1.25,T)+0.06*math.sin(T*5)
  u=max(0,T-2.58); return y+ (u*u*15 if u<0.9 else 12.15+27*(u-0.9)-max(0,u-1.9)**2*6)
def wv(T): return 1.66*ss(3.02,3.55,T)*(1-ss(4.55,5.20,T))
for k in range(int(8*1200)):
  T=k*dt-1.0
  if k%10==0: X.append(round(x,3));Y.append(round(yv(T),3));Z.append(round(z,3));H.append(round(h,4));K.append(round(wv(T),4))
  h+=wv(T)*dt; v=V-14*ss(2.6,3.9,T); x+=math.sin(h)*v*dt; z+=math.cos(h)*v*dt
if __name__=="__main__": print("cap final",h,"T 3",[ (round(X[int((t+1)*120)]),round(Y[int((t+1)*120)]),round(Z[int((t+1)*120)]),round(H[int((t+1)*120)],2)) for t in (0,1,1.35,1.75,2.1,2.5,3,3.5,4,4.5,5,5.5)])
D3={"X":X,"Y":Y,"Z":Z,"H":H,"K":K}
ROT="(window.__AVR3=window.__AVR3||(()=>{const r=[];window.__AV.traverse(o=>{if(o.isGroup&&o.children.some(c=>c.geometry&&c.geometry.type==='CircleGeometry')){r.push(o);o.children.forEach(c=>{if(c.geometry.type!=='CircleGeometry'){c.scale.x=0.45;}else{c.material=c.material.clone();c.material.color.setHex(0xb9a8c8);c.material.opacity=0.22;}});}});return r;})()).forEach(r=>{r.rotation.z=T*61;});"
TJ=("const D=window.__D3;const SI=(A,t)=>{const i=Math.max(0,t+1)*120,k=Math.min(A.length-2,Math.floor(i)),f=Math.min(1,i-k);return A[k]*(1-f)+A[k+1]*f;};const ss=(a,b,x)=>{const q=Math.min(1,Math.max(0,(x-a)/(b-a)));return q*q*(3-2*q);};"
    "const px=SI(D.X,T),py=SI(D.Y,T),pz=SI(D.Z,T),ph=SI(D.H,T),bk=SI(D.K,T-0.02)*0.68+0.04*Math.sin(T*2.6);const vy=(SI(D.Y,T+0.03)-SI(D.Y,T-0.03))/0.06;"
    "{const g=window.__AV;g.rotation.order='YXZ';g.position.set(px,py,pz);g.rotation.set(-Math.atan2(vy,62)*0.95,ph,-bk);%s}"
    "if(window.__lsq!==T){window.__lsq=T;const Wj=window.__W(),FX=Wj.FX;if(T<0.35)for(let q=0;q<9;q++){const sd=q%%2?1:-1;FX.mat.uniforms.col.value.setHex(0xe9e4ff);Wj.emitDust(px+sd*(0.5+Math.random()*1.5),-0.45,pz+1.0+Math.random()*3,sd*(1.5+Math.random()*3.5),50,0.07+Math.random()*0.10);FX.v[FX.i*3+1]=1.0+Math.random()*2.4;FX.g[FX.i]=9;FX.life[FX.i]=0.35+Math.random()*0.2;}}")%ROT
A3="const d=20.5-3.2*ss(0,1.5,T)+5.0*ss(1.75,2.6,T);const lx=2.4-3.0*ss(0,1.3,T)+3.4*ss(1.5,2.6,T);return {p:[px+lx,py+0.35+0.25*T+0.5*ss(2.0,2.6,T),pz+d],t:[px-0.1-1.2*ss(1.6,2.5,T),py+4.3+1.5*ss(0.3,1.4,T)+0.3*ss(1.9,2.5,T),pz],fov:62+13*ss(1.65,2.2,T)};"
B3=("const hl=SI(D.H,T-0.28),d=18.5+2.0*ss(3.0,4.2,T);const gx=Math.sin(hl),gz=Math.cos(hl);const qy=SI(D.Y,T-0.26);return {p:[px-gx*d,Math.max(3.4,qy+0.4+2.6*ss(3.3,4.4,T)),pz-gz*d],t:[px+Math.sin(ph)*16,py+8.7-5.4*ss(3.2,4.8,T),pz+Math.cos(ph)*16],fov:62};")
S3={"A":TJ+A3,"B":TJ+B3}
EX=open("/root/w/av/fix.js").read().replace("\n","")+"window.__TR=%s;"%os.environ.get("TRR","0")+"window.__D3=%s;"%json.dumps(D3)
if __name__=="__main__" and len(sys.argv)>2:
  out=sys.argv[1]; Wd=int(sys.argv[2]); sh=[ASH("w0",S3["A"],2,pre=3,extra=EX,wait=int(os.environ.get("WAIT0","4000")))]
  for a in sys.argv[3:]:
    q=a.split(':'); k=q[0]; t0=float(q[1]); n=int(q[2]); ev=int(q[3]) if len(q)>3 else 1
    sh.append(ASH(k+"_%03d"%int(round(t0*100)),S3[k],n,t0=t0,every=ev,extra=EX))
  print(run(sh,out,w=Wd,h=Wd*16//9))
