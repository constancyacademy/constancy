from PIL import Image,ImageDraw,ImageFont
F='/usr/share/fonts/opentype/inter/Inter-%s.otf';f=lambda n,s:ImageFont.truetype(F%n,s)
D='/mnt/project-files/• Jeu · Captures/'
O=lambda n:Image.open('/tmp/%s.jpg'%n).convert('RGB')
C=[('coupe','du Coupé','Coupé','Blanc nacré, rétroviseurs roses, filets rose et cyan'),('suv','du SUV','SUV','Noir mat, cuir graphite, une ligne de lumière chaude'),('gt','de la GT','GT','Orange de la carrosserie, cuir noir surpiqué orange'),('minuit','du Minuit','Minuit','Bleu acier, sièges clairs, barre au milieu du pare-brise'),('or',"de l'Éclipse",'Éclipse','Or champagne, cuir noir, rétroviseurs gris foncé'),('hyper',"de l'Hyper Gold",'Hyper Gold','Or jaune, cuir noir, capot or et prise d\'air noire'),('loc','de la voiture de location','Location et rue',"L'intérieur prend la couleur de la voiture prise, ici un taxi")]
W=2400;m=40;g=24;w=(W-2*m-g)//2;h=round(w*780/1688)
def T(d,x,y,s,c=(245,243,250),k=34,n='SemiBold'): d.text((x,y),s,font=f(n,k),fill=c)
for k,a,n,t in C:
    im=Image.new('RGB',(W,160+h+80),(14,12,20));d=ImageDraw.Draw(im);T(d,m,34,"Intérieur %s"%a,k=48);T(d,m,98,t+'. De nuit, format téléphone, au cloud. Pas en ligne.',(170,160,190),30,'Regular')
    for i,(p,l) in enumerate((('O','Dehors'),('I','Dedans'))): x=m+i*(w+g);im.paste(O(p+'_'+k).resize((w,h),Image.LANCZOS),(x,160));T(d,x,160+h+14,l)
    im.save(D+'• Graphiste · Intérieur %s [V1 · Dehors et dedans, nuit].jpg'%a,quality=92)
W=2400;w=1000;h=round(w*780/1688);R=h+22;im=Image.new('RGB',(W,150+R*7+10),(14,12,20));d=ImageDraw.Draw(im);T(d,m,30,"Chaque intérieur suit la voiture vue de dehors",k=50);T(d,m,94,'De nuit, format téléphone, au cloud. Pas en ligne.',(170,160,190),30,'Regular')
import textwrap
for j,(k,a,n,t) in enumerate(C):
    y=150+R*j;T(d,m,y+20,n,k=38)
    for q,l in enumerate(textwrap.wrap(t,18)): T(d,m,y+80+q*36,l,(170,160,190),26,'Regular')
    for i,p in enumerate('OI'): im.paste(O(p+'_'+k).resize((w,h),Image.LANCZOS),(340+i*(w+20),y))
im.save(D+'• Graphiste · Intérieurs de toutes les voitures [V1 · Dehors et dedans, nuit].jpg',quality=90);im.resize((1000,round(im.height*1000/W))).save('/tmp/x.jpg',quality=88)
