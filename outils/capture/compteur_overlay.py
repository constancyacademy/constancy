# compteur.py <dossier> <durée> <texte> [cy]  · pastille fixe (texte du montage, pas l'interface du jeu)
import sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
d,T,txt=sys.argv[1],float(sys.argv[2]),sys.argv[3]; cy=float(sys.argv[4]) if len(sys.argv)>4 else 0.70
os.makedirs(d,exist_ok=True); W,H=1080,1920
f=ImageFont.truetype('/tmp/fnt/inter600.ttf',84)
im=Image.new('RGBA',(W,H),(0,0,0,0)); dr=ImageDraw.Draw(im)
tw=dr.textlength(txt,font=f); wbox=int(tw+110); hbox=128; x0=(W-wbox)//2; y0=int(H*cy)-hbox//2
sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x0,y0+8,x0+wbox,y0+hbox+8),radius=40,fill=(0,0,0,110))
im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(12))); dr=ImageDraw.Draw(im)
dr.rounded_rectangle((x0,y0,x0+wbox,y0+hbox),radius=40,fill=(12,10,16,215),outline=(255,63,164,255),width=5)
dr.text((W//2,y0+hbox//2+30),txt,font=f,fill=(255,255,255,255),anchor='ms')
for i in range(int(round(T*60))): im.save(f"{d}/f{i:04d}.png") if i==0 else os.link(f"{d}/f0000.png",f"{d}/f{i:04d}.png")
print(d)
