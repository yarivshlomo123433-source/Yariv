# 🔴 YARIV'S ULTIMATUM (Dec 10 2026, after #9 took ~6 h and ended at 6/10): "if it takes the same hours again and you don't reach 9 in 1.5-2 hours, I stop working with you."
- Hard budget per video: 2 h wall clock from topic to upload pack. Producer posts the clock to Yariv at every stage.
- At 1:30 a gatekeeper score is due. If < 9 at 2:00: stop, send Yariv the video + score + the exact gap, no endless fix rounds.
- Decide everything BEFORE building: caption system (one system, every word, world palette), transitions per cut, SFX list per visible contact. Pre-gate on stills + caption plan + sound plan before any full render.
- NOTHING visual is ever reused (Yariv's standing rule): every world, object, caption look and transition is built new for each video. Only the TOOLS (render scripts, timing/caption code, checks) are reused.

- Yariv, Dec 10: "if you work 6 hours the video must come out 12/10. I don't mind 10 hours, but the score must be beyond 10. 700 rounds and it all comes out garbage, and it ate my Claude usage." Time and usage must buy QUALITY, not patches. No fix round may only patch symptoms in post; if the score does not rise by >= 1.5 per round, stop and rethink the approach (medium, shot design), and tell Yariv.

# Studio playbook: hard rules distilled from agent-lessons.md (every agent obeys this BEFORE working)
Updated by the producer after every video. A rule here is a gate, not advice. Target: a full video in <= 2 h.

## Clock (time boxes; the producer reports the clock to Yariv at each stage)
| stage | max | done when |
|---|---|---|
| topic | 20 min | hack-list search done FIRST; hidden part/mechanism + the law/standard behind it; 2 owners, quotes opened (not snippets); gatekeeper 9 |
| script + VO + word timings | 15 min | <= 70 words, Kokoro bm_fable 1.15-1.22, words.json |
| refs + shot list | 20 min | every shot lists its render engine + seconds; total render <= 45 min |
| stills of ALL shots | 30 min | one round + one fix round, contact sheet |
| PRE-GATE (gatekeeper on stills + sound plan) | 10 min | NO full render before this passes |
| full render | 45 min | EEVEE 1080x1920 60 fps 32 spp, RT half-res, 1 shadow ray |
| final gate + one fix pass | 20 min | 9+, partial re-render only |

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
