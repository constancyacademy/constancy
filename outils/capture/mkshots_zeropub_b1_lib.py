import sys
exec(open('/root/w/zp/j4.py').read().split('if __name__')[0])
PL=("{const X=window.__X();if(!window.__PL){window.__PL=X.planes.splice(0,1)[0];}const m=window.__PL.mesh;delete m.visible;m.visible=true;}")
def PLPOS(x,y,z,ry): return "{const m=window.__PL.mesh;m.position.set(%s,%s,%s);m.rotation.set(0,%s,0,'YXZ');}"%(x,y,z,ry)
NOPL="{if(window.__PL){const m=window.__PL.mesh;Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
def F(s,fps=4):
  s["fps"]=fps; s["pre"]=1; return s
S=[]
# A : Constancy City qui arrive vers la caméra, tours derrière
S.append(F(SHF("a1",CARX(-640,-16,330,"-Math.PI/2")+"const gg=W7.GH(cx,cz);"+L(("cx-13","gg+1.3","cz+3.2"),("cx+4","gg+1.6","cz"),52),4,dt=690,me=(-800,320),extra=NACRE+NOPL)))
S.append(F(SHF("a2",CARX(-640,-16,330,"-Math.PI/2")+"const gg=W7.GH(cx,cz);"+L(("cx-10","gg+0.8","cz-3.5"),("cx+6","gg+2.5","cz+1"),56),4,dt=690,me=(-800,320),extra=NACRE+NOPL)))
# P : l'avion qui double la voiture au ras des palmiers
S.append(F(SHF("p1",CARX(-700,-16,330,"-Math.PI/2")+"const gg=W7.GH(cx,cz);"+PLPOS("cx+60-70*U","gg+38","cz+2","-Math.PI/2")+L(("cx+9","gg+1.6","cz+1.5"),("cx-30","gg+9","cz"),66),6,dt=690,me=(-800,320),extra=NACRE+PL)))
run(S,"/root/w/zp/rep2",540,960,wait=False,name="rep2")
print("ok")
