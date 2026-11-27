---
name: "ai-film-review-and-finish"
description: "Use when Yariv sends a finished AI film/short (Gemini, Seedance, ZORYNTH, Aziza) to review: diagnose second by second what broke, then add an intro title card and an end screen with part-2 tease and like/subscribe CTA."
---

# Review + finish an AI short film

First used on ZORYNTH "The Ember Egg" (Nov 2026, 2x15s Seedance joined, 30s). Reply in Hebrew only, short tables. Tell the truth about what is weak, and also say what works.

## 1. Diagnose (always before touching anything)
- Copy the upload, ffprobe (resolution, fps, length).
- Contact sheet at 2 fps (`fps=2,scale=270:-1,tile=10x6`), plus a close sheet at 4 fps around every seam between parts.
- Loudness with ebur128 (target about -14 LUFS for Shorts).
- Give a table: second | what is wrong | why it happens in the AI tool | fix for next time.

## 2. Problems found in The Ember Egg (check for these every time)
| problem | lesson for the next prompt/edit |
|---|---|
| 3-4.5s: the camera follows the girl's back into darkness, no face, a dead dark shot | write "camera stays in front of her face"; cut dead dark shots in the edit |
| 7-9.5s: the fight is dark and blurry, you cannot see who hits whom | one clear hit: wind-up, contact, reaction, medium shot, lit by a torch/candle; no crowd fight |
| 15.0-15.7s: a black dip between part 1 and part 2, with a caption still fading on black | end state of part 1 = first frame of part 2; in the edit cut the black, never leave a caption on black |
| location jumps at the seam (window seat, then floor by the door) | restate the location and the character's exact position in part 2's first line |
| the creature changes size (small, giant, small) | decide the size once and state it in both parts; transformations are staged on camera |
| one-word captions jumping in size, placed over faces and the glowing egg, skipping words | 2-3 words per line, fixed size, the lower third safe zone, a soft shadow so it reads on bright light; use animated-captions-hebrew rules (English for ZORYNTH) |
| 27-30s: the army reveal holds 3s with nothing happening | keep the cliffhanger 1.5-2s, then the end screen |
| entrance order (caught by Yariv): the chaser enters the room, then a SECOND door appears and he enters again through it | in every prompt fix the room's doors/exits from second 0 ("the hall has ONE door, on the left"); each character enters once, and once inside never "enters" again; check every entrance and exit on the contact sheet |
| dialogue attribution (caught by Yariv): the fox IS the girl's mother, but the girl speaks the line that belongs to the fox | for every line in the script write WHO says it and check that it fits who they are in the story; if a creature/spirit is a character, its lines stay its own; re-read the script as a viewer: who knows what, who would say this |

| props appear from nowhere (The Iron Warden): a second pedestal shows up mid-run; Jonah's torch appears only at 9s | list every prop with its owner and place from second 0 ("Jonah holds a lit torch in his left hand from the first frame"); end each prompt with "no new objects appear" |
| a prop changes design between parts: the sword turns into a stone slab; the flat compass becomes a pocket compass with a ring | describe key props identically in both parts, with shape and material ("a flat round brass compass the size of a palm, no chain, no ring") |
| the voice may not match the speaker ("RUN!" sounded high-pitched, as if Mara said Jonah's line) | after generating, check pitch per line (median F0: men are about 100-140 Hz, women 170-250 Hz, a deep creature under 100 Hz) and flag mismatches |

Caption check (from The Iron Warden): no two cues may overlap in time (a hero word must end before the next line starts); in a close-up face ending, darken and blur the end-screen background more (brightness about 0.45) so the text does not sit on the face.

Rule: check the small details too: entrances and exits, who says which line, and objects that appear or vanish. Yariv notices them even when most viewers do not.

What worked: the strong first-second hook (a run with a glowing egg and a chase), the realism, and the cliffhanger (an army of torches).

## 3. Intro title card (keep it short: retention)
- 1.5-1.8s max. Never a black intro: use the film's FIRST frame, blurred and darkened, so the hook is already visible.
- "ZORYNTH FILMS" small with wide tracking, then the title in Cinzel, gold gradient + glow, letters stagger blur-in; "PART 1 OF 2".
- At the end, the background sharpens to exactly the film's first frame, so the cut is invisible. Embers/particles at low opacity.
- Sound must match THE FILM'S world (Yariv: "no weird sounds"). Before making SFX, listen to/measure the film's own score and mood, and match it: for epic fantasy use a low orchestral swell, deep taiko/drum hit, choir or string pad, wind; never synthetic beeps, sci-fi sweeps or UI dings. Keep it subtle under the title; the tail rolls into the film.

## 4. End screen (5-6s)
- Start from the film's LAST frame (freeze + slow push-in), darken only about 35% so the cliffhanger stays visible. Place text above and below the key image, not on it.
- "TO BE CONTINUED", then "PART 2" slam (scale 2.2 to 1, blur 22 to 0, gold glow) with a boom, then "COMING SOON".
- CTA row: LIKE, SUBSCRIBE (red), bell. An animated cursor clicks each one (like fills, subscribe becomes "SUBSCRIBED", the bell rings) with soft, film-matching SFX (a muted drum tap or a low chime in the film's key, never bright electronic dings). Then @ZorynthFilms and "so you don't miss Part 2".
- Safe zone: keep it out of the right 15% and the bottom 20% (Shorts buttons and description).
- Fade out in the last 0.35s.

## 5. Build
- One HTML page (screens.html?scene=intro|end), render(t) only, Playwright at 1080x1920 with deviceScaleFactor 2 to match 4K sources, piped to ffmpeg.
- SFX in numpy (riser, boom, drone, click, ding).
- Concat intro + film + end at the film's fps and resolution; mix audio (intro tail over the film start); loudnorm I=-14 TP=-1.5.
- Check a contact sheet of the first 2.5s and the last 6s before sending.

## 6. Honest notes for Yariv
- An intro on Shorts costs retention: keep it very short and over the hook frame, or put the title over the first 1.5s of the film instead.
- Fixes inside the shots (dark fight, size changes) cannot be done in the edit: they go into the next prompt.