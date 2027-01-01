import sys
from PIL import Image
L=sys.argv[2:]; w=Image.new('RGB',(750*len(L),1333))
for i,f in enumerate(L): w.paste(Image.open(f).resize((750,1333)),(750*i,0))
w.save(sys.argv[1])
