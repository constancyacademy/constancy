import numpy as np, wave, subprocess
from scipy.signal import butter, sosfilt
SR=48000; D=7.1; N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(5)
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f,o=2): return sosfilt(butter(o,f,btype='low',fs=SR,output='sos'),x)
def seg(a,b,f=0.012): return np.clip((t-a)/f,0,1)*np.clip((b-t)/f,0,1)
# temps de prise U pour chaque instant du réel, et géométrie avion-caméra
U=np.where(t<2.6,t,np.where(t<4.6,t-2.6+0.5,t-4.6+3.3))
P2=(t>=2.6)&(t<4.6)
along=np.where(P2,100-45*U,38*(U-1.8)); vv=np.where(P2,45.0,38.0)
perp2=np.where(P2,4**2+26**2,34**2+22**2)
d=np.sqrt(along**2+perp2)
vr=np.where(P2,vv*along/d,-vv*along/d)   # >0 quand l'avion se rapproche
# moteur à hélice : ronflement 4 cylindres + battement des pales, Doppler, absorption avec la distance
f0=82*343/(343-vr)
ph=2*np.pi*np.cumsum(f0)/SR
eng=(np.sign(np.sin(ph))*0.35+np.sin(ph)*0.5+0.35*np.sin(2*ph+0.3)+0.25*np.sin(3*ph)+0.15*np.sin(5*ph))
eng*=(1+0.35*np.sin(ph/2))   # battement des pales
nz=rng.standard_normal(N)
rough=bp(nz,300,3000,2)*0.5*(0.6+0.4*np.sign(np.sin(ph)))
amp=np.clip(30/d,0,1.4)
x_near=lpf(eng+rough,4500,2); x_far=lpf(eng+rough,900,2)
w=np.clip((d-30)/120,0,1)
plane=(x_near*(1-w)+x_far*w)*amp*0.5
# souffle de passage (rase-mottes au-dessus de la caméra en P2)
whoosh=bp(rng.standard_normal(N),200,5000,2)*np.exp(-((d-26)/14)**2)*P2*0.5
# ambiance jungle : insectes, oiseaux, vent
ins=bp(rng.standard_normal(N),4500,8000,2)*(0.5+0.5*np.sin(2*np.pi*23*t)**2)*0.05
wind=lpf(rng.standard_normal(N),400,2)*0.18
birds=np.zeros(N)
for k in range(9):
  a=rng.uniform(0,D-0.3); L=int(0.12*SR); i=int(a*SR); u=np.arange(L)/SR; f=rng.uniform(2600,4200)
  s=np.sin(2*np.pi*(f+900*np.sin(2*np.pi*14*u))*u)*np.sin(np.pi*u/0.12)
  birds[i:i+L]+=s[:max(0,min(L,N-i))]*0.05
amb=ins+wind+birds
# appel de dinosaure grave, lointain, au début de la fin (plan large)
roar=np.zeros(N); i=int(4.9*SR); L=int(1.4*SR); u=np.arange(L)/SR
r=(np.sin(2*np.pi*(70+25*np.sin(2*np.pi*1.3*u))*u)+0.4*bp(rng.standard_normal(L),80,500,2))*np.sin(np.pi*u/1.4)**2
roar[i:i+L]+=lpf(r,600,2)[:max(0,min(L,N-i))]*0.22
x=plane+whoosh+amb+roar
for c in (2.6,4.6):
  k=int((c-0.1)*SR); L=int(0.2*SR); u=np.arange(L)/SR
  x[k:k+L]*=1-0.25*np.sin(np.pi*u/0.2)**2
x=x/np.max(np.abs(x))*0.8
wv=wave.open('/root/w/vj/aa/raw.wav','wb'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((x*32767).astype(np.int16).tobytes()); wv.close()
subprocess.run(['ffmpeg','-v','error','-y','-i','/root/w/vj/aa/raw.wav','-af','loudnorm=I=-17:TP=-3:LRA=11,aresample=48000','-ac','2','/root/w/vj/aa/mix.wav'],check=True)
print('ok')
