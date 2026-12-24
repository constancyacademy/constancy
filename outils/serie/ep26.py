# Essais « formats américains » (26.12) · 9 : Le même saut, de 0 $ à 1 000 000 $ (Stunt Park, vraie physique du jeu)
exec(open('/root/w/n24/nlib.py').read())
E_=os.environ.get
OFF="window.__EX=null;for(const k of ['__SUVR','__GIV','__REN'])if(window[k])window[k].visible=false;{const W9=window.__W();if(W9.P.dmgs)W9.P.dmgs={};if(window.__DMG)window.__DMG.dirty=true;}window.__LG=[];"
T_=lambda p,t,f:"return {p:[%s],t:[%s],fov:%s};"%(p,t,f)
CARS9={"citadine":40,"coupe":52,"suv":54,"gt":68,"hyper":84,"minuit":104,"or":108,"nacre":112}
ZL=-929.0 # lèvre du grand tremplin
LOG="window.__LG&&window.__LG.push([+T.toFixed(3),+c.z.toFixed(1),+(c.jy||0).toFixed(2),+c.v.toFixed(1),+(window.__W().GH(c.x,c.z)).toFixed(2)]);"
CAM9={ # poursuite, même cadre pour chaque voiture
 "P":T_("c.x+1.6,cy+2.3,c.z-7.6","c.x-0.1,cy+0.9,c.z+6","58"),
 "Q":"const g0=Math.min(window.__W().GH(c.x,c.z),3),hh=cy-g0;"+T_("c.x-1.35,g0+1.75+0.72*hh,c.z-8.2","c.x+0.12,g0+1.35+0.86*hh,c.z+6","60"),
 "N":"const g0=Math.min(window.__W().GH(c.x,c.z),3),hh=cy-g0;"+T_("c.x-0.35,g0+1.75+0.72*hh,c.z-8.2","c.x+0.05,g0+1.35+0.86*hh,c.z+6","60"), # la Constancy City saute 2 m plus à gauche : l'éolienne ne la cache pas
 "S":"const g0=0.8;"+T_("-462.5+0.012*(c.z+929),1.7,Math.max(-938,c.z-9)","c.x+0.6,1.6+0.8*(cy-g0),c.z+3","58"),
 "L":T_("-456,1.2,-915+0.35*(c.z+929)","c.x,cy+1,c.z","50"),
 "D":T_("-463,1.3,-921","c.x,cy+0.8,c.z","62-12*Math.min(1,T/2)")}
# halos de voiture trop forts sur la neige au ras du sol : plafonnés à la prise (LX9="$DOUX")
DOUX="window.__EX=()=>{const W=window.__W();if(!window.__LS){window.__LS=[];W.scene.traverse(o=>{if(o.isLight&&(o.isPointLight||o.isSpotLight))window.__LS.push(o);});}if(!W.camera.__k){W.camera.__k=1;const r=W.scene.onBeforeRender;W.scene.onBeforeRender=function(){window.__LS.forEach(o=>{if(o.intensity>.38)o.intensity=.38;});if(r)r.apply(this,arguments);};}};"
def D9(cid,cm_,n,ev,back=10,k=0.6,x=-470):
  v=CARS9[cid]*k
  return DSHOT("9%s_%s"%(cm_,cid),cid,(x,ZL-16-back,0),v,[[x,400]],LOG+CAM9[cm_],n,vt=v,wait=int(E_("W9","9000")),every=ev,extra=OFF+(DOUX if cid=="nacre" else ""),pre=6,look=5)
if __name__=="__main__":
  sh=[]
  for a in sys.argv[2:]:
    c,cm_,n,ev=a.split(':'); sh.append(D9(c,cm_,int(n),int(ev),float(E_("BACK","10")),x=float(E_("X9","-470"))))
  run(sh,sys.argv[1],w=int(E_("W","1080")),h=int(E_("H","1920")))
