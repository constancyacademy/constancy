import json,os,time,sys
def run(jd,job,name,timeout=3600):
    f=f'{jd}/{name}.json'; json.dump(job,open(f+'.tmp','w')); os.rename(f+'.tmp',f)
    t=time.time()
    while not os.path.exists(f+'.done'):
        time.sleep(2)
        if time.time()-t>timeout: raise Exception('timeout')
    r=None
    if os.path.exists(f+'.res'): r=json.load(open(f+'.res'))
    if os.path.exists(f+'.err'): print('ERR',open(f+'.err').read()[:500])
    return r

# ---- avantapres_b1 (T2, monteur 7/12 20h30) : même caméra dans la V25 (12/11) et la V310 (7/12) ----
# Démons : V25 = git show 197213d:index.html + les assets de ce commit dans /root/v25site (git --work-tree=/root/v25site checkout 197213d -- .)
#          VD=/root/vendor NODE_PATH=$(npm root -g) setsid node capx.js <jobs_v25> v25   ·   ... capx.js <jobs_cur> cur
# Puis : python3 mkshots_avantapres_b1.py
TT="const T=window.__T0?(performance.now()-window.__T0)/1000:0;"
CAMS={
 'c1':"(G)=>{"+TT+"return {p:[260-9*T,60-1.2*T,300-11*T],t:[-62,30,35],fov:60};}",   # Constancy City, nuit
 'c2':"(G)=>{"+TT+"return {p:[120-7*T,12-0.8*T,4],t:[-7*T,8,4],fov:62};}",           # la rue, nuit
 'c3':"(G)=>{"+TT+"return {p:[-470,3,40-7*T],t:[-400,0.5,-50-7*T],fov:60};}",          # la plage, coucher (b2 : au bord de l'eau ; b1 : p [-500,6,60-7T] t [-380,4,-40-7T])
}
DAY={'c1':840,'c2':840,'c3':650}
HIDE="{const W6=window.__W();if(window.__FW&&window.__FW.pts)window.__FW.pts.visible=false;W6.scene.traverse(o=>{if(o.isSprite&&o.material&&o.material.map&&o.material.map.image&&o.material.map.image.width==512&&o.material.map.image.height==128)o.visible=false;});}"
if __name__=='__main__':
    import threading
    OLD=[dict(name='o1',k='c1',n=72),dict(name='o2',k='c2',n=54),dict(name='o3',k='c3',n=60)]
    NEW=[dict(name='n1',k='c1',n=84,toff=1.0),dict(name='n2',k='c2',n=72,toff=0.5),dict(name='n3',k='c3',n=180,toff=0.6)]
    def sh(L): return [dict(name=s['name'],n=s['n'],fps=60,dayT=DAY[s['k']],wait=6000,toff=s.get('toff',0),js=HIDE,camjs=CAMS[s['k']]) for s in L]
    th=[threading.Thread(target=run,args=('/root/t2/jv25',{'out':'/root/t2/full_v25','w':1080,'h':1920,'shots':sh(OLD)},'full_v25',7200)),
        threading.Thread(target=run,args=('/root/t2/jcur',{'out':'/root/t2/full_cur','w':1080,'h':1920,'shots':sh(NEW)},'full_cur',7200))]
    [t.start() for t in th];[t.join() for t in th]
