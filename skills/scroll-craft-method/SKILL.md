---
name: "scroll-craft-method"
description: "Use when building or redesigning a premium scroll-driven website or Shopify store page for Yariv: apply the Scrollcraft method (brief, feeling curve, device variety, layered hero, scroll verification)."
---

# Scrollcraft method (from the peleg__dror reel, Nov 2026; source: github.com/nateherkai/scroll-craft, MIT, free)

Reply to Yariv in Hebrew only, short, tables. The reel's "comment אתר for the skill" is a DM funnel; the skill itself is free on GitHub. Full engine (scrollcraft.js/.css), references and scripts can be cloned from GitHub into the workspace when building (git works from the sandbox). Its kie.ai asset generation costs money: never use it; use Yariv's own Flow/Gemini clips and store photos instead.

## Core idea
Scroll is a timeline: the wheel scrubs, the page is a film with real text on top, and each section behaves differently so the visitor keeps scrolling to see what the next one does.

## Order of work (never skip)
1. Brief: vibe in 3-5 words + references from any medium, the journey section by section in his words, energy curve, the ONE moment to remember (the peak), one thing no site does (seed of the signature move), how far from premium-minimal, one continuous world or distinct scenes, what assets he has. If he delegates ("you decide"), write it yourself and say so.
2. Journey of 4-7 beats (Recognition, Tension, Turn, Substance, Range, Commitment). A section that serves no beat is cut.
3. Feeling curve: one line per act (emotion + what causes it) BEFORE choosing devices. One peak with the largest scroll span; the act before it is quieter.
4. Score: each beat gets a device (scrub video, pin + kinetic copy, reveal wipe, pan/horizontal, parallax layers, pointer response...). At least 4 device families, never the same twice in a row, max 2 video scrubs.
5. One bespoke signature move coded for this site only.
6. Build real HTML/sections with tokens (canvas, surface, ink, ink-soft, accent, accent-ink + 2 fonts).
7. Verify by scrolling: screenshots at several positions per act on desktop, 390px phone and reduced motion; check dead scroll, text contrast on the real frame, intermediate states; then a real phone.

## Hero standard
Dimensional layering: separate background, subject, foreground and atmosphere planes moving at slightly different rates, product parked between mid and foreground, headline readable between planes. A single background with fading text is not premium.

## Hard rules (ship-blockers)
| never | instead |
|---|---|
| soft clay / low-poly diorama as the default world | photographic world (his Flow clips, real product photos) |
| scroll cue, arrow, animated mouse | nothing |
| 01/06 section counters | delete them |
| an eyebrow above every heading | at most one per three sections |
| em dash in visible copy | period, comma, colon |
| centred copy in every act | vary: lead, trail, centre, split |
| same device twice in a row / five identical sections | vary the device per beat |
| three competing peaks or none | one peak |
| ending that fades into the footer | a close that resolves and holds |
| invented statistics | only real numbers |
| full-frame dark overlay for contrast | scrim only under the text |
| text baked into images | real markup |
| gradient text, neon glow | weight and size |
| animating width/height/top/left | transform, opacity, clip-path |
| audio on scrub clips | strip it |
| encode scrub video like normal playback | dense keyframes (every few frames) so seeking is smooth |

## Lessons from the Toyvella build (Nov 2026)
- Scroll snapping/pinning that fights the user made the store feel stuck: never snap back.
- The code-built cream 3D world is exactly the "clay diorama" this method bans; the photographic hero (his Flow clip of the dog and cat) is the right base.
- Video files cannot be uploaded from the sandbox to Shopify; they need his computer online (device bridge) or one upload in Shopify admin Files.