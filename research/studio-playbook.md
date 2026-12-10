# 🔴 YARIV'S ULTIMATUM (Dec 10 2026, after #9 took ~6 h and ended at 6/10): "if it takes the same hours again and you don't reach 9 in 1.5-2 hours, I stop working with you."
- Hard budget per video: 2 h wall clock from topic to upload pack. Producer posts the clock to Yariv at every stage.
- At 1:30 a gatekeeper score is due. If < 9 at 2:00: stop, send Yariv the video + score + the exact gap, no endless fix rounds.
- Decide everything BEFORE building: caption system (one system, every word, world palette), transitions per cut, SFX list per visible contact. Pre-gate on stills + caption plan + sound plan before any full render.
- NOTHING visual is ever reused (Yariv's standing rule): every world, object, caption look and transition is built new for each video. Only the TOOLS (render scripts, timing/caption code, checks) are reused.

- Yariv, Dec 10: "if you work 6 hours the video must come out 12/10. I don't mind 10 hours, but the score must be beyond 10. 700 rounds and it all comes out garbage, and it ate my Claude usage." Time and usage must buy QUALITY, not patches. No fix round may only patch symptoms in post; if the score does not rise by >= 1.5 per round, stop and rethink the approach (medium, shot design), and tell Yariv.

# Studio playbook: hard rules distilled from agent-lessons.md (every agent obeys this BEFORE working)
Updated by the producer after every video. A rule here is a gate, not advice. Target: a full video in <= 2 h.

## Clock (time boxes; the producer reports the clock to Yariv at each stage)
| stage | max | done when | #9 real (Dec 10) |
|---|---|---|---|
| topic | 20 min | hack-list search done FIRST; hidden part/mechanism + the law/standard behind it; 2 owners, quotes opened (not snippets); gatekeeper 9 | ~70 min (4 gate rounds) |
| script + VO + word timings | 15 min | <= 70 words, Kokoro bm_fable 1.15-1.22, words.json | ~20 min |
| refs + shot list | 20 min | every shot lists its render engine + seconds; total render <= 45 min | ~30 min (first plan had 5-7 h of Cycles) |
| stills of ALL shots | 30 min | one round + one fix round, contact sheet | ~90 min (4 rounds, cameras written blind) |
| PRE-GATE (gatekeeper on stills + sound plan) | 10 min | NO full render before this passes | skipped -> v1 failed 4/10 |
| full render | 45 min | EEVEE 1080x1920 60 fps 32 spp, RT half-res, 1 shadow ray | ~36 min x4 renders |
| final gate + one fix pass | 20 min | 9+, partial re-render only | ~3 h of post patches (6 -> 6 -> 6) |

## Picture (from #9)
- EEVEE only. No Cycles shots. 4K = lanczos upscale, called "upscaled".
- Never a round white bowl seen from above (reads as a toilet). Sink = rectangular, overflow hole, chrome faucet in frame.
- Water in EEVEE: only close-ups (ripples, bubbles, rings). No whole bowl, no splash crown.
- Frame 0: the danger AND the hero readable, already moving, contrast >= 55, bright area 0.15-0.65.
- Every render prints each caption word's box; safe zone y 150-1380, x < 950; wall signs hidden in pairs when cut.
- No near-blank frames (> 0.3 s of empty white/black). Every beat of the script must be visible on screen with its cause.
- End card >= 2.5 s, channel name >= 70% width, then loop to frame 0.
- Rebuild node trees from nodes.clear() every build; Child Of on cameras is banned (camera went inside geometry).
- Never reuse a visual asset from a previous video; reuse only the code tools.

## Sound
- Real recordings only (Dec 4 rule). Exception: #9 only (Yariv, Dec 10). If no approved library is on the PC: stop and tell the producer.
- A sound plays only while its action is on screen. No noise beds. Stems exported separately; music under VO 18-20 dB measured on stems.

## Facts
- Every number says where and when (e.g. "110 US deaths, 1980-86"). Never "law" for a voluntary standard.

## After EVERY video: retro before the next one starts (Yariv, Dec 10 2026: "learn from every video, not only at night")
Right after the final gate (pass or fail) and again after Yariv's verdict on the video:
1. Producer writes research/retro/<video>.md: real time per stage vs the clock, every gate fail with its cause, Yariv's words.
2. Every agent that worked on the video reads the retro + the gate report and writes 1-3 lines in agent-lessons.md (what it got wrong, the rule from now on).
3. Producer folds them into this playbook at once (a numbered hard rule, not a note). The next video may not start until this is done.
4. When the video's numbers arrive (channel-analyst), its KEEP/FIX lines are added to the same retro file.

## Captions (from #9 retro, Yariv: "half the video has no captions")
- EVERY spoken word appears as a caption, timed 0-2 frames before it is heard. In-world words are extra, never a replacement.
- script-writer writes the caption card list (all words); shot-director places every card per shot (safe zone, never over in-world text or the action).

## Gate checks (every gate, every video)
- Word coverage: compare words.json with the caption list; one missing word = FAIL.
- Jumps: frame-to-frame luma diff on ALL frames; any spike inside a shot (not at a cut) = FAIL until explained.
- Every SFX anchored to the frame of the visible contact (strip +-0.15 s); no visible cause = cut.
- Pre-gate on stills + sound plan BEFORE any full render.

## Visual direction (Yariv on #9: "you are in the right direction, visuals can still improve")
Keep the realistic EEVEE world + in-world words + bright frame 0 + end card loop. Improve: water must read as liquid (light linking for mirror reflections), no flat props (circuit boards, trays), every hero object with real detail.
- (Yariv on #9 v42, Dec 10: "same caption colors every day, and they don't look like the captions already in the video") Narration captions must be built from the SAME material/look as the video's in-world words, and their palette + highlight colour must differ from the last 3 videos. White text with a yellow (or red) active word is banned. The gatekeeper compares caption colours to the last 3 videos on every gate.
- (Yariv on #9 v44: 'duplicates in the captions') A spoken word already written in-world in the same shot is NOT repeated in the narration overlay. Gate check: overlay words vs in-world words per shot = 0 duplicates.
- (Yariv on #9, Dec 10, verbatim intent: "all captions must be the SAME captions; add the narrator's missing words ON THE WALL, beautifully, with beautiful transitions for captions and between shots") ONE caption system per video. When the video uses in-world captions, EVERY spoken word is built in-world (3D text on real surfaces), never a 2D overlay on top. No word appears twice. Captions animate in/out (rise from the surface, light sweep on the spoken word). Shots are joined by object-carried transitions (whip along the carrier, push-through, match cut), not bare hard cuts.
- Upload pack ALWAYS has: title, description, TAGS (15-20, <=500 chars), pinned comment, audience (not for kids), visibility. (Yariv Dec 10: 'why do you keep forgetting tags')

## ALL-BLENDER FAST PIPELINE (Dec 10 2026, Yariv: "I want everything in Blender because it looks professional, but not so many hours: find a solution")
1. Script + VO + words.json first (15 min). Shot list includes: camera, transition per cut, every caption word as in-world 3D text (object, surface, frame), every SFX contact frame. Caption text objects are GENERATED by script from words.json (never placed by hand, never a 2D overlay).
2. LOOKDEV once: one hero still per video, max 2 rounds (25 min).
3. ANIMATIC of the whole film in Blender: EEVEE at 25% resolution, 4 spp, no RT (~0.1-0.2 s/frame, ~3-5 min for the film), muxed with VO + rough SFX. ALL review rounds happen on the animatic: gatekeeper checks motion, jumps, captions (every word, no duplicates, safe zone), transitions, sound sync. Fixes = change numbers in the config, re-run the animatic of that shot only (seconds).
4. FINAL render once, only after the animatic passes (EEVEE 1080x1920 60 fps 32 spp, RT half-res, <= 40 min). After it: a still-quality check only (no motion changes allowed at this stage).
5. Builders work in parallel, one per shot, each owns its shot's .blend.
Budget: topic 20 + script/VO 15 + lookdev 25 + build/animatic 30 + animatic gate/fixes 15 + final render 40 = ~2.4 h, and the final render runs unattended.

## CHANNEL RULE: the verdict is at 3 hours (Dec 10 2026, Yariv, from every video on the channel)
A Short that has not climbed after 2-3 h does not take off later. channel-analyst judges every video at 3 h (viewed%, avg view %), not at 24-48 h, and its FIX rules go into the next video at once.


## SCHOOL 2026-12-10: hard rules from today's repeated mistakes (numbered, every agent)
1. A fix is done only when the gatekeeper sees it in frames it pulled itself. Builder fix-lists are claims, not proof (3 gates found "fixed" items still on screen).
2. Every re-check diffs old vs new text/frames line by line: what was REMOVED (slow-mo, a hit, a word) and what NEW overclaim the fix added.
3. Before the first still, every camera is checked by numbers: not inside geometry, hero + every caption word box inside the safe zone (world_to_camera_view of bound_box). No camera is written blind.
4. Every build starts clean: nodes.clear() AND purge orphan materials/node groups in the live Blender (stale ripple chains piled up 5x).
5. Bright emitters reflected in water/glossy surfaces: use light linking so the hero water does not mirror area lights (the "white rectangles").
6. Ink colours are tested in a still under AgX before use (red #C21A12 rendered salmon, black rendered grey).
7. SFX cues are re-derived from measured contact frames after EVERY re-render; a cue list keyed to shot starts is invalid.
8. Topic files: 2+ independent owners per claim, each with URL + opened quote; mark "opened" vs "snippet". A press release of the same paper is not a second source.
9. script-writer counts the approved lines' words BEFORE writing (cap 70).
10. Agents never poll for a file; the producer hands each agent its exact input file and version.
11. On a time-boxed fix: first still within 10 min, design after seeing it.
12. Every plan states its total render time up front; over budget = rejected before building.

## SCHOOL 2026-12-10 (b): measurable gate checks (from the gatekeeper's playbook review)
13. Caption mode: each video declares ONE mode in the shot list, IN-WORLD (default) or OVERLAY. The "every word as caption, in-world is extra" lines apply to OVERLAY only. The yellow-pop line in agent-lessons (secret9 v4) is SUPERSEDED.
14. Overlap check: per frame at 2 fps, every caption box vs every in-world text box and the hero box; any intersection = FAIL. Printed by the render script.
15. Jump scan on a versioned raw (frame count must equal duration x 60, else void): spike > 3x local median off a cut; freeze = diff < 0.02 for 3+ frames; alternation (30 fps doubling); every dissolve checked at 2 fps for double images. Never fix a jump with a held frame.
16. Music-under-VO = integrated LUFS of VO stem minus music stem (music folded to mono), measured by the gate; 18-20 dB. A reported block mean does not count.
17. Cameras checked at start / mid / LAST frame of every move; scan for parts inside opaque objects.
18. Phone copy < 30 MB, checked first.
19. Gate diffs the script beat table vs frames row by row (beat visible with its cause); one "no" = FAIL.
20. Frame 0 metrics: contrast = std of luma (0-255); bright area = fraction of pixels with luma > 160.
21. Every cut lists its transition type in the shot list; a hard cut without a listed reason = FAIL.
22. Sound proof: sound.md lists per cue the source file, library and licence; the gate greps audio code for synthesis (modal|karplus|np.sin|noise burst): a hit = FAIL.
OPEN, needs Yariv: (a) one budget (2 h vs 2.4 h animatic, render cap 30/40/45 min), (b) VO <= 55 words / video 20-24 s, (c) approve ONE free recording library (FilmCow: royalty-free, commercial OK; VCSL: CC0) before #10, (d) "KEEP" = method only, new world/caption material.
23. Frame 0 is mid-action: every shot is animated from frame -12 (pre-roll), so the hero already moves at frame 0; the spoken question is fully on screen by 0.8 s.
24. Object-carried cuts = match-on-action: shots.md names per cut the carrier, its exit screen point + direction on the last frame and entry point + direction on the next first frame; the builder checks both (world_to_camera_view); a jump > 60 px or a stop at the cut = FAIL before any still. No cross-dissolves (they left double images in #9).
25. Payoff in the last 3 s, not mid-video.
OPEN, needs Yariv: (e) loop ending: last frame = frame 0's composition with the channel name built inside that frame, instead of the separate >= 2.5 s end card.
26. Water close-ups: transmission 1, IOR 1.333, rough 0.06, DITHERED + raytrace refraction + thickness SLAB; key/fill light-linked EXCLUDE, one thin area light linked INCLUDE to the water for the reflection (school/2026-12-10/water_school.py). Gate: the bottom is visible through the water. Open gap: rings too regular (decal look), no depth tint.
27. Animatic preset: 25%, 4 spp, ray tracing ON half-res when a shot has water or glass (RT off turns water into a dark slab). Never judge water in an RT-off animatic.
