import os,math,sys,json
exec(open('/root/w/fe/ex.py').read())
CLR="{const F=window.__FW;if(F&&F.life){for(let i=0;i<F.n;i++){F.life[i]=0;F.pos[i*3+1]=-999;F.col[i*3]=F.col[i*3+1]=F.col[i*3+2]=0;}F.flash=0;}}"
FWON="{const F=window.__FW;if(F){F.next=1e9;F.party=0;}if(F&&F.pts){F.pts.visible=true;F.pts.material.visible=true;F.mat.uniforms.uI.value=window.__UI||1.15;}const W6=window.__W();W6.G.mode='play';}"
def BURSTW(x,y,z,t,key,c1=(1,.45,.8),c2=(1,.75,.25),n=200,spd=52,sz=4.4,ring=0,r0=5.0):
  return ("{const F=window.__FW;if(F&&F.pos&&U>=%f&&!window.%s){window.%s=1;const A={x:%f,y:%f,z:%f};"
          "const c1=[%f,%f,%f],c2=[%f,%f,%f],N=%d,S=%f,R0=%f;for(let q=0;q<N;q++){let dx,dy,dz;if(%d){const a=q/N*6.283;dx=Math.cos(a);dy=Math.sin(a)*0.3;dz=Math.sin(a);}else{dy=Math.random()*2-1;const a=Math.random()*6.283,r=Math.sqrt(1-dy*dy);dx=Math.cos(a)*r;dz=Math.sin(a)*r;}"
          "const cc=q%%2?c1:c2,s=S*(0.85+Math.random()*0.2);const i=F.i=(F.i+1)%%F.n,k=i*3;F.pos[k]=A.x+dx*R0*(0.8+Math.random()*0.4);F.pos[k+1]=A.y+dy*R0*(0.8+Math.random()*0.4);F.pos[k+2]=A.z+dz*R0*(0.8+Math.random()*0.4);F.v[k]=dx*s;F.v[k+1]=dy*s;F.v[k+2]=dz*s;F.life[i]=F.max[i]=(1.8+Math.random())*1.25;"
          "F.base[k]=cc[0];F.base[k+1]=cc[1];F.base[k+2]=cc[2];F.kind[i]=2;F.sz[i]=%f;}F.flash=Math.max(F.flash||0,0.12);}}")%(t,key,key,x,y,z,c1[0],c1[1],c1[2],c2[0],c2[1],c2[2],n,spd,r0,ring,sz)
PK=(1,.45,.8); GD=(1,.75,.25); CY=(.35,.8,1); RD=(1,.25,.35); VI=(.75,.4,1); GR=(.4,1,.55)
def RB(keys): return "if(!window.__rb){window.__rb=1;"+"".join("window.%s=0;"%k for k in keys)+"}"
def BW(bs):
  keys=[b[4] for b in bs]
  return "if(window.__rbT===undefined||T<window.__rbT){"+"".join("window.%s=0;"%k for k in keys)+"}window.__rbT=T;"+"".join(BURSTW(*b) for b in bs)
def SHF(name,body,n,pre=30,dt=840,extra="",me=(-520,-56),people=True,traf=True,wait=2500):
  js=NO+NOPLANE+HB+UNFPV+(notraf if traf else "")+HYP+NOSTAR+("" if people else HP)+SETME(*me)+PATHJS+FWON+CLR+extra
  b="const U=T-%f;"%((pre+1)/60.0)+FWON+body
  s=shot(name,b,dayT=dt,n=n,toff=0,wait=wait,js=js); s["far"]=20000; s["fps"]=60; s["pre"]=pre
  return s
