# bruitages avionnuit_b1 (A3) : hélice 4 cylindres selon la vraie distance de chaque plan (Doppler), murmure lointain de la fête foraine, petites vagues sous la jetée, vent · la voix et la nappe sont ajoutées par mix_sfx_e3b.py
import numpy as np, wave, sys
from scipy.signal import butter, sosfilt
out=sys.argv[1]; SR=48000; D=6.0; N=int(D*SR); t=np.arange(N)/SR; rng=np.random.default_rng(21)
C1,C2=104/60,236/60
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],btype='band',fs=SR,output='sos'),x)
def lpf(x,f,o=2): return sosfilt(butter(o,f,btype='low',fs=SR,output='sos'),x)
def DA(U): T=U+0.05; return np.sqrt(60**2+44**2+(22-16*T)**2)
def DD(U): T=U+0.05; return np.sqrt(26**2+8**2+17**2)+2*np.sin(T*1.3)
def DR(U): T=U+0.05; return np.sqrt(60**2+44**2+(-34+16*T)**2)
def PL(Df,UU,f0b=84):
  d=Df(UU); d2=Df(UU+1e-3); vr=-(d2-d)/1e-3; f0=f0b*343/(343-np.clip(vr,-80,80)); ph=2*np.pi*np.cumsum(f0)/SR
  eng=(np.sign(np.sin(ph))*0.35+np.sin(ph)*0.5+0.35*np.sin(2*ph+0.3)+0.25*np.sin(3*ph)+0.15*np.sin(5*ph))*(1+0.35*np.sin(ph/2))
  rough=bp(rng.standard_normal(N),300,3000,2)*0.5*(0.6+0.4*np.sign(np.sin(ph)))
  amp=np.clip(30/d,0,1.4); w=np.clip((d-30)/120,0,1)
  return (lpf(eng+rough,4500,2)*(1-w)+lpf(eng+rough,900,2)*w)*amp*0.5
def ss(a): a=np.clip(a,0,1); return a*a*(3-2*a)
XF=0.1; wD=ss((t-(C1-XF/2))/XF); wR=ss((t-(C2-XF/2))/XF)
plane=PL(DD,t)*(1-wD)+PL(DA,t-C1)*wD*(1-wR)+PL(DR,t-C2)*wR
crowd=bp(rng.standard_normal(N),250,1400,2)*(0.10+0.03*np.sin(2*np.pi*0.7*t))*(0.4+0.6*wD)
waves=lpf(rng.standard_normal(N),500,2)*(0.5+0.5*np.sin(2*np.pi*t/2.4))*0.08
wind=lpf(rng.standard_normal(N),250,2)*(0.05+0.12*(1-wD))
x=plane+crowd+waves+wind
L=int(0.02*SR); x[:L]*=np.linspace(0,1,L)
x=x/np.max(np.abs(x))*0.7; m=np.stack([x,x],1)
with wave.open(out,'wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32767).astype('<i2').tobytes())
print('ok')
