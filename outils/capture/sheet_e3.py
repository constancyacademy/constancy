import sys,glob
from PIL import Image,ImageDraw
d=sys.argv[1]; specs=sys.argv[2].split(','); cols=int(sys.argv[3]) if len(sys.argv)>3 else 8
fs=[]
for sp in specs:
  nm,a,b,st=sp.split(':'); 
  for i in range(int(a),int(b),int(st)): fs.append((nm,i,"%s/%s_%03d.png"%(d,nm,i)))
ims=[(n,i,Image.open(f)) for n,i,f in fs if __import__('os').path.exists(f)]
w,h=ims[0][2].size; rows=(len(ims)+cols-1)//cols
o=Image.new('RGB',(cols*w,rows*h),'black'); dr=ImageDraw.Draw(o)
for k,(n,i,im) in enumerate(ims):
  x,y=(k%cols)*w,(k//cols)*h; o.paste(im,(x,y)); dr.text((x+4,y+4),"%s%d"%(n,i),fill='yellow')
o.save(sys.argv[4] if len(sys.argv)>4 else d+'/sheet.png'); print(o.size)
