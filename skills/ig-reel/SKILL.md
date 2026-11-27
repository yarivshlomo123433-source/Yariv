---
name: "ig-reel"
description: "Write an Instagram Reel (or any short ad/video) from a raw idea: 3 hooks from 26 formulas, scored, then the spoken script, on-screen text and a timed beat sheet. Use for reels, ad scripts, hooks or voiceovers."
---

# ig-reel

Source: Jake Schincariol, instagram-agent-skill (MIT). Tools and the 26 formulas: `סוכנים - של קלוד/סקילים/instagram-agent-skill/skills/ig-reel/` (hooks.json, hookscore.py, beats.py). Reply to Yariv in Hebrew; the reel itself in the account's language (Toyvella = English).

```bash
python3 hookscore.py hooks.txt              # rank hook options
python3 hookscore.py --hook "one line"      # score one
python3 beats.py script.txt --target 30     # timed beat sheet
```

## Before you write
1. Read the account's rulebook in `סוכנים - של קלוד/למידה/` and `למידה/בנק השראה.md`. Yariv's rules override this skill.
2. Read `hooks.json`: 26 formulas, each with template, example, on-screen version, purpose and how it gets ruined.
3. If the idea is thin, ask one batched question: what happened, to whom, what did it cost or return. A Reel needs one specific true thing.

## The shape
```
0:00-0:02  HOOK     spoken line and on-screen line written separately; motion in frame 1
0:02-0:07  STAKE    why it matters to the viewer, one line
0:07-...   BODY     one idea per beat, the frame changes every beat
LAST 3s    PAYOFF   deliver what the hook promised, then one ask
LAST LINE  LOOP     echo one word from the hook
```
Length 15-45 seconds.

## The loop
1. Three hooks from three different formulas, each with spoken + on-screen line.
2. Score them; show the ranking. Under 50 = no hook yet.
3. Script on the winner: plain spoken language, short lines.
4. Time it with beats.py; fix every flag (hook past 3s, beat over 4s, no loop).
5. Print: script block, on-screen text list with timings, hook score, length.
6. Never publish. Yariv approves; uploads only through the approved route.

## On-screen text
- Six words or fewer per card; hook card up at frame 1.
- Safe zone on 1080x1920: nothing above y=230 or below y=1440, keep the right 230px clear.
- Burn in captions; most people watch muted.

## Rules
- One idea per Reel. Numbers over adjectives. No intro, no logo sting. One ask.
- Never fabricate metrics, reviews or results. Product claims only from the real Shopify listing.