import os,sys,json
exec(open('/root/w/fe/ex.py').read())
SIGNOFF="{const W6=window.__W();W6.scene.traverse(o=>{if(o.isMesh&&o.material&&o.material.map&&o.material.map.image&&o.material.map.image.width===1024&&o.material.map.image.height===300&&o.material.side===2&&o.parent&&!o.parent.__hid){const p=o.parent;p.__hid=1;Object.defineProperty(p,'visible',{configurable:true,get:()=>false,set:()=>{}});}});}"
P={"x":13.5,"z":745,"r":3.14159265,"g":[]}
V=float(os.environ.get("VV","27"))
P2={"x":-232,"z":-59.6,"r":-1.5707963,"g":[]}
cams={
 "R1b":CARP(P2,"%f*T"%V,str(V))+"return {p:[cx+11.5-0.9*T,cy+3.6-0.25*T,cz+1.2],t:[cx-40,cy+3.2,-58.2],fov:56};",
 "R1":CARP(P2,"%f*T"%V,str(V))+"return {p:[cx+11.5-0.9*T,cy+3.6-0.25*T,cz-0.6],t:[cx-40,cy+3.2,-57.5],fov:56};",
 "R2":CARP(P2,"%f*T"%V,str(V))+"return {p:[cx+8.5-0.6*T,cy+1.4,cz+2.6-0.4*T],t:[cx-40,cy+3.5,-58.5],fov:58};",
 "A1":CARP(P,"%f*T"%V,str(V))+"return {p:[cx+1.6,cy+9.5-1.6*T,cz+17-0.8*T],t:[cx-0.6,cy+0.3,cz-42],fov:58};",
 "A2":CARP(P,"%f*T"%V,str(V))+"return {p:[cx+3.2-0.5*T,cy+2.2,cz+10.5-0.6*T],t:[cx-0.8,cy+1.6,cz-50],fov:60};",
}
sel=sys.argv[1].split(','); n=int(sys.argv[3]); fps=int(sys.argv[4]); W_=int(sys.argv[5])
sh=[SH("x",cams[sel[0]],1,cid="hyper",dt=420,extra=SIGNOFF)]
for k in sel:
  s=SH(k,cams[k],n,cid="hyper",dt=420,extra=SIGNOFF,fps=fps); sh.append(s)
print(run(sh,sys.argv[2],w=W_,h=W_*16//9,name=os.path.basename(sys.argv[2])))
