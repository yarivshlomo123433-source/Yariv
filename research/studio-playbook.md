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
- Reuse the asset library (tools/prof-lab-engine/assets/) before modelling anything new.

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
