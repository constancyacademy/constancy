exec(open('/root/w/sp/shots.py').read())
S=[SP("xs",L(("0","200","0"),("0","0","-100"),60),1,pre=2)]
S.append(SP("A",AP(cam=("-37","0.6","171.5"),fin=("-27.5","4.8","156"),fov=70),135,extra=NOBEAM))
S.append(SP("B",BB2(tg=("-28.5","3.6","157"),fov=66),100,extra=NOBEAM))
S.append(SP("D",DD3(),195,extra=NOBEAM))
run(S,"/root/w/sp/fin5",1080,1920,name="fin5")
