import sys
sys.path.insert(0,'/root/cap'); sys.path.insert(0,'/home/claude/rushes/outils/capture')
exec(open('/home/claude/rushes/outils/capture/mkshots_creature_b2.py').read())
def LT2(i): return "{const W6=window.__W();if(!window.__LT){window.__LT=new THREE.PointLight(0xffe6f2,0,140,1.0);W6.scene.add(window.__LT);}window.__LT.intensity=%s;}"%i
def MKJ(name,body,n=1,o=0,light=0,wait=2500,fps=60,pre=3):
  s=_MK(name,body,n=n,o=o,js=NOAURA+AWAY+LT2(light),wait=wait); s["fps"]=fps; s["pre"]=pre; s["toff"]=o; return s
NOBEAM="{const W6=window.__W();if(!window.__NB){window.__NB=1;let n=0;try{if(W6.JW&&W6.JW.beams){[].concat(W6.JW.beams).forEach(b=>{const o=b&&(b.mesh||b);if(o&&o.isObject3D){Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});n++;}});}}catch(e){}W6.scene.traverse(o=>{if(!o.isMesh||!o.material||o.material.blending!==THREE.AdditiveBlending)return;if(!o.geometry.boundingBox)o.geometry.computeBoundingBox();const b=o.geometry.boundingBox;const h=(b.max.y-b.min.y)*o.scale.y;if(h>120){Object.defineProperty(o,'visible',{configurable:true,get:()=>false,set:()=>{}});n++;}});console.log('LOG NB '+n);}}"
def MKJ(name,body,n=1,o=0,light=0,wait=2500,fps=60,pre=3,nobeam=True):
  s=_MK(name,body,n=n,o=o,js=NOAURA+AWAY+LT2(light)+(NOBEAM if nobeam else ""),wait=wait); s["fps"]=fps; s["pre"]=pre; s["toff"]=o; return s
