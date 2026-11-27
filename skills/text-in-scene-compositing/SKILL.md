---
name: "text-in-scene-compositing"
description: "Use when Yariv wants a title or caption to live INSIDE the footage: behind a person/mountain/object, engraved in snow/sand/walls, or tracked to a surface as the camera moves."
---

# Text inside the scene (behind objects, engraved, tracked)

Learned from the frameandflow.club.il carousel (Nov 2026): a brand title sitting behind mountains, and text engraved into snow that follows the camera. Their "comment AI for the prompts" is a DM funnel; we build it ourselves. Reply to Yariv in Hebrew only, short, tables. Use it 1-3 times per video as a "wow" moment, never on every caption.

## Effect 1: title behind an object (mountains, a person, a giant)
| step | how |
|---|---|
| 1 | Extract frames (ffmpeg) |
| 2 | Mask the foreground per frame: rembg / u2net for people and objects; for mountains/sky use a sky mask (brightness + colour threshold, cleaned with morphology) |
| 3 | Smooth the mask over time (average with 1-2 neighbouring frames) to stop flicker |
| 4 | Layer order: background frame, then text, then the foreground cut-out on top |
| 5 | Match the text to the light: same colour temperature, slight atmospheric haze for distance, a little grain |
Works best with locked or slow camera and hard edges (mountains, armor). Hair, smoke and fast motion flicker at 720p: say so.

## Effect 2: text engraved in snow / sand / a wall, following the camera
| step | how |
|---|---|
| 1 | Track 4+ points on the surface with OpenCV optical flow (cv2.goodFeaturesToTrack + calcOpticalFlowPyrLK) |
| 2 | Compute a homography per frame (cv2.findHomography, RANSAC) |
| 3 | Warp the text layer onto the surface with that homography |
| 4 | Make it look engraved: inner shadow + highlight on the edge from the scene's light direction, blend with multiply/overlay, borrow the surface texture |
| 5 | Reveal: carve in letter by letter or wipe in, with a soft sound (snow crunch, stone scrape) |
Needs a flat, textured surface and a smooth camera. Fails on fast pans, motion blur or surfaces covered by people.

## Effect 3 (optional): fake depth with AI footage
If a frame has no clean separation, ask Yariv to generate the shot in Gemini/Seedance with an empty space for the title ("wide shot, mountains in the foreground, empty sky"): easier than fixing it in the edit.

## Other two items in the carousel (for reference)
- 3D model from one product photo: true image-to-3D needs a model service (Meshy etc.) that usually costs credits: ask first. Free alternative: a Three.js turntable with the photo on a shaped card/extrusion (looks 2.5D, not a real model).
- Landing page: we already build these as artifacts / the Design type.

## Check before sending
Stills at the start, middle and end of each effect: no flicker at edges, the text stays glued to the surface, readable, not in the Shorts UI zones.