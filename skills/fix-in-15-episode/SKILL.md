---
name: "fix-in-15-episode"
description: "Use when building a Fix in 15 home-fix Short for Yariv's English channel @fixin15daily."
---

# Fix in 15 episode recipe (approved level: ep3 'water ring', Nov 27 2026)

Yariv's English Shorts channel @fixin15daily: Claude-coded 3D home fixes, free (Three.js + Playwright + ffmpeg, Kokoro VO am_puck speed ~1.15, numpy music). He rated ep3 'a higher level'. Reply to him in Hebrew only, short, tables. Also apply motion-craft-laws, kinetic-film-captions, skill-finder and yariv-creative-checklist (Step 2b variety).

## 0. The production line (departments, in order; from the corbinsylk 'CreatorOS' reel, Nov 30 2026)
Run every episode through these 8 departments, each with one owner skill and one pass/fail check. A step fails = stop and fix before the next.
| # | department | job | check |
|---|---|---|---|
| 1 | Research | verify the hack in 2+ reputable sources; note its limit | no myths (lesson: baking soda + vinegar sink video flopped, 1 like on 117 views) |
| 2 | Script | hook + 15 s script + 'when it does NOT work' (yt-script) | problem readable in frame 0 |
| 3 | Design | pick style via the variety gate (1b) | 5+ rows changed vs last 3 episodes |
| 4 | Animation | build + render (motion-craft-laws, coded-animation-catalog) | stills at 6-10 times before full render |
| 5 | Sound | VO, music, object SFX only (real-sfx-sound-design) | -14 LUFS, no caption sounds |
| 6 | QA | contact sheet, duration, end hold, caption timing | gates pass |
| 7 | Packaging | title, cover frame, description (yt-package) | short specific question title, no emoji, no 'Any', no #shorts in title; cover = the problem, never a Subscribe button |
| 8 | Analytics | after 48 h: views, Viewed vs Swiped, likes | log the lesson in 1c |
One Short per day max; never 3 in a day.

## 1. Pick the hack
- REAL and tested: verify with a web search (2+ reputable home/cleaning sources) before building; cite them in the reply.
- Something almost everyone has at home (hair dryer, ice cube, dry-erase marker) and can try tonight.
- Know its limit (e.g. white ring yes, dark ring no) and show it on screen.

## 1b. VARIETY GATE (Yariv, Nov 28 2026: 'again not varied, everything looks the same')
Mistake: ep2 v2 reused ep3's beat order, 3D-type hook, timer, cutaway, GONE slam, chair+coaster CTA and the same caption style. The beat table below is a CHECKLIST of jobs (hook, wrong fix, do, proof, payoff, limit, CTA), NOT a template. Before writing any code, fill this table against the last 3 episodes and change at least 5 rows; show it to Yariv in the delivery:
| row | pick something not used in the last 3 episodes |
|---|---|
| format | myth vs fact / wrong way vs right way split screen / POV hands doing it / 3 fixes in one / experiment with a test patch / ASMR macro close-up / before-after wipe / countdown race / 'I tested it' log |
| hook device | object lifts off / zoom out from extreme macro / split-screen shock / a 'NO!' moment stopping the wrong fix / question on a sticky note / timer starts |
| proof format | cross-section cutaway / magnifier / timelapse clock / split comparison / meter or gauge / x-ray view / slow-motion macro |
| caption style | bar highlight / 3D extruded flip / handwritten marker / sticky notes / LED dot-matrix / labels attached to objects / typewriter / taped paper strip (torn paper banner with masking-tape corners, heavy italic caps, one line at the top of a 3D scene, swaps each beat; from the phantasticbrian reel, Dec 2026) |
| palette and light | warm night / cool daylight / dark studio with one spotlight / bright pastel / golden hour |
| camera | follow cam / top-down / orbit / locked macro then whip / POV first person / dolly through |
| payoff | 3D word slam / wipe reveal / ghost outline / clean sparkle sweep / split merges into one |
| CTA ending | object returns the right way / checklist ticks / 'your turn' with a hand / loop back to frame 1 |
| music | change tempo, instruments and key every episode |
Only the 'FIX #n' badge and the tiny 'FIX IN 15' end line may repeat.

