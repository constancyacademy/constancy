import sys,json,time,os
jd=sys.argv[2] if len(sys.argv)>2 else '/root/cap2/jobs'
nm='e%d'%int(time.time()); p=jd+'/'+nm+'.json'
json.dump({"out":"/root/w/evout","w":540,"h":960,"shots":[],"eval":open(sys.argv[1]).read()},open(p+'.tmp','w')); os.rename(p+'.tmp',p)
while not os.path.exists(p+'.done'): time.sleep(2)
if os.path.exists(p+'.err'): print(open(p+'.err').read()[:1500])
if os.path.exists(p+'.res'): print(open(p+'.res').read()[:9000])
