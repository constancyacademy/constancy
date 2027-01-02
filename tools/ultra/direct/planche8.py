# planche V8 : référence, version refusée (film V5), maintenant (film V6) · plaques noires et bord arrière, même image
from PIL import Image, ImageDraw, ImageFont
ft=lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Regular.otf',s); M,G,W=40,40,540
P='/mnt/project-files/• Prototypes/'; im=Image.new('RGB',(M*2+W*3+G*2,1640),(12,13,17)); d=ImageDraw.Draw(im); d.text((M,24),'• Ultra et références · Écarts [V8]',font=ft(36),fill=(255,255,255))
def rang(y,h,L,w=W):
    for i,(t,p) in enumerate(L):
        X=M+i*(w+G); d.text((X,y),t,font=ft(22),fill=(200,200,205)); r=max(w/p.size[0],h/p.size[1]); q=p.resize((round(p.size[0]*r),round(p.size[1]*r)),Image.LANCZOS); x0,y0=(q.size[0]-w)//2,(q.size[1]-h)//2; im.paste(q.crop((x0,y0,x0+w,y0+h)),(X,y+34))
o=lambda f: Image.open(f).convert('RGB')
def c(f,a,b,e,g): q=o(f) if isinstance(f,str) else f; w,h=q.size; return q.crop((int(a*w),int(b*h),int(e*w),int(g*h)))
ref=o(P+'• Graphiste · Ultra et références [Écarts, V7].jpg').crop((M,118,M+W,118+720))
rang(84,720,[('Référence · « Six messages »',ref),('Maintenant · De dos, 100 km/h',o('dv6/0030.jpg')),('Maintenant · Freinage de profil',o('dv8/0053.jpg'))]); L2=(W*3+G)//2
rang(870,330,[('Refusé · 59e3dc1, film V5, profil',c('/tmp/v5f/0295.jpg',0,.42,1,.65)),('Maintenant · Même image',c('dv8/0053.jpg',0,.42,1,.65))],L2)
Q=('/tmp/t59/tour_frein_1.jpg','/tmp/tF/tour_frein_1.jpg'); R=('/tmp/t59/tour_frein_3.jpg','/tmp/tF/tour_frein_3.jpg')
rang(1260,300,[('Refusé · Arrière gauche, freinage',c(Q[0],0,.27,1,.58)),('Maintenant · Arrière gauche',c(Q[1],0,.27,1,.58)),('Refusé · Arrière droite, freinage',c(R[0],0,.27,1,.58)),('Maintenant · Arrière droite',c(R[1],0,.27,1,.58))],(W*3+G*2-G*3)//4)
d.text((M,1600),'02.01.2027 · Page d’essai filmée image par image, pas en temps réel · Pas encore contrôlée · Usage interne',font=ft(20),fill=(150,150,155)); im.save('/tmp/planche8.jpg',quality=90)
