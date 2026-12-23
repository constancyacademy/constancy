import json,base64,numpy as np
from PIL import Image,ImageDraw
o=json.load(open('son/out.json')); SR=22050; R={}; ims=[]
for k,v in o.items():
    x=np.frombuffer(base64.b64decode(v),'<i2').astype(np.float32)/32768/0.3
    n=1024; w=np.hanning(n); F=np.array([np.abs(np.fft.rfft(x[i:i+n]*w)) for i in range(0,len(x)-n,256)]); f=np.fft.rfftfreq(n,1/SR)
    P=(F**2).mean(0); c=(P*f).sum()/P.sum(); b=[P[(f>=a)&(f<z)].sum()/P.sum()*100 for a,z in ((0,150),(150,600),(600,2000),(2000,9000))]
    L=np.log10(P[1:]+1e-6); R[k]=L
    print(f"{k:15s} rms {np.sqrt((x**2).mean()):.3f} max {abs(x).max():.2f} centre {c:5.0f} Hz bandes",' '.join('%3.0f'%q for q in b))
    S=np.clip((20*np.log10(F[:,:240]+1e-4)+25)/70,0,1); im=Image.fromarray((S.T[::-1]*255).astype('uint8')).resize((300,200)); d=ImageDraw.Draw(im); d.text((5,5),k,fill=255); ims.append(im)
W=6; H=(len(ims)+W-1)//W; Z=Image.new('L',(300*W,200*H)); [Z.paste(m,(300*(i%W),200*(i//W))) for i,m in enumerate(ims)]; Z.save('out/pv.jpg')
K=["gt","hyper","minuit","or","givre","nacre","citadine"]
for s in ("_av","_ap"):
    print(s); [print(a.ljust(9),' '.join('%.2f'%np.sqrt(((R[a+s]-R[a+s].mean()-R[b+s]+R[b+s].mean())**2).mean()) for b in K)) for a in K]
