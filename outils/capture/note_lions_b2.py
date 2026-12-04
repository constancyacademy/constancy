exec(open('/root/w/li/plans.py').read().split('if __name__')[0])
def NOTE(bg):
  return "{document.body.style.setProperty('background','%s','important');const gm=document.getElementById('game');if(gm)gm.style.setProperty('visibility','hidden','important');const nb=document.getElementById('notes');nb.innerHTML='';nb.style.setProperty('zoom','3.3');nb.style.setProperty('width','300px','important');nb.style.setProperty('max-width','300px','important');window.__W().notify('red','<b>⚠️ Attention, fauves !</b> Des lions rôdent dans la savane. Reste à distance, ils ne plaisantent pas.',9999);setTimeout(()=>{document.querySelectorAll('#notes, #notes *').forEach(e=>e.style.setProperty('visibility','visible','important'));},200);}"%bg
sh=[]
for bg in ("#000000","#ffffff"):
  s=mkplan("H",n=1,extra=NOTE(bg),wait=3000); s["name"]="note_"+bg[1:]; sh.append(s)
run(sh,'/root/w/li/nt2',w=1080,h=1920)
CLEAN="(()=>{document.body.style.removeProperty('background');const gm=document.getElementById('game');gm.style.removeProperty('visibility');const nb=document.getElementById('notes');nb.innerHTML='';nb.style.removeProperty('zoom');nb.style.removeProperty('visibility');return 1;})()"
print(run([],'/root/w/li/nt2',ev=CLEAN))
