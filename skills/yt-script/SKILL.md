---
name: "yt-script"
description: "Write a short-video script from a raw idea: five hooks scored against 21 formulas, the best two shown, then the beat-by-beat script with what is on screen. Use for any YouTube/Shorts/TikTok script or hook."
---

# yt-script

Source: Jake Schincariol, youtube-agent-skill (MIT). Tools and the 21 formulas: `סוכנים - של קלוד/סקילים/youtube-agent-skill/skills/yt-script/` (hookscore.py, hooks.json). Reply to Yariv in Hebrew.

```bash
python3 hookscore.py hooks.txt          # rank hook options
python3 hookscore.py --hook "one line"  # score one
```

## Before you write
1. Read the channel's rulebook in `סוכנים - של קלוד/למידה/` (Aziza or Zorynth). Yariv's rules there override this skill.
2. Never invent a number, result or source.

## The shape
**The opening is the whole job.** It must confirm what the title/thumbnail promised, open a question the viewer cannot close, and prove the payoff exists.
1. **Hook.** Write FIVE against the 21 formulas, score them, keep the top two, show both with scores. Never hand over one hook.
2. **The turn.** One sentence on what the video does, then start doing it. No channel intro, no subscribe pitch.
3. **The body.** One idea per beat, each marked `[ON SCREEN: ...]`.
4. **The payoff.** Deliver what the hook promised, explicitly.
5. **The close.** One ask, not three. For loops, the last line sets up the first.

## What to hand back
- the two best hooks with their scores
- the script beat by beat with `[ON SCREEN: ...]`
- runtime estimate (150 words/min)
- which formula the winning hook used and why it fits

## The gate
Nothing here publishes. Last line: **לאשר או לשנות?**