---
name: "premium-website-build"
description: "Use when building or redesigning a website, landing page or Shopify store page for Yariv or a client and it must look premium/viral, not template-like."
---

# Premium website build (from the textura.us "Viral Website Prompts" carousels, Nov 2026)

Reply to Yariv in Hebrew only, short, tables. He sends several of these carousels; each shows 5 real-looking sites (Dantora, Forma, Lumea...) with a 600-1,100 line prompt behind each one (getlayers.ai). The "comment PROMPTS" offer is a DM funnel; we do not need it.

## The lesson: why those sites look premium
| element | what they all do |
|---|---|
| One hero visual carries the wow | a full-width cinematic AI-generated scene (3D/surreal: DNA made of particles, a ribbed arch in a lavender desert with floating chrome spheres, a statue on a stone block under a glowing ring). Usually a looping video, framed in a big rounded container. The UI around it is minimal |
| Palette | monochrome world in one hue (sage, lavender, black) + ONE accent (lime pill, light ring) |
| Type | one big calm headline (light or serif, 2 lines), small body, tiny caps labels. No shouting |
| UI | thin pill nav bar floating on the visual, pill chips for services, a small form or CTA with a round arrow button |
| Below the hero | a row of small cards: a stat card with a progress bar, a text card, a dark card with a second visual (e.g. a galaxy swirl) |
| Scroll motion | headline words blur-in one by one ("One clinic. One record."), cards with different colour blocks (yellow, photo, deep teal) slide in, the cursor is custom (small circle) |
| Restraint | lots of empty space, few elements, everything aligned to one grid |

## The method: brief before code
A vague brief gives the average site. Before writing code, write the whole site down (that is what their 600-1,100 line prompts are): every section, colour hex, font size, spacing, every animation with duration/easing/delay, hover states, mobile layout. Use motion-direction-brief + html-motion-principles to fill it. Build only after the brief is complete.

## Checklist before calling a page premium
- Is there ONE cinematic visual that makes people stop? If not, that is the gap: say so, and get it made (Flow/Gemini image or a 5-8 s loop, in the brand palette), never fake it with CSS shapes.
- One hue world + one accent; no rainbow of section colours.
- Headline calm and big; labels tiny; body short.
- Nav and chips as pills; one primary CTA.
- Every scroll reveal is soft (blur + fade + small rise), never jumpy; no scroll-jacking or snapping (it made Yariv's store feel stuck).
- Check on a real phone width: nothing overflows sideways.

## For Shopify
Build as theme sections with settings and blocks (editable), product data from Shopify (`image_url`, `money`), the hero visual uploaded as a theme/file asset or video; keep it in a draft theme until Yariv approves publishing.