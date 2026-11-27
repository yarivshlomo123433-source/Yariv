---
name: "aziza-gemini-script"
description: "Use whenever Yariv asks for a Savta Aziza video script (Hebrew, Gemini Omni / Google Flow) — single 10s clip or multi-part episode."
---

# Savta Aziza — Gemini Omni script standard (v10, 2026-11-09)

## NON-NEGOTIABLE FORMAT (he said it repeatedly — never break it)
- ONE SINGLE CONTINUOUS TAKE of 15 seconds — NO CUTS AT ALL. Write: "ONE SINGLE CONTINUOUS TAKE — NO CUTS AT ALL. The camera moves smoothly like a steadicam, gliding closer to whoever is talking and pulling back for the action." Describe the action as a timeline (0–4s, 4–7s…), never as numbered shots. Cuts caused identity swaps and mess.
- Short, precise prompt (~250 words).
- Every hit CLEARLY VISIBLE: wind-up → clear contact ("clearly hits … with full force") → half a second of slow motion on the impact → big exaggerated reaction. Medium shot, both full bodies visible, nothing hiding the impact.
- He works professionally: no apologies, no jokes; if something is unclear or uncertain, say so plainly.

## VARIETY — HE IS FED UP WITH REPEATS ("כל הסרטונים נראים אותו דבר")
Every video must use an anger reaction, hits and curses that were NOT used in the previous videos. Before writing, list what the last videos used and pick different ones.
- BANNED for now (overused): steam from ears, eye twitch, slipper smack, kick in the backside, ear twist/drag.
- Anger reaction bank (pick ONE new one per video): slowly taking off her earrings and handing them to someone (classic "getting ready to fight"), rolling up her sleeves one by one, cracking her neck and knuckles, her face turning red like a tomato from the neck up, her thick eyebrows merging into one angry line, a vein popping on her forehead, tying her headscarf knot tighter like a boxer, calmly putting down her handbag and stretching like before a fight.
- Hit bank (pick 2–3 new ones per video, always tied to an object/feature in THAT scene): yanking his man-bun/ponytail like a slot-machine lever, launching him in a rolling chair into a glass wall, pulling his hoodie over his head and spinning him, flicking his forehead so hard he slides back, pinching his cheek and pulling it like rubber, swinging her handbag into his stomach, tipping a bucket/bowl over his head, sitting on him like a bench, stuffing his own prop (balloon, cake, popcorn) in his face, spinning him like a top by his tie/strap, bonking him with a rolled newspaper, pushing him into a pool/fountain (avoid camera underwater).
- Curse bank (never reuse the curse from the previous video): יא אהבל, יא חמאר, יא חתיכת זבל, יא כלומניק, שו ביק, יא סחבה, יא שועל, יא אפס, יא מניאק, יא בטלן, יא ערס בוכה + a roast of something visible on him.
- Worlds: never repeat a recent location type. Tired of door scenes, beach, chases.

## Dialogue — must be genuinely funny
- Max 3 lines: opponent 1, Aziza 2. Each ≤7 words. NO word repeated between lines.
- Aziza's first line is NEVER a generic threat ("עכשיו תראה", "עכשיו תקבל" were rejected). It must FLIP his insult back on him and ROAST something visible about him (e.g. he says she's too old → "ואתה בלי מוח בכלל, יא תינוק עם קוקו!").
- Final line = role-reversal punch (she becomes the boss/ref/winner: "אתה מפוטר! ותביא לי קפה, יא כלומניק!").
- Gender: lines TO Aziza unmistakably feminine ("את", "תצאי", "זקנה"); never ambiguous "לך". Lines TO him masculine ("אתה"). State "a young MAN".
- Curses harsh, never softened ("יא חכם בלילה" rejected as too soft).

## Proven failure modes → rules
- Door exits broke twice (guide vanished, door appeared inside a bookshelf, door vanished). Avoid exits. If required: door with a fixed visible place from second one, still camera, numbered steps, final frame described.
- Objects used at the end get a FIXED place from the first second; never write a line that invites the model to move them ("staring at the hourglass" pulled it to his face).
- One location only; location changes break continuity.
- When one character takes another's place, it happens on camera in the same take, and looks are restated: "they NEVER swap looks: Aziza always her own patterned headscarf and long patterned dress; he always [his look]."
- Only two characters by default; write "Only two characters exist."
- Complex motion (dancing, hand close-ups, tearing things apart) breaks — big readable slapstick only.

