# planche V7 : référence, version refusée (film V4), maintenant (film V5) · trou de roue, avant puis maintenant
from PIL import Image, ImageDraw, ImageFont
ft=lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Regular.otf',s); M,G,W=40,40,540
P='/mnt/project-files/• Prototypes/'; im=Image.new('RGB',(M*2+W*3+G*2,1500),(12,13,17)); d=ImageDraw.Draw(im); d.text((M,24),'• Ultra et références · Écarts [V7]',font=ft(36),fill=(255,255,255))
def rang(y,h,L):
    for i,(t,p) in enumerate(L):
        d.text((M+i*(W+G),y),t,font=ft(22),fill=(200,200,205)); r=max(W/p.size[0],h/p.size[1]); q=p.resize((round(p.size[0]*r),round(p.size[1]*r)),Image.LANCZOS); x0,y0=(q.size[0]-W)//2,(q.size[1]-h)//2; im.paste(q.crop((x0,y0,x0+W,y0+h)),(M+i*(W+G),y+34))
ref=Image.open('/tmp/V3.jpg').convert('RGB').crop((20,115,560,1075)); o=lambda f: Image.open(f).convert('RGB')
def c(f,a,b,e,g): q=o(f); w,h=q.size; return q.crop((int(a*w),int(b*h),int(e*w),int(g*h)))
rang(84,720,[('Référence · « Six messages »',ref),('Maintenant · De dos, 100 km/h',o('dv6/0030.jpg')),('Maintenant · Freinage de profil',o('dv8/0050.jpg'))])
k=o(P+'• Contrôleur · Ultra [Défaut, passage de roue, V2].jpg')
rang(870,270,[('Avant refusé · 4281e73, film V4',c('/tmp/av.jpg',0.05,.38,1,.66)),('Maintenant · Même image, sans voile ni pointillés',c('dv7/0030.jpg',0.05,.38,1,.66)),('Maintenant · Calandre de près',c('dv7/0030.jpg',0.42,.48,1,.645))])
rang(1200,210,[('Roue refusée · Freinage, 3,1°',k.crop((747,94,1454,654)).crop((180,110,600,400))),('Maintenant · Arrière gauche, 3,1°',c('/tmp/tour_frein_1.jpg',0,.25,1,.5)),('Maintenant · Arrière droite, 3,1°',c('/tmp/tour_frein_3.jpg',0,.25,1,.5))])
d.text((M,1455),'01.01.2027 · Page d’essai filmée image par image, pas en temps réel · Pas encore contrôlée · Usage interne',font=ft(20),fill=(150,150,155)); im.save('/tmp/planche7.jpg',quality=90)
