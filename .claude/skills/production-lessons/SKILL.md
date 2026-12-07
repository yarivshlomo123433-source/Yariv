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
