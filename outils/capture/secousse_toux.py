# secousse de caméra 3 px calée sur les toux du moteur (montage) · python3 shake.py in_dir prefix out.mp4 "0.07,0.25,0.89"
import sys,glob,math
from PIL import Image
d,pre,out,ts=sys.argv[1],sys.argv[2],sys.argv[3],[float(x) for x in sys.argv[4].split(',')]
fs=sorted(glob.glob('%s/%s_*.png'%(d,pre))); import os; od='/root/w/av/shk'; os.makedirs(od,exist_ok=True)
for f in glob.glob(od+'/*.png'): os.remove(f)
S=1.012
for i,f in enumerate(fs):
    t=i/60; dx=dy=0
    for t0 in ts:
        if t>=t0:
            e=math.exp(-(t-t0)/0.06)
            dx+=3.5*e*math.sin((t-t0)*2*math.pi*22); dy+=3.0*e*math.cos((t-t0)*2*math.pi*17)
    im=Image.open(f).convert('RGB'); w,h=1080/S,1920/S; x0=(1080-w)/2-dx/S; y0=(1920-h)/2-dy/S
    im.resize((1080,1920),Image.LANCZOS,box=(x0,y0,x0+w,y0+h)).save('%s/s%03d.png'%(od,i))
os.system('ffmpeg -v error -y -framerate 60 -i %s/s%%03d.png -c:v libx264 -crf 14 -pix_fmt yuv420p %s'%(od,out)); print(len(fs))
