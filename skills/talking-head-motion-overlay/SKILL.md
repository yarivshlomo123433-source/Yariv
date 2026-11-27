---
name: "talking-head-motion-overlay"
description: "Use when Yariv wants a talking-head or explainer reel (his footage, an AI presenter or Aziza) upgraded with motion-graphic cards, split-screen diagrams and bold Hebrew captions."
---

# Talking head + motion-graphic overlays (explainer reel style)

Learned from a Hebrew tech-explainer reel (kfiryahav, Nov 2026). Learn the technique, never copy the creator's content, set or look. Reply to Yariv in Hebrew only, short, tables.

## What the style is
| element | how it looks |
|---|---|
| Set | presenter at a desk with a mic, dark slatted wall, coloured LED light (purple/teal), one neon sign of the topic in the background, a plant for depth |
| Captions | 2-3 words at a time, bold white Hebrew, centred on the chest, soft shadow, synced to speech |
| Pop-in cards | a dark glassy rounded card with an icon + brand name slides up from the bottom when the thing is mentioned (e.g. a lock icon + service name), blurred at the edges while entering |
| Split layout | when explaining a concept the video shrinks into a rounded card in the bottom half and the top half becomes an animated diagram on a dark textured background |
| Diagram | a central node (accent colour) with thin lines branching to small labelled pills that light up one by one with glowing dots travelling along the lines |
| CTA | "comment WORD and I'll send it in DM" (an automated comment-to-DM funnel); the post gets many one-word comments, which pushes reach |

## How we make it (free pipeline)
1. Footage: Yariv films himself on the phone, or a Gemini/Flow AI presenter, or Aziza. Script first (hook in line 1, one idea, CTA at the end).
2. Timing: get word timings from the voice (whisper when available, otherwise script + silence detection) and confirm by stills.
3. Graphics: build cards, diagram and captions as one HTML page with render(t), transparent background, rendered frame by frame with Playwright; composite over the footage in Python/ffmpeg.
4. Layout switch: animate the footage scale/position into a rounded card (bottom ~55%) with an ease-in-out over ~0.4s; diagram fades/slides into the top half; reverse when the explanation ends.
5. Every card enters with motion + a sound (pop/whoosh); captions follow animated-captions-hebrew (RTL, first spoken word is rightmost).
6. Grade: slight contrast, keep skin natural; keep captions in the 55-75% height safe zone and away from the right edge buttons.
7. Check stills at the busiest moments, then render 1080x1920.

## Use for Yariv
- Explainers about his AI workflow, NOVA Studio products, behind-the-scenes of Aziza/ZORYNTH, client ads that need a presenter.
- Pair with motion-direction-brief (direction table) and shorts-hook-retention-edit (hook, pacing, sound).