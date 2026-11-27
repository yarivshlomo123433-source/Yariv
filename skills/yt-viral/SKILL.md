---
name: "yt-viral"
description: "Find what is working in a YouTube/TikTok niche, ranked by how far each video beat its own channel's median, and name the formula. Use for niche research, competitor research or a swipe file."
---

# yt-viral

Source: Jake Schincariol, youtube-agent-skill (MIT). Tools copy: `סוכנים - של קלוד/סקילים/youtube-agent-skill/skills/yt-viral/swipe.py`. Reply to Yariv in Hebrew.

Raw view counts rank channel size, not ideas. Rank by **multiple over each channel's own median** - the only version of the question that is about the video.

```bash
python3 swipe.py collected.json --min 2.0
```

## Collecting the input
- At least **four videos per channel**, or a median means nothing - skip that channel and say so.
- Format: `[{"channel":"...","title":"...","views":412000,"url":"...","duration":613}]`
- **Read, do not scrape.** Public listings only. Never act in Yariv's accounts: no likes, follows or comments. Videos opened in the browser are muted.

## Reading the output
The multiple is the signal. The formula line is a judgement about the TITLE/hook, not a claim about why the video worked - say so.

Hand back: the top five with their multiples, the formula each used, and the ONE structural thing they share. Then: which of those Yariv could actually make this week, in his channel's voice, with Gemini/Flow and what he has.

## The gate
Nothing here publishes. Output ends in a block Yariv can copy, and the last line is: **לאשר או לשנות?**