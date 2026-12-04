import sys,json,math; sys.path.insert(0,'/root/cap'); from h import *
LX,LZ=735.4,-1128.0
LIONS=[(728.71,-1132.95,1.0845),(730.72,-1125.66,1.2114),(746.65,-1125.61,3.4241)]
L=lambda p,t,f=60: "return {p:[%s],t:[%s],fov:%s};"%(p,t,f)
NOHYPE="{const W7=window.__W();window.__fwBig=0;W7.scene.traverse(o=>{if(o.name==='hypeBillets'||o.name==='billetsRoute'||o.name==='billetsReve'){Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
GHJ="const GH9=(x,z)=>window.__W().GH(x,z);"
def mk(name,body,n=1,w=1500,dayT=690,fps=None,js="",pre=""):
  s=shot(name,body,dayT=dayT,n=n,wait=w,js=notraf+NOHYPE+js,pre=GHJ+pre); s["far"]=20000
  if fps: s["fps"]=fps
  return s
def sheet(out,names,cols=6,sc=0.25):
  from PIL import Image
  import glob
  fs=[]
  for n in names: fs+=sorted(glob.glob(out+'/'+n+'_*.png'))
  ims=[Image.open(f) for f in fs]; w,h=int(ims[0].width*sc),int(ims[0].height*sc)
  rows=(len(ims)+cols-1)//cols; I=Image.new('RGB',(w*cols,h*rows))
  for i,im in enumerate(ims): I.paste(im.resize((w,h)),((i%cols)*w,(i//cols)*h))
  p=out+'_sheet.png'; I.save(p); return p