## 1b+. Style follows the episode TYPE (agreed with Yariv, Nov 30 2026)
Variety without a fixed identity confuses viewers; identity without variety risks YouTube's inauthentic-content rule. So:
| episode type | style | tool |
|---|---|---|
| Myth vs Fact | cut paper, cross-section x-ray, MYTH/FACT stamps | Animate (tools/gh/animate, style cut-paper) |
| Wrong vs Right | coded 3D | Three.js pipeline |
| Why it works (science) | math / x-ray look | Animate (math) |
| 3 fixes in 30 s | sketchbook / watercolor | p5.brush or Animate (sketchbook) |
Always the same: narrator voice (Kokoro am_puck), the FIX IN 15 tag, problem -> fix -> when it does NOT work, an end question that invites comments.
Myth vs Fact #1 (soda + vinegar sink, 18.8 s) built with Animate: export ~45 s; VO from Kokoro mixed with ffmpeg (music stem ducked by sidechain, loudnorm -14). Weak spots to fix next time: tag font fell back to a plain face, the limit scene was empty, the wrench read as a magnifier.

## 1b++. Visual devices bank (t1mline 'DIRECTOR' reel, Nov 30 2026; the skill itself is a DM funnel, only the devices are useful)
| device | how | fits |
|---|---|---|
| detective board | cork board, pinned paper notes with the myths people believe, red strings, then a big stamp ('MYTH' / 'WRONG QUESTION') | Myth vs Fact hook |
| parody contrast | first show the bad way in a deliberately cheap look (rainbow text, clip-art stars), then cut to the clean premium version | Wrong vs Right |
| giant keyword | small 'There is' then a huge red 'NO' filling the frame | hook line, one per episode |
| voxel world | blocky Minecraft-like desk/room scene | variety style for a future episode |

## 1b-2. EDIT COUNCIL before every episode (Yariv, Dec 1 2026: 'I don't want to repeat this again')
Mistake: the Blender drawer episode got taped paper-strip captions, copied from the last reel he sent, on a 3D video, after paper was already used. Rule:
1. Before choosing ANY edit element, read the episode log below and list what the last 3 episodes used per row of the variety gate.
2. Search the WHOLE library (200+ video skills: user skills + plugins like video-shotcraft, Picsart motion-pattern-library, kinetic-film-captions, coded-animation-catalog, motion-craft-laws, text-in-scene-compositing), never only the skills from the latest reels.
3. Run the five advisors on the edit itself (captions, proof format, camera, music, payoff, CTA): each must check (a) fits THIS video's medium (3D video = 3D in-scene captions, not flat graphics), (b) not used in the last 3, (c) matches Yariv's saved rules.
4. Show Yariv the council table + the chosen style per row BEFORE building, and wait for his go.
5. After delivery, add the episode's styles to the log.

## 1c. Every episode must beat the last one (Yariv, Nov 28 2026)
Keep a short log of each episode: what Yariv praised, what he criticised, the gate numbers (shot share, luma motion) and YouTube retention once known. Before building, read the log and write 3 concrete upgrades over the previous episode (one visual, one story/pacing, one sound). Never repeat a criticised item.
Log so far:
| ep | Yariv's verdict | fix next time |
|---|---|---|
| ep1 v3 marker | ok; viewers swiped in second 1 (15.6% stayed) | problem must be readable in frame 0 without sound |
| ep2 v2 carpet | 'nice but everything looks the same as ep3' | apply the variety gate |
| ep3 water ring | 'higher level, liked it' | keep the why-it-works cutaway idea, change its format |
| ep2 v3 wrong vs right | 'varied, but a bit too fast' | slow the pacing (below) |
| drawer (Blender Cycles, candle wax) | stopped the paper-strip captions: 'it's 3D, why paper, we said vary' | 3D extruded in-scene captions partly behind objects, rendered as a separate Blender text pass with scene holdout; never repeat paper strips |

