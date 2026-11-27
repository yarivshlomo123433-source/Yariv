---
name: "animated-captions-hebrew"
description: "Use when Yariv wants animated captions, kinetic text or word-by-word subtitles (Hebrew or English) on a short video, ad or reel."
---

# Animated captions (smooth minimal style), Hebrew-first

Learned from Matt Loui "Smooth Style Captions" (759K views, he reports 130% retention on a short with this style), Learn By Leo and Joris Hermans. Reply to Yariv in Hebrew only, short, tables.

## When to use captions at all
- Use them to make the viewer understand and notice specific words, not to fill empty space. Captions as filler become annoying and steal the spot of a better visual.
- If there is truly nothing else on screen, captions are still better than nothing.
- Max 3 words on screen at once. For the first 5-10 s, replace plain captions with a bigger kinetic version of the first sentence.

## Font
Simple beats fancy: if it is hard to read, people stop reading.
- English: Inter Bold, Montserrat, Poppins, Helvetica-like.
- Hebrew equivalents: Heebo 800/900, Rubik 700-800, Assistant 800 (all free from Google Fonts / @fontsource).
- English only: uppercase. Hebrew has no case, so use weight and size for hierarchy.
- Letter spacing about -1 (tight).

## The base word animation (exact recipe)
| property | value |
|---|---|
| entrance | opacity 0 -> 1 and slide up from ~100 px below to its spot |
| duration | ~12 frames at 30fps (0.4 s); if it feels fast, extend by ~3 frames |
| easing | quad ease-out: fast start, slows into place (never linear) |
| blur | 0.5 s blur-in on entry and blur-out on exit |
| shadow | soft: blur up, distance 10, angle -70 deg, opacity 25% |
| timing | each word appears exactly when it is spoken, stays until the phrase ends |

## Layering (what makes it look pro)
- One layer per word, staggered to the voice. 3-4 words per line, then clear and start the next line.
- Emphasize the key word: different color (warm orange/yellow, or the brand accent like our deep red), bigger scale, optional glow, optionally a second font.
- Bigger words = louder words. Vary size for rhythm.

## Implementation in our pipeline (HTML render path)
- Get word timings: Yariv's script + voice file. Use whisper word timestamps if available; otherwise time by hand from the waveform and confirm with stills.
- Hebrew: dir="rtl" on the container, words flow right to left; when staggering, the FIRST spoken word is the RIGHTMOST. Keep punctuation at the left end.
- Each word is a span positioned absolutely; render(t) sets opacity, translateY, filter: blur() from t only. Easing: easeOutQuad = 1-(1-x)^2.
- Safe zone for 9:16: keep captions between ~55% and ~75% of frame height and away from the right 15% (TikTok/Reels buttons) and the bottom 15% (description).
- Check stills at the busiest moments: overflow, RTL order, mixed Hebrew-English words, numbers.

## Honest limits
This style is time-consuming by hand; automating it with word timings is the point of doing it in code. Bad word timing ruins it, so always verify timing against the audio.