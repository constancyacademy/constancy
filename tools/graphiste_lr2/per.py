import numpy as np
from PIL import Image
A='/home/user/c322/assets/'
names=['fac_res1_day','fac_res2_day','fac_art1_day','fac_wgold_day','fac_coral_day','fac_day1','fac_day2','fac_day3','fac_glass2_day','fac_bronze_day','fac_graphite_day']
for n in names:
    im=np.asarray(Image.open(A+n+'.jpg').convert('L').resize((512,512)),dtype=np.float32)/255
    out=[]
    for ax,lab in ((0,'x'),(1,'y')):
        p=im.mean(axis=ax); p=p-p.mean(); f=np.abs(np.fft.rfft(p)); f[0]=0
        top=np.argsort(f)[::-1][:4]
        out.append('%s: %s' % (lab, ' '.join('%d(%.0f)'%(k,f[k]) for k in top)))
    print('%-18s %s | %s | lum %.2f' % (n, out[0], out[1], im.mean()))
