# Son du jeu refait hors ligne (mêmes recettes que le jeu : moteur dents de scie filtré, vent, roulement neige, bruit de pas) ; usage : son.py D out.wav profil.json
import numpy as np,json,sys,wave
from scipy.signal import butter,sosfilt,lfilter
SR=48000; D=float(sys.argv[1]); out=sys.argv[2]; P=json.load(open(sys.argv[3])); N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(24)
env=lambda k,d=0.:np.interp(t,[a for a,b in P[k]],[b for a,b in P[k]]) if k in P else np.full(N,d)
bp=lambda lo,hi,x:sosfilt(butter(2,[lo,hi],'bandpass',fs=SR,output='sos'),x)
lp=lambda f,x,n=2:sosfilt(butter(n,f,'lowpass',fs=SR,output='sos'),x)
def stereo(x,w=0.0,d=0.011):
    k=int(d*SR); r=np.concatenate([np.zeros(k),x[:-k]]); return np.stack([x*(1-w)+r*w,x*(1-w)-r*w],1) if w else np.stack([x,x],1)
v=env('v'); ge=env('moteur',1.)
rng2=0;rpm=0.26+0.035*v+0.02*np.sin(6*t)+0.012*np.interp(t,np.arange(0,D+.1,.05),rng.standard_normal(len(np.arange(0,D+.1,.05))))
f=30+72*rpm; ph=2*np.pi*np.cumsum(f)/SR
saw=sum(np.sin(h*ph+1.7*h*h)/h**0.95 for h in range(1,15)); put=1+0.35*np.sin(ph/2); eng=np.tanh(lp(900,saw*put)*0.8)*ge*(0.30+0.018*v)
eng+=bp(90,420,rng.standard_normal(N))*0.35*ge*(0.6+0.03*v)*(0.6+0.4*np.sin(ph/2)**2)
w=np.cumsum(rng.standard_normal(N))*0; b=rng.standard_normal(N); wind=lfilter([0.02],[1,-1/1.02],b); wind=bp(120,900,wind); wind/=np.abs(wind).max()
wind*=env('vent',0.25)*(0.75+0.25*np.sin(2*np.pi*0.23*t+1))
whis=bp(520,760,b); whis/=np.abs(whis).max(); wind+=whis*0.10*env('vent',.25)*(0.5+0.5*np.sin(2*np.pi*0.31*t))
c=rng.standard_normal(N)*(0.35+0.65*(rng.random(N)<0.02)*3); roll=bp(250,2600,c); roll/=np.abs(roll).max(); roll*=0.55*np.clip(v/14,0,1.4)*env('neige',1.)
y=stereo(eng,0)+stereo(wind,0.35)+stereo(roll,0.25)
def add(x,t0,g=1.,pan=0.):
    i=int(t0*SR); 
    if i>=N: return
    L=min(len(x),N-i); y[i:i+L,0]+=x[:L]*g*(1-max(0,pan)); y[i:i+L,1]+=x[:L]*g*(1+min(0,pan))
def grelot(L=0.5):
    n=int(L*SR); q=np.arange(n)/SR; s=np.zeros(n)
    for fr in (2350,3140,4210,5330,6720): s+=np.sin(2*np.pi*(fr*(1+rng.uniform(-.01,.01)))*q+rng.uniform(0,6))*np.exp(-q*rng.uniform(9,16))*rng.uniform(.5,1)
    return s/np.abs(s).max()
def pas(): 
    n=int(.26*SR); q=np.arange(n)/n; e=np.sin(np.minimum(1,q*5)*np.pi/2)*(1-q)**1.3*np.where(rng.random(n)<.35,1,.3); s=bp(500,2200,rng.standard_normal(n))*e; return s/np.abs(s).max()
def frein():
    n=int(.9*SR); q=np.arange(n)/SR; s=bp(300,3000,rng.standard_normal(n))*np.exp(-q*2.2)*np.minimum(1,q*30)*(rng.random(n)<.6); return s/np.abs(s).max()
def pouf():
    n=int(.9*SR); q=np.arange(n)/SR; s=lp(700,rng.standard_normal(n))*np.exp(-q*7)*(1-np.exp(-q*60)); return s/np.abs(s).max()
def boum():
    n=int(2.2*SR); q=np.arange(n)/SR; s=lp(260,rng.standard_normal(n),3)*np.exp(-q*3.2)*4+bp(1500,6000,rng.standard_normal(n))*(rng.random(n)<.02)*np.exp(-q*1.8)*3; return s/np.abs(s).max()
def siffle():
    n=int(1.0*SR); q=np.arange(n)/SR; s=np.sin(2*np.pi*np.cumsum(900+900*q)/SR)*np.exp(-q*1.5)*.3+bp(1500,5000,rng.standard_normal(n))*.15; return s
def porte():
    n=int(.35*SR); q=np.arange(n)/SR; s=lp(500,rng.standard_normal(n))*np.exp(-q*22)*3+np.sin(2*np.pi*95*q)*np.exp(-q*25); return s/np.abs(s).max()
def cliq():
    n=int(.05*SR); q=np.arange(n)/SR; return np.sin(2*np.pi*1900*q)*np.exp(-q*160)
def voile():
    n=int(1.1*SR); q=np.arange(n)/SR; s=lp(900,rng.standard_normal(n))*np.exp(-q*5)*(1-np.exp(-q*40)); return s/np.abs(s).max()
def accroc():
    n=int(.5*SR); q=np.arange(n)/SR; s=bp(80,1500,rng.standard_normal(n))*np.exp(-q*9); return s/np.abs(s).max()
FN=dict(grelot=grelot,pas=pas,frein=frein,pouf=pouf,boum=boum,siffle=siffle,porte=porte,clic=cliq,voile=voile,accroc=accroc)
for e in P.get('ev',[]): add(FN[e[1]](),e[0],e[2],e[3] if len(e)>3 else 0)
y/=np.abs(y).max(); y*=0.8
raw=out+'.raw.wav'
with wave.open(raw,'wb') as W: W.setnchannels(2);W.setsampwidth(2);W.setframerate(SR);W.writeframes((y*32767).astype('<i2').tobytes())
import subprocess,re
def I(p,af='anull'):
    r=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af',af+',ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1])
g=0
for _ in range(5):
    af=f'volume={g}dB,alimiter=limit=0.58:attack=2:release=60:level=false'; i,p=I(raw,af); g+=(-14-i)
    if abs(-14-i)<.15: break
subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-af',af,'-ar','48000',out],check=True); print(I(out))
