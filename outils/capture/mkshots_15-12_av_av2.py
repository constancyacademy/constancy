exec(open('/root/w/av/av.py').read().split('if __name__==')[0])
ROT="(window.__AVR2=window.__AVR2||(()=>{const r=[];window.__AV.traverse(o=>{if(o.isGroup&&o.children.some(c=>c.geometry&&c.geometry.type==='CircleGeometry'))r.push(o);});return r;})()).forEach(r=>{r.rotation.z=T*70;});"
XA=float(os.environ.get("XA","-652"))
TA=("const V=56,px=%f+0.25*Math.sin(T*2.1),pz=712+V*T;const ss=(a,b,x)=>{const q=Math.min(1,Math.max(0,(x-a)/(b-a)));return q*q*(3-2*q);};const PY=(t)=>1.1+3.9*ss(-0.1,1.15,t)+7*Math.max(0,t-1.95)*Math.max(0,t-1.95)+0.08*Math.sin(t*5);const py=PY(T),vy=(PY(T+0.02)-PY(T-0.02))/0.04;"
    "{const g=window.__AV;g.rotation.order='YXZ';g.position.set(px,py,pz);g.rotation.set(-Math.atan2(vy,V)*0.9,0,0.05*Math.sin(T*2.6));%s}")%(XA,ROT)
CA2="const d=21.5-4.0*ss(0,1.6,T);return {p:[px+2.6-1.9*T,py+0.2+0.25*T,pz+d],t:[px-0.1,py+3.0,pz],fov:62};"
# sortie : plan large derrière l'avion qui vire vers la ville
XC0=float(os.environ.get("XC","-683"))
S2={"A":(TA+CA2),"C":(TR()+ROT+CC)}
if __name__=="__main__":
  out=sys.argv[1]; Wd=int(sys.argv[2]); sh=[ASH("w0",S2["A"],2,pre=3,wait=int(os.environ.get("WAIT0","4000")))]
  for a in sys.argv[3:]:
    q=a.split(':'); k=q[0]; t0=float(q[1]); n=int(q[2]); ev=int(q[3]) if len(q)>3 else 1
    sh.append(ASH(k+"_%03d"%int(round(t0*100)),S2[k],n,t0=t0,every=ev))
  print(run(sh,out,w=Wd,h=Wd*16//9))
