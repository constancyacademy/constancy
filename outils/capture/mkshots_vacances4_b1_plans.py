import sys,json,os; sys.path.insert(0,'/root/cap'); exec(open('/root/cap/lib212.py').read())
# vacances4_b1 : Dino Resort de nuit (montagnes russes avec looping, tour de chute, lagune) · noms lus : W.RES W.buildResort
# job : [nom, p, t, fov, n, dp, dt, u0 (train, fraction du circuit, None = libre), t0 (tour de chute, s, None = libre), dayT, every]
out=sys.argv[1]; J=json.loads(sys.argv[2]); Wd=int(sys.argv[3])
PRE=int(os.environ.get("PRE","60"))
sh=[]
w=mk("warm","{const g=window.__GT;if(g)g.position.set(0,-500,0);}"+lk([-60,30,-2950],[-150,15,-3010],60),n=1,dt=840); w["pre"]=5; w["fps"]=60; sh.append(w)
for j in J:
  nm,p,t,fov,n,dp,dq,u0,t0=j[:9]; dt=j[9] if len(j)>9 else 840; ev=j[10] if len(j)>10 else 1
  body="{const X5=window.__W().XM;if(X5&&X5.snow&&!X5.snow.__h){X5.snow.__h=1;Object.defineProperty(X5.snow,'visible',{configurable:true,get:()=>false,set:()=>{}});}}{const g=window.__GT;if(g)g.position.set(0,-500,0);}const U=T-%f;const R=window.__W().RES;"%((PRE+1)/60.0)
  if u0 is not None: body+="if(R&&R.curve){R.u=%f+U*16/R.curve.getLength();}"%u0
  if t0 is not None: body+="if(R){R.t=%f+U;}"%t0
  body+="return {p:[%f+(%f)*U,%f+(%f)*U,%f+(%f)*U],t:[%f+(%f)*U,%f+(%f)*U,%f+(%f)*U],fov:%f};"%(p[0],dp[0],p[1],dp[1],p[2],dp[2],t[0],dq[0],t[1],dq[1],t[2],dq[2],fov)
  s=mk(nm,body,n=n,dt=dt); s["pre"]=PRE; s["fps"]=60
  if ev>1: s["every"]=ev
  sh.append(s)
print(run(sh,out,w=Wd,h=Wd*16//9))
