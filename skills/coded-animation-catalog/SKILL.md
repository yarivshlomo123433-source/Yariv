---
name: "coded-animation-catalog"
description: "Use when Yariv wants a coded motion-graphics clip (stat, headline, map, 3D, doodle, product reveal) for an ad, reel or explainer: pick from the 30-format catalog and render it to video."
---

# 30 coded animation formats (catalog)

Learned from the ultra.skills reel "30 Claude Animations" (Nov 2026). The lesson: every format is one short clip (5-10 s, 9:16) that Claude writes as code (HTML/CSS + GSAP or Three.js), renders frame by frame to video, with no stock footage and no credits. The reel's free pack is a "comment ANIMATE" DM funnel: we do not need it. We rebuild each format ourselves. Reply to Yariv in Hebrew only, short, tables.

## How every format is built (our pipeline)
- One HTML page 1080x1920. A global render(t) sets every style from t only (or one paused GSAP timeline seeked to t). This makes the output deterministic, with no jumps.
- Playwright with /usr/bin/google-chrome renders the frames, piped to ffmpeg (libx264 veryfast CRF 18). For 3D use Three.js with swiftshader (see motion-ad-maker path B).
- Hebrew text: Heebo/Rubik woff2, dir=rtl. English: DM Sans / Inter.
- Music and SFX: numpy, synced to the hits.
- Optional: the hyperframes / hyperframes-animation skills (already installed) have the same ideas as ready rules and blueprints. Check them first.

## The catalog
| # | format | what it shows | how | best for Yariv |
|---|---|---|---|---|
| 1 | Map Route | a line drawing a route between points on a map | SVG path stroke-dashoffset + pins popping | delivery clients (Moshiko), "we ship everywhere" |
| 2 | Headline | a big headline slamming in word by word | staggered words, blur-in, scale 1.3 to 1 | hook of any ad |
| 3 | Teardown | a product splitting into its parts | exploded view: layers move apart on z | Toyvella product features |
| 4 | Split Flap | airport-board letters flipping to a word | per-char rotateX flips with random chars before the final | prices, discounts, launch dates |
| 5 | Git City | data as a 3D city of glowing bars | Three.js instanced boxes, height = value | views/sales growth |
| 6 | Stat Chart | a big number counting up + a line chart shooting up | count-up + SVG line draw + glowing dot + event label | results, "x10 sales" |
| 7 | Globe Arcs | arcs flying between cities on a 3D globe | Three.js sphere + bezier tubes | international shipping, ZORYNTH channel stats |
| 8 | Agent Swarm | many small dots/agents moving toward a goal | particles with steering | explaining his AI agents |
| 9 | Before After | a wipe slider between two images | clip-path moving + handle | cleaning company (A.A. Mula), Aziza before/after |
| 10 | Swiss Grid | bold text on a grid with colour blocks flipping | CSS grid, blocks scale in sequence | premium brand intros |
| 11 | Blueprint Draw | a technical drawing being drawn line by line | SVG strokes on blue grid | Deck Master app, products |
| 12 | Paper Desk | papers/cards sliding onto a desk top view | 2D transforms, soft shadows | lists, plans |
| 13 | Laptop Reveal | a laptop opening to show a screen | CSS 3D lid rotateX + screen content | store website, NOVA Studio digital products |
| 14 | Notifications | phone notifications stacking (sales, likes) | cards dropping in with spring + ding SFX | "you got a sale" Shopify ads |
| 15 | Iso Flow | isometric diagram of a process | isometric tiles + moving packets | how a service works |
| 16 | Ink Wash | text/image appearing like ink in water | SVG turbulence displacement + mask | luxury, cinematic titles |
| 17 | Type Slam | one huge word stretched to fill the frame | scaleY/scaleX squash, hard cuts on the beat | punchline, CTA |
| 18 | Day Counter | "day 1 ... day 30" counter with progress | number roll + bar | challenges, channel growth |
| 19 | Hologram | product as a glowing hologram | scanlines, cyan glow, flicker, Three.js | sci-fi, ZORYNTH promos |
| 20 | Ink Doodle | hand-drawn stick-figure comic with a joke | SVG wobble strokes (redraw each 3 frames) | funny viral ads, Toyvella humour |
| 21 | Deep Time | a timeline zooming across years | log-scale zoom, labels passing | history/story explainers |
| 22 | Contour Map | topographic lines moving | noise field marching squares | backgrounds, cinematic intros |
| 23 | Neon Silhouette | a figure outlined in neon | edge-detected outline + glow + flicker | night/party vibe ads |
| 24 | Particle Logo | particles gathering into a logo | sample logo pixels, particles fly to targets | logo outro (Toyvella paw-heart) |
| 25 | Turntable | a product rotating 360 on a podium | Three.js podium + extruded/texture product | e-commerce product showcase |
| 26 | Money Stack | bills/coins stacking up | instanced meshes falling with bounce | savings, prices, sales |
| 27 | Receipt | a receipt printing line by line | mono font, paper slides down, total highlighted | price breakdown, "what you get" |
| 28 | Iceberg | small part above water, big part below | low-poly iceberg, camera dives, labels | "what people don't see" explainers |
| 29 | POV Doodle | first-person doodle scene | hand-drawn POV frame + wobble | relatable funny reels |
| 30 | Terminal Bloom | code terminal text that blooms into a visual | typed text, then particles explode into shape | AI/tech content, agents |

