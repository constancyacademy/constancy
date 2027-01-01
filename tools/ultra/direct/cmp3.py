from PIL import Image
import numpy as np,os
zs=[z for z in (157,120) if os.path.exists(f'dx/a{z}_2.png')]
W=Image.new('RGB',(3*len(zs)*540,460))
for j,z in enumerate(zs):
    I=[Image.open(f'dx/a{z}_{i}.png').convert('RGB') for i in (0,1,2)]
    a,b=[np.asarray(i,int) for i in I[1:]]; d=abs(a-b).max(2); print(z,d.max(),'>8',round((d>8).mean()*100,2),'>25',round((d>25).mean()*100,2), 'bas >25',round((d[560:]>25).mean()*100,2))
    for i in (0,1,2): W.paste(I[i].crop((0,500,540,960)),((j*3+i)*540,0))
W.save('/tmp/a.jpg',quality=90)
