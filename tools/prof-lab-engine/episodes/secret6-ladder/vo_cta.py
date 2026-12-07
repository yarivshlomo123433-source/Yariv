import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("../../kmodel/kokoro-v1.0.onnx", "../../kmodel/voices-v1.0.bin")
lines = [
 "Sixty-seven degrees? Too flat.",
 "Researchers measured two hundred sixty-five ladders set up by pros. Average: sixty-seven.",
 "The standard is seventy-five. At sixty-seven, the feet need about sixty percent more grip.",
 "The fix is printed on most extension ladders. Almost nobody uses it.",
 "Toes to the feet, arms straight out. Your palms should touch a rung.",
 "Seventy-five. Locked.",
 "Not for step ladders. Only the ones that lean.",
 "Send this to someone with a ladder. Prof's Secret Lab.",
]
sr=24000; out=[]; meta=[]; t=0.0
for i,l in enumerate(lines):
    a, sr = k.create(l, voice="bm_fable", speed=1.18, lang="en-gb")
    nz = np.where(np.abs(a)>0.01)[0]; a = a[max(0,nz[0]-240):nz[-1]+480]
    meta.append({"i":i,"text":l,"start":t,"dur":len(a)/sr}); out.append(a); t += len(a)/sr
    gap = 0.35 if i<len(lines)-1 else 0.1
    out.append(np.zeros(int(gap*sr))); t += gap
sf.write("vo_raw.wav", np.concatenate(out), sr)
json.dump(meta, open("vo_lines_raw.json","w"), indent=1)
print(round(t,2))