Style log (fill every episode): ep | format | caption style | proof | palette | camera | payoff | CTA | music
| drawer | Blender photoreal, off-frame hand | 3D in-scene text behind objects | side close-up of wax on runners | warm night lamp | handheld jitter, low side close-up | drawer glides + SMOOTH slam | drawer closes | warm keys 96 BPM, music stop on payoff |
| Myth vs Fact #1 sink (cut paper, 18.8 s) | ~9 h: 666 views (5.7x the old sink's 117), avg view 0:13 of 18.8 s, but only 14.8% Viewed vs 85.2% Swiped; 631 from Shorts feed, 24 from search | title works and those who stay watch ~70%; the FIRST FRAME fails: a calm cute sink does not stop the scroll. Next: frame 0 = the action at its peak (fizz erupting / hair wad pulled out) + a giant 2-3 word claim filling the frame ('THIS IS A MYTH'), no slow intro |

## 1d. Pacing (ep2 v3 was 'a bit too fast')
- VO speed 1.0-1.05 (not 1.12-1.17); leave 0.2-0.4 s breaths between lines.
- Every on-screen text stays at least 1.2 s after its last word lands; max 2 new caption cards per 2 s.
- One beat = one idea; don't stack a note, a gauge and a scribble in the same second.
- Fast cuts only in the hook and the payoff; the 'do' and 'proof' beats get room to breathe.

## 2. Structure (16-22 s)
| beat | sec | content |
|---|---|---|
| Hook | 0-1.5 | the problem revealed by motion (glass lifts off the ring, couch lifts off the dent) + 3D question type standing in the scene |
| Don't | 1.5-3 | the wrong fix enters and is rejected; struck-through words |
| Do | 3-6 | the household tool in 3D doing the trick, with visible energy (heat particles, water) |
| Why it works | ~3 s | macro cutaway or cross-section (trapped water drops escaping the finish, fibers swelling). This 'proof' beat is what lifted ep3 |
| Payoff | 1 s | hero 3D word slams onto the clean surface with a dust puff: the ONE impact in the music |
| Limit | 2 s | when it does NOT work (dark ring, wool rug) |
| CTA | 2 s | the object returns the right way (glass on a coaster) = loop + lesson; 3D 'TRY IT TONIGHT' partly behind the object; bubble 'Did it work? Tell me' |
| End | <=1.2 s | small 'FIX IN 15 / a new fix every day', no card |

## 3. Look rules learned
- 3D type: TextGeometry (helvetiker_bold) with bevel, clearcoat, real shadows, sized to fit the frame (frame half-width = distance x tan(fov/2) x 0.5625); partly behind the hero object; readable through glass.
- Macro sets: build them small (scale the group) and frame the whole slab; make inner layers translucent so the proof is visible.
- Particles always use a round soft sprite (never square points).
- Captions never over the hero object; move the line if it covers it.
- One accent colour per episode with a meaning (heat = coral, ice = cyan, marker = yellow); never reuse the previous episode's accent, caption style, proof format or palette.
- Object sounds are fine (ice clink, dryer whoosh); no sounds on captions; one impact only.

## 4. Render workflow
- Stills at 6-10 times first, then fix, then the full render detached: `setsid nohup python3 shoot.py > render.log 2>&1 < /dev/null & disown` (a render tied to a tool call dies with it).
- Small fixes after the full render: re-render only the affected frame range and overlay it with ffmpeg (enable=between).
- Gates: look.py (duration, empty frames, end hold, final shot <=25%), then describe the contact sheet frame by frame.

## 5. Delivery
Video + table of beats + YouTube title (<=40 chars mobile), description with the limit and a comment question, tags, pinned comment. Suggest spacing uploads 1 per day.