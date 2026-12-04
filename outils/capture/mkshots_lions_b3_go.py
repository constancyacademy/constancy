exec(open('/root/w/li/b3.py').read())
TO=-31/60
sh=[mkB('warm',1,cz=-1186.0,ch=15.0,tz=-1124.0,ty=1.0,fov=46,cx=737.0,tx=738.5)]
sh.append(mkB('B',136,cz=-1186.0,ch=15.0,tz=-1124.0,ty=1.0,fov=46,cx=737.0,tx=738.5,toff=TO,pre=30))
print(run(sh,'/root/w/li/rB2',w=1080,h=1920,wait=False))
exec(open('/root/w/li/b3.py').read())
P=math.pi; TO=-31/60
sh=[mkH3('warm',1,1102.0,-537.0,P/2,4.0,0.42,0.16,fov=50,ty=4.0)]
sh.append(mkH3('C',104,1102.0,-537.0,P/2,4.0,0.42,0.16,fov=50,ty=4.0,toff=TO,pre=30))
print(run(sh,'/root/w/li/rC2',w=1080,h=1920,wait=False))
exec(open('/root/w/li/b3.py').read())
P=math.pi; TO=-31/60
sh=[mkB('warm',1)]
sh.append(mkB('B',136,cz=-1173.0,ch=11.0,tz=-1133.0,fov=46,toff=TO,pre=30))
sh.append(mkH2('C',104,1101.0,-537.0,P/2,4.0,"0.50+0.12*(T)",ty=4.2,fov=54,toff=TO,pre=30))
sh.append(mkD('D',104,x0=1170.0,cx0=1108.0,cv=1.0,cz0=-535.5,h=1.1,tx=1114.6,tz=-529.8,ty=1.2,pan=0.6,fov=42,toff=TO,pre=30))
print(run(sh,'/root/w/li/rBCD',w=1080,h=1920,wait=False))
