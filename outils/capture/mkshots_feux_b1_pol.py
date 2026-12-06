POL=("{const W9=window.__W();if(!window.__POL){const g=W9.makeCar({id:'trafic',color:0xffffff},{model:'car_police'});g.userData.patrol='car_police';W9.ambLights(g);W9.scene.add(g);window.__POL=g;}const g=window.__POL;delete g.visible;g.visible=true;window.__lt=null;}")
NOPOL="{const g=window.__POL;if(g){g.visible=false;}}"
def POLX(x0,v,z,ry="Math.PI/2"):
  # voiture de police qui roule sur z, cap +x, roues qui tournent, gyrophares (170 ms)
  return ("const W7=window.__W();const g=window.__POL;const cx=(%s)+(%s)*T,cz=%s;g.position.set(cx,W7.GH(cx,cz),cz);g.rotation.y=%s;"
          "if(window.__lt!=null&&T>window.__lt){W7.spinWheels(g,%s,0,T-window.__lt);}window.__lt=T;const ph=Math.floor(T*1000/170)%%2;const m=g.userData.ambL;if(m){m.red.color.setHex(ph?0xff2440:0x551018);m.blue.color.setHex(ph?0x0f1d55:0x3a7bff);}")%(x0,v,z,ry,v)
