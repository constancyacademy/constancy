import numpy as np, wave, subprocess, sys
from scipy.signal import butter, sosfilt
SR=48000; D=float(sys.argv[1]); OUT=sys.argv[2]; cuts=[float(v) for v in sys.argv[3].split(',')]; b0,b1=map(float,sys.argv[4].split(':')); cash=float(sys.argv[5])
N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(11)
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f,o=2): return sosfilt(butter(o,f,btype='low',fs=SR,output='sos'),x)
def hpf(x,f,o=2): return sosfilt(butter(o,f,btype='high',fs=SR,output='sos'),x)
subprocess.run(['ffmpeg','-v','error','-y','-t',str(D+0.5),'-i','/root/monteur/mus/mus_04_drum_and_bass.mp3','-ac','1','-ar',str(SR),'-f','f32le','/root/w/zp/m4.raw'],check=True)
m=np.fromfile('/root/w/zp/m4.raw',dtype=np.float32)[:N].astype(np.float64); m=np.pad(m,(0,N-len(m))); m/=np.sqrt(np.mean(m**2))+1e-9
x=m*0.16
# moteur diesel de la citerne (ralentit au freinage, se tait à l'arrêt)
run=np.where(t<b0,1.0,np.clip(1-(t-b0)/(b1-b0),0,1)); run[t>=cash+0.95]=1.0  # boucle : la fin repart en poursuite
f=np.where(t<b0,62,62*np.clip(run,0.45,1)); ph=2*np.pi*np.cumsum(f)/SR
dz=(np.sign(np.sin(ph))*0.45+np.sin(2*ph)*0.35+np.sin(3*ph)*0.2)
x+=lpf(dz,500,2)*0.08*np.maximum(run,0.25)
# sifflement du gaz qui fuit + crépitement des étincelles (tant qu'elle roule)
leak=(t<b1)|(t>=cash+0.95)
x+=hpf(rng.standard_normal(N),3500,2)*0.022*leak
cr=np.zeros(N)
for k in range(int(D*16)):
  tk=rng.uniform(0,D)
  if not ((tk<b0) or (tk>=cash+0.95)): continue
  i=int(tk*SR); L=int(0.025*SR); u=np.arange(L)/SR
  if i+L<N: cr[i:i+L]+=rng.standard_normal(L)*np.exp(-u*220)
x+=bp(cr,1500,7000)*0.10
# freinage : crissement des pneus et soupir des freins à air
br=np.exp(-((t-(b0+b1)/2)/((b1-b0)/1.6))**2)*(t>b0-0.05)*(t<b1+0.25)
sq=np.sin(2*np.pi*np.cumsum(1900+180*np.sin(2*np.pi*7*t))/SR)
x+=(sq*0.06+bp(rng.standard_normal(N),900,4000)*0.12)*br
i=int(b1*SR); L=int(0.6*SR); u=np.arange(L)/SR
air=bp(rng.standard_normal(L),2000,9000)*np.exp(-u*5)*np.clip(u/0.03,0,1)*0.18
x[i:i+L]+=air[:max(0,min(L,N-i))]
# la musique se creuse pendant le freinage et revient sur le cash
duckk=1-0.55*np.clip((t-b0)/0.25,0,1)*np.clip((cash+0.05-t)/0.1,0,1)
x=x*duckk+0*x
# cash : impact + pièces
i=int(cash*SR); L=int(1.1*SR); u=np.arange(L)/SR
s=np.sin(2*np.pi*(50+70*np.exp(-u*18))*u)*np.exp(-u*5)*0.8+lpf(rng.standard_normal(L),3000)*np.exp(-u*10)*0.3
ding=sum(np.sin(2*np.pi*fq*u)*np.exp(-u*7) for fq in (1568,2093,2637))*0.12
x[i:i+L]+=(s*0.55+ding)[:max(0,min(L,N-i))]
for c in cuts:
  k=int((c-0.16)*SR); L=int(0.32*SR); u=np.arange(L)/SR
  w=bp(rng.standard_normal(L),500,6000)*np.sin(np.pi*u/0.32)**2*0.14
  x[k:k+L]+=w[:max(0,min(L,N-k))]
x*=np.clip(t/0.005,0,1); x=x/np.max(np.abs(x))*0.8
w=wave.open(OUT,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close(); print('ok')
