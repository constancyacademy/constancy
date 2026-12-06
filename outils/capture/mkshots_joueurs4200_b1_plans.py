exec(open('/root/w/fe/lib.py').read())
def CARX(x0,v,z,ry):
  return ("const W7=window.__W();const g=window.__SUVG;const cx=(%s)+(%s)*T,cz=%s;g.position.set(cx,W7.GH(cx,cz),cz);g.rotation.order='YXZ';g.rotation.y=%s;"
          "if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,%s,0,T-window.__lt);}window.__lt=T;")%(x0,v,z,ry,abs(v))
NOSUV="{const g=window.__SUVG;if(g){delete g.visible;g.visible=false;}}"
P={}
P["A"]=lambda n: SHF("A",CARX(-40,-14,-115.5,"-Math.PI/2")+L(("cx-9+1.5*T","1.0","-112.2"),("cx+0.5","0.9","-115.5"),54),n,me=(-70,-110),extra=CARJ("hyper"))
P["B"]=lambda n: SHF("B",L(("-77-1.5*U","1.8","-106"),("-88","2.4","-124"),56),n,me=(-66,-96),extra=NOSUV)
P["C"]=lambda n: SHF("C","const a=0.7+0.25*U;"+L(("84+17*Math.cos(a)","74","28+17*Math.sin(a)"),("84","70","28"),58),n,me=(80,30),extra=NOSUV)
P["D"]=lambda n: SHF("D",L(("70","20+24*U","140"),("28","78+18*U","-28"),62),n,me=(60,120),extra=NOSUV)
NACRE=CARJ("nacre")+"{const g=window.__SUVG;const n=g.userData.nacre;if(n&&!g.__nc){g.__nc=1;n.em=[];const H=o=>{if(o&&o.isObject3D)Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});};['pool','beams','halo','haloS','under'].forEach(k=>{const o=n[k];if(Array.isArray(o))o.forEach(H);else H(o);});}}"
P["C"]=lambda n: SHF("C",CARX(-820,-16,330,"-Math.PI/2")+"const gg=W7.GH(cx,cz);"+L(("cx+7.5-1.2*T","gg+1.6+0.5*T","cz+2.4-2.0*T"),("cx-2","gg+0.9","cz"),56),n,me=(-800,320),extra=NACRE)
if __name__=="__main__":
  names=sys.argv[1].split(','); out=sys.argv[2]; ns=[int(v) for v in sys.argv[3].split(',')]; w=int(sys.argv[4]) if len(sys.argv)>4 else 1080
  S=[P[nm](n) for nm,n in zip(names,ns)]
  run(S,out,w,w*16//9,wait=False); print("job envoyé")
