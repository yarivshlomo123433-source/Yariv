import json, re, numpy as np, soundfile as sf
from pocketsphinx import Decoder
import subprocess
S = 1/(1.12*0.95)
meta = json.load(open("vo_lines_raw.json"))
a, sr = sf.read("vo_raw.wav")
num = {"75":"seventy five"}
words_all = []
for m in meta:
    seg = a[int(m["start"]*sr):int((m["start"]+m["dur"])*sr)]
    sf.write("/tmp/seg.wav", seg, sr)
    pcm = subprocess.run(["ffmpeg","-loglevel","error","-i","/tmp/seg.wav","-ar","16000","-ac","1","-f","s16le","-"],capture_output=True).stdout
    text = re.sub(r"[^a-z' ]"," ", m["text"].lower().replace("-"," ")).split()
    text = [w.replace("'s","s") for w in text if w]
    d = Decoder(samprate=16000, bestpath=False)
    try:
        d.set_align_text(" ".join(text))
        d.start_utt(); d.process_raw(pcm, full_utt=True); d.end_utt()
        d.set_alignment(); d.start_utt(); d.process_raw(pcm, full_utt=True); d.end_utt()
        al = [(w.name, w.start, w.duration) for w in d.get_alignment() if w.name not in ("<sil>","<s>","</s>")]
    except Exception as e:
        print("fallback", m["i"], e); al=[]
    if len(al)!=len(text):
        # even spread fallback
        n=len(text); al=[(w, int(j*m["dur"]*100/n), int(m["dur"]*100/n)) for j,w in enumerate(text)]
        print("even", m["i"])
    for (name,st,du),w in zip(al,text):
        words_all.append({"line":m["i"],"w":w,"t":round((m["start"]+st/100)*S,3),"d":round(du/100*S,3)})
lines=[{"i":m["i"],"text":m["text"],"start":round(m["start"]*S,3),"end":round((m["start"]+m["dur"])*S,3)} for m in meta]
json.dump({"lines":lines,"words":words_all}, open("timing.json","w"), indent=1)
for l in lines: print(l["i"], l["start"], l["end"], l["text"])
print(len(words_all))