## Gemini Omni 1.2 Flash (Nov 2026)
- Up to 15s. He has Pro → use Flow with Omni Flash 1.2 (15s). Gemini app 15s rolls to Ultra first. Veo 3.1 and Omni 1.1 retire Dec 5, 2026.
- Weak spots: rapid sports movement, complex physics. Only English fully supported — keep Hebrew short.
- Flow credits (third-party, unconfirmed): Pro = 1,000/month + 50/day; ~15 credits per 10s Omni clip at 720p; in-chat edit = 40 credits.

## ON-SCREEN TEXT / BUBBLES
- NEVER write "speech bubbles", "comic balloons", "subtitles", "captions", "letters", "words", "speaker" anywhere, not even as "NO …".
- Use: "Clean cinematic frame. Dialogue is heard as voices only."
- No transliteration, no nikud. Plain Hebrew in double quotes with the delivery ("says in sharp, mocking Hebrew").
- Nothing written anywhere: closed laptops, plain shirts, plain cards, no clocks with numbers, no signs.

## How he runs it
- Attaches Aziza's ORIGINAL reference image (made in Gemini). Never ChatGPT images.
- "Flash-Lite" → refusals; new chat.
- Small glitch → short in-chat edit: "Change only [X]. Keep everything else identical." Never add new negative words to a fix.
- When he sends a video, extract frames (ffmpeg contact sheet) and diagnose exactly which second broke and why before rewriting.
- Check /areas/aziza-video-ideas.md; never recycle ideas/characters. If unsure an idea is new, pitch 3–4 one-liners in different worlds.

## TEMPLATE — continuous 15s take
```
IMPORTANT: The attached image is ONLY a character reference for Savta Aziza, a fictional 3D cartoon character. Match her exactly. Do NOT use it as the first frame.

Big-budget 3D animated cartoon, stylized caricatures, exaggerated slapstick, vertical 9:16, 15 seconds. ONE SINGLE CONTINUOUS TAKE — NO CUTS AT ALL. The camera moves smoothly like a steadicam, gliding closer to whoever is talking and pulling back for the action.

One location only: [location]. Fixed objects that stay in the same place the whole video: [each object + exact place]. Only two characters exist and they NEVER swap looks: Savta Aziza (always her own patterned headscarf and long patterned dress from the reference), and [opponent: a MAN, age, look, nothing written on clothes]. [Light]. Clean cinematic frame. Dialogue is heard as voices only.

The continuous action:
0–4s: [trigger] — camera glides to him — he says in [tone] Hebrew to her: "[feminine-address insult]"
4–7s: camera glides to Aziza — [NEW anger reaction from the bank] — she says in sharp, mocking Hebrew: "[flip + roast + curse]"
7–11s: camera pulls back to a medium shot, both full bodies visible — [2–3 NEW hits from the bank, each: wind-up, clear contact with full force, half-second slow motion, big reaction].
11–15s: same take — [role reversal on camera] — she says: "[role-reversal punch + curse]"
Final frame: [exact positions of both characters and key objects].

Sound: [specific SFX per hit], fast comic music, no music under dialogue.
```

## Pre-send check (every script — actually do it)
- One continuous take, timeline format, ~250 words.
- Anger reaction, hits and curses NOT used in recent videos (no steam, no eye twitch, no slipper, no backside kick, no ear twist for now).
- Aziza's first line flips his insult + roasts something visible; last line is a role-reversal punch; no repeated words; gender unmistakable.
- One location, two characters, never-swap-looks line, fixed object places, final frame described, no exits.
- Every hit: wind-up → clear contact → slow-mo → big reaction, full bodies in frame.
- No text anywhere; no forbidden words.
- If something he asks for will likely break, say so in one line before writing, then write it as precisely as possible.