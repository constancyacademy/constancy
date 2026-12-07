import sys
exec(open('/root/w/zp/j4.py').read().split('if __name__')[0])
PL=("{const X=window.__X();if(!window.__PL){window.__PL=X.planes.splice(0,1)[0];}const m=window.__PL.mesh;delete m.visible;m.visible=true;}")
def PLPOS(x,y,z,ry): return "{const m=window.__PL.mesh;m.position.set(%s,%s,%s);m.rotation.set(0,%s,0,'YXZ');}"%(x,y,z,ry)
NOPL="{if(window.__PL){const m=window.__PL.mesh;Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
def F(s,fps=4):
  s["fps"]=fps; s["pre"]=1; return s
LN="{const m=window.__LN;delete m.visible;m.visible=true;}"
NOLN="{const m=window.__LN;if(m)Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}"
def LNPOS(x,y,z,ry): return "{const m=window.__LN;m.position.set(%s,%s,%s);m.rotation.set(0,%s,0,'YXZ');}"%(x,y,z,ry)
WK="{const W6=window.__W();if(!window.__WK){window.__WK=1;let k=0;(W6.WALKERS||[]).forEach(w=>{if(Math.round(w.path[0][0])==-416){w.s=30+k*4.2+(k%2)*1.5;w.off=((k%3)-1)*1.1;w.v=Math.abs(w.v)*(k%3==0?1:-1);k++;}});}}"
S=[]
S.append(SHF("w0",CARX(-925,-16,330,"-Math.PI/2")+L(("cx+9","3","cz"),("cx","1","cz"),60),1,dt=690,me=(-800,320),extra=NACRE+NOPL+NOLN))
S.append(SHF("A",CARX(-925,-16,330,"-Math.PI/2")+"const gg=W7.GH(cx,cz);"+L(("cx+9","gg+1.4","cz+1.5"),("cx-30","gg+10","cz"),68),165,dt=690,me=(-800,320),extra=NACRE+NOPL+NOLN))
S.append(SHF("B",WK+L(("-410","1.4","199+1.5*U"),("-417","1.8","232"),50),90,dt=690,me=(-400,150),extra=NOSUV+NOPL+NOME+NOLN))
S.append(SHF("P",CARX(-880,-16,330,"-Math.PI/2")+"const gg=W7.GH(cx,cz);"+LNPOS("cx+20-85*U","gg+34","cz+3","-Math.PI/2")+L(("cx+6","gg+0.7","cz-2.5"),("cx-25","gg+14","cz+2"),74),185,dt=690,me=(-800,320),extra=NACRE+NOPL+LN))
run(S,"/root/w/zp/fin",1080,1920,wait=False,name="fin1")
print('sent')
