import sys,os,math,json,time; sys.path.insert(0,'/root/cap')
from h import *
def L(p,t,fov=60): return "return {p:[%s,%s,%s],t:[%s,%s,%s],fov:%s};"%(tuple(p)+tuple(t)+(fov,))
GV="{const W8=window.__W();W8.GUING.people.forEach(h=>{if(!h.__gv&&Math.abs(h.position.x+422)<40){h.__gv=1;Object.defineProperty(h,'visible',{configurable:true,get:()=>true,set:()=>{}});if(h.userData.cup){const c=h.userData.cup;Object.defineProperty(c,'visible',{configurable:true,get:()=>true,set:()=>{}});}}});}"
NOLIFE="{const W8=window.__W();const H=g=>{if(g&&g.isObject3D&&!g.__h){g.__h=1;Object.defineProperty(g,'visible',{configurable:true,get:()=>false,set:()=>{}});}};['heli','gulls','raptors','beach'].forEach(k=>{let v=W8.life&&W8.life[k];if(!v)return;const a=Array.isArray(v)?v:[v];a.forEach(o=>{if(!o)return;H(o.isObject3D?o:null);H(o.mesh);H(o.g);H(o.obj);});});}"
NOPAN="{const e=document.getElementById('screen');if(e){e.classList.add('hidden');e.innerHTML='';}}"
SNOWFIX="{const X=window.__W().XM;if(X&&X.snow){X.snow.material.sizeAttenuation=false;X.snow.material.size=4.5;X.snow.material.needsUpdate=true;}}"
x=lambda W: (W.GH, W.XM, W.STADIUM, W.MT)
g={'__name__':'stade'}; exec(open('/home/claude/rushes/outils/capture/mkshots_stade.py').read(),g)
P={}
def GL(p,t,fov=58): return GV+NOLIFE+L(p,t,fov)
P["G5"]=GL(("-432+1.2*T","1.9","88"),("-414","2.2","78"))
P["G7"]=GL(("-430","1.9","90-1.5*T"),("-414","2.4","80-1.5*T"),56)
P["G8"]=GL(("-434+1.5*T","2.6","70+2.5*T"),("-416","1.8","81"),56)
for k in ("S1","S2","S3","S4","S5"): P["ST"+k[1]]=g['S'][k][1]
# Mont Constantine MT (0 ; -2050), sommet 255 m : vue vers la ville
P["M1"]="const GH=window.__W().GH;const y=GH(0,-2050);"+L(("0","y+4","-2030+3*T"),("0","40","0"),55)
P["M2"]="const GH=window.__W().GH;const y=GH(30,-1990);"+L(("30","y+3","-1990+4*T"),("-40","30","-200"),50)
P["F1"]=NOLIFE+L(("4","9+0.5*T","-220-2*T"),("6","10","-260"),60)
P["F2"]=NOLIFE+L(("4","3","-200-3*T"),("6","14","-260"),62)
P["V1"]=NOLIFE+L(("-200+20*T","180","700"),("0","20","0"),55)
for i,(d,h,a) in enumerate([(160,70,0.0),(160,70,1.6),(160,70,3.1),(220,110,-1.6),(90,40,0.8)]):
  P["SD%d"%i]=NOLIFE+L(("-175+%f*Math.cos(%f+0.03*T)"%(d,a),"%f"%h,"985+%f*Math.sin(%f+0.03*T)"%(d,a)),("-175","0","985"),55)
P["SI"]=NOLIFE+L(("-175","25","985-60"),("-175","5","985+20"),70)
P["V2"]=NOLIFE+L(("150-25*T","140","420"),("28","120","-28"),55)
P["V3"]=NOLIFE+L(("-250","90+6*T","300"),("28","150","-28"),55)
P["V4"]=NOLIFE+L(("40","60+30*T","260"),("28","200","-28"),62)
P["SD6"]=NOLIFE+L(("-175+90*Math.cos(0.8+0.12*T)","40-4*T","985+90*Math.sin(0.8+0.12*T)"),("-175","2","985"),55)
P["SD7"]=NOLIFE+L(("-175+75*Math.cos(0.7+0.15*T)","28-3*T","985+75*Math.sin(0.7+0.15*T)"),("-185","8","975"),60)
P["V5"]=NOLIFE+L(("120-30*T","150-8*T","520-70*T"),("20","110","-60"),58)
P["V6"]=NOLIFE+L(("60-10*T","95","380-80*T"),("28","140","-28"),62)
P["V7"]=NOLIFE+L(("-60+40*T","120","360-30*T"),("28","130","-28"),55)
P["G9"]=GL(("-428+1.5*T","1.7","86-1*T"),("-418","1.6","79"),58)
if __name__=="__main__":
  sel=sys.argv[1].split(','); out=sys.argv[2]; w=int(sys.argv[3]) if len(sys.argv)>3 else 540
  ts=[float(x) for x in (sys.argv[4] if len(sys.argv)>4 else "0.2,1.4").split(',')]
  shots=[]
  for k in sel:
    for t in ts: shots.append(shot("%s_t%02d"%(k,int(t*10)),P[k],dayT=840,toff=t,wait=2500,js=notraf+NOPAN+SNOWFIX))
  print(run(shots,out,w=w,h=w*16//9))
