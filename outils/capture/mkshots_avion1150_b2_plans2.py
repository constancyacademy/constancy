exec(open('/root/w/av/b2.py').read())
sh=[MK("x",C["P1"],toff=0.05),
    MK("P2I",P2("Math.PI-0.25","14-0.8*(T-1.95)","0","3.5","40","3","5"),n=76,toff=1.95)]
print(run(sh,'/root/w/av/full2',w=1080,h=1920,name='full2',wait=False))
