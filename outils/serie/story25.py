import subprocess,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
g=json.load(open('spec8.json')).get('grade','')
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss','1.2','-i','/root/monteur/src/l8_C.mp4','-frames:v','1']+(['-vf',g] if g else [])+['/tmp/st.png'],check=True)
im=Image.open('/tmp/st.png').convert('RGBA'); W,H=im.size; F=ImageFont.truetype('/tmp/fnt/inter600.ttf',72)
L=["Personne ne m'a rien offert.".replace("'","\u2019"),"Ce soir, 21\u00a0h."]
sh=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(sh); t=Image.new('RGBA',(W,H),(0,0,0,0)); e=ImageDraw.Draw(t)
for i,l in enumerate(L):
    x=(W-d.textlength(l,font=F))/2; y=400+i*96
    d.text((x,y+3),l,font=F,fill=(0,0,0,255),stroke_width=7,stroke_fill=(0,0,0,255)); e.text((x,y),l,font=F,fill='white',stroke_width=2,stroke_fill=(20,20,34,230))
im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(12))); im=Image.alpha_composite(im,t)
im.convert('RGB').save('/tmp/story_livraison8_b1.jpg',quality=93)