## Deep dive: premium website showcase on a laptop (from the enkywebstudio reel, Nov 2026)
Marked "AI content". A realistic laptop on a wooden desk, its screen plays a living landing page: an editorial serif headline ("MAKE TIME TASTE BETTER"), the hero product (latte cup, coffee bean) with a liquid ribbon sweeping behind it, small label cards (ORIGIN / ROAST / FLAVOR) floating and tilting in 3D, a cursor clicking the CTA, then the page changes to the next section.
| layer | how we build it |
|---|---|
| The page | a real HTML landing page (artifact/Design type) with a render(t) animation: floating cards with perspective tilt, a product that bobs, an SVG/canvas liquid ribbon, a cursor and click ripple, section change |
| The device | a photo or AI image of a laptop on a desk (Gemini/Flow, or Unsplash for free), with an empty screen |
| Compositing | perspective-warp each rendered page frame into the screen corners (cv2.getPerspectiveTransform), add a screen glare and a slight vignette |
| Camera | a slow push-in or a small parallax drift on the whole shot |
Note: the reel was likely made with an image-to-video model from a page screenshot, so its on-screen small text is garbled. Our coded version keeps every word sharp, which is the advantage. Fits: showcasing the store (NOVA Studio), the Deck Master app, client websites.

## Deep dive: "keynote-style" product promo on a desk monitor (edita.visuals reel, Nov 2026)
A 16 s spec promo made with Claude ("Opus 5.5 cooked", a comment-for-guide funnel), shown playing on a monitor in a dark wood-slat room with a keyboard and a glowing orange lamp. It reuses a real tech company's logo and wording, which we NEVER do: only Yariv's or the client's brand.
| sec | scene | how we build it |
|---|---|---|
| 0-2.5 | soft green aurora blobs drifting on black, a thin line of text fades in, letter by letter ("With ...") | 3-4 blurred radial gradients moving with sine noise; text with blur-in stagger |
| 2.5-4 | a logo icon pops in between the words, the text slides apart to make room | the icon scales with overshoot; a flex gap animates |
| 4-6 | a frosted-glass 3D card with app icons tilts in, with a cursor | backdrop blur, a white 1px border, rotateX/rotateY, drop shadow |
| 6-10 | the camera flies down a tunnel whose 4 walls are app screenshots, centre text "Just Ask" then "See The Magic" | 4 planes in CSS 3D (top, bottom, left, right), translateZ toward the camera; swap the centre text on the beat |
| 10-12 | a glass pill progress bar counts 45% to 93% to 100% with green light streaks bursting out | count-up number, a fill width, a streak burst of curved lines at 100% |
| 12-14 | the tagline builds word by word ("Pro" to "Pro Workflow" to "Pro Workflow Unleashed") | words append with a fade and a slight scale |
| 14-16 | the brand logo glows in the aurora, then a light page flash; end card with the handle | logo glow pulse; a white flash; an end card |
The monitor-on-desk shot: render the promo flat, then perspective-warp it into the screen of a desk photo or AI image (cv2 perspective transform), add a screen glow onto the desk and a slight vignette (same as the laptop showcase).
Palette rule: one accent colour (here green) on black; everything else white or grey. Fits: launching a NOVA Studio product, the Deck Master app, a channel trailer.

