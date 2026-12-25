# Essai A [V3] : voiturette filmée côté passager (la caisse cache les jambes), sans les halos de phares mal placés sur ce véhicule
exec(open('/root/w/n28/ep28.py').read().split('def G9')[0])
CG["Q"]="const g0=Math.min(window.__W().GH(c.x,c.z),3),hh=cy-g0;"+T_("c.x+1.0,g0+1.6+0.8*hh,c.z-5.6","c.x-0.1,g0+1.1+0.88*hh,c.z+6","58")
CG["G"]=T_("-476.8,2.6,-923.5+0.72*Math.max(0,c.z+919)","c.x,2.15+0.75*(cy-0.8),c.z","60")
# le bas des jambes s'arrête au plancher de la voiturette
CLIP=("const R=window.__W().renderer;R.localClippingEnabled=true;const V=p.constructor;if(!window.__PLN){const P0=R.clippingPlanes;window.__PLN=null;}m.updateMatrixWorld(true);const u=new V(0,1,0).transformDirection(m.matrixWorld),q=new V(0,FLOOR,0).applyMatrix4(m.matrixWorld);"
 "if(!window.__PL9){window.__PL9=new THREE.Plane(u.clone(),0);M.traverse(o=>{if(o.material)(Array.isArray(o.material)?o.material:[o.material]).forEach(k=>{k.clippingPlanes=[window.__PL9];k.needsUpdate=true;});});}window.__PL9.normal.copy(u);window.__PL9.constant=-u.dot(q);").replace('if(!window.__PLN){const P0=R.clippingPlanes;window.__PLN=null;}','').replace('FLOOR',E_('FL','0.40'))
NET=("{const f0=window.__EX;window.__EX=()=>{const m=window.__GF,M=window.__W().meMesh;if(m){m.traverse(o=>{if(o.isSprite)o.visible=false;});const p=M.position,c=window.__W().G.car,ch=Math.cos(c.h),sh=Math.sin(c.h);p.y+=%s;p.x-=ch*%s;p.z+=sh*%s;CLIP}};}".replace('CLIP',CLIP)%(E_("SIT","0.5"),E_("IN","0.2"),E_("IN","0.2")))
def G9(cm_,n,ev,back):
  return DSHOT("9G"+cm_,"citadine",(-470,ZL-16-back,0),10.2,[[-470,400]],LOG+CG[cm_],n,vt=30,wait=int(E_("W9","9000")),every=ev,extra=OFF+GOLF+NET,pre=6,look=5)
GOLF=GOLF[:-1]+"m.traverse(o=>{if(o.material&&o.material.color&&[0x1f4e8c,0x1f6b3a].includes(o.material.color.getHex()))o.material.color.setHex(0xb3242c);});}" # sac rouge sur tous les plans (couleur tirée au hasard par le jeu)
if __name__=="__main__":
  sh=[]
  for a in sys.argv[2:]:
    cm_,n,ev,b=a.split(':'); sh.append(G9(cm_,int(n),int(ev),float(b)))
  run(sh,sys.argv[1],w=int(E_("W","1080")),h=int(E_("H","1920")))
