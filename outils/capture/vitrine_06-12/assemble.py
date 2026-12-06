import subprocess,json,sys,os
F='/root/w/vi/F'; O='/root/w/vi/out'; os.makedirs(O,exist_ok=True); T='/root/w/vi/seg'; os.makedirs(T,exist_ok=True)
cfg=json.load(open(sys.argv[1]))
# cfg: {"name":..., "fmt":"L"|"P"|"P23", "audio":true/false, "shots":[{"s":"S1","a":0,"n":180,"ly":"expr in n (0..1 fraction of 1600)","px":0.5}] }
fmt=cfg['fmt']; segs=[]
for i,sh in enumerate(cfg['shots']):
  src=sh.get('dir',F)
  if fmt=='L':
    ly=sh.get('ly','0.21875'); vf=f"crop=1600:900:0:'1600*({ly})',scale=1920:1080:flags=lanczos"
  elif fmt=='P':
    px=sh.get('px',0.5); vf=f"crop=900:1600:{int(700*px)}:0,scale=1080:1920:flags=lanczos"
  else:
    px=sh.get('px',0.5); vf=f"crop=1066:1600:{int(534*px)}:0,scale=1080:1620:flags=lanczos"
  if sh.get('native'): vf=sh['native']
  out=f"{T}/{cfg['name']}_{i}.mp4"
  subprocess.run(['ffmpeg','-v','error','-y','-framerate','60','-start_number',str(sh['a']),'-i',f"{src}/{sh['s']}_%03d.png",'-frames:v',str(sh['n']),
    '-vf',vf+',format=yuv420p','-c:v','libx264','-preset','slow','-crf',str(cfg.get('crf',16)),'-r','60',out],check=True)
  segs.append(out)
lst=f"{T}/{cfg['name']}.txt"; open(lst,'w').write(''.join(f"file '{s}'\n" for s in segs))
tot=sum(sh['n'] for sh in cfg['shots'])/60
fin=f"{O}/{cfg['name']}.mp4"
if cfg.get('audio'):
  subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-ss','0','-t',str(tot),'-i','/root/w/vi/a/mus_theme.mp3',
    '-filter_complex',f"[1:a]atrim=0:{tot},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.05,afade=t=out:st={tot-1.2}:d=1.2,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000[a]",
    '-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',fin],check=True)
else:
  subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-map','0:v','-c:v','copy','-an','-movflags','+faststart',fin],check=True)
print(fin,round(tot,3),os.path.getsize(fin)/1e6,'Mo')
