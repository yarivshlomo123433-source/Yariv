---
name: "motion-direction-brief"
description: "Use before building any coded animation, ad or explainer video (HTML/3D rendered to video): write a full direction brief so the result is not generic, and for the dark editorial explainer style."
---

# Motion direction brief (why coded animations look cheap, and the fix)

Learned from a clipcat.app reel ("If your Claude AI animation looks cheap", ~1K likes / 260 comments, Nov 2026). Reply to Yariv in Hebrew only, short, with tables.

## The core idea
A one-line prompt ("animate a jellyfish") forces about 1,000 silent guesses, and each guess falls back to the safest default: mood neutral, colour default, depth flat, speed steady, no sound. 1,000 safe choices = one boring video. The fix is not a longer prompt, it is DIRECTION: decide every category on purpose before writing code.

## Direction brief: fill all of this before building (never leave a row on default)
| Category | Decide |
|---|---|
| Story beat | the one thing the viewer must feel/understand in each scene |
| Mood | one word + reference (tense, luxurious, playful, eerie) |
| Palette | background, ONE accent, text colour (hex). Use the brand's real colours when there is a brand |
| Light | where light comes from, glow, rim light, shadows |
| Depth | layers: foreground / subject / background, parallax, 3D or fake-3D, depth of field |
| Camera | push-in, orbit, dolly, rack focus — never a locked camera for a whole scene |
| Speed & easing | per move: ease-out entrances, ease-in exits, slow-fast-slow inside the frame; never steady speed |
| Anticipation | "pull back, then jump": a small opposite move before every big move |
| Follow-through | "the body stops, the parts don't": tails, hair, cloth, particles keep moving and settle |
| Secondary motion | dust, particles, light flicker, breathing — always something alive |
| Slow motion moments | pick 1-2 hero moments at 0.4x to show detail |
| Typography | font, sizes, which word gets the accent colour, how words enter |
| Sound | music bed + a sound for every hit/text/transition, synced to the frame |
| Transitions | a custom transition tied to the brand or story (e.g. logo-shape wipe), not a plain cut/fade |
| Ending | loop or CTA; last frame designed on purpose |

## Dark editorial explainer style (as in the reel)
- Charcoal/black background with a soft radial light, subtle dot grid and thin concentric rings around the subject.
- Small monospace chapter label top-left: orange number + line + caps label ("01 —— MOVEMENT").
- Headline in a clean grotesk (Inter / DM Sans / Heebo for Hebrew), two lines: first line white, second line the accent colour ("Ease in. / Ease out.").
- One glowing hero subject in the middle (translucent, subsurface glow, rim light).
- Before/after inside the same frame: the flat grey "default" version vs the lit, accent-coloured "directed" version.
- Teaching diagrams drawn as UI: tick-mark timelines (steady spacing vs eased spacing), parameter cards with thin accent borders (MOOD neutral / COLOUR default / DEPTH flat), tiny mono labels ("0.4x SLOW MOTION", "↓ PULL BACK").
- Cards can sit tilted in 3D and slide across.

## How we build it (our free pipeline)
- One HTML page 1080x1920, a global render(t) that sets everything from t only; Three.js for 3D/glow subjects, SVG/DOM for text, cards and diagrams; Playwright screenshots per frame piped to ffmpeg (see motion-ad-maker, path B).
- Music/SFX synthesized in numpy; a trending sound can be added on Instagram at upload.
- Check stills at the busiest moments before the full render.

## Combining with Gemini/Flow footage (Yariv's preference)
Do not play AI clips and then graphics one after the other. Integrate them: graphics react to the footage (product pops out of the shot as a 3D card at the key moment, price lands when the result shows, captions and diagrams sit inside the scene, brand-shape transitions between shots).

## Growth tactic seen in the reel
"Comment a word" to get a resource sent by DM (an automated comment-to-DM funnel) drives hundreds of comments. Use it only with a real free resource; no fake comments.