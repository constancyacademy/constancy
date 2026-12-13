# python3 mixv.py <voix.mp3> <t_voix> <durée> <sortie.wav>  · musique 04 baissée de 10 dB sous la voix
import sys,subprocess,numpy as np,wave,re,tempfile,os
SR=48000; vf,tv,T,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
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
N=int(round(T*SR))
v=dec(vf,'highshelf=f=6000:g=-2.5,acompressor=threshold=-24dB:ratio=2.5:attack=15:release=220:makeup=1')
fr=int(0.05*SR); lv=np.array([20*np.log10(np.sqrt((v[i:i+fr]**2).mean())+1e-9) for i in range(0,len(v)-fr,fr)])
st=np.argmax(lv>-45)*fr; en=(np.where(lv>-40)[0].max()+1)*fr
P=v[st:en].copy(); dry=len(P)
rng=np.random.default_rng(3); n=int(1.1*SR); ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*3.0)
ir=np.convolve(ir,np.ones(16)/16,'same'); ir=np.concatenate([np.zeros(int(0.018*SR)),ir]); ir/=np.sqrt((ir**2).sum())
fd=int(0.16*SR); P[-fd:]*=qo(fd); x=np.concatenate([P,np.zeros(int(0.85*SR))])
nf=1<<(len(x)+len(ir)).bit_length(); wet=np.fft.irfft(np.fft.rfft(x,nf)*np.fft.rfft(ir,nf),nf)[:len(x)]
wet*=np.sqrt((P**2).mean())/(np.sqrt((wet[:dry]**2).mean())+1e-12); P=x+0.5*wet
P*=10**((-17-lufs(P))/20); P[:int(0.18*SR)]*=qi(int(0.18*SR)); P[-int(0.6*SR):]*=qo(int(0.6*SR))
voice=np.zeros(N); p0=int(tv*SR); seg=P[:max(0,N-p0)]; voice[p0:p0+len(seg)]+=seg
m=dec('/root/monteur/mus/mus_04_drum_and_bass.mp3',ch=2)[:N]
m*=10**((-17-lufs(m))/20)
act=np.zeros(N); act[p0:min(N,p0+dry)]=1; k=int(0.3*SR); act=np.convolve(act,np.ones(k)/k,'same')
duck=1-0.7*np.clip(act,0,1); m*=duck[:,None]
m[:int(0.01*SR)]*=qi(int(0.01*SR))[:,None]; fo=int(0.3*SR); m[-fo:]*=qo(fo)[:,None]; voice[-fo:]*=qo(fo)
mix=m+np.stack([voice,voice],1); mix*=10**((-18-lufs(mix))/20)
pk=np.abs(mix).max()
if pk>0.7: mix=np.tanh(mix/0.7)*0.7
wr(out,mix)
print({'voix_debut':tv,'voix_fin_seche':round(tv+dry/SR,2),'duree':T,'crete_db':round(20*np.log10(np.abs(mix).max()),1),'lufs':lufs(mix)})
