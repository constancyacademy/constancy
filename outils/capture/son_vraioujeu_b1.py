import numpy as np, wave, subprocess
from scipy.signal import butter, sosfilt
SR=48000; D=7.0; N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(11)
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f,o=2): return sosfilt(butter(o,f,btype='low',fs=SR,output='sos'),x)
def hpf(x,f,o=2): return sosfilt(butter(o,f,btype='high',fs=SR,output='sos'),x)
def seg(a,b,fade=0.012):
  return np.clip((t-a)/fade,0,1)*np.clip((b-t)/fade,0,1)
# PLUIE : souffle large + gouttes (clics filtrés), même niveau au début et à la fin (boucle)
nz=rng.standard_normal(N)
rain=bp(nz,900,7000,2)*0.32+lpf(nz,500,2)*0.10
drops=np.zeros(N); idx=rng.integers(0,N,2600); drops[idx]=rng.uniform(-1,1,len(idx)); drops=bp(drops,2000,9000,2)*1.6
RAIN=rain+drops
# voiture sur route mouillée (prise AF : U = temps de la prise) : chuintement des pneus + moteur, Doppler
def car(U,x0=-55,v=15,ux=2,cx=-30,lat=3.2,f0=62,gain=1.0,sport=False):
  x=x0+v*(U-ux); d=np.sqrt((x-cx)**2+lat**2); vr=v*(cx-x)/d; a=np.clip(6/d,0,1.2)
  f=f0*343/(343-vr); ph=2*np.pi*np.cumsum(f)/SR
  eng=(np.sign(np.sin(ph))*0.4+np.sin(2*ph)*0.4+np.sin(3*ph)*0.2)
  eng=lpf(eng,700 if not sport else 1400,2)*(0.25 if not sport else 0.45)
  hiss=bp(rng.standard_normal(len(U)),1200,6500,2)*0.9+bp(rng.standard_normal(len(U)),250,900,2)*0.5
  return (eng+hiss)*a*gain
x=np.zeros(N)
# A : réel 0-1 = prise U 2-3 ; F : réel 5-7 = prise U 0-2
mA=t<1.0; x[mA]+=car(t[mA]+2.0)[...]
mF=t>=5.0; x[mF]+=car(t[mF]-5.0)
x+=RAIN*(seg(-1,1.0)+seg(5.0,8.0))*1.0
# D : fête foraine sous la pluie (orgue de manège lointain, foule)
mD=(t>=1.0)&(t<1.85)
notes=[523.25,659.25,783.99,659.25,587.33,698.46,880.0,698.46]
org=np.zeros(N)
for k in range(12):
  a=1.0+k*0.075; L=int(0.07*SR); i=int(a*SR); u=np.arange(L)/SR; f=notes[k%8]
  org[i:i+L]+=(np.sin(2*np.pi*f*u)+0.5*np.sin(2*np.pi*2*f*u)+0.25*np.sin(2*np.pi*3*f*u))*np.exp(-u*18)
org=lpf(org,2200,2)*0.10
crowd=bp(rng.standard_normal(N),250,1600,2)*(0.7+0.3*np.sin(2*np.pi*3.1*t))*0.30
x+=(org+crowd+RAIN*0.75)*seg(1.0,1.85)
# C : révélation, souffle qui monte (grue), coup sourd à 1,85 s, la Constancy City passe en bas
mC=(t>=1.85)&(t<3.0); UC=t-1.85
wind=bp(rng.standard_normal(N),150,2500,2)*np.clip((t-1.85)/0.9,0,1)**1.5*0.55
x+=(RAIN*np.clip(1-(t-1.85)/1.2,0.35,1)+wind)*seg(1.85,3.0)
cc=np.zeros(N); cc[mC]=car(UC[mC],x0=-80,v=24,ux=0,cx=-28,lat=6,f0=95,gain=0.9,sport=True); x+=cc*seg(1.85,3.0)
i=int(1.85*SR); L=int(1.3*SR); u=np.arange(L)/SR
boom=np.sin(2*np.pi*(44+55*np.exp(-u*22))*u)*np.exp(-u*4.5)*0.9+lpf(rng.standard_normal(L),1800)*np.exp(-u*10)*0.3
x[i:i+L]+=boom*0.6
# M : place de nuit, ville lointaine, fontaine, murmure
amb=lpf(rng.standard_normal(N),380,2)*0.5+bp(rng.standard_normal(N),1500,5000,2)*0.12+bp(rng.standard_normal(N),300,1200,2)*0.12*(0.6+0.4*np.sin(2*np.pi*1.7*t))
x+=amb*seg(3.0,4.0)
# V : vagues au coucher du soleil
sw=0.5+0.5*np.sin(2*np.pi*(t-4.0)/1.6-1.2); wav=bp(rng.standard_normal(N),200,3500,2)*(0.25+0.75*sw**2)*0.6+lpf(rng.standard_normal(N),300,2)*0.25
x+=wav*seg(4.0,5.0)
# petit souffle de coupe
for c in (1.0,3.0,4.0,5.0):
  k=int((c-0.15)*SR); L=int(0.3*SR); u=np.arange(L)/SR
  x[k:k+L]+=bp(rng.standard_normal(L),600,5000)*np.sin(np.pi*u/0.3)**2*0.08
x=x/np.max(np.abs(x))*0.8
w=wave.open('/root/w/vj/a/raw.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg','-v','error','-y','-i','/root/w/vj/a/raw.wav','-af','loudnorm=I=-17:TP=-3:LRA=11,aresample=48000','-ac','2','/root/w/vj/a/mix.wav'],check=True)
print('ok')
