import numpy as np, wave, subprocess, sys
from scipy.signal import butter, sosfilt
SR=48000; D=float(sys.argv[1]); OUT=sys.argv[2]
B=0.414; c1=1.65; c2=2.9; c3=4.15; STOP=5.25; TAIL=7.4667
N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(7)
def bp(x,lo,hi,o=4): return sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f,o=4): return sosfilt(butter(o,f,btype='low',fs=SR,output='sos'),x)
def hpf(x,f,o=4): return sosfilt(butter(o,f,btype='high',fs=SR,output='sos'),x)
def env(a,b,fi=0.02,fo=0.05):
  e=np.clip((t-a)/fi,0,1)*np.clip((b-t)/fo,0,1); return e
# musique
subprocess.run(['ffmpeg','-v','error','-y','-ss','0','-t',str(D+0.5),'-i','/root/monteur/mus/mus_01_phonk_drift.mp3','-ac','1','-ar',str(SR),'-f','f32le','/root/w/ex/a/m.raw'],check=True)
m=np.fromfile('/root/w/ex/a/m.raw',dtype=np.float32)[:N].astype(np.float64); m=np.pad(m,(0,N-len(m)))
m/=np.sqrt(np.mean(m**2))+1e-9; m*=0.16
# moteur : régime selon le plan
def rpm(tt):
  if tt<c1: return 95
  if tt<c2: return 105
  if tt<c3: return 70+25*np.clip((tt-c2-0.6)/0.6,0,1)
  if tt<STOP: return 90-50*(tt-c3)/(STOP-c3)
  if tt<TAIL: return 28
  return 95
f0=np.array([rpm(x) for x in t]); ph=2*np.pi*np.cumsum(f0)/SR
eng=(np.sin(ph)+0.5*np.sin(2*ph)+0.3*np.sin(3*ph+1)+0.2*np.sign(np.sin(0.5*ph)))*0.5
eng=lpf(eng,900,2)+bp(rng.standard_normal(N),200,1200,2)*0.25*(f0/100)
lev=np.where(t<STOP,1.0,0.35); lev=lpf(lev,8,1)
eng*=lev*0.09
# souffles sur les coupes
wh=np.zeros(N)
for c in (c1,c2,c3):
  k=int((c-0.18)*SR); L=int(0.45*SR); u=np.arange(L)/SR
  x=bp(rng.standard_normal(L),400,6000,2)*np.sin(np.pi*np.clip(u/0.45,0,1))**2
  wh[k:k+L]+=x[:max(0,min(L,N-k))]*0.35
# crissement dans le virage (rush C 0,5-1,5 = reel c2-0,3+0,5)
a=c2+0.2; b=c2+1.2
sq=bp(rng.standard_normal(N),1800,4200,3)*0.5+np.sin(2*np.pi*np.cumsum(1150+90*np.sin(2*np.pi*7*t))/SR)*0.12
sq*=env(a,b,0.08,0.2)*0.55
# freinage jusqu'à l'arrêt
br=bp(rng.standard_normal(N),1500,3800,3)*0.45+np.sin(2*np.pi*np.cumsum(980-200*np.clip((t-c3)/(STOP-c3),0,1))/SR)*0.15
br*=env(c3+0.05,STOP+0.05,0.05,0.12)*0.5
# tic-tac du chrono sur les temps
tk=np.zeros(N)
bt=np.arange(0,STOP,B/2)
for i,x in enumerate(bt):
  k=int(x*SR); L=int(0.03*SR); u=np.arange(L)/SR
  amp=0.22 if x<c2 else 0.34
  fr=3200 if i%2==0 else 2400
  tk[k:k+L]+=np.sin(2*np.pi*fr*u)*np.exp(-u/0.006)*amp
# « ×2 » : souffle qui tombe + impact + carillon de caisse
fx=np.zeros(N)
k=int(STOP*SR); L=int(0.3*SR); u=np.arange(L)/SR
fx[k:k+L]+=bp(rng.standard_normal(L),600,5000,2)*np.sin(np.pi*u/0.3)*0.25
k=int((STOP+0.28)*SR); L=int(0.6*SR); u=np.arange(L)/SR
fx[k:k+L]+=np.sin(2*np.pi*55*u)*np.exp(-u/0.12)*0.6+hpf(rng.standard_normal(L),2000,2)*np.exp(-u/0.02)*0.3
for j,fr in enumerate((1318.5,1760.0,2637.0)):
  kk=k+int(j*0.07*SR); L2=int(0.8*SR); u2=np.arange(L2)/SR
  s=np.sin(2*np.pi*fr*u2)*np.exp(-u2/0.25)*0.16
  fx[kk:kk+L2]+=s[:max(0,min(L2,N-kk))]
x=m+eng+wh+sq+br+tk+fx
x*=np.clip(t/0.01,0,1)
x=x/np.max(np.abs(x))*0.8
w=wave.open('/root/w/ex/a/raw.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
