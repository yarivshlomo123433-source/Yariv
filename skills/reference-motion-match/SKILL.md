---
name: "reference-motion-match"
description: "Use when Yariv sends a reel, gif or site whose animation STYLE he wants in his own video/ad/site: rebuild the motion in our code and verify it frame by frame against the reference until timing and easing match."
---

# Reference motion match (capture, compare, correct loop)

Learned from the thedigitalkinggg reel (Nov 2026) about Reanimate, an open-source MIT Claude Code skill (github.com/NiazMorshed2007/reanimate). The reel's "comment REMOTION for the repo" is a DM funnel; the repo is public, we don't need it. Reply to Yariv in Hebrew only, short, tables.

## The idea
Don't eyeball a reference and say "looks about right". Measure it: capture the reference frames, write a motion spec, build, render our version with the SAME size/fps/crop, compare frame by frame, fix the smallest thing the evidence points at, repeat (2-5 rounds). Deliver with proof: side-by-side sheets and numbers.

## Fidelity (decide and say it first)
| level | when | must match |
|---|---|---|
| motion-faithful (default for Yariv) | "make it move/feel like this" | order, stagger, timing of every step (about 80 ms), easing family (ease-out / spring / overshoot), direction and distance relative to size, layout proportions. Copy, colours, fonts and images are HIS brand, never the reference's |
| pixel-faithful | only for Yariv's OWN assets (his old video, his store) | also fonts, colours, spacing |
Never clone another creator's content, characters, logos or exact look: we match the MOTION technique and apply it to his product.

## Steps in our pipeline
1. Get the reference: Instagram/TikTok via the cloud browser (screenshots every 0.5-1 s, muted) or a file he uploads (ffmpeg frames at 10-30 fps, crop out app UI, cursor and captions bar).
2. Contact sheet with timestamps (ffmpeg fps + drawtext + tile); read EVERY sheet; the easing lives in the middle frames, not first/last.
3. Motion spec table: element | property | start | duration | from -> to | easing | stagger | notes. No "?" left.
4. Build in our HTML render(t) / Three.js page, same 1080x1920 and fps.
5. Render the same time range, make side-by-side sheets (ref | ours | diff) and compare per row; fix one thing per round.
6. Report: what matches, what differs and why (font not available, AI footage we can't recreate in code).

## Tools
- Our own: ffmpeg + PIL sheets + Playwright render (no install needed).
- Reanimate itself: cloud workspace ONLY, never on Yariv's computer (his rule: GitHub tools stay in Claude's cloud). Security check Dec 1 2026: MIT, last commit Oct 31 2026, scripts only spawn ffmpeg, deps are playwright, ffmpeg-static, pixelmatch, pngjs; no postinstall, no network calls besides the setup download. Cloned to /home/claude/tools/gh/reanimate; Bun installed in the cloud. Running its setup.sh was blocked by a permission check in the session: ask Yariv for an explicit OK before running it, otherwise use our own ffmpeg + PIL loop above (same method).
- Seen again in the finn.marketer reel (Dec 2026, 'comment REANIMATE' DM funnel): same public repo, nothing new.

## Honest limits
It verifies motion, not realism: a photoreal AI clip can't be matched by coded 3D. Instagram compression and app overlays add noise; crop them and compare timing columns, not raw pixels.