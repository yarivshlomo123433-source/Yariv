import json, numpy as np, soundfile as sf
T=json.load(open('timing.json')); L=T['lines']
st=lambda i:L[i]['start']; en=lambda i:L[i]['end']
cut=[0]+[st(i)-0.12 for i in range(1,8)]; DUR=en(7)+0.65
SR=44100; N=int(DUR*SR); rng=np.random.default_rng(4)
def env(n,a,d): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/d)
def put(buf,t0,x,g=1.0):
    i=int(t0*SR); j=min(len(buf),i+len(x)); 
    if i<len(buf): buf[i:j]+=g*x[:j-i]
# ---- music: 104 BPM daytime funk in E minor (bass, claps, muted guitar)
bpm=104; beat=60/bpm; mus=np.zeros(N)
lock=cut[5]+(cut[6]-cut[5])/3
def ks(f,dur,bright=0.5,decay=0.996):
    n=int(dur*SR); P=max(2,int(SR/f)); buf=rng.uniform(-1,1,P)
    if bright<1: buf=np.convolve(buf,np.ones(3)/3,'same')
    out=np.zeros(n)
    for i in range(n):
        out[i]=buf[i%P]; buf[i%P]=decay*0.5*(buf[i%P]+buf[(i+1)%P])
    return out
def bassnote_old(f,dur):
    n=int(dur*SR); t=np.arange(n)/SR; x=np.sin(2*np.pi*f*t)+0.35*np.sin(2*np.pi*2*f*t)+0.12*np.sign(np.sin(2*np.pi*f*t))
    return x*env(n,0.004,dur*0.55)
def clap():
    n=int(0.18*SR); x=rng.normal(0,1,n); x=np.convolve(x,np.ones(6)/6,'same'); e=np.zeros(n)
    for o in (0,0.011,0.022): k=int(o*SR); e[k:]+=env(n-k,0.001,0.05 if o<0.02 else 0.09)
    return x*e*0.6
def kick():
    n=int(0.3*SR); t=np.arange(n)/SR; f=50+90*np.exp(-t*30); return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,0.002,0.14)
def hat():
    n=int(0.05*SR); x=rng.normal(0,1,n); x=x-np.convolve(x,np.ones(3)/3,'same'); return x*env(n,0.001,0.015)*0.35
def mute_old(f):
    n=int(0.11*SR); t=np.arange(n)/SR; x=sum(np.sin(2*np.pi*f*h*t)/h for h in (1,2,3,4)); return x*env(n,0.002,0.03)*0.5
bassline=[82.4,0,82.4,98.0, 0,110.0,98.0,0, 82.4,0,82.4,123.5, 110.0,0,98.0,73.4]  # 16ths pattern over a bar (E2..)
chord=[329.6,392.0,493.9]
from functools import lru_cache
@lru_cache(None)
def _bass(f,d): x=ks(f,d,bright=0.3,decay=0.997); x=np.convolve(x,np.ones(8)/8,'same'); return x*env(len(x),0.003,d*0.6)*1.6
def bassnote(f,dur): return _bass(round(f,1),round(dur,3))
@lru_cache(None)
def _mute(f): x=ks(f,0.14,bright=1,decay=0.985); return x*env(len(x),0.001,0.045)*0.9
def mute(f): return _mute(round(f,1))
t=0.0; step=beat/4; k=0
while t<DUR:
    s=k%16; bar=k//16
    drop = lock-0.05<=t<lock+beat*4   # music stops on the 75 lock for one bar
    if not drop:
        if s in (0,8) or s==10: put(mus,t,kick(),0.9)
        if s in (4,12): put(mus,t,clap(),0.8)
        if s%2==0: put(mus,t,hat(),0.6 if s%4 else 0.35)
        f=bassline[s]
        if f: put(mus,t,bassnote(f,step*1.6),0.55)
        if s in (2,6,11,14): 
            for c in chord: put(mus,t+0.004*chord.index(c),mute(c*(1 if bar%2==0 else 0.89)),0.22)
    t+=step; k+=1
# gentle fade at the very end so the loop is clean
fe=int(0.25*SR); mus[-fe:]*=np.linspace(1,0,fe)
# 2-4 kHz cut not needed for synth; keep it simple low-passed a bit
mus=np.convolve(mus,np.ones(3)/3,'same')
# ---- object SFX (no caption sounds)
sfx=np.zeros(N)
def scrape(dur,g):
    n=int(dur*SR); x=rng.normal(0,1,n); x=np.convolve(x,np.ones(20)/20,'same'); am=0.6+0.4*np.sin(2*np.pi*13*np.arange(n)/SR)
    return x*am*np.minimum(1,np.arange(n)/(0.03*SR))*np.linspace(1,0.2,n)*g
def clank(f,d,g):
    n=int(d*SR); t=np.arange(n)/SR; x=sum(np.sin(2*np.pi*f*r*t)*a for r,a in ((1,1),(2.76,.5),(5.4,.25),(8.9,.12)))
    return x*env(n,0.001,d*0.3)*g
def thud(g):
    n=int(0.25*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*(70+40*np.exp(-t*25))*t)*env(n,0.002,0.08)*g
def click(g): n=int(0.02*SR); return rng.normal(0,1,n)*env(n,0.0005,0.004)*g
put(sfx,0.0,scrape(2.0,0.35))                                   # feet already sliding at frame 0
uu=lambda i,u:cut[i]+(cut[i+1]-cut[i])*u
for i in range(16): put(sfx,uu(1,0.08+i*0.035),click(0.18+0.01*(i%3)))   # 265 set-ups: ghost ladders tick in
put(sfx,uu(2,0.1),thud(0.3)); put(sfx,uu(2,0.5),thud(0.45))      # grip bars rise
put(sfx,uu(3,0.02),click(0.3)); put(sfx,uu(3,0.95),clank(1500,0.35,0.16))  # macro on the label, line goes plumb
for i in range(7): put(sfx,uu(4,0.05+i*0.05),click(0.25))        # ruler unfolds
for i in range(3): put(sfx,uu(4,0.4+i*0.11),click(0.25))
put(sfx,uu(4,0.75),clank(1400,0.25,0.18))                          # tap on the rung
put(sfx,lock,clank(260,0.9,0.6)); put(sfx,lock,thud(0.6))          # the metal CLACK lock
put(sfx,cut[6],scrape(0.6,0.2))                                    # step ladder slides in
np.save('mus.npy',mus); np.save('sfx.npy',sfx)
sf.write('music.wav',mus/np.abs(mus).max()*0.8,SR); sf.write('sfx.wav',sfx/np.abs(sfx).max()*0.8,SR)
print('lock',round(lock,3),'DUR',round(DUR,3))
