---
name: "blender-3d-pipeline"
description: "Use when Yariv wants more realistic 3D than our Three.js renders (Fix in 15, ads, products): build the scene in Blender via Blender MCP on his PC or headless bpy, render with Cycles/Eevee."
---

# Blender 3D pipeline (from the firstshot.ai reel, Nov 2026)

Lesson: Claude builds 3D scenes and objects much more realistically when it drives Blender instead of hand-coding WebGL. The bridge is the open-source Blender MCP (github.com/ahujasid/blender-mcp, now 'mcp-for-blender', MIT, ~22k stars): an addon inside Blender opens a local socket, and Claude sends it Python (bpy) to create objects, materials, lights, cameras and renders. The reel's 'comment 3D for the guide' is a DM funnel; we don't need it. Reply to Yariv in Hebrew only, short, tables. Free only.

## When to use Blender vs our Three.js pipeline
| need | use |
|---|---|
| photoreal materials: carpet fibers (hair particles), glass/water refraction, fabric, metal, wood with real reflections | Blender (Cycles) |
| physics: liquids, cloth falling, objects dropping and bouncing, smoke/steam | Blender (simulations) |
| fast iterations, kinetic captions, UI overlays, quick tips | Three.js + HTML (existing) |
| best of both | render the 3D in Blender, add captions/overlays in our HTML layer and mix in ffmpeg |

## Route A (recommended): Blender MCP on Yariv's PC
1. Yariv installs Blender (free, blender.org) and the addon file from the repo (Edit > Preferences > Add-ons > Install).
2. In Claude desktop config add the server: command `uvx`, args `["mcp-for-blender"]` (needs uv installed). In the 3D view press N > MCP tab > Start MCP Server.
3. Claude builds the scene through the MCP tools, checks viewport screenshots, then renders on his GPU (Eevee: seconds per frame; Cycles: better, slower).
4. Never install anything on his PC without his OK; the addon runs Python with full access, use only the official repo.

## Route B: headless in the cloud workspace
`pip install bpy --break-system-packages` (Blender as a Python module). Cycles on CPU only: OK for stills and short shots, too slow for full 16 s films at high quality. Test one frame first and report the time per frame honestly.

## Proof it scales to a short film (damianodesu reel, Dec 2026)
A cinematic dark-room scene (desk, laptop, two characters, animation, light beams) was built entirely by Claude Code driving Blender: "I never opened Blender". The creator's own face was composited in with Higgsfield (paid, sponsored #HiggsfieldCreator): we skip that part. The skill is only offered via a 'comment SKILL' DM funnel, no public repo: our pipeline already covers it.
Story device worth reusing: give objects/tools a personality and a conflict (two AIs fighting on one desk). For Fix in 15: the wrong fix vs the right fix as two characters on the counter.

## Yariv's machine (Dec 2026)
Gaming laptop with RTX 4050 and Blender installed. Default: Claude writes the bpy script in the cloud, Yariv runs it locally. Eevee for daily episodes, Cycles only for special ones. First step: a 3-second Eevee test scene to measure seconds per frame before planning episodes around it.

## Reference library: blender-skills (omar.xdev reel, Dec 1 2026)
github.com/arjun988/blender-skills: MIT, about 5.4k stars, 95 Blender skills written as Markdown only (no scripts to run, only a website config). Security check passed; cloned to the cloud at /home/claude/tools/gh/blender-skills/.claude/skills/. Its 'senior 3D artist' flow: plan the job (blender-director), then build props (prop-artist, set-dressing), then light (lighting), then render (rendering), then review (qa-review). Before writing any Blender script, read the matching SKILL.md files there and follow their numbers. Most useful for Fix in 15: lighting, materials, realistic-style, camera-cinematography, prop-artist, set-dressing, rendering, physics-sim, cloth-sim, vfx-fx, qa-review. Its 'references/mcp-tools.md' assumes Blender MCP on the PC; for our route (Claude writes a bpy script, Yariv runs it) take the method and values, not the MCP calls. The reel's 'comment BLENDER' is a DM funnel; the repo is public.

## Voxel character in real footage (drillup.io reel, Dec 1 2026)
A mascot built only from small bevelled cubes (body grid with two empty cubes as eyes, cube hands and feet) stands on a real laptop keyboard: shallow depth of field, contact shadow, warm light matched to the plate, serif italic cinematic subtitles. Promo for their skill via a 'comment EVOLVE' DM funnel; we don't need it. How we build it: Blender array of cubes (bevel 2 mm, satin copper material) parented to a rig of empties for limbs; plate = a photo/video Yariv shoots, camera solved with Blender's free Motion Tracking; shadow catcher on the surface; render character + shadow as a transparent pass and comp over the plate. Use for a channel mascot or a product character. Cubes can scatter and rebuild (the 'evolve' moment).

## Caption layer in Blender (drawer episode, Dec 1 2026)
In-scene 3D captions are rendered as a SEPARATE transparent pass from the same .blend: every scene mesh is_holdout=True and visible_shadow=False, wall/floor is_shadow_catcher=True, film_transparent, 32 samples. Words hide behind real objects, and a text fix costs minutes, not a full re-render. Preview layouts first in the cloud with bpy 5.2.3 (/home/claude/tools/bpy-venv) at 270x480, 8 samples. Dark lacquer text reads on beige walls; one hero word in the accent colour.

## Build checklist (either route)
- Real scale (1 unit = 1 m), HDRI or area lights + one key light, depth of field on the camera.
- Procedural materials with imperfections (roughness variation, bump, dust).
- Keyframe everything from a timed shot list (same structure as fix-in-15-episode).
- Render PNG sequence with transparent or plain background, then composite captions/3D type in our HTML layer, mix audio, run motion-craft-laws gates.