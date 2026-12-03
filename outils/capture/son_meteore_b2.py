import numpy as np, wave
from scipy.signal import butter,sosfilt
SR=48000; D=8.0; N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(21)
bp=lambda x,lo,hi: sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
TB=1.6
# grondement de la boule de feu qui approche (monte jusqu'à l'impact)
k=np.clip(t/TB,0,1)
roar=bp(rng.standard_normal(N),60,900)*(0.5+0.5*k**2)*(t<TB+0.05)*0.9
roar+=bp(rng.standard_normal(N),25,140)*0.9*(t<TB+0.05)
roar+=bp(rng.standard_normal(N),900,4000)*0.25*k**3*(t<TB)
# impact : coup sourd + souffle + craquement, éteint avant 2,9 s
u=t-TB; m=u>=0
f=32+70*np.exp(-np.clip(u,0,None)*7); ph=2*np.pi*np.cumsum(f)/SR
boom=m*np.sin(ph)*np.exp(-np.clip(u,0,None)*1.6)*0.45
boom+=m*bp(rng.standard_normal(N),40,2500)*np.exp(-np.clip(u,0,None)*4)*0.7
# braises et feu qui crépite après
cr=np.zeros(N); kk=int((TB+0.6)*SR)
while kk<N-3000:
  L=int(rng.uniform(0.004,0.02)*SR); cr[kk:kk+L]+=rng.standard_normal(L)*np.exp(-np.arange(L)/(L/3))*0.22; kk+=int(rng.uniform(0.05,0.25)*SR)
cr=bp(cr,800,6000)
bed=bp(rng.standard_normal(N),25,160)*1.1*(t>TB)*np.clip((t-TB)*2,0,1)
sfx=roar+boom+cr+bed
a=10**(-2/20)
g=np.where(t<2.97,1,np.where(t<3.07,1-(1-a)*(t-2.97)/0.10,np.where(t<3.9,a,np.where(t<4.5,a+(1-a)*(t-3.9)/0.6,1))))
#sfx*=g (ducking géré par mix_me.py)
st=np.stack([sfx,sfx*0.97],1); st/=np.abs(st).max()*1.25
with wave.open('/root/w/me/a/sfx.wav','wb') as w:
  w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes())
