import subprocess,sys
o=sys.argv[1]; d='/root/w/vt/prod_'+o
plan=[("P1",1.4,4.4),("P1b",0.0,1.4),("P2",0.0,3.0),("P3",0.0,3.0),("P4",0.1,2.5),("P5",0.0,3.0),("P6",0.0,1.4),("P7",0.0,3.0)]
inp=[];fc=[]
for i,(k,a,b) in enumerate(plan):
  inp+=['-framerate','60','-i',f'{d}/{k}{("w" if (k=="P1b" and o=="h") else o)}_%03d.png']
  fc.append(f'[{i}:v]trim=start_frame={round(a*60)}:end_frame={round(b*60)},setpts=PTS-STARTPTS,format=yuv420p[v{i}]')
tot=sum(b-a for _,a,b in plan)
fc.append(''.join(f'[v{i}]' for i in range(len(plan)))+f'concat=n={len(plan)}:v=1:a=0,fade=t=in:st=0:d=0.4,fade=t=out:st={tot-0.8:.3f}:d=0.8[v]')
n=len(plan)
inp+=['-i','/home/claude/constancy/assets/mus_theme.mp3']
fc.append(f'[{n}:a]atrim=0:{tot:.3f},afade=t=in:st=0:d=0.3,afade=t=out:st={tot-1.2:.3f}:d=1.2,loudnorm=I=-16:TP=-1.5:LRA=7[a]')
out=sys.argv[2]
cmd=['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-c:v','libx264','-preset','slow','-crf','23','-maxrate','7M','-bufsize','14M','-pix_fmt','yuv420p','-r','60','-c:a','aac','-b:a','160k','-movflags','+faststart',out]
subprocess.run(cmd,check=True); print(out,tot)
