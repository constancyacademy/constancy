from PIL import Image, ImageDraw, ImageFont
import glob
ft=lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Regular.otf',s)
W,H=540,960; M=40; G=40; TW=M*2+W*3+G*2; im=Image.new('RGB',(TW,120+H+70+70+560+60),(12,13,17)); d=ImageDraw.Draw(im)
d.text((M,24),'• Ultra et références · Écarts [V6]',font=ft(36),fill=(255,255,255))
top=['Référence · « Six messages »','Version refusée · fc80ee6, 100 km/h','Maintenant · 100 km/h']
V=Image.open('/tmp/V3.jpg').convert('RGB').crop((20,115,560,1075)); A=Image.open('/home/user/ultra/dv5/0060.jpg'); B=Image.open('/home/user/ultra/dv6/0060.jpg')
for i,(t,p) in enumerate(zip(top,(V,A,B))): d.text((M+i*(W+G),80),t,font=ft(24),fill=(200,200,205)); im.paste(p.resize((W,H)),(M+i*(W+G),116))
y=116+H+30; lab=['Profil gelé · 5acda4b','Profil refusé · fc80ee6','Maintenant · Freinage, pneus à 0 mm de la route']
c=Image.open('/mnt/project-files/• Prototypes/• Contrôleur · Ultra [Gelé contre nouveau].jpg').convert('RGB'); k=c.size[0]/1400; gel=c.crop((int(11*k),int(50*k),int(444*k),int(248*k))); nou=c.crop((int(455*k),int(50*k),int(887*k),int(248*k)))
pr=Image.open('/tmp/profil6.jpg').convert('RGB')
h2=int(W*198/433)
for i,(t,p) in enumerate(zip(lab,(gel,nou,pr))):
    d.text((M+i*(W+G),y),t,font=ft(24),fill=(200,200,205)); r=p.size[0]/p.size[1]; R=W/h2
    if r<R: hh=int(p.size[0]/R); y0=int(p.size[1]*0.52-hh/2); p=p.crop((0,y0,p.size[0],y0+hh))
    im.paste(p.resize((W,h2),Image.LANCZOS),(M+i*(W+G),y+38))
yb=y+38+h2+24; d.text((M,yb),'01.01.2027 · Page d’essai filmée image par image, pas en temps réel · Pas encore contrôlée · Usage interne',font=ft(20),fill=(150,150,155))
im=im.crop((0,0,TW,yb+44)); im.save('/tmp/planche6.jpg',quality=90); print(im.size)
