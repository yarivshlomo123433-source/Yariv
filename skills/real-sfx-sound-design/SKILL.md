---
name: "real-sfx-sound-design"
description: "Use when adding sound effects or checking the audio of any video Yariv makes (Fix in 15, ads, promos): real recorded SFX from free CC0 libraries, frame-accurate placement, and a listening check."
---

# Real SFX sound design (vedd.ai reel, Nov 2026)

Lesson: Claude's motion graphics are strong now; the weak part is sound made from synthesized beeps. Fix it with real recordings placed on the exact frame, then let the agent listen to the mix. Their 'comment SFX' is a DM funnel; we don't need it. Reply to Yariv in Hebrew only, short, tables. Free only.

## Tools named in the reel (checked Nov 2026)
| tool | what | status for us |
|---|---|---|
| Openverse (openverse.org) | search engine for openly licensed audio from Freesound, Jamendo and Wikimedia Commons; anonymous API with licence, category and length filters | the cloud shell can't reach its API. Use Yariv's PC via the device bridge, or he downloads the chosen files. Prefer CC0 (no attribution, commercial OK) |
| earshot (github.com/Leonxlnx/earshot, MIT) | lets a coding agent hear audio: describe, match, find and critique sounds, CPU-only, CLI and MCP; can also forge new sounds in code and refine them by listening | INSTALLED in the cloud (Dec 1 2026): venv /home/claude/tools/earshot-venv, repo /home/claude/tools/gh/earshot, extras [measure]. Works: `earshot make "<sound in words>" -o x.wav` (no model, no network; unknown words like 'snake' are skipped, so check the 'not understood' line) and `earshot measure file` (peaks, clipping, bands). Not installed yet: the [listen] extra (torch + CLAP models) for describe/critique |
| Real SFX skill | finds every moment that needs a sound and puts a real recording on the exact frame | repo unverified: rebuild the method ourselves |

## Method
1. Cue sheet from the render timeline: every on-screen OBJECT event with its frame (ice lands, glass taps the table, dryer switches on, cloth swipe, cap click, whoosh on fast camera moves).
2. One real recording per cue, trimmed to the transient, placed so the attack lands exactly on the contact frame (or 1 frame early).
3. Layer quietly under the VO; duck with sidechain; loudness -14 LUFS.
4. Listen check: waveform and onset detection (librosa/ffmpeg silencedetect) to confirm each hit is on its frame and nothing clips; with earshot installed, ask it to describe and critique the mix.
5. Peak gate (learned Dec 1 2026): earshot measure found Myth #1 at true peak +0.1 dBTP with 16 clipped samples, confirmed by ffmpeg ebur128. Every final mix must end with loudnorm I=-14:TP=-1.5 (or a limiter at -1.5 dBTP), then verify with `ffmpeg -af ebur128=peak=true` that the true peak is at most -1.0. Use ffmpeg's integrated LUFS as the reference: earshot's LUFS read about 3 dB louder on the same file.
5. Keep a local library folder (sfx/) of the CC0 files we've used, with source and licence noted.

## Rules that still hold
- Films (ZORYNTH): no sounds on captions, ever.
- Sounds belong to OBJECTS and camera moves, not to text.
- One impact per video; no booms on every beat.