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
