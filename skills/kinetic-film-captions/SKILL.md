---
name: "kinetic-film-captions"
description: "Use when Yariv wants \"crazy\"/premium kinetic captions on a film, short or ad (ZORYNTH, Toyvella, Aziza): word-by-word kinetic typography synced to the voice, with hero words animated in 3D, light-trail and stretch effects."
---

# Kinetic captions for films and shorts

Learned from the ai.akshu reel (Nov 2026). It is a paid promo (#HiggsfieldPartner) for Higgsfield KATANA, a paid tool with a trial: we do NOT buy it. The technique it shows is kinetic typography: each word or pair of words gets its own motion (3D extruded letters sliding in, a glowing light/comet that "writes" the word, letters stretching, the camera gliding through the text), plus highlighted keywords. We build all of it in our free coded pipeline (HTML render(t) + Playwright + ffmpeg; see motion-ad-maker and coded-animation-catalog). Reply to Yariv in Hebrew only, short, tables.

## The core rule for films: two layers
| layer | what | when |
|---|---|---|
| Base captions | 2-3 words per line, fixed size, clean bold sans (Inter/Montserrat 800 for English, Heebo 900 for Hebrew), soft shadow, gentle fade/slide in (12 frames, ease-out) | every spoken line, timed exactly to the voice |
| Hero words | ONE word per key line gets a big kinetic move | max 1 every 3-4 seconds: the hook, the punchline, the twist, the cliffhanger |

If every word is crazy, nothing is: the eye gets tired and stops reading. That is the difference between "premium" and "messy".

## Hero-word effects (pick per meaning)
| effect | how | fits |
|---|---|---|
| 3D slam | extruded letters (stacked text-shadows or Three.js), scale 2.2 to 1, blur 20 to 0, small camera shake + low hit | shouts: "RUN!" |
| Light-writer | a glowing comet travels along the word, letters appear behind it, with a fading trail | magic/mystery: "Keeper" |
| Stretch | scaleY 1.6 to 1 with overshoot, letter-spacing collapses | tension, strain: "let go" |
| Ember/particle burst | the word forms from particles or burns away into embers | fantasy, fire |
| Whisper fade | small, letter by letter, with low opacity and slow blur-in | whispers, final cliffhanger line: "All of them." |
| Colour hit | the key word in the film's own light colour (blue glow for the Warden, gold for fire), never random neon | every hero word |

## Typography as a camera journey (from the slateacademy_ reel, Nov 2026)
A motion showcase with no tutorial in it (After Effects/Blender). The technique: the words of a voice line live in 3D space, the camera flies from word to word, and each word is styled by its MEANING.
| technique | how we build it |
|---|---|
| 3D word layout | place each word at its own x/y/z and angle (CSS 3D transforms or Three.js text); the camera (perspective + translateZ/rotate on a parent) glides to the next word on the beat of the voice; past words stay visible, blurred by depth of field |
| Semantic styling | the look of the word acts out its meaning: "damage" in red with dripping letters, "cinematic" in a cool blue, "life" glowing warm, "cold" frosted, "broken" cracked or split |
| Depth of field | words far from the camera are blurred and darker, the current word sharp and lit |
| Logo or title payoff | the text orbits a 3D logo or title in a ring, then collapses into it with a flash |
| Faint giant outline letters | huge outlined letters of the key word sit in the background at about 10% opacity |

Use it for: intros, trailers, ad hooks, the end of a channel trailer, quote-style shorts. Do NOT use it for film dialogue captions: there the viewer must watch the faces; keep the two-layer rule above.

## Text wrapped on 3D rings / tunnel (from the nodir.ai_ reel, Nov 2026)
Caption says it was made with Claude in one prompt (motion design). Technique seen frame by frame:
| element | how we build it (Three.js) |
|---|---|
| Stacked rings / cylinder bands | CylinderGeometry open-ended, several rings stacked on the y-axis, each ring a band with its own label ("RING 08 • LOOP"), small tick marks and chevrons along it |
| Text wrapped on the ring | draw the words on a canvas texture, map it on the band so the word curves around it; scroll the texture offset for motion |
| Camera spiral | the camera orbits and dives down/through the rings, words come towards the lens and pass by |
| Mixed type pairs | heavy black sans with a coloured offset shadow ("NEED", "SOMEONE") alternating with a light italic serif inside a dark band ("deeper", "known"): contrast between loud and soft words |
| Look | cream paper background, teal line-art wireframe (sketch/blueprint), a faint drawn city, a little film grain and blur at the edges |
Best for: a quote/voice line, an intro, a poetic hook. Keep each word on screen long enough to read (about 0.4 s or more).

## Placement rules (lessons from The Ember Egg)
- Never over faces, eyes or the brightest light source (the glowing egg made "LEAH" unreadable). Lower third by default; move up only if the action is low in frame.
- Keep out of the Shorts UI: the right 15% and the bottom 18%.
- No caption over a black frame or across a cut.
- Speaker colour or position (optional): the giant/creature's lines in a different weight or colour so the viewer knows who speaks (prevents the "who said that line" confusion).

## Timing
- Word timings from the voice: pocketsphinx (English, offline) or by hand from the waveform; confirm with stills.
- Each word appears exactly as it is spoken; a line stays until the next line or 0.3s after the last word.
- Hero effects start 2-3 frames BEFORE the word is heard, so the eye arrives in time.

## Sound
- FILMS (ZORYNTH etc.): NO sound on captions at all. Captions are silent; the film's own audio carries the scene (Yariv, Nov 27, 2026: 'who ever heard a sound for captions?').
- Ads only, and only if Yariv asks: a soft sound on a hero word.

## What Yariv wants for film captions (Nov 27, 2026)
- Beautiful 3D type that sits partly BEHIND the characters (text-in-scene): cut out the person/giant (matte per frame) and layer the word between the background and the character, so the character's body covers part of the letters. Use text-in-scene-compositing for the matte.
- 3D look: extruded letters with real depth and light matching the scene (blue glow from the Warden, warm torch light), not flat stickers.
- Rejected on The Iron Warden Ep2: flat line captions; caption sounds; words floating on top of everything.

## Check before sending
Stills at every hero word, and at the busiest frames: readable, not on faces, not in the UI zones, spelled exactly like the script.