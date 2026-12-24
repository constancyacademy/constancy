import re,os
D='/home/user/i324/';W='/home/user/t/w/v324/';os.makedirs(W,exist_ok=True)
for n in os.listdir(D):
    if n not in('index.html','.git') and not os.path.lexists(W+n): os.symlink(D+n,W+n)
if not os.path.lexists(W+'node_modules'): os.symlink('../node_modules',W+'node_modules')
p=open('/home/user/t/w/v323/on.html',encoding='utf-8').read()
T=[l for l in p.split('\n') if l.startswith('window.__T = ')][0];Wl=[l for l in p.split('\n') if l.startswith('window.__W = ')][0]
pl=p.split('\n');i=pl.index(T)
m={l.split('/')[-1]:l for l in re.findall(r'src="(node_modules/[^"]+)"',p)}
def mk(src,out,hab):
    s=open(src,encoding='utf-8').read()
    nxt=next(l for l in pl[i:] if not l.startswith('window.__') and l.strip() and s.split('\n').count(l)==1)
    t=T.replace("ckAC,","ckAC,"+(" HAB, HAB_CARS, habBuild, MNS, BRC, XWS," if hab else ""),1)
    s=s.replace('\n'+nxt,'\n'+t+'\n'+Wl+'\nwindow.__set=m=>{m.position.copy(carMesh.position);m.rotation.y=G.car.h;scene.remove(carMesh);carMesh=m;scene.add(m);G.ride={kind:"voiture"};};window.__X=()=>({crash,GSHOP,advGad,habScan,habBuild});window.__take=(k,c,pt)=>{const m=makeCar({id:"trafic",color:c},{model:k,keepPaint:!pt});m.position.copy(carMesh.position);m.rotation.y=G.car.h;scene.remove(carMesh);carMesh=m;scene.add(m);G.ride={kind:"voiture"};G.onFoot=false;return Object.keys(MODELS).filter(q=>/^car_/.test(q));};\n'+nxt,1)
    s=re.sub(r'src="(https://cd[^"]+\.js)"',lambda x:'src="%s"'%m[x.group(1).split('/')[-1]] if x.group(1).split('/')[-1] in m else x.group(0),s)
    open(W+out,'w',encoding='utf-8').write(s);print(out,len(s),len(re.findall('src="https://cd',s)))
mk('/tmp/before.html','av.html',0);mk(D+'index.html','ap.html',1)
