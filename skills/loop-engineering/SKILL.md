---
name: "loop-engineering"
description: "Use when building or running Yariv's Claude Code agents or any repeated task (renders, scripts, store reports): design a loop with a goal, a real verifier, stop conditions and a budget instead of one-shot prompts."
---

# Loop engineering (loops instead of one-shot prompts)

Learned from the eilon.grouper reel "stop writing prompts, start writing loops" (Nov 2026), verified against public sources: Boris Cherny (head of Claude Code at Anthropic) said he no longer prompts Claude directly and that his job is to write loops; Addy Osmani named it "loop engineering" (June 2026). Reply to Yariv in Hebrew only, short, tables.

## The idea
A prompt is one instruction. A loop is a goal that prompts itself: act, check, read the result, try again, until a stop condition is met. The quality of the loop equals the precision of its definition of "done". A loop with no real check is the agent agreeing with itself on repeat.

## The loop contract (write these 6 lines before any loop)
| # | decision | example (render loop) |
|---|---|---|
| 1 | Trigger: what starts it | Yariv uploads clips / a schedule / a new order |
| 2 | Goal: one sentence | a finished 9:16 video with captions synced to the voice |
| 3 | Verifier: a check that prints pass/fail | contact sheet + no caption overlap + no black frames + loudness -14 LUFS +/-1 + caption text equals the script |
| 4 | Fix step: what to do on fail | read the failing check, change only that, re-render |
| 5 | Stop conditions | all checks pass, OR max N attempts (default 3), OR any step would cost money/credits |
| 6 | Report | what passed, what was fixed, what is still uncertain |

## Claude Code building blocks
| block | use |
|---|---|
| /goal | a completion condition checked after every turn by a small evaluator model |
| /loop and scheduled tasks | repeat on a schedule (daily store report, weekly agents review) |
| Stop hook | block "done" until the verifier passes |
| Skills | written-down knowledge the loop reads every run (our saved skills) |
| Subagents / worktrees | parallel loops that do not collide |

## Rules for Yariv's setup
- Free only: a stop condition must fire before anything spends credits (Gemini, Seedance, vidIQ, ElevenLabs) and ask Yariv.
- Nothing is posted or changed in the store/channel without his approval, even inside a loop.
- Cap tokens: max attempts per loop, and summaries instead of full logs.
- The verifier must be real (a command, a measurement, a frame check), never "looks good to me".