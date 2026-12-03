# son du séisme : grondement grave continu, craquements du sol, verre qui éclate sur les coupes, musique d'action dessous
import numpy as np, wave, sys, subprocess
SR=48000; D=float(sys.argv[1]); CUTS=[float(x) for x in sys.argv[2].split(',')]; CRK=[float(x) for x in sys.argv[3].split(',')]; MUS=sys.argv[4]; MS=float(sys.argv[5]); OUT=sys.argv[6]
N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(11)
from scipy.signal import butter, sosfilt
def bp(x,lo,hi,o=4): return sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f,o=4): return sosfilt(butter(o,f,btype='low',fs=SR,output='sos'),x)
def hpf(x,f,o=4): return sosfilt(butter(o,f,btype='high',fs=SR,output='sos'),x)
wn=rng.standard_normal(N+SR).astype(np.float64)
# grondement : bruit grave modulé + sous-basse qui ondule
rum=lpf(wn[:N],70,4)*3.2
mod=0.75+0.25*np.sin(2*np.pi*0.9*t)*np.sin(2*np.pi*1.7*t+1)
sub=np.sin(2*np.pi*np.cumsum(38+6*np.sin(2*np.pi*0.6*t))/SR)*0.32
grind=bp(wn[SR//2:SR//2+N],120,420,2)*0.10*(0.6+0.4*np.sin(2*np.pi*3.1*t)**2)
rumble=(rum*mod+sub+grind)
rumble*=np.clip(t/0.03,0,1)
# craquements du sol (déchirure du bitume) : claquement + crépitement qui suit
crk=np.zeros(N)
for c in CRK:
  k=int(c*SR); 
  if k>=N: continue
  L=min(int(0.9*SR),N-k); u=np.arange(L)/SR
  snap=rng.standard_normal(L)*np.exp(-u/0.012)*0.9
  body=lpf(rng.standard_normal(L),900,2)*np.exp(-u/0.25)*0.9
  cr=np.zeros(L); kk=0
  while kk<L-400:
    l=int(rng.uniform(0.002,0.012)*SR); l=min(l,L-kk); cr[kk:kk+l]+=rng.standard_normal(l)*np.exp(-np.arange(l)/(l/3))*0.5*np.exp(-kk/SR/0.45); kk+=int(rng.uniform(0.008,0.04)*SR)
  crk[k:k+L]+=hpf(snap,300,2)+body+bp(cr,600,5000,2)
# verre qui éclate sur les coupes et pluie d'éclats
gls=np.zeros(N)
def shatter(c,amp):
  k=int(c*SR); L=min(int(1.2*SR),N-k)
  if L<=0: return
  u=np.arange(L)/SR; x=hpf(rng.standard_normal(L),2500,4)*np.exp(-u/0.05)*0.8
  for j in range(70):
    s=int(rng.exponential(0.22)*SR); 
    if s>=L: continue
    f=rng.uniform(2800,9000); l=min(int(0.12*SR),L-s); uu=np.arange(l)/SR
    x[s:s+l]+=np.sin(2*np.pi*f*uu)*np.exp(-uu/rng.uniform(0.01,0.05))*rng.uniform(0.05,0.22)*np.exp(-s/SR/0.6)
  gls[k:k+L]+=x*amp
for c in CUTS: shatter(c,1.0)
for j in range(int(D*7)):
  c=rng.uniform(0,D); shatter(c,0.18)
sfx=rumble*0.9+crk*0.8+gls*0.75
# musique
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(MS),'-t',str(D+0.2),'-i',MUS,'-ac','1','-ar',str(SR),'/root/w/sq/a/mus.wav'],check=True)
w=wave.open('/root/w/sq/a/mus.wav'); m=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float64)/32768; m=np.pad(m,(0,max(0,N-len(m))))[:N]
mix=sfx+m*0.42
st=np.stack([mix,mix],1); st[:int(0.02*SR)]*=np.linspace(0,1,int(0.02*SR))[:,None]
st=st/np.abs(st).max()*0.9
w=wave.open(OUT,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes());w.close()
print('ok',OUT)
