# story 19h : python3 story40.py <image> <sortie.jpg> <ligne 1> <ligne 2…> (dans les marges)
import sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from marges import verifier
im=Image.open(sys.argv[1]).convert('RGBA').resize((1080,1920)); W,H=im.size; L=sys.argv[3:]; F=ImageFont.truetype('/tmp/fnt/inter600.ttf',66)
sh=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(sh); t=sh.copy(); e=ImageDraw.Draw(t)
for i,l in enumerate(L):
    x=(W-d.textlength(l,font=F))/2; y=310+i*84
    d.text((x,y+3),l,font=F,fill=(0,0,0,255),stroke_width=7,stroke_fill=(0,0,0,255)); e.text((x,y),l,font=F,fill='white',stroke_width=2,stroke_fill=(20,20,34,230))
verifier(t,L[0]); im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(12))); im=Image.alpha_composite(im,t); im.convert('RGB').save(sys.argv[2],quality=93)
