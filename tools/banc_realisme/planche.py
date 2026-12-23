import sys; from PIL import Image
o,w,c,*f=sys.argv[1:]; w=int(w); c=int(c); I=[Image.open(x) for x in f]; h=int(I[0].height*w/I[0].width); r=(len(I)+c-1)//c; P=Image.new('RGB',(w*c,h*r))
for i,x in enumerate(I): P.paste(x.resize((w,h)),((i%c)*w,(i//c)*h))
P.save(o,quality=88)
