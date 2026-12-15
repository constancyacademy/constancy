import sys,glob
from PIL import Image,ImageDraw
# python3 sheet.py out.jpg step tw "glob1" ["glob2"...]
out,step,tw=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
fs=[]
for g in sys.argv[4:]: fs+=sorted(glob.glob(g))[::step]
th=tw*16//9; cols=10
W=Image.new('RGB',(tw*cols,th*((len(fs)+cols-1)//cols)))
for i,f in enumerate(fs):
  im=Image.open(f).convert('RGB').resize((tw,th)); d=ImageDraw.Draw(im); d.text((4,4),f.split('/')[-1][:-4],fill=(255,255,0))
  W.paste(im,((i%cols)*tw,(i//cols)*th))
W.save(out,quality=80); print(len(fs))
