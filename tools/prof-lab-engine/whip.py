# Zoom-blur "whip" over each cut: blur peaks on the cut frame and hides it. Usage: whip.py src_dir dst_dir cuts.json
import sys, json, os, shutil, numpy as np
from PIL import Image
src,dst,cj=sys.argv[1:4]; os.makedirs(dst,exist_ok=True)
cuts=[round(c*60) for c in json.load(open(cj))]
fs=sorted(os.listdir(src))
for f in fs: 
    if not os.path.exists(os.path.join(dst,f)): os.link(os.path.join(src,f),os.path.join(dst,f))
R=5
for c in cuts:
    for i in range(c-R,c+R):
        if i<0 or i>=len(fs): continue
        s=1-abs(i-(c-0.5))/R   # 0..1, peak across the cut
        if s<=0: continue
        im=Image.open(os.path.join(src,fs[i])).convert('RGB'); W,H=im.size
        acc=np.zeros((H,W,3),np.float32); n=10
        for k in range(n):
            z=1+0.10*s*k/(n-1)
            w,h=int(W*z),int(H*z); t=im.resize((w,h),Image.BILINEAR).crop(((w-W)//2,(h-H)//2,(w-W)//2+W,(h-H)//2+H))
            acc+=np.asarray(t,np.float32)
        out=Image.fromarray((acc/n).clip(0,255).astype(np.uint8))
        p=os.path.join(dst,fs[i]); os.remove(p); out.save(p,quality=95)
print('whip on',len(cuts),'cuts')
