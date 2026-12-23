# python3 mixv2.py <phrase.mp3> <durée> <sortie.wav> [tempo] [écart]
# phrase dès 0,12 s (légère réverbération, sortie en sinus), puis « Constancy dot F R » chuchoté (voix_signature, grosse réverbération entière) 0,3 à 0,55 s après la phrase sèche, phrase -21 LUFS, chuchoté -22,5 LUFS, mus_04 baissée de 10 dB sous la voix
import sys,subprocess,numpy as np,wave,re,tempfile,os
SR=48000; vf,T,out,BED=sys.argv[1],float(sys.argv[2]),sys.argv[3],sys.argv[4]; P0=float(sys.argv[5]) if len(sys.argv)>5 else 0.12; tempo=1.0; gap=0.33
def dec(p,af=None,ch=1):
    c=['ffmpeg','-v','error','-i',p]+(['-af',af] if af else [])+['-ac',str(ch),'-ar',str(SR),'-f','f32le','-']
    a=np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).copy(); return a.reshape(-1,ch) if ch>1 else a
def wr(fn,x):
    y=x if x.ndim==2 else np.stack([x,x],1)
    with wave.open(fn,'wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
def lufs(x):
    fn=tempfile.mktemp(suffix='.wav'); wr(fn,x)
    r=subprocess.run(['ffmpeg','-i',fn,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr; os.remove(fn)
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1])
qi=lambda n:np.sin(np.linspace(0,np.pi/2,n)); qo=lambda n:np.cos(np.linspace(0,np.pi/2,n))
N=int(round(T*SR)); fr=int(0.05*SR)
lvl=lambda a:np.array([20*np.log10(np.sqrt((a[i:i+fr]**2).mean())+1e-9) for i in range(0,len(a)-fr,fr)])
v=dec(vf,'highshelf=f=6000:g=-2.5,acompressor=threshold=-24dB:ratio=2.5:attack=15:release=220:makeup=1'+(',atempo=%g'%tempo if tempo!=1 else ''))
lv=lvl(v); st=np.argmax(lv>-45)*fr; en=(np.where(lv>-40)[0].max()+1)*fr
P=v[st:en].copy(); dry=len(P)
rng=np.random.default_rng(3); n=int(1.1*SR); ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*3.0)
ir=np.convolve(ir,np.ones(16)/16,'same'); ir=np.concatenate([np.zeros(int(0.018*SR)),ir]); ir/=np.sqrt((ir**2).sum())
fd=int(0.16*SR); P[-fd:]*=qo(fd); x=np.concatenate([P,np.zeros(int(0.85*SR))])
nf=1<<(len(x)+len(ir)).bit_length(); wet=np.fft.irfft(np.fft.rfft(x,nf)*np.fft.rfft(ir,nf),nf)[:len(x)]
wet*=np.sqrt((P**2).mean())/(np.sqrt((wet[:dry]**2).mean())+1e-12); P=x+0.5*wet
P*=10**((-21-lufs(P))/20); P[:int(0.18*SR)]*=qi(int(0.18*SR)); P[-int(0.6*SR):]*=qo(int(0.6*SR))
Wv=dec('/root/w/voix/voix_signature_constancy-dot-fr-chuchote-reverb.mp3','highshelf=f=6000:g=-2.5')
wl=lvl(Wv); ws=np.argmax(wl>-45)*fr; Wv=Wv[ws:]
Wv*=10**((-22.5-lufs(Wv[:int(3.5*SR)]))/20); Wv[:int(0.3*SR)]*=qi(int(0.3*SR))
p0=int(P0*SR); w0=p0+dry+int(gap*SR)
voice=np.zeros(N); voice[p0:p0+len(P)]+=P[:max(0,N-p0)]; seg=Wv[:max(0,N-w0)]; voice[w0:w0+len(seg)]+=seg
wl=lvl(Wv); core=(w0+(np.where(wl>wl.max()-12)[0].max()+1)*fr)/SR
fo=int(0.9*SR); voice[-fo:]*=qo(fo)
m=dec(BED,ch=2)[:N]
if len(m)<N: m=np.concatenate([m,np.zeros((N-len(m),2))])
m*=10**((-16-lufs(m))/20)
act=np.zeros(N); act[p0:min(N,int(core*SR))]=1; k=int(0.3*SR); act=np.convolve(act,np.ones(k)/k,'same')
m*=(1-0.6*np.clip(act,0,1))[:,None]; m[:int(0.01*SR)]*=qi(int(0.01*SR))[:,None]; m[-fo:]*=qo(fo)[:,None]
mix0=m+np.stack([voice,voice],1); C=0.66; g=10**((-14-lufs(mix0))/20)
for _ in range(4):
    mix=mix0*g; mix=np.where(np.abs(mix)>0.5,np.sign(mix)*(0.5+(C-0.5)*np.tanh((np.abs(mix)-0.5)/(C-0.5))),mix); d=-14-lufs(mix)
    if abs(d)<0.15: break
    g*=10**(d/20)
wr(out,mix)
print({'lufs':round(lufs(mix),2),'phrase_debut':0.12,'phrase_fin_seche':round((p0+dry)/SR,2),'chuchote_debut':round(w0/SR,2),'coeur_fin':round(core,2),'marge_fin':round(T-core,2),'crete':round(20*np.log10(np.abs(mix).max()),1)})
