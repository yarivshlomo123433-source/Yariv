---
name: "yariv-video-director"
description: "Use before building ANY coded video for Yariv (Fix in 15, ads, promos, ZORYNTH extras): the one director file with every rule learned from fixing his past videos, plus the order to run them."
---

# Yariv's video director (one file, every lesson)

Idea from the t1mline reel (Dec 1 2026): 'there is no prompt, there is a director': one skill file that holds every rule learned from fixing your own videos. The creator's file is only sent by DM ('comment director'), so we build our own from Yariv's real feedback. Reply in Hebrew only, short tables. Add a row to the lessons log after EVERY video Yariv comments on.

## Order of work
1. Read the request word by word, then the lessons log below.
2. Variety table vs the last 3 videos on that channel (style, captions, proof format, colours, music, camera). Send it and WAIT for approval.
3. Script + VO first (Kokoro af_heart ~1.05, natural, balanced pace, 0.2-0.4 s breaths). Get word timings; every cut and caption hangs on them.
4. Build in code, render on Yariv's RTX 4050 through the built-in browser (Three.js + WebCodecs). No Blender.
5. Stills of EVERY shot (not 3 of them) before the full render; fix framing with live overrides.
6. Full render, mux, gates (contact sheet 2 fps, ebur128 -14 LUFS / TP -1.5), then send with the upload pack.

## Rules by department
| department | rule |
|---|---|
| camera | never place the camera inside or at the same spot as the hero object; hero fills 30-60% of frame; background tells where we are (stand, lamp, window), never a black void |
| light | AgX tone mapping, warm key + cool rim; small practical lights at low intensity (0.05-0.1), emissive near 0 on white objects or they burn to white |
| objects | an object must read as itself in one glance: show a candle along its length with the wick visible, not end-on (end-on = paper towel roll) |
| props in frame | two props in one shot must both be visible: smaller one forward, bigger one to the side, nothing cropped by the frame edge |
| motion | ease in/out, overshoot on arrivals, sub-frame motion blur (4-5 samples), nothing moves at constant speed |
| story | hook problem visible in frame 0 without sound; one idea per beat; a 'why it works' proof beat; one payoff; limit; CTA that loops |
| captions | 2-3 words, one red hero word; Yariv wants beautiful 3D captions (extruded, lit, partly behind objects) as the default upgrade; no sound on captions ever |
| sound | real SFX for object actions only, lo-fi bed, one music stop on the payoff, -14 LUFS |
| pace | not slow, not rushed: VO ~1.05, text stays 1.2 s after landing |
| variety | never copy the last video's style; pick from the whole skill library by what the video shows |
| ending | every video ends with a branded outro (1.5-2 s): the channel name as a designed 3D/animated logo in that video's style, the @handle, a subscribe cue, and a sound sting matching the music. Never end on the last caption alone or a tiny text line |

## Lessons log (add a row per video)
| date | video | Yariv said | rule added |
|---|---|---|---|
| Nov 2026 | Blender drawer | slow and boring | no Blender; code + his GPU |
| Nov 2026 | code drawer v1 | robotic narrator, too fast | natural voice, balanced pace |
| Nov 2026 | 3D video with paper strips | 'we said variety' | variety table before every build |
| Dec 1 2026 | fable_test 3 s | 'came out really nice' | realistic recipe: PBR textures, HDRI, GTAO, bokeh, grain |
| Dec 1 2026 | drawer real episode | 'really nice', wanted 3D captions | 3D captions by default next time; check every shot still (candle burned white, candle end-on, can cropped) |
| Dec 1 2026 | zipper experiment (3D chrome captions, dives, time freeze) | ending was just 'SAVE THIS ONE', no channel name, no nice outro | branded outro rule (see 'ending') |