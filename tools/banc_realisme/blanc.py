import sys; from PIL import Image; import numpy as np
for p in sys.argv[1:]:
    a=np.asarray(Image.open(p).convert('RGB')).astype(int); m=a.min(2)[len(a)//2:]; print(p,'bas : blanc pur %.1f %%'%(100*(m>=250).mean()),'médiane',np.median(a[len(a)//2:].reshape(-1,3),0))
