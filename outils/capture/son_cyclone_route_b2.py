import numpy as np, wave, sys
SR=48000; D=float(sys.argv[1]); TP=float(sys.argv[2]); N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(11)
def lp(x,a):
  y=np.empty_like(x); s=0.0
  for i in range(len(x)): s+=a*(x[i]-s); y[i]=s
  return y
def rd(p):
  w=wave.open(p); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768; return a.reshape(-1,2)
n=rng.standard_normal(N).astype(np.float32)
wind=lp(n,0.01)*14*(0.75+0.25*np.sin(2*np.pi*0.7*t)+0.15*np.sin(2*np.pi*2.3*t))
howl=lp(rng.standard_normal(N).astype(np.float32),0.03)*np.sin(2*np.pi*(180+40*np.sin(2*np.pi*0.4*t))*t)*0.5
rain=(n-lp(n,0.05))*0.04
rpm=np.full(N,140.0); ph=2*np.pi*np.cumsum(rpm)/SR
eng=sum(np.sin(k*ph)/k for k in range(1,8))*0.06
# passage de la voiture devant la caméra
u=t-TP; pb=np.exp(-(u/0.25)**2)
wh=(n-lp(n,0.1))*pb*0.35
dop=sum(np.sin(k*2*np.pi*np.cumsum(170-60*np.tanh(u/0.15))/SR)/k for k in range(1,6))*pb*0.25
mus=rd('mus.wav')[:N]
hits=np.zeros(N,np.float32)
for th in [float(x) for x in sys.argv[4].split(',')]:
  uu=np.clip(t-th,0,None); hits+=np.sin(2*np.pi*(55*uu-10*uu*uu))*np.exp(-uu*5)*(t>=th)*0.6
wh*=2.0; dop*=1.6
duck=1-0.5*np.exp(-np.clip(t-TP+0.15,0,None)*3)*(t>TP-0.15)
mix=mus*0.42*duck[:,None]+(wind*0.8+howl+rain+eng+wh+dop+hits)[:,None]
mix[:int(0.03*SR)]*=np.linspace(0,1,int(0.03*SR))[:,None]
mix=mix/np.abs(mix).max()*0.8
w=wave.open(sys.argv[3],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype('<i2').tobytes());w.close()
