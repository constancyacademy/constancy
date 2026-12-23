import os,sys
src=open('/root/w/n24/hv.py').read().rsplit('if __name__',1)[0]; exec(src)
# caméra du joueur (aucune caméra imposée) + interface du jeu visible
CSS="{let s=document.getElementById('y8css');if(!s){for(const q of document.querySelectorAll('style'))if(q.textContent.startsWith('body *:not(#game)'))q.disabled=true;s=document.createElement('style');s.id='y8css';document.head.appendChild(s);}const G=window.__W().G;G.camView=0;G.fpv=false;G.quiet=1e12;for(const e of document.querySelectorAll('body *'))if(!e.children.length||e.textContent.length<90){if(/Séisme|Zone sûre/.test(e.textContent)&&e.textContent.length<90)e.style.display='none';}}"
INI="{const I9=window.__INIT;window.__INIT=()=>{I9();const G=window.__W().G,h=document.getElementById('help');G.mission=null;G.helpTimer=0;if(h){h.innerHTML='';h.classList.remove('on');}};}"
def YB(n,ev):
  s=S('Y',n,ev); s['name']='B'; s['js']=s['js']+CSS+INI; s['camjs']="(()=>null)"; return s
run([YB(int(sys.argv[2]),int(sys.argv[3]))],sys.argv[1],w=int(os.environ.get('W',1920)),h=int(os.environ.get('H',1080)))
