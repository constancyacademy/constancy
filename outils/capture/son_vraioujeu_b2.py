import numpy as np, wave, subprocess
from scipy.signal import butter, sosfilt
SR=48000; D=6.9; N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(12)
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f,o=2): return sosfilt(butter(o,f,btype='low',fs=SR,output='sos'),x)
def seg(a,b,fade=0.012): return np.clip((t-a)/fade,0,1)*np.clip((b-t)/fade,0,1)
nz=rng.standard_normal(N)
rain=bp(nz,900,7000,2)*0.32+lpf(nz,500,2)*0.10
drops=np.zeros(N); idx=rng.integers(0,N,2400); drops[idx]=rng.uniform(-1,1,len(idx)); drops=bp(drops,2000,9000,2)*1.6
RAIN=rain+drops
def car(U,x0=-55,v=15,ux=2,cx=-30,lat=3.2,f0=62,gain=1.0,sport=False):
  x=x0+v*(U-ux); d=np.sqrt((x-cx)**2+lat**2); vr=v*(cx-x)/d; a=np.clip(6/d,0,1.2)
  f=f0*343/(343-vr); ph=2*np.pi*np.cumsum(f)/SR
  eng=(np.sign(np.sin(ph))*0.4+np.sin(2*ph)*0.4+np.sin(3*ph)*0.2)
  eng=lpf(eng,700 if not sport else 1400,2)*(0.25 if not sport else 0.45)
  hiss=bp(rng.standard_normal(len(U)),1200,6500,2)*0.9+bp(rng.standard_normal(len(U)),250,900,2)*0.5
  return (eng+hiss)*a*gain
x=np.zeros(N)
mA=t<0.9; x[mA]+=car(t[mA]+1.9)
mF=t>=4.9; x[mF]+=car(t[mF]-4.9)
x+=RAIN*(seg(-1,0.9)+seg(4.9,8.0))
# vitrines : pluie + ville (murmure, pas)
city=bp(rng.standard_normal(N),250,1500,2)*(0.7+0.3*np.sin(2*np.pi*2.3*t))*0.22
steps=np.zeros(N)
for k in range(4):
  i=int((0.98+k*0.22)*SR); L=int(0.05*SR); u=np.arange(L)/SR
  steps[i:i+L]+=bp(rng.standard_normal(L),300,3000,2)*np.exp(-u*60)*0.25
x+=(RAIN*0.9+city+steps)*seg(0.9,1.85)
# grue : pluie qui s'éloigne, vent qui monte, coup sourd, Constancy City dessous
e=np.clip((t-1.85)/1.2,0,1); e=e*e*(3-2*e)
wind=bp(rng.standard_normal(N),150,2500,2)*np.clip((t-1.85)/0.9,0,1)**1.5*0.5
x+=(RAIN*np.clip(1-e,0.35,1)+wind)*seg(1.85,4.0)
mC=(t>=1.85)&(t<4.0); cc=np.zeros(N); cc[mC]=car(t[mC]-1.85,x0=-80,v=24,ux=0,cx=-28,lat=6,f0=95,gain=0.9,sport=True)*np.clip(1-0.6*e[mC],0.3,1); x+=cc*seg(1.85,4.0)
i=int(1.85*SR); L=int(1.3*SR); u=np.arange(L)/SR
x[i:i+L]+=(np.sin(2*np.pi*(44+55*np.exp(-u*22))*u)*np.exp(-u*4.5)*0.9+lpf(rng.standard_normal(L),1800)*np.exp(-u*10)*0.3)*0.6
# au ras de la chaussée : pluie proche, éclaboussures, circulation lointaine
spl=np.zeros(N); idx=rng.integers(int(4.0*SR),int(4.9*SR),900); spl[idx]=rng.uniform(-1,1,len(idx)); spl=bp(spl,800,6000,2)*2.2
x+=(RAIN*1.15+spl+lpf(rng.standard_normal(N),300,2)*0.25)*seg(4.0,4.9)
for c in (0.9,1.85,4.0,4.9):
  k=int((c-0.15)*SR); L=int(0.3*SR); u=np.arange(L)/SR
  x[k:k+L]+=bp(rng.standard_normal(L),600,5000)*np.sin(np.pi*u/0.3)**2*0.06
x=x/np.max(np.abs(x))*0.8
w=wave.open('/root/w/vj/a2/raw.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i','/root/w/vj/a2/raw.wav','-af','loudnorm=I=-17:TP=-3:LRA=11,aresample=48000','-ac','2','/root/w/vj/a2/mix.wav'],check=True)
print('ok')
