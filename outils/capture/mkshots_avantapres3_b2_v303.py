import json,os,time,sys
# repérage avant/après : même caméra dans les 2 versions · python3 sc.py <jobsdir> <out> '<json [[nom,p,t,fov,dayT,n,every,dp,dt]]>' <largeur>
def run(jd,job,name,timeout=7200):
    f=f'{jd}/{name}.json'; json.dump(job,open(f+'.tmp','w')); os.rename(f+'.tmp',f)
    t=time.time()
    while not os.path.exists(f+'.done'):
        time.sleep(2)
        if time.time()-t>timeout: raise Exception('timeout')
    if os.path.exists(f+'.err'): print('ERR',open(f+'.err').read()[:500])
TT="const T=(window.__T0?(performance.now()-window.__T0)/1000:0)-(%s);"
HIDE="{const X5=window.__W().XM;if(X5&&X5.snow&&!X5.snow.__h){X5.snow.__h=1;Object.defineProperty(X5.snow,'visible',{configurable:true,get:()=>false,set:()=>{}});}}{const W6=window.__W();if(window.__FW&&window.__FW.pts)window.__FW.pts.visible=false;W6.scene.traverse(o=>{if(o.isSprite&&o.material&&o.material.map&&o.material.map.image&&o.material.map.image.width==512&&o.material.map.image.height==128)o.visible=false;});}"
jd,out,J,Wd=sys.argv[1],sys.argv[2],json.loads(sys.argv[3]),int(sys.argv[4])
sh=[]
for j in J:
    nm,p,t,fov,dt,n,ev=j[:7]; dp=j[7] if len(j)>7 else [0,0,0]; dq=j[8] if len(j)>8 else [0,0,0]; toff=j[9] if len(j)>9 else 0
    cam="(G)=>{"+(TT%(21/60.0))+"return {p:[%f+(%f)*T,%f+(%f)*T,%f+(%f)*T],t:[%f+(%f)*T,%f+(%f)*T,%f+(%f)*T],fov:%f};}"%(p[0],dp[0],p[1],dp[1],p[2],dp[2],t[0],dq[0],t[1],dq[1],t[2],dq[2],fov)
    s=dict(name=nm,n=n,fps=60,dayT=dt,wait=5000,js=HIDE,camjs=cam,pre=20)
    if ev>1: s['every']=ev
    sh.append(s)
run(jd,{'out':out,'w':Wd,'h':Wd*16//9,'shots':sh},'j%d'%int(time.time()))
print('ok')
