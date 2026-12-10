# Retro: Secret #9 hair-dryer lifeguard plug (Dec 10 2026)
## Yariv's words (to every agent)
- "איך יכול להיות שאחרי 5 שעות כאלה דברים קורים" : after ~5 h, half the video had no captions and there were jumps.
- "באמת אפשר לשפר ויזואליות אבל אתם בכיוון הנכון" : the visuals can still improve, BUT the direction is right. Keep: realistic EEVEE bathroom world, in-world words, frame 0 with the danger + giant words, channel end card + loop.
## Clock (target <= 2 h)
| stage | real |
|---|---|
| topic | ~1.2 h (4 gate rounds) |
| stills | ~1.5 h (4 realism rounds) |
| v1 full render before a pre-gate | 40 min render, failed 4/10 |
| v2 / v2.1 / v3 fix rounds | ~2 h, gates 6/10, 6/10 |
| v4 post-only captions + jumps | ~35 min |
## Root causes
1. Captions: the plan put only key words in the world; nobody checked spoken words vs on-screen words. Every agent assumed someone else covers it.
2. Jumps inside shots (panel closes/reopens, floating text) slipped through 3 gates: gates looked at 0.5 s samples, not frame-to-frame diffs.
3. Rendering the whole film before a pre-gate on stills + sound plan.
4. Agents anchored SFX to words/shot starts, not to visible contact frames.
## Rules from now (folded into studio-playbook.md)
See "Captions" and "Gate checks" sections there.
- Yariv's final verdict on v45 (Dec 10): "overall the video is very beautiful, a few very small issues, the video itself looks great, it just needs to improve". KEEP for #10 the level of realism, the in-world words and the frame-0 approach; improve the small issues via the animatic gate.
- Uploaded by Yariv from his phone, Dec 10 2026 ~14:10 (file secret9_v45_1080p60.mp4). Nightly channel-analyst: first numbers tonight; compare at 24 h / 48 h by views per hour.
- Numbers at 109 min (Yariv's screenshots, 15:42): 123 views ("37 below usual"), stayed-to-watch 49.1% vs swiped 50.9% (Secret #5: 14.4%), avg view 0:15 of ~31 s (~48%), watch time 0.2 h, 0 subs. Reading: frame 0 fixed a lot (x3.4 vs #5) but half still swipe, and viewers leave at mid-video -> algorithm gives a small test batch only. FIX for #10: stronger first 1 s (question + motion), total 20-24 s, payoff late + loop to frame 0. Verdict at 3 h (channel rule).
- Dec 10, Yariv (from every video on the channel): if views don't climb in the first 2-3 h, the Short does not take off later. Channel rule: the verdict is at 3 h, not 24-48 h. #9 verdict = test batch only (123 views).
