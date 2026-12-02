import numpy as np, wave, sys
SR=48000; D=float(sys.argv[1]); MS=float(sys.argv[2]); N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(5)
def rd(p):
  w=wave.open(p); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768; return a.reshape(-1,2)
def lp(x,a):
  y=np.empty_like(x); s=0.0
  for i in range(len(x)): s+=a*(x[i]-s); y[i]=s
  return y
# moteur : régime qui descend pendant le freinage (0-2,6 s) puis ralenti jusqu'à 3,8 s
rpm=np.where(t<2.6, 95-45*(t/2.6), 50)
ph=2*np.pi*np.cumsum(rpm)/SR
eng=sum(np.sin(k*ph+0.3*k)/k**0.9 for k in range(1,9))*0.12
eng*=(1+0.25*np.sin(2*np.pi*7*t))
env=np.clip(t/0.05,0,1)*np.where(t<3.8,1,np.clip(1-(t-3.8)/0.6,0,1))
eng=lp(eng.astype(np.float32),0.2)*env
mus=rd('mus.wav')[int(MS*SR):int(MS*SR)+N]
mix=mus*0.6+eng[:,None]*0.9
mix[:int(0.03*SR)]*=np.linspace(0,1,int(0.03*SR))[:,None]
mix=mix/np.abs(mix).max()*0.8
w=wave.open(sys.argv[3],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype('<i2').tobytes());w.close()
