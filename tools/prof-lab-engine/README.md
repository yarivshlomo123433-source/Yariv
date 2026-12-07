# Prof's Secret Lab: coded Shorts engine

Built for Secret #6 (ladder angle, Dec 2026). Everything is free and runs headless in the cloud.

| step | tool | notes |
|---|---|---|
| voice | `episodes/*/vo.py` | Kokoro-onnx voice A: `bm_fable`, speed 1.18, en-gb. Model files go in `../kmodel/` (kokoro-v1.0.onnx, voices-v1.0.bin). Then ffmpeg: `asetrate=24000*1.12,aresample=44100,atempo=0.95,vibrato=f=6:d=0.12,aecho=0.8:0.6:18:0.12` |
| word timings | `episodes/*/align.py` | pocketsphinx alignment, times scaled by 1/(1.12*0.95) -> `timing.json` |
| scene | `episodes/*/scene.html` | Three.js r170 (`three.js` here, via importmap). `?w=2160&h=3840`. Exposes `renderAt(t)`, `DUR`, `probe()` (caption boxes in 1080x1920 space), `READY` |
| depth of field | inside scene.html | EffectComposer: RenderPass -> BokehPass (focus on wall/ladder) -> overlay pass (layer 1 = camera-pinned captions, always sharp) -> OutputPass |
| caption placement | `solve.js` | `node solve.js '[{"key":"c7","shot":7,"want":[x,y],"w":width}]'` (targets in 1080x1920) |
| stills | `shot.js` | `node shot.js 540 960 t1,t2,...` -> `stills/t{t}.png` + probe output |
| frames | `render.js` | serve the episode folder: `python3 -m http.server 8765`; run 3 workers: `node render.js 0 3 & node render.js 1 3 & node render.js 2 3`; writes `frames/f00000.jpg`, skips existing frames |
| music + SFX | `episodes/*/audio.py` | numpy funk (Karplus-Strong bass/guitar), music drops at the lock, object SFX per shot |
| mix | ffmpeg | vo + music*0.16 (EQ -4 dB @3 kHz) + sfx*0.55 -> loudnorm I=-14 -> volume -> alimiter 0.78; measure with ebur128, aim -14.0 LUFS |
| encode | ffmpeg | `-framerate 60 -i frames/f%05d.jpg -i mix.wav -vf noise=alls=3:allf=t,format=yuv420p -c:v libx264 -preset slow -crf 15 -c:a aac -b:a 320k` |

Rules the engine is built around: Shorts safe zone (text y 150-1380 of 1920, x < 950), frame 0 = giant words + motion, the last frame equals frame 0 (loop), no glow, no people or hands. Fonts are OFL (Big Shoulders Stencil, Allerta Stencil, Stardos Stencil). Install: `npm i` (three for the postprocessing addons), `pip install kokoro-onnx pocketsphinx soundfile numpy`, Playwright with Chromium.

## On Yariv's PC (NVIDIA RTX 4050, 6 GB): `gpu.mjs`

No Playwright or python server needed: it drives the installed Chrome over CDP, forces the NVIDIA GPU (`--force_high_performance_gpu`; without it Chrome picks the Intel iGPU) and serves files itself.

| command | what |
|---|---|
| `node gpu.mjs bench secret6-ladder` | GPU check + ms/frame at 4K |
| `node gpu.mjs still secret6-ladder 0,5,10` | PNG stills (540x960 default, `--w --h`) + `probe()` |
| `node gpu.mjs render secret6-ladder` | 4K frames, 2 workers (best: 3+ run out of VRAM and get 4x slower), resumes |
| `node gpu.mjs encode secret6-ladder [--fast]` | libx264 master settings; `--fast` = NVENC preview (~25 s) |
| `node gpu.mjs all secret6-ladder` | render + encode |

Measured Dec 7 2026, Secret #6 (29.1 s, 1747 frames @ 4K60): 2 workers ~100 ms/frame, ~3 min full render (1 worker ~5.4 min; CPU SwiftShader ~2 h).
