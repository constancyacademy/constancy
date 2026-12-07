import os,sys,json
exec(open('/root/w/fe/ex.py').read())
# grande roue qui tourne (W.FAIR.wheel, W.WRIDE), caméra dans une nacelle qui monte
RR0='0.223';RW='0.36'
SPIN="{const W6=window.__W();try{W6.WRIDE.on=true;W6.WRIDE.sp=%s;}catch(e){console.log('LOG spin '+e.message);}}"
def ROT(r0,w):
  return "{const W9=window.__W();const F=W9.FAIR,wp=F.wheel.position;if(window.__RT==null||T<window.__RTl){window.__RT=T;}window.__RTl=T;F.wheel.rotation.x=(%s)+(%s)*(T-window.__RT);F.gond.forEach(gd=>{const a=gd.a+F.wheel.rotation.x;gd.g.position.set(wp.x,wp.y+Math.sin(a)*32.4,wp.z+Math.cos(a)*32.4);});}"%(r0,w)
def NAC(k,dx,dy,dz,tx,ty,tz,fov):
  return (ROT(RR0,RW)+"const W8=window.__W();const F=W8.FAIR;const gd=F.gond[%d];const gp=gd.g.position;if(Math.round(T*60)%%30==0)console.log('LOG nac '+[T.toFixed(2),gp.x.toFixed(1),gp.y.toFixed(1),gp.z.toFixed(1),F.wheel.rotation.x.toFixed(3)].join(' '));"
          "return {p:[gp.x+(%s),gp.y+(%s),gp.z+(%s)],t:[gp.x+(%s),gp.y+(%s),gp.z+(%s)],fov:%s};")%(k,dx,dy,dz,tx,ty,tz,fov)
def WV(px,py,pz,fov):
  return (ROT(RR0,RW)+"const W8=window.__W();const F=W8.FAIR;const wp=F.wheel.position;return {p:[wp.x+(%s),(%s),wp.z+(%s)],t:[wp.x,wp.y-4,wp.z],fov:%s};")%(px,py,pz,fov)
js0=NO+NOPLANE+HB+UNFPV+notraf+HYP+NOSTAR+SETME(-300,-60)
def S(nm,body,n,sp="0.3",fps=60):
  s=shot(nm,body,dayT=420,n=n,wait=2500,js=js0+SPIN%sp); s["far"]=20000; s["fps"]=fps; s["pre"]=30; return s
EV="(()=>{const W=window.__W();const F=W.FAIR;return {w:[F.wheel.position.x,F.wheel.position.y,F.wheel.position.z,F.wheel.rotation.x],n:F.gond.length,g:F.gond.slice(0,4).map(g=>[g.a,g.g.position.x,g.g.position.y,g.g.position.z])};})()"
