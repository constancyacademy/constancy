import sys; from PIL import Image; import numpy as np
a,b=[Image.open(x).convert('RGB') for x in sys.argv[1:3]]; A,B=[np.asarray(x).astype(int) for x in (a,b)]; d=abs(A-B).max(2)
print({s:int((d>=s).sum()) for s in (1,4,8,16,32,64)}, d.size); D=Image.fromarray(np.clip(d*6,0,255).astype('uint8')).convert('RGB'); w,h=a.size
o=Image.new('RGB',(w,h*3)); o.paste(a,(0,0)); o.paste(b,(0,h)); o.paste(D,(0,2*h)); o.save('/tmp/d.png')
