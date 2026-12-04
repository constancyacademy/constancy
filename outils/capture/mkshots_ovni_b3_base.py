import sys,json,math; sys.path.insert(0,'/root/cap'); from h import *
NOUFO=open('/root/cap/noufo.js').read()
SETUP="""{const W6=window.__W();const G6=W6.G,U6=W6.UFO;const x=%f,z=%f;G6.onFoot=true;G6.me.x=x;G6.me.z=z;G6.me.h=%f;const mm=W6.meMesh;if(mm){if(mm.parent!==W6.scene)W6.scene.add(mm);mm.position.set(x,W6.GH(x,z)+0.25,z);mm.rotation.set(0,%f,0);mm.visible=true;}U6.st=null;U6.leave=null;if(U6.crew)U6.crew.forEach(a=>a.visible=false);if(U6.dome){U6.dome.material.opacity=0.85;U6.dome.material.depthWrite=true;}U6.beam.visible=false;U6.mesh.rotation.set(0,0,0);G6.ufoRide={t:0,x:x,z:z,gy:W6.GH(x,z)%s};G6.farT=0;window.__RT0=%f;}"""
PRE="""const W6=window.__W(),R6=W6.G.ufoRide,U6=W6.UFO;if(R6)R6.t=window.__RT0+T;if(U6.crew&&!U6.__bp){U6.__bp=1;U6.crew.forEach(a=>{const b=a.userData&&a.userData.bub;if(b)Object.defineProperty(b,'visible',{configurable:true,get:()=>false,set:()=>{}});});}const M6=U6.mesh.position;const gy=R6?R6.gy:0;"""
CLOUD="if(!window.__NCL){window.__NCL=1;W6.scene.traverse(o=>{if(o.isInstancedMesh&&o.material&&o.material.uniforms&&o.material.uniforms.sheet){Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
X,Z,HD=-112.0,-250.0,0.0
def setup(t0,h=None,dest=None,x=None,z=None):
  d="" if dest is None else ",dest:{x:%f,z:%f}"%dest
  hh=HD if h is None else h
  return SETUP%(x if x is not None else X,z if z is not None else Z,hh,hh,d,t0)
def mk(name,t0,body,n=1,w=1500,fps=None,h=None,dest=None,x=None,z=None,extra=""):
  s=shot(name,body,dayT=840,n=n,wait=w,js=notraf+setup(t0,h,dest,x,z)+extra,pre=PRE+CLOUD); s["far"]=20000
  if fps: s["fps"]=fps
  return s
def sheet(out,names,cols=6,sc=0.25):
  from PIL import Image
  import glob
  fs=[]
  for n in names: fs+=sorted(glob.glob(out+'/'+n+'_*.png'))
  if not fs: return None
  ims=[Image.open(f) for f in fs]; w,h=int(ims[0].width*sc),int(ims[0].height*sc)
  rows=(len(ims)+cols-1)//cols; I=Image.new('RGB',(w*cols,h*rows))
  for i,im in enumerate(ims): I.paste(im.resize((w,h)),((i%cols)*w,(i//cols)*h))
  p=out+'_sheet.png'; I.save(p); return p
NOHYPE="{const W7=window.__W();window.__fwBig=0;W7.scene.traverse(o=>{if(o.name==='hypeBillets'||o.name==='billetsRoute'||o.name==='billetsReve'){Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
L=lambda p,t,f=60: "return {p:[%s],t:[%s],fov:%s};"%(p,t,f)
H=0.25*math.pi
DEST=(3.6,28.0)
