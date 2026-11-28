exec(open('/root/w/av/b2.py').read())
sh=[MK("x",C["P1"],toff=0.05),
    MK("P1",C["P1"],n=135,toff=0.25),
    MK("P2H",P2("Math.PI-0.25","14-0.8*(T-2.45)","0","3.5","40","3","3"),n=80,toff=2.45),
    MK("P3B",P3N("4","7.5","2.4","60","8"),n=96,toff=2.95)]
print(run(sh,'/root/w/av/full',w=1080,h=1920,name='full',wait=False))
