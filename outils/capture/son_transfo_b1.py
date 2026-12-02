import numpy as np, wave, sys
SR=48000; D=float(sys.argv[1]); TB=float(sys.argv[2]); MS=float(sys.argv[3]) if len(sys.argv)>3 else 0
N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(7)
def lp(x,a): 
  y=np.empty_like(x); s=0.0
  for i in range(len(x)): s+=a*(x[i]-s); y[i]=s
  return y
def rd(path):
  w=wave.open(path); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768; return a.reshape(-1,2)
# pluie
wn=rng.standard_normal(N).astype(np.float32)
rain=(wn-lp(wn,0.05))*0.05
drops=np.zeros(N,np.float32)
for k in rng.integers(0,N,int(D*60)): 
  L=min(300,N-k); drops[k:k+L]+=rng.standard_normal(L)*np.exp(-np.arange(L)/40)*0.05
rain+=drops
# crépitements avant le boum
cr=np.zeros(N,np.float32)
k=int(0.02*SR)
while k<int((TB-0.02)*SR):
  inten=0.25+0.75*(k/SR/TB)**1.5
  L=int(rng.uniform(0.004,0.03)*SR); L=min(L,N-k)
  cr[k:k+L]+=rng.standard_normal(L)*np.exp(-np.arange(L)/(L/3))*0.35*inten
  k+=int(rng.uniform(0.03,0.16)*(1.2-0.6*k/SR/TB)*SR)
buzz=(0.06*np.sign(np.sin(2*np.pi*100*t))+0.03*np.sin(2*np.pi*50*t))*np.clip(t/TB,0,1)**1.2*(t<TB)
cr=cr-lp(cr,0.15)
# boum
u=t-TB; m=u>=0
boom=np.zeros(N,np.float32)
f=35+60*np.exp(-np.clip(u,0,None)*6)
ph=2*np.pi*np.cumsum(f)/SR
boom+=m*np.sin(ph)*np.exp(-np.clip(u,0,None)*2.2)*0.9
nb=rng.standard_normal(N).astype(np.float32)
boom+=m*(nb-lp(nb,0.08))*np.exp(-np.clip(u,0,None)*9)*0.9
boom+=m*lp(nb,0.02)*np.exp(-np.clip(u,0,None)*1.5)*1.2
crack=np.zeros(N,np.float32); kb=int(TB*SR); crack[kb:kb+200]=rng.standard_normal(200)*np.exp(-np.arange(200)/50)*1.0
# étincelles après
aft=np.zeros(N,np.float32); k=kb+int(0.5*SR)
while k<N-2000:
  L=int(rng.uniform(0.004,0.02)*SR); aft[k:k+L]+=rng.standard_normal(L)*np.exp(-np.arange(L)/(L/3))*0.18; k+=int(rng.uniform(0.15,0.5)*SR)
aft=aft-lp(aft,0.15)
# grondement de tonnerre lointain
thu=lp(rng.standard_normal(N).astype(np.float32),0.004)*11*np.exp(-np.clip(t-(TB+1.6),0,None)*1.2)*(t>TB+1.6)*np.clip((t-(TB+1.6))*3,0,1)
sfx=rain+cr+buzz+boom+crack+aft+thu
mus=rd('mus.wav')[int(MS*SR):int(MS*SR)+N].mean(1)
gm=np.ones(N,np.float32)*0.55
gm*=np.where((t>TB-0.35)&(t<TB),np.clip(1-(t-(TB-0.35))/0.2,0.15,1),1)
mix=sfx+mus*gm
st=np.stack([mix,mix],1)
st[:int(0.04*SR)]*=np.linspace(0,1,int(0.04*SR))[:,None]
st[-int(0.06*SR):]*=np.linspace(1,0.6,int(0.06*SR))[:,None]
st=st/np.abs(st).max()*0.8
w=wave.open(sys.argv[4],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes());w.close()
