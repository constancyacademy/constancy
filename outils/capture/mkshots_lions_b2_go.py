import sys; exec(open('/root/w/li/b2.py').read())
sh=[mkC2('warm',1,pre=2)]
sh.append(mkA3('A',216,toff=-31/60,pre=30))
sh.append(mkC2('C',100,x0=1107.0,cv=3.8,toff=-31/60,pre=30))
sh.append(mkD('D',100,x0=1121.6,toff=-31/60,pre=30))
print(run(sh,'/root/w/li/rACD',w=1080,h=1920,wait=False))
