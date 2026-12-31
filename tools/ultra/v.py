import sys
from zone import *
d,*ks=sys.argv[1:]; L=roues(d); im=Image.new('RGB',(2000,1600)); i=0
for k in map(int,ks):
  for x,y,R in moyeux(L[k]):
    h=int(R*1.0); c=(round(x),round(y)); f=lambda p: Image.open(p).crop((c[0]-h,c[1]-h,c[0]+h,c[1]+h)).resize((400,400),Image.LANCZOS)
    im.paste(f(f'v4def/{d}/u{k:04d}.jpg'),(400*(i%5),800*(i//5))); im.paste(f(f'{d}/u{k:04d}.jpg'),(400*(i%5),800*(i//5)+400)); i+=1
im.save('o/z.jpg')
