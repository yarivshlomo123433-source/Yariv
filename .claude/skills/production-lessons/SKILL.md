---
name: production-lessons
description: Lessons from making Prof's Secret Lab Secret #6 (Dec 7 2026). Use for every new coded Short and every reel Yariv sends to learn from. Covers stills-before-render, depth of field, the share-line ending and downloading Instagram reels in the cloud.
---

# Production lessons (Secret #6, Dec 7 2026)

Approved by Yariv in chat. Reply to him in Hebrew. The engine lives in `tools/prof-lab-engine/` (README there).

| # | rule | why |
|---|---|---|
| 1 | The gatekeeper checks ~15 stills (frame 0, every shot, every caption card, the last frame) BEFORE the full 4K render. One full render per video. | Secret #6 took 4 full renders (v4-v7, ~1.5 h on cloud CPU) because each gatekeeper FAIL came after a render. |
| 2 | Every video has depth of field: Three.js EffectComposer, RenderPass -> BokehPass (focus on the wall/subject) -> overlay pass for camera-pinned captions on layer 1 (always sharp) -> OutputPass. Low aperture in wide shots, stronger in close-ups. | The gatekeeper's quality floor asks for shallow depth of field. It is already built into the engine's scene.html. |
| 3 | The ending is a spoken share line aimed at a person ("Send this to someone with a ladder."), a card in the scene that keeps moving, then a cross-fade back to the frame-0 composition so the last frame equals frame 0. No end screen and no Subscribe card. | Shorts have no end screens. Shares to non-followers and loops count more than likes. A frozen card (over 0.5 s) fails the pacing check. |
| 4 | Instagram reels download in the cloud: `yt-dlp -o reel.mp4 <url>`, frames with `ffmpeg -vf fps=1`, transcript with faster-whisper from a 16 kHz mono WAV. Watch and transcribe before any verdict, never from the caption alone. YouTube is still blocked from the cloud, so ask Yariv for the file. | It worked on Dec 7 2026, which corrects the older note that Instagram is blocked. |

Also from Secret #6: frame 0 hook words are pinned to the camera at about 1/3 of the frame height inside the safe zone, the subject is already moving at t = 0, and dial or chart numbers are hidden under the hook.

## Lessons from the dakbuilds Blender reel (Dec 7 2026, approved by Yariv)
Full report: `research/2026-12-reel-dakbuilds-blender-skills.md`.

| # | rule | why |
|---|---|---|
| 5 | **Blender QA gate**: after every bpy scene build and before any render, run our own check. Write it ourselves; never install their package. It finds: z-fighting (BVHTree overlap of coplanar faces within 1 mm), floating islands, inside-out or inconsistent normals, and unapplied scale. Add our own rules: no people or hands in frame, Shorts safe zone, no emissive/glow materials. Fix every error before rendering. | Method from EL4CTEO/blender-skills `blender-asset-qa` (MIT, reviewed via the API: no network, no install scripts). Flicker from overlapping faces shows up in the render. |
| 6 | **Proof device for the bank**: a printed receipt that feeds out of a printer line by line, with rolling numbers, one real verified source per line (e.g. CPSC ✓) and a VERIFIED stamp landing at the end. Max 2 s. For a future episode, never copied as-is. | The reel's "PROMPTS 1 / HOURS 0 / 0:00" receipt, made stronger and tied to our VERIFIED brand. |
| 7 | **Reel review**: frame every 1-1.5 s until the reel loops back to frame 0 (seek the <video> with JS in the built-in browser), then check the GitHub repo AND the npm package (scripts, publisher) AND the code it runs. State what is already covered before what is new. No audio in the built-in browser: say so, and use the cloud path in rule 4 when the words matter. | The gatekeeper failed the first report on all of these. |

## Lessons from the skillwars NOMAD reel (Dec 7 2026, approved by Yariv)
Full report: `research/2026-12-reel-skillwars-nomad.md`.

| # | rule | why |
|---|---|---|
| 7b | **Reel review, paid ads**: a reel that looks like a recommendation may be a paid ad (a #<Tool>Creator tag, the tool that made the animation shown at the end) with a "Comment WORD" DM funnel. Check for this and say it before any analysis | the NOMAD reel looked like a tip and was a Higgsfield MAGI-2 ad |
| 8 | **Limit beat, phrasing**: in the existing Limit beat (fix-in-15-episode), state the limit as the viewer's own question ("ANY CATCH?") and then answer it, instead of a flat statement. Note on an existing beat, not a new beat | the viewer asks it anyway; the answer holds them to the end |

## Lessons from the pedrambuilds Qwen 4 reel (Dec 7 2026, approved by Yariv)
Full report: `research/2026-12-reel-pedrambuilds-qwen4.md`.

| # | rule | why |
|---|---|---|
| 9 | **Local-model reels (Ollama + Claude Code)**: compare the model file size (qwen4 q4 = 37 GB) with the PC's RAM and GPU (RTX 4050, 6 GB VRAM). Never change ANTHROPIC_BASE_URL of the working Claude Code. Only the official model, never community uploads. The service stays on 127.0.0.1; port 11434 is never opened to the network. Check CVEs (Bleeding Llama CVE-2026-7482, the Windows updater CVE-2026-42248/42249). Get an independent score from Artificial Analysis | the reel said "runs on your computer, killed Claude Pro"; reality: 37 GB, AA score 25, known CVEs |
| 10 | **Voxel rebuild (bank)**: one InstancedMesh cube set breaks apart and rebuilds into the next object at every cut, with target points sampled from each object's surface (MeshSurfaceSampler). Ours: a click on each landing (sound on the object only), cubes come out of a real object in the scene, motion blur in flight, our world's light. Bank only; never two episodes in a row (like glyph silhouette) | the only new detail in the reel; carrier ideas are still invented fresh per video |

## Lessons from the elasthic.motion moss-ad reel (Dec 7 2026, approved by Yariv)
Full report: `research/2026-12-reel-elasthic-moss-ad.md`. Same creator and $35 FOLDER pack as blender-3d-pipeline (Dec 6); we still don't buy it.

| # | rule | why |
|---|---|---|
| 11 | **Geometry Nodes scatter in bpy**: Distribute Points on Faces (density from a vertex group) -> Instance on Points with 4-6 plant models, random rotation/scale, Realize only for the hero. On the RTX 4050 use EEVEE, or cap the instance count before Cycles. Blender stays for the hero shot only (blender-3d-pipeline: hero shots only, must win a still test) | dense "millions of plants" worlds were not in our Blender recipes |
| 12 | **End reveal + in-world switch (bank)**: fly through a macro world in Three.js; the ending is one continuous pull-back, no white flash (the hero shot is Blender only if it wins the still test), revealing the world sits inside the object, then the loop goes back to the macro. An in-world switch (a flat object in the scene) flips with a real click, and the world reacts on the same frame with a live number (e.g. humidity 42% -> 68%). No emissive or glow. Bank only; never two episodes in a row | the reel's strongest beats; carrier ideas are still invented fresh per video |
