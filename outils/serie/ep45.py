# 02.01 · 17h : « Le même saut. Avec des taxis dessous. » [V3] · cadrages neufs, conducteur visible, ralenti en vraies images (FPS=120)
# python3 ep45.py <dossier> voiture:caméra:n:pas:recul
_s=open('/root/rushes/outils/serie/ep38.py').read(); exec(_s.split('\nif __name__')[0].replace("def G38","def _G38"))
# H : face à la voiture, au bout de la rangée de taxis, elle passe au-dessus et vient vers nous
CAM9["H"]="const ze=__ZE__,hh=cy-Math.min(window.__W().GH(c.x,c.z),3);"+T_(E_("HP","c.x+3.4,4.3,ze"),E_("HT","c.x-%s,0.6+0.55*hh+%s*(ze-Math.min(c.z,ze-9)),Math.min(c.z,ze-9)"%(E_("DX","0.3"),E_("TLT","0.2"))),E_("HF","54"))
CAM9["S"]=CAM9["W"]=CAM9["H"]  # W : ralenti commencé en vol (TOFF secondes sautées après la 1re image, 180 s au plus par prise)
VOI="if(!window.__VOI)window.__VOI=()=>{const v=new THREE.Vector3();window.__W().scene.traverseVisible(o=>{if(o.isSprite&&o.layers.mask&&o.getWorldScale(v).x>300)o.layers.mask=0;});};window.__VOI();"
def G45(k,cm_,n,ev,back):
  x={"nacre":-467.8}.get(k,-470); v=CARS9[k]*.6
  s=DSHOT("9%s_%s"%(cm_,k),k,(x,ZL-16-back,0),v,[[x,400]],VOI+LOG+(CGT if k=="gt" else "")+CAM9[cm_].replace("__ZE__",str(Z0T+PT*(NT[k]-1)+float(E_("DZE","10")))),n,vt=999,wait=int(E_("W9","9000")),every=ev,extra=(CGT if k=="gt" else "")+OFF+KO+TAX(NT[k],x)+(DOUX if k=="nacre" else ""),pre=int(E_("PRE","6")),look=5)
  if E_('FPS',''): s['fps']=float(E_('FPS',''))
  if E_('TOFF',''): s['toff']=float(E_('TOFF',''))
  return s
if __name__=="__main__": exec(_s.split('if __name__=="__main__":')[1].replace("\n  ","\n").replace("G38(","G45(").strip())
