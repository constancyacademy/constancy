import sys,json,os; sys.path.insert(0,'/root/cap'); exec(open('/root/cap/lib212.py').read())
# vacances4_b2 : Dino Resort de nuit SANS le train du grand huit · noms : W.RES W.buildResort
# job : [nom, p, t, fov, n, dp, dt(visée), t0 tour (None = libre), every, acc(p), accT]
out=sys.argv[1]; J=json.loads(sys.argv[2]); Wd=int(sys.argv[3])
PRE=int(os.environ.get("PRE","60"))
BASE=("{const X5=window.__W().XM;if(X5&&X5.snow&&!X5.snow.__h){X5.snow.__h=1;Object.defineProperty(X5.snow,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
 "{const g=window.__GT;if(g)g.position.set(0,-500,0);}window.__W().G.dawn=0;"
 "{const W=window.__W();if(!W.RES.grp)W.buildResort();(W.RES.train||[]).forEach(o=>{const L=o&&o.isObject3D?[o]:Object.values(o||{}).filter(v=>v&&v.isObject3D);L.forEach(m=>{if(!m.__h){m.__h=1;Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}});});}")
sh=[]
w=mk("warm",BASE+lk([-60,30,-2950],[-150,15,-3010],60),n=1,dt=840); w["pre"]=5; w["fps"]=60; sh.append(w)
for j in J:
  nm,p,t,fov,n,dp,dq,t0=j[:8]; ev=j[8] if len(j)>8 else 1; ap=j[9] if len(j)>9 else [0,0,0]; at=j[10] if len(j)>10 else [0,0,0]
  body=BASE+"const U=T-%f;const R=window.__W().RES;"%((PRE+1)/60.0)
  if t0 is not None: body+="if(R){R.t=%f+U;}"%t0
  body+="return {p:[%f+(%f)*U+(%f)*U*U,%f+(%f)*U+(%f)*U*U,%f+(%f)*U+(%f)*U*U],t:[%f+(%f)*U+(%f)*U*U,%f+(%f)*U+(%f)*U*U,%f+(%f)*U+(%f)*U*U],fov:%f};"%(p[0],dp[0],ap[0],p[1],dp[1],ap[1],p[2],dp[2],ap[2],t[0],dq[0],at[0],t[1],dq[1],at[1],t[2],dq[2],at[2],fov)
  s=mk(nm,body,n=n,dt=840); s["pre"]=PRE; s["fps"]=60
  if ev>1: s["every"]=ev
  sh.append(s)
print(run(sh,out,w=Wd,h=Wd*16//9))
