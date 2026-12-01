---
name: "motion-craft-laws"
description: "Use before building or reviewing ANY coded motion video for Yariv (Fix in 15 tips, ads, promos, trailers, kinetic type): apply the motionmaxxing craft laws, never-ship list and render gates, then review the render honestly."
---

# Motion craft laws (from motionmaxxing, Apache-2.0)

Learned from the theo_the_editor reel "5 Claude skills for video editors" (Nov 2026). The most useful one for us is motionmaxxing by Tejas Makwana (github.com/Tejashmakwana/motionmaxxing): an open-source skill that builds motion films in plain HTML rendered with Chrome + ffmpeg (exactly our pipeline), with timing measured from 53 professional films and scripted quality gates. Clone it each session: `git clone --depth 1 https://github.com/Tejashmakwana/motionmaxxing /home/claude/tools/motionmaxxing` (GitHub is reachable). Its ElevenLabs voice/music scripts need a paid key: we use free Kokoro + numpy instead. Reply to Yariv in Hebrew only, short, tables.

Other items in that reel: HyperFrames (HTML to video, already in our toolkit), Skill Creator (we have it), Animation Principles by dylantarre (Disney's 12 principles, MIT; our html-motion-principles skill covers them), UI UX Pro Max (web design systems, for sites not videos).

## Before building: answer these in the storyboard
1. Every beat buys ONE belief: write "Buys: the viewer ___" or cut the beat. At most 25% of beats are "the point".
2. Show it, then say it: a claim is followed by the thing actually happening (the ink actually lifting), not a caption describing it.
3. Shots hand off: the last frame of beat N is the first of beat N+1 (the marker that finishes tracing becomes the object that flies out; the cloth wipe becomes the transition).
4. The hero moment gets the hardest work (3D, dense comp) and must be screenshot-worthy.

## Craft laws (measured)
| law | numbers |
|---|---|
| Cut on motion, never on rest | cuts every 0.3-2.3 s; scenes start already moving |
| Land decelerates, leave accelerates | most travel in the first 4-8 frames, then a long tail, no bounce; median move about 10 frames (0.33 s); one visible spring per film max |
| Almost nothing fades | things arrive by moving, cutting, unmasking or focusing |
| Arrive from oversize | logos/cursors/hero words crash in from about 2-3.5x and decelerate; nothing grows from zero; spend big scale ONCE, the ending gets smaller |
| No dead frame | a held frame keeps one living thing; a designed 0.6-1.5 s breath before the payoff is good |
| One system | one blur grammar, one accent colour with one meaning, one type family |
| Words at speech rhythm | words 2-4 frames apart in a fast hook, 4-6 headline, 8-12 voice-led; on-screen word lands 0-2 frames BEFORE it is heard; VO about 2.5-3 words/s |
| Act the meaning on the word | "scrub" shakes, "gone" wipes away, "breaks" splits; for the 1-2 words that matter only |

## Never ship (delete it)
- Page chrome: corner labels, tracked-caps labels, counters/step labels like "STEP 1 · TRACE", progress bars, timecodes.
- Deck layouts: kicker above headline, held left headline block.
- Generic UI cards with a dot and "label · $value".
- Slogan copy: "Not just X", one-word triplets, "Unlock", "Meet X".
- Invented stats; giant cropped word or colour-flood wipe as a default.
- A footer ending (logo + tagline + button) held more than 1.4 s; end hold 0.6-1.4 s.
- A render nobody looked at.

## Gates on the render (run the scripts, quote numbers)
`python3 tools/motionmaxxing/scripts/look.py film.mp4 --out look --expect <s>` (G0 render ok, G2 no empty frames, G3 end card <= 1.4 s) and `node tools/motionmaxxing/scripts/lint.mjs index.html` (G5 no page chrome). G1 (proof readable, UI text >= 4% of height) and G4 (one hero per frame) by eye on the sheet. Describe every sheet frame in one sentence before judging. A fail is fixed, never argued.

## Applied to Fix in 15 (our tips format)
Hook = the stain itself in frame 1 + a fast word line; proof = the trick actually working on screen; payoff = before/after; end = short (<= 1.4 s), no footer card. Energy comes from cutting on motion and word rhythm, NOT from booms or a punch on every beat.