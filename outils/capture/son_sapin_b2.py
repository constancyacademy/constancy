import numpy as np, wave, subprocess, sys
from scipy.signal import butter, sosfilt
SR=48000; D=float(sys.argv[1]); OUT=sys.argv[2]
cuts=[float(v) for v in sys.argv[3].split(',')]; hit=float(sys.argv[4]); passby=float(sys.argv[5]); vv=[float(v) for v in sys.argv[6].split(',')]; vroom=list(zip(vv[0::2],vv[1::2]))
N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(7)
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f,o=2): return sosfilt(butter(o,f,btype='low',fs=SR,output='sos'),x)
def hpf(x,f,o=2): return sosfilt(butter(o,f,btype='high',fs=SR,output='sos'),x)
subprocess.run(['ffmpeg','-v','error','-y','-ss','0','-t',str(D+0.5),'-i','/root/monteur/mus/mus_03_electro_house.mp3','-ac','1','-ar',str(SR),'-f','f32le','/root/w/sa/m.raw'],check=True)
m=np.fromfile('/root/w/sa/m.raw',dtype=np.float32)[:N].astype(np.float64); m=np.pad(m,(0,N-len(m)))
m/=np.sqrt(np.mean(m**2))+1e-9; m*=0.17
x=m.copy()
def add(k,s):
  e=min(len(s),N-k)
  if k>=0 and e>0: x[k:k+e]+=s[:e]
# grelots de Noël (clochettes) sur les plans du sapin
def bells(a,b,amp=0.05):
  k=a
  while k<b:
    L=int(0.12*SR); u=np.arange(L)/SR
    s=sum(np.sin(2*np.pi*f*u)*np.exp(-u*35) for f in (5200,6300,7400))*amp*(0.6+0.4*rng.random())
    add(int(k*SR),s); k+=0.07+0.03*rng.random()
bells(0.0,0.35,0.035); bells(1.6,2.0,0.04)
# voiture : grondement moteur qui monte
for a,b in vroom:
  L=int((b-a)*SR); u=np.arange(L)/SR; f0=55+35*u/(b-a)
  ph=2*np.pi*np.cumsum(f0)/SR; s=(np.sin(ph)+0.5*np.sin(2*ph)+0.25*np.sin(3*ph))
  s=lpf(s+0.3*lpf(rng.standard_normal(L),400),900)*np.minimum(1,u/0.15)*np.minimum(1,(b-a-u)/0.15)*0.10
  add(int(a*SR),s)
# passage de la voiture (souffle Doppler)
L=int(1.0*SR); u=np.arange(L)/SR; env=np.exp(-((u-0.5)/0.18)**2)
s=bp(rng.standard_normal(L),300,3000)*env*0.16; add(int((passby-0.5)*SR),s)
# impact « +650 $ » : coup sourd + tiroir-caisse + étincelles
L=int(1.2*SR); u=np.arange(L)/SR
thump=np.sin(2*np.pi*(48+60*np.exp(-u*20))*u)*np.exp(-u*9)*0.9
ding=sum(np.sin(2*np.pi*f*u)*np.exp(-u*6) for f in (1318.5,1975.5,2637))*0.12
cr=np.zeros(L)
for c in range(40):
  p=int((0.02+rng.random()*0.6)*SR)
  if p+500<L: cr[p:p+500]+=hpf(rng.standard_normal(500),4000,2)*np.exp(-np.arange(500)/70)*0.25
add(int(hit*SR),(thump*0.55+ding+cr*0.4))
# ka-ching (2e coup de clochette)
L2=int(0.8*SR); u2=np.arange(L2)/SR
add(int((hit+0.12)*SR),sum(np.sin(2*np.pi*f*u2)*np.exp(-u2*5) for f in (2093,2637,3136))*0.09)
# souffles sur les coupes
for c in cuts:
  k=int((c-0.18)*SR); L=int(0.36*SR); u=np.arange(L)/SR
  add(k,bp(rng.standard_normal(L),500,6000)*np.sin(np.pi*u/0.36)**2*0.16)
x*=np.clip(t/0.005,0,1)
x=x/np.max(np.abs(x))*0.8
w=wave.open(OUT,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
print("ok")
