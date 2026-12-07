# Full-sequence QA: hard jumps, caption-band flicker, loop match, audio gaps. Usage: python3 seq_qa.py frames_dir audio.wav
import sys, numpy as np, subprocess
from PIL import Image
fd, wav = sys.argv[1], sys.argv[2]
import glob; fs=sorted(glob.glob(fd+'/f*.jpg'))
L=[np.asarray(Image.open(f).convert('L').resize((135,240)),dtype=np.float32) for f in fs]
d=np.array([abs(L[i]-L[i-1]).mean() for i in range(1,len(L))])
bad=[]
# hard jump: big single-frame change with calm neighbours (no wipe/whip around it)
for k in range(1,len(d)-1):
    if d[k]>20 and d[k-1]<6 and d[k+1]<6: bad.append('HARD CUT t=%.2f diff=%.1f'%((k+1)/60,d[k]))
# flicker in caption band (rows 150-700 of 1920): alternating brightness sign 4+ frames
band=np.array([x[19:88].mean() for x in L]); bd=np.diff(band)
for i in range(2,len(bd)-2):
    w=bd[i-2:i+3]
    if all(abs(w)>0.3) and all(np.sign(w[:-1])!=np.sign(w[1:])): bad.append('FLICKER t=%.2f'%(i/60))
loop=abs(L[0]-L[-1]).mean(); print('loop diff %.1f'%loop)
if loop>8: bad.append('LOOP mismatch %.1f'%loop)
out=subprocess.run(['ffmpeg','-hide_banner','-i',wav,'-af','asetnsamples=11025,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level','-f','null','-'],capture_output=True,text=True).stderr
r=[float(l.split('=')[1]) for l in out.splitlines() if 'RMS_level' in l and 'inf' not in l.split('=')[1]]
print('audio quarter-seconds',len(r),'min RMS %.0f'%min(r))
gaps=[i/4 for i,x in enumerate(r[:-2]) if x<-40]
if gaps: bad.append('AUDIO GAP at '+str(gaps))
print('median motion %.2f'%np.median(d))
print('\n'.join(bad) if bad else 'CLEAN: no hard cuts, no flicker, loop ok, no audio gaps')
