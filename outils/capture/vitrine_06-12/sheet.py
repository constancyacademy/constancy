import sys,glob
from PIL import Image,ImageDraw
d,shot,step,cols,sz=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
fs=sorted(glob.glob(f'{d}/{shot}_*.png'))[::step]
rows=(len(fs)+cols-1)//cols
o=Image.new('RGB',(cols*sz,rows*sz))
for i,f in enumerate(fs):
  im=Image.open(f).convert('RGB').resize((sz,sz)); ImageDraw.Draw(im).text((3,3),f.split('_')[-1][:3],fill='yellow')
  o.paste(im,((i%cols)*sz,(i//cols)*sz))
o.save(sys.argv[6],quality=80); print(len(fs))
