---
name: "gpu-browser-render"
description: "Use when rendering any coded 3D/motion video for Yariv: run the Three.js scene in the built-in browser on his PC (RTX 4050) and encode there with WebCodecs, instead of slow cloud rendering."
---

# GPU render in Yariv's browser (proven Dec 1 2026, drawer episode v3)

Why: the cloud renders WebGL on CPU (swiftshader), so scenes look like cheap toys and take minutes. Yariv's PC has an RTX 4050; the built-in browser pane (mcp__remote-devices__Claude_Browser__*) renders on it. 468 frames at 1080x1920 with soft shadows, bloom and bokeh took about 5 seconds. Yariv does NOT want Blender for daily episodes (too slow).

## Pipeline
1. Open a neutral page in the browser pane (navigate https://example.com). file:// and localhost do not work there.
2. javascript_tool: import Three.js and addons from https://esm.sh/three@0.170.0 (jsdelivr addons fail on the bare 'three' import), plus https://esm.sh/mp4-muxer@5.
3. Build the scene with a deterministic renderAt(t) (seeded random only). Render WebGL to a hidden canvas, then composite onto a 2D canvas: pixel transitions, vignette, captions.
4. Expose knobs and objects on window (window.K for camera distance, fov, exposure and bloom; window.OBJ for objects) so fixes need no full re-paste. A closure value can be overridden by patching that object's position.set.
5. Check a contact sheet in the page (window.sheet([...times], cols)), take a fresh screenshot, then zoom. Zoom alone reuses the last screenshot.
6. Encode with WebCodecs: VideoEncoder avc1.640034, 20 Mbps, hardware, 30 fps, VideoFrame from the 2D canvas, then mp4-muxer ArrayBufferTarget with fastStart in-memory. Download through an a[download] click.
7. The file lands in C:/Users/yariv/Downloads as a random-name .tmp of the right size. Find it with device_list_dir, stage it, rename it to .mp4, then mux voice and music in the cloud with ffmpeg at -14 LUFS.

## Gotchas
- Instanced meshes whose count changes: set frustumCulled=false.
- A child of an offset group takes local coordinates; don't add the group's offset twice.
- In 9:16, a vertical fov of about 36 is narrow: frame with distance and fov knobs and check every shot.
- Chrome or metal needs envMapIntensity of about 10 when environmentIntensity is low, or it reads as a black bar.
- javascript_tool rejects \u escapes; use \x25 or plain characters.

## Realistic recipe Yariv approved ('came out really beautiful', Dec 1 2026, fable_test.mp4)
Use this as the default look for Fix in 15, not voxels (he never asked for cubes; the miftahul reference was about variety and polish).
- Model real furniture, not primitives: RoundedBoxGeometry (examples/jsm/geometries) for every panel with 4-8 mm radius, tapered splayed legs (CylinderGeometry), a raised drawer panel, a lathe brass knob, a lower shelf with books. Props: lathe lamp with emissive shade and a bright unlit bulb, lathe mug with torus handle, plant.
- Materials from Poly Haven in the browser (api.polyhaven.com/files/<slug>, 2k Diffuse + Rough + nor_gl): oak_veneer_01 (furniture, clearcoat 0.35), wood_floor (tint darker), beige_wall_001 (tint blue-grey for night). HDRI lythwood_room at environmentIntensity about 0.12.
- Light: AgX tone mapping, warm SpotLight key from front-left with soft shadows, warm PointLight inside the lamp with shadows, cool blue rim. A window as an unlit canvas texture of night sky with city dots (bloom and bokeh turn them into lights).
- Post: RenderPass, GTAOPass, BokehPass focused on the hero (the knob), UnrealBloomPass about 0.35, OutputPass. Then on the 2D canvas: vignette, light grain, captions.
- Motion blur: render 5 sub-frames per frame over half a frame and average them on the 2D canvas (globalAlpha 1/(s+1)).
- Life: damped impulses (exp decay times sine) drive everything on each yank: stand tilt, drawer jam, mug hop, lamp shade wobble, light flicker, a dust burst from the gap, camera shake; plus a slow handheld push-in.
- Framing in 9:16: vertical fov 40, camera about 2 m away pushing to 1.5 m.
- Preview: the pane's devicePixelRatio is 2.5; put a position:fixed canvas 400 css px wide with three frames side by side and take a plain screenshot (zoom coordinates are unreliable).
- No transparent Sprites with GTAO (black blotches); additive Points are fine.
- Still weak: no hand, wood a bit plain.

## Style that worked (miftahul reference)
A stylised voxel world (instanced 5 cm cubes), a dark night room, one warm key light plus a blue rim, bloom, bokeh and dust. Clean Segoe UI 800 captions, word by word with blur-in, one red keyword with red corner marks. A pixel-mosaic transition into a macro world. Voice: Kokoro af_heart at speed 1.05, a balanced pace of about 15 seconds. Warm lo-fi music at 92 BPM, one music stop on the payoff.