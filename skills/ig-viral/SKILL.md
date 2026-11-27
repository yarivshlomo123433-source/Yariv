---
name: "ig-viral"
description: "Find reels/shorts working right now in a niche, ranked by how far each beat its own account's median, name each hook formula, and turn it into a swipe file. Use for niche research or 'what should we make next'."
---

# ig-viral

Source: Jake Schincariol, instagram-agent-skill (MIT). Tool: `סוכנים - של קלוד/סקילים/instagram-agent-skill/skills/ig-viral/swipe.py`. Reply to Yariv in Hebrew.

## The idea
Raw views are not evidence. Rank on the **outlier multiple**: views / that account's own recent median. Above 3x = signal; below 1.5x = a normal day. Prefer accounts within ~10x of our size.

## Step 1: accounts
6-12 accounts: 4 direct (same niche), 4 adjacent (same audience, other niche), 2-4 big ones for format only.

## Step 2: look (reading, not scraping)
- Use the built-in browser at human speed: ~10 accounts, a dozen reels each. No crawler, no scraping service, no background loop.
- Never log in for Yariv, never ask for a password. Videos muted. No likes, follows, comments or DMs.
- Copy the formula, never the video. Attribute every row.
- Per reel: account | followers | median (middle of last 12) | views | hook (first line verbatim) | first on-screen text | length | CTA.
- YouTube Shorts are a legitimate second corpus (public counts and captions).

## Step 3: rank
TSV with header `account followers median views hook`, then `python3 swipe.py captured.tsv --out swipe.md`.

## Step 4: report three things
1. Which formulas over-index in the top third (with counts).
2. What the top third share structurally (hook length, moving first frame, where the ask is).
3. The unclassified hooks - read by hand; may be a new formula.
State sample size and confidence plainly.

## Step 5: our version
For the top three formulas write a hook line for our account (our product, our true numbers), and add the technique to `למדידה/בנק השראה.md`.