import numpy as np, wave, subprocess, sys, json
from scipy.signal import butter, sosfilt
SR=48000; D=float(sys.argv[1]); OUT=sys.argv[2]
booms=[float(v) for v in sys.argv[3].split(',')]
cuts=[float(v) for v in sys.argv[4].split(',')]
crowd=[[float(v) for v in p.split(',')] for p in sys.argv[5].split(';')]
siren=[float(v) for v in sys.argv[6].split(',')]   # début, fin de la sirène
N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(21)
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f,o=2): return sosfilt(butter(o,f,btype='low',fs=SR,output='sos'),x)
def hpf(x,f,o=2): return sosfilt(butter(o,f,btype='high',fs=SR,output='sos'),x)
def env(a,b,fi=0.05,fo=0.08): return np.clip((t-a)/fi,0,1)*np.clip((b-t)/fo,0,1)
subprocess.run(['ffmpeg','-v','error','-y','-ss','0','-t',str(D+0.5),'-i','/root/monteur/mus/mus_03_electro_house.mp3','-ac','1','-ar',str(SR),'-f','f32le','/root/w/fe/a/m.raw'],check=True)
m=np.fromfile('/root/w/fe/a/m.raw',dtype=np.float32)[:N].astype(np.float64); m=np.pad(m,(0,N-len(m)))
m/=np.sqrt(np.mean(m**2))+1e-9; m*=0.16
x=m.copy()
# détonations : coup sourd + souffle + crépitement
for b in booms:
  k=int(b*SR); L=int(1.8*SR); u=np.arange(L)/SR
  thump=np.sin(2*np.pi*(55+40*np.exp(-u*18))*u)*np.exp(-u*7)*0.9
  nz=lpf(rng.standard_normal(L),1800,2)*np.exp(-u*5.5)*0.55
  cr=np.zeros(L)
  for c in range(70):
    p=int((0.25+rng.random()*1.2)*SR)
    if p+600<L: cr[p:p+600]+=hpf(rng.standard_normal(600),2500,2)*np.exp(-np.arange(600)/90)*(0.25+0.4*rng.random())*np.exp(-(p/SR-0.3)*1.2)
  s=(thump+nz+cr*0.5)*0.55
  e=min(L,N-k)
  if e>0: x[k:k+e]+=s[:e]
# brouhaha de la fête foraine
bab=sum(bp(rng.standard_normal(N),f,f*1.6)*(0.5+0.5*np.sin(2*np.pi*(0.7+0.3*i)*t+i)) for i,f in enumerate((300,520,850,1300)))
bab/=np.sqrt(np.mean(bab**2))+1e-9
for cA,cB in crowd: x+=bab*env(cA,cB,0.12,0.15)*0.05
# sirène deux tons (police), qui passe
sA,sB=siren
f=np.where(((t-sA)/0.42).astype(int)%2==0,435.0,580.0)
ph=2*np.pi*np.cumsum(f)/SR
sir=(np.sin(ph)+0.45*np.sin(2*ph)+0.2*np.sin(3*ph))
pas=np.clip(1-np.abs((t-(sA+sB)/2)/((sB-sA)/2+0.3)),0.35,1)
sir=lpf(sir,3500,2)*env(sA,sB,0.06,0.1)*pas*0.20
x+=sir if sB>sA else 0
# souffles sur les coupes
for c in cuts:
  k=int((c-0.18)*SR); L=int(0.36*SR); u=np.arange(L)/SR
  s=bp(rng.standard_normal(L),500,6000)*np.sin(np.pi*u/0.36)**2*0.18
  e=min(L,N-k)
  if k>=0 and e>0: x[k:k+e]+=s[:e]
x*=np.clip(t/0.005,0,1)
x=x/np.max(np.abs(x))*0.8
w=wave.open(OUT,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
print("ok")
