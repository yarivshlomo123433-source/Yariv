---
name: "timed-world-reel-method"
description: "Use when Yariv wants a realistic/energetic 3D reel or ad built by Claude itself (no Flow/credits), or sends a 'sketch-to-animation' style reel to learn from."
---

# Timed-world reel method (learned from themilesholden reels, Nov 2026)
Reply to Yariv in Hebrew only, short, tables. Learn the METHOD from his reference videos and apply it to HIS product; never copy the video's idea, world or look. Before building, load and apply: yariv-creative-checklist, motion-direction-brief, shorts-hook-retention-edit, animated-captions-hebrew, html-motion-principles, motion-ad-maker. Name in the delivery which skill changed what.

## What the reference reels do (the lesson)
| element | how |
|---|---|
| timed spec (prompt.md) | second-by-second lines (0.00-1.40, 1.40-4.20...), one beat/location every 1.5-2s, exact end punch (clock flips, bell, pin lands) |
| one continuous take | no cuts; camera flies through glass/screens/water between worlds; ends back where it started = loop |
| WORLD section | real scale (1 unit = 1 m or 10 cm), real references (maps, real places), a materials list with imperfections (faded plaster, algae at waterline, iron grates, clay tiles) and time-of-day light |
| UI layer | phone status bar, nav card, AR chevrons on the floor: makes the 3D feel real |
| energy | crowd/particles in frame, camera never stops, punch on every beat |
| funnel | 'comment Prompt / link in bio' = lead funnel; we don't need their tutorial |

## Build recipe (our pipeline)
1. Write prompt.md first: WORLD (scale, materials, light, products described in words true to the store) + timed shot list + UI layer + VO lines. Save it next to the project.
2. Three.js page 1080x1920, render(t) deterministic; Playwright + swiftshader -> ffmpeg (see motion-ad-maker path B).
3. Realism checklist: procedural canvas textures (wood planks with grain + gaps, mottled plaster, jute weave, brushed-steel roughness map); RoomEnvironment at low intensity (~0.35); one strong warm sun with shadows through a window frame (window shadow on floor); fake volumetric beams (additive gradient planes) + dust points; exposure ~0.78; plants/rug/props for scale; never plain glossy toy materials.
4. Energy: 128 BPM grid, smooth continuous camera, whip moves with speed lines, product actions on beats (ball bounces, kibble rain through frame). Big accents only on 2-3 counted beats; no punch/shake on every beat (Yariv hated the 'booms').
5. Overlay: status bar (time flips at the end), bottom product card with price per section, VO-synced captions (max 3-4 words, blur-up per word), brand + URL end card, flash on the big drop.
6. Sound: numpy track with a soft kick (no tanh distortion), clap/hats/bass/lead, whoosh on whips, soft pop per card, riser before the reveal, ONE impact max, ding on the end punch; Kokoro VO, sidechain ducking, loudnorm -14.
7. Review: contact sheet at 2 fps before sending; check washed-out light, empty frames, text overlap, out-of-frame products.

## Two paths (decide first, tell Yariv which)
| path | look | who does what |
|---|---|---|
| A. Realistic (reels 1-3: battle, Venice, Paris Find My) | real-looking footage + UI layer on top | Claude writes the timed prompt (WORLD + timeline + RULES) -> Yariv generates once in Flow/Seedance and sends the clip -> Claude reviews frame by frame and adds UI, captions, VO, music, end card. The realistic footage in those reels comes from an AI video model, NOT from code; 'Get Tutorial / link in bio' hides exactly that step |
| B. Graphic (reel 4: sanji.chien 'motion design with Claude') | flat bold color backgrounds, huge clean sans type, sticker badges, a mouse cursor that highlights/selects words, UI-like screens; mixed with a talking-head | Claude builds it alone in code (HTML -> video), no credits. Best for explainers like '3 reasons for the fountain' |

## RULES block (put at the end of every timed prompt, learned from the Paris reel)
- No slow motion, no fades: things leave the frame by moving.
- Motion blur only on fast moves; camera on smooth eased paths.
- Events land on counted beats ('on beat 16 a dark glass layer settles', 'on beat 24 the arrow becomes a circle'): a few big moments on beats, NOT a punch on every beat.
- Exact brand colors and fonts (hex + font name), official icons only.
- One clean ending punch (clock flips, pin lands, bell, icon closes) that loops to the start.

## Mistakes Yariv rejected (Nov 27, 2026)
- 'Booms' in every video: heavy tanh kick + impacts + loudnorm -13 + FOV punch and camera shake on every beat felt like constant bangs and jumps. Fix: soft kick, smooth camera, keep ONE impact for the ending only, loudness about -14.
- Glossy smooth toy-like products in an empty world = not realistic. Realism needs materials, light, props and imperfections, or AI footage (path A).
- Describing the reel instead of acting: after a lesson, save/update the skill immediately and say which skill changed what in the result.
- He sends reels to LEARN the method for HIS products, never to copy their idea or look.

## Funnels seen (ignore, don't buy)
'Comment Prompt / Skill / MOTION', 'link in bio', '$1,000 in a day': lead funnels and hype; the method is fully covered here.

## Honest limits
Code 3D = stylized-realistic, not photoreal; no real animals or faces. For photoreal footage use AI video (Flow/Seedance) and composite our UI/captions/3D on top. Never spend credits without Yariv's OK.