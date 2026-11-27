---
name: "motion-ad-maker"
description: "Use when Yariv asks for an ad, promo, commercial or channel trailer video (motion graphics, images, 3D, Hebrew text/voiceover) for any brand, product, client or his own channels."
---

# Motion Ad Maker

Build polished ad videos in the style of the Netflix spec ad: cinematic, minimal, typographic, not app-like. Reply to Yariv in Hebrew only, concise, with tables. No English words in replies (no tool or format names like HTML, MP4, Remotion); describe things in plain Hebrew.

## Hard rules
- Free only. Never spend credits (ElevenLabs, Picsart, Canva, Adobe, runvid, vidIQ) without Yariv's explicit OK for that specific generation. If any tool asks for money, stop and tell him.
- No real brand logos, signature sounds, show titles or characters unless the client supplied them. Spec ads for real brands end with "פרסומת מעריצים · לא רשמית".
- ElevenLabs free plan = non-commercial + attribution. For a paid client, Yariv records himself (then voice cleanup) or buys Starter.
- Say up front what cannot be done (no real people filmed, no lip sync, no voice cloning).

## Workflow
1. Brief (ask only what's missing): brand/product, feeling, platform, length (15/30/60s), format (9:16 default for social, 16:9 for YouTube/TV).
2. Script table: seconds | scene | on-screen text | voiceover line. Keep 5-7 scenes, one idea: a hook in the first 2s, payoff + CTA at the end.
3. Assets: images from Unsplash (free) or prompts for ChatGPT/Gemini (same style/lighting, no text inside images, empty space for copy, product also on plain background). Voice: Yariv's recording or ElevenLabs (with OK).
4. Render with the video-making skill approach: Python + PIL frames piped to ffmpeg, one mp4 per scene, 1080x1920 @30fps, CRF 18 veryfast, concat with -c copy, then mux audio.
   - Hebrew text: PIL with RAQM, direction='rtl'. Fonts: Heebo/Rubik variable from github.com/google/fonts (raw.githubusercontent.com works).
   - Look: black/dark base, one accent color, glow via downscaled blur, film grain, vignette, white flash cuts, Ken Burns/parallax on images, guiding line between scenes.
   - Music/SFX: synthesize in numpy (drone, kicks on cuts, riser, impact, pad). No copyrighted music.
5. Before the full render, draw stills at the busiest moments and check them (text sizes, RTL punctuation, cropping of long words).
6. Deliver with SendUserFile, plus a short scene table. Offer one next step.

## Render path B: HTML + CSS 3D + Three.js (use for 3D walls, app-screen mockups, 3D icons)
Proven on the Savta Aziza Netflix-style trailer (31s, Nov 2026).
- One HTML page, 1080x1920, all scenes absolutely positioned. A global `render(t)` sets every style from t only (seeded random, easing helpers, no CSS animations), so any frame is reproducible.
- Playwright (python) with `executable_path='/usr/bin/google-chrome'`, viewport 1080x1920; per frame `evaluate('render(t)')` + jpeg screenshot piped to ffmpeg (image2pipe mjpeg -> libx264 veryfast CRF 18 yuv420p). ~5 min for 31s.
- Hebrew font: `npm i @fontsource/heebo`, copy heebo-hebrew-{400,700,900}-normal.woff2 next to the page, @font-face; wait `document.fonts.ready`.
- Three.js: `npm i three`, copy three.module.js and jsm/environments/RoomEnvironment.js (fix its import to the local path). ES modules need a local http server (`python3 -m http.server`), not file://. Chrome args: `--use-angle=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist`. Renderer: `alpha:true, preserveDrawingBuffer:true`, ACES tone mapping, exposure ~0.95, PMREM RoomEnvironment for reflections. Module sets `window.ctaReady=true`; render script waits for it.
- 3D look that worked: ExtrudeGeometry with big bevels (heart, rounded follow pill with + that flips to a check, share arrow + gold torus), MeshPhysicalMaterial clearcoat; deep red 0xb8000c (brighter reds wash to salmon); red point rim lights; additive bokeh particles; burst of small hearts / confetti in front (z>0) on click; HTML cursor + ripple on top for clicks; Hebrew labels as HTML overlay, not 3D text.
- Gotchas: in an RTL page give absolutely positioned tiles explicit `left:0;top:0` or they anchor to the wrong side. Keep 3D icons <= ~80% of frame width (camera z=22, fov 35 => visible width ~7.8 units). Never enter a scene with translate+rotate while the previous scene crossfades: Yariv saw it as a jump. Use a gentle scale + fade. Long Hebrew titles at 200px+ overflow 1080px: stack on two lines.
- Assets from a screen recording: extract frames with ffmpeg, auto-crop profile-grid thumbnails by detecting dark gutter rows, dedupe with an average hash, crop full-screen frames to avoid app UI (top bar, right icons, captions).

## Recipe: channel trailer (Netflix style, 25-31s, 9:16)
| sec | scene |
|---|---|
| 0-2.4 | hook: 3 fast full-screen cuts with white flashes + question ("מכירים את הסבתא הזאת?") |
| 2.4-6.5 | 3D wall of 60 thumbnails flying in from depth, camera dolly, huge blurred red word behind, red flash out |
| 6.5-9 | title slam (blur+scale 3->1 in 0.35s, red glow), subtitle, zoom-through exit |
| 9-13 | "הסרטונים הכי נצפים": rows with huge outlined rank numbers 1-3, real view counts |
| 13-15.5 | likes counter running to the real total, floating hearts |
| 15.5-20 | neon-red app screen: search bar types the name, hero card with "פרק חדש" badge, results pop in |
| 20-23 | hero image Ken Burns + title + "סרטון חדש כל יום" |
| 23-31 | 3D CTA: like (click -> heart burst), follow (click -> check + confetti), share (arrow shoots); icons line up on top; round avatar + "מחכה לכם בפרופיל" |
Use only numbers Yariv's own profile shows, and say where they came from.

## Music (original, numpy)
120 BPM, beat grid aligned so section starts land on beats; Am-F-C-G one bar each. Layers: kick (pitch sweep + tanh) + syncopated kick, claps on 2&4, 16th hats with rolls before drops, 808 on roots, supersaw pad lowpassed and sidechained to the kick, 16th pluck arp, saw/square lead melody in the main section (octave up in the finale). Intro filter sweep; breakdown with impact + riser before the title; SFX layer (impacts on cuts, whooshes, typing clicks, pops, dings) synced to the animation; FFT-convolution reverb; tanh soft limiter. Yariv wants real music under the visuals, not only transition noise. Still suggest a quiet trending sound on top when posting to TikTok.

## Learning new styles from references
Yariv sends reference videos (screen recordings work best; YouTube or Instagram links may be blocked, so try the cloud browser). Make a contact sheet (fps 1-10 + tile), break down the hook, transitions, pacing, type, color, camera moves and sound sync, rebuild the technique with his own assets, then add the proven recipe to this skill. Copy style and technique only, never the reference's logos, characters, footage or music.

## Honest pushback
A channel trailer works best pinned to the top of the profile or as a paid promo. As a normal feed post it usually gets fewer views than a real funny episode. Say so. Don't promise "$2M studio" quality: this is strong motion graphics, not character animation. To level up, ask for a Google Flow clip of the character (e.g. Aziza tapping the heart) and composite it.