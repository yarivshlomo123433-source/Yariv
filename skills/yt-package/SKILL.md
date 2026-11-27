---
name: "yt-package"
description: "Write and lint a video title and thumbnail text as one pairing (truncation, duplication, vagueness) before publishing. Use for title ideas, thumbnail text, low CTR or repackaging a video."
---

# yt-package

Source: Jake Schincariol, youtube-agent-skill (MIT). Tool: `סוכנים - של קלוד/סקילים/youtube-agent-skill/skills/yt-package/title.py`. Reply to Yariv in Hebrew.

The title and the thumbnail are ONE unit. Written separately, the thumbnail repeats the title and half the click surface says the same thing twice.

```bash
python3 title.py --title "..." --thumb "AI RAN IT"
python3 title.py titles.txt   # one per line, ranked
```

## Rules
- **60 characters** = desktop search cut; **40** = mobile home feed. Report both.
- **Thumbnail must not repeat the title.** Different words, same promise.
- **Three words maximum on the thumbnail.**
- **A number, a name or a date** beats any adjective.
- **Max two all-caps words** before it reads as spam.
- Never invent a number or result.

## Write ten, keep two
Generate ten titles, score them, show the top three with score and the specific issue on each. For the winner, write the thumbnail brief: expression, framing, the three words, and how the background holds contrast at feed size.

## The gate
Nothing here publishes. Last line: **לאשר או לשנות?**