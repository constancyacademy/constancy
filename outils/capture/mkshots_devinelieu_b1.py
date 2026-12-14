import sys,json; sys.path.insert(0,'/root/cap'); exec(open('/root/cap/lib212.py').read())
# devinelieu_b1 : gros plan du néon du moyeu de la grande roue, puis dézoom rapide (1,15-2,05 s) qui révèle la roue entière et la fête foraine, nuit
out=sys.argv[1]; n=int(sys.argv[2]); Wd=int(sys.argv[3]); fov0=float(sys.argv[4]) if len(sys.argv)>4 else 18
cam=("const U=T-61/60;const u=Math.min(1,Math.max(0,(U-1.2)/0.9));const s=u<0.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2;"
     "const a=[-555+0.9*U,40.6-0.25*U,-54.8+0.9*U],b=[-480-1.0*(U-2.1),26+0.3*(U-2.1),-62+1.2*(U-2.1)];"
     "const ta=[-575,40.2,-56],tb=[-575,37,-56];const L=(i)=>a[i]+(b[i]-a[i])*s,M=(i)=>ta[i]+(tb[i]-ta[i])*s;"
     "return {p:[L(0),L(1),L(2)],t:[M(0),M(1),M(2)],fov:%f+(58-%f)*s};")%(fov0,fov0)
s=mk("R2","{const g=window.__GT;if(g)g.position.set(0,-500,0);}"+cam,n=n,dt=840); s["pre"]=60; s["fps"]=60
w=mk("warm","{const g=window.__GT;if(g)g.position.set(0,-500,0);}"+lk([-555,40,-54],[-575,40,-56],18),n=1,dt=840); w["pre"]=5; w["fps"]=60
print(run([w,s],out,w=Wd,h=Wd*16//9))
