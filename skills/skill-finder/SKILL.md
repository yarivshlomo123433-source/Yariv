---
name: "skill-finder"
description: "Use before any video, ad, edit or build for Yariv when choosing which skill/style to use: match the task to the best saved skill first, then search skills.sh only if nothing fits."
---

# Skill finder: the right skill for each job

Learned from the benkimball.ai reel (Nov 2026): Claude has a 'find-skills' skill that finds the RIGHT skill for a task instead of using whatever is familiar. The public version searches the open skills directory (skills.sh, `npx skills find <query>`). The reel is a 'comment Skills' DM funnel; we don't need it. Reply to Yariv in Hebrew only, short, tables.

## Order (always)
1. Read the task: what is the video/output, which channel, what did the last 3 on that channel look like.
2. Search Yariv's OWN library first: scan the full skills list (user skills + plugins), and match by what the job is, not by which reel he sent last (see yariv-creative-checklist Step 2b routing table).
3. Pick 1 base style + 1-2 format skills + the always-on ones (honest-pushback, decision-council, hebrew-only-replies). Write in one line why each fits.
3b. Cloud reference libraries (cloned, reviewed, read-only; read the matching SKILL.md, never install their hooks): ECC 'Everything Claude Code' (affaan-m/ECC, MIT, 328 skills + 72 agents for coding work: planning, code review, security, TDD; for Yariv's Claude Code agents and app projects) at /home/claude/tools/gh/ecc; blender-skills (95 Blender skills) at /home/claude/tools/gh/blender-skills. Only the official repos: ECC warns that re-uploads and mirrors may contain malware.
4. Only if nothing saved fits: search skills.sh (WebFetch https://skills.sh/ or WebSearch 'skills.sh <topic>'). In the shell `npx skills find <query>` may be blocked; then use the web.
5. Before suggesting an outside skill: check the source repo, licence, install count, what it runs. Never install it, never run its scripts, never pay, without Yariv's OK. Prefer learning its method into our own skill.

## Cloned GitHub video toolbox (cloud workspace only, /home/claude/tools/gh; security-checked Nov 30 2026, from the princegupta.ai '5 repos' reel)
| tool | repo | licence | use for | note |
|---|---|---|---|---|
| Animate | cth9191/animate | MIT | coded animation in cut paper, crosshatch ink, riso, sketchbook, math (manim-style), pixel, isometric, or a style matched from references | great for Fix in 15 variety and 'why it works' explainers; installs packages at runtime (cloud only) |
| OpenMotion | nexu-io/open-design | Apache-2.0 | rebuild a reference video's shot order, transitions, type and pacing with our own content | pairs with reference-motion-match |
| OpenMontage | calesthio/OpenMontage | AGPL-3.0 | topic to full video pipeline; zero-key path (Piper TTS, stock images, Remotion) | never enable paid providers without Yariv's OK |
| video-use | browser-use/video-use | MIT | edit real talking footage by transcript | needs a paid ElevenLabs key; free fork Moh4696/freecut not yet checked |
| HyperFrames | heygen-com/hyperframes | Apache-2.0 | HTML to video, website to video | already in our toolkit |
p5.brush (acamposuribe/p5.brush, MIT) is installed in /home/claude/tools/p5brush for watercolor and hand-drawn looks.
Rule: anything from GitHub goes only into the cloud workspace, never onto Yariv's computer; star counts in reels are often inflated, so trust licence + activity.

## Outside libraries checked (skillwars.ai '5 free GitHub tools' reel, Dec 1 2026; 'comment PLUGINS' DM funnel)
| tool | verdict |
|---|---|
| Lemo-Opuscar (github.com/lemomo-ai/lemo-opuscar, ~15k stars) | worth it as a STYLE LIBRARY: 98 film styles in 15 categories, each a style prompt + a demo film made in code (Canvas/WebGL, local TTS, own music). Code MIT, but docs/style prompts CC BY-NC 4.0: learn the method, write our own prompts for monetized channels. Gallery: lemomo-ai.github.io/lemo-opuscar. Cloud only, never on Yariv's PC |
| NVIDIA SkillSpector (github.com/NVIDIA/SkillSpector, Apache-2.0) | worth it: scans a skill/repo for malicious patterns before use. Not a sandbox: a clean scan is not proof. Cloning it in the cloud was blocked by the safety check on Dec 1; ask Yariv before retrying |
| Ponytail | real, coding-only (less code). Independent test (JetBrains) measured about 10% lower cost, not the advertised 45%. Not needed for video work |
| FreeLLMAPI | real router of free non-Claude models; needs API keys from many providers. Not relevant |
| Agent Reach | already rejected |

## Lemo-Opuscar style library (cloud copy, Dec 1 2026)
Cloned with Yariv's OK to /home/claude/tools/gh/lemo-opuscar (cloud only). 100 styles in styles/<slug>/STYLE.md (e.g. blueprint, teardown, instruction-manual, iso-infographic, precise-mechanism, microscope, security-xray, thermal-camera, tilt-shift, paper-popup, papercut-red, risograph, swiss-motion, glass-product, white-model, brick-toy, neon-tubes, spy-titles, telestrator, living-screencast). Before picking an edit style, scan this list next to our own skills and choose by what the video shows. Read STYLE.md files as reference only; do NOT run plugin/skills/lemo-opuscar/scripts/setup.sh (it auto-updates itself with git reset --hard and installs packages). Style texts are CC BY-NC: write our own prompts for monetized channels.
Security: NVIDIA SkillSpector installed at /home/claude/tools/ss-venv (run: skillspector scan <folder> --no-llm; scan the skill folder, not a whole repo). Opuscar skill scored 31/100 MEDIUM, CAUTION (chaining: setup script clones and installs) = fine to read, don't execute.

## Variety check (built in)
If the chosen style equals the last video's style on the same channel, swap at least 3 of: proof format, caption style, accent colour, camera move, music, ending.

## In the delivery
One table row per skill used: skill / why it fits this video / what it changed.