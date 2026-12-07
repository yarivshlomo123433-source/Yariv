---
name: channel-strategy
description: Prof's Secret Lab positioning and growth rules (Dec 2026 research). Use when picking a topic, reviewing why a Short under-performed, or planning Blender/Unreal/code render work.
---

# Prof's Secret Lab: channel strategy (research of Dec 7 2026)
STATUS: APPROVED by Yariv on Dec 7 2026. Full report with sources: `research/2026-12-youtube-and-craft.md`.
Frame 0, loop, captions and variety rules live in `yariv-video-director` and CLAUDE.md section 5: follow those, this skill does not restate them.

## Positioning (approved Dec 7 2026)
"Almost-secret tips, verified, with the proof shown, in a coded world that never repeats."
- The life-hack niche has a trust problem (5-Minute Crafts: BBC Click and Ann Reardon debunked hacks). Our edge is TRUST: 2+ reputable sources per tip, and show WHY it works (mechanism on screen).
- One fixed brand signature only ("Secret #N" + a "VERIFIED" proof moment). Everything else changes every episode.

## Facts vs claims
- OFFICIAL: "viewed vs swiped away" is a Studio metric (YouTube has not said it is the ranking signal). Retention is shown; thresholds are not public.
- OFFICIAL: inauthentic content policy (2025, clarified Jul 2026): templated/repetitive/mass-produced content loses monetization channel-wide. AI itself is allowed.
- OFFICIAL: YPP Shorts path 1,000 subs + 10M qualified Shorts views in 90 days (older pages show other numbers; update due Feb 1 2027: re-check the page before planning).
- VENDOR CLAIMS ONLY: seed-batch sizes, "70% viewed" targets, upload-gap thresholds. Never cite as YouTube rules.
- OUR INTERNAL RULE (not YouTube's): 3 Shorts in a row sharing world + palette + captions + camera = FAIL.
- Our one data point: Secret #5, 14.4% viewed. It points at frame 0; confirm with more uploads.

## Craft rules (all tools)
- No linear motion: ease in/out, small anticipation, slight overshoot and settle.
- AgX view transform, chosen BEFORE lighting.
- Depth of field to steer the eye; shutter-based motion blur.
- Compare our shot next to a pro reference shot.

## Tools
- Code: Three.js + deterministic `renderAt(t)`. PC: `node tools/prof-lab-engine/gpu.mjs all <episode>` (2 workers, ~3 min @4K60). Remotion is free for individuals/companies up to 3 people (re-check licence; changes in v5). Motion Canvas = 2D only.
- Blender: `blender -b file.blend -P script.py -a -- --cycles-device OPTIX`. EEVEE for speed. Geometry Nodes for "mechanism" reveals. 6 GB VRAM limit.
- Unreal 5: Cine Camera Actor (tracking focus); MRQ / Movie Render Graph via Python as a project startup script. Lumen by default; Path Tracer is slow on 6 GB.
- Touching the PC (checking or installing Blender/Unreal) needs Yariv's explicit OK each time.

## Yariv's PC (checked Dec 7 2026, with his OK)
- Blender 5.2.3: `C:\Program Files\Blender Foundation\Blender 5.2\blender.exe`
- Unreal Engine 5.8: `C:\Users\yariv\Epic Games\UE_5.8` (editor: `Engine\Binaries\Win64\UnrealEditor.exe`)
- GPU: RTX 4050 Laptop, 6 GB. Running a render job on the PC still needs his OK for that job.