## Deep dive: editorial collage motion (_nixel_01 "Premium Motion Graphics" reel, Nov 2026)
A motion designer's portfolio reel: three rounded vertical cards on a deep brown background under a two-line header (thin italic script "Premium" above a bold sans "Motion Graphics" in cream). Each card plays a different short piece in the same look. The caption is a service promo (link in bio), not a DM funnel. Learn the technique; never copy its statues, slogans or brand names.
| element | what it looks like | how we build it |
|---|---|---|
| Palette | warm paper cream/beige with a soft vignette, deep brown/black frame, black ink, ONE hot orange accent | 3 colours + accent only; radial vignette; light film grain |
| Type mix | thin calligraphic italic + heavy condensed italic serif ("meet / NEURA FLOW"), outlined swash serif word ("Time"), tiny justified body paragraph under it | 2-3 faces with strong contrast in weight and style; outline via -webkit-text-stroke |
| Labels | orange pill label with white serif text ("Rich or Poor", "Which one are you?"); black strip banner with cream italic caps across the frame | rounded rect, slight gradient; banner slides in from the side |
| Imagery | grayscale cut-out objects with soft drop shadows (statue head, butterfly, stone, hourglass, tiny walking silhouettes), ONE part recoloured orange | cut-outs on paper; recolour one slice with a mask |
| Slice effect | an object cut diagonally into 3-4 strips that slide apart, the middle strip turns orange | clip-path polygons on copies of the image, offset with stagger + ease-out |
| Typewriter | a sentence typed word by word with a grey block cursor, typed words dark, upcoming words grey | per-word opacity + a cursor rect that moves |
| Line connect | an orange string draws from one object to another (stone tied to butterfly), crossing an orange bar | SVG path stroke-dashoffset |
| Grid | a dot/cross grid draws in behind the hero word or a big orange "?" | SVG lines scaling in with stagger |
| Transitions | a huge orange object (bowling-pin/pawn shape) sweeps across and wipes to the next scene; 4-point stars drift and rotate | big shape on a fast ease-in-out path covering the frame; slow star rotation as secondary motion |
| Pacing | calm, minimal, one idea per card, lots of empty paper space | a held still moment before each reveal (html-motion-principles) |
Why it feels premium: restraint (one accent colour), editorial type contrast, real-looking grayscale objects instead of flat icons, and every move eased with a pause before the reveal.

## Reference library: MotionVideo (from a Hebrew reel, Nov 2026)
A free gallery site of 600+ AI-made motion videos (search "MotionVideo", tagline "Motion worth making"), each shown with the prompt and creator skill that made it. Categories: Product UI, Phone, Charts, Diagrams, Kinetic type, Shapes, Particles, Characters, Photos, Music, Code. The reel's 3-step method: (1) choose a video, (2) copy its prompt, (3) Claude builds it.
Our way to use it: when Yariv likes a style there, take it as a reference for the TECHNIQUE only, write our own direction brief with his brand/content, and build it in our pipeline. Never copy a creator's exact video, text or brand. The site is reached through the cloud browser; screenshot the reference and break it down like a reel lesson.

## How to use it
1. Pick 1-3 formats that serve the MESSAGE of the ad (not because they look cool). A 30 s ad = hook format (Headline/Type Slam/Split Flap) + proof format (Stat Chart/Before After/Turntable/Notifications) + outro (Particle Logo).
2. Integrate with Gemini/Seedance footage: put the coded layer INTO the footage (tracked labels, receipt over the product, notification over the scene), not as separate slides (Yariv's Toyvella feedback).
3. Brand: Toyvella teal #1f6f68, cream #faf7f2, terracotta #b4532f, DM Sans; never the reel's neon-lime look unless the brand is that.
4. Write a motion-direction-brief first, apply html-motion-principles, check with yariv-creative-checklist.
5. Render stills at the busiest moments before the full render.

## Honest limits
- These are motion graphics, not real footage. Characters and live action still come from Gemini/Seedance.
- Heavy 3D (Git City, Globe, Money Stack) renders slowly on swiftshader: keep particle counts moderate and clips short.
- Do not reuse the reel's demo data, brand names ("Nordvik Pay") or exact layouts: copy the technique, not the content.