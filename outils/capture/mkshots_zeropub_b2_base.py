import sys
exec(open('/root/w/zp/j4.py').read().split('if __name__')[0])
NOPL="{if(window.__PL){const m=window.__PL.mesh;Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}}"
MKLN="{const W=window.__W(),F=window.__F();if(!window.__LN){const g=new THREE.Group();const m=F.modelInstance('plane_liner');m.position.z=-W.MODELS.plane_liner.size.z/2;g.add(m);W.scene.add(g);window.__LN=g;}}"
LN=MKLN+"{const m=window.__LN;delete m.visible;m.visible=true;}"
NOLN="{const m=window.__LN;if(m)Object.defineProperty(m,'visible',{configurable:true,get:()=>false,set:()=>{}});}"
def LNPOS(x,y,z,ry): return "{const m=window.__LN;m.position.set(%s,%s,%s);m.rotation.set(0,%s,0,'YXZ');}"%(x,y,z,ry)
def F(s,fps=4):
  s["fps"]=fps; s["pre"]=1; return s
