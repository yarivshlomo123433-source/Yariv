# Secret #9 final gate 2: FAIL 6/10 (Dec 10 ~11:15). Fix pass 3 (partial re-render only; timing.json FINAL)
VISUAL (blender-builder):
1. 0.0, 30.4-31.0, 22.5-23.75: remove the broken white rectangles/zigzag at the bottom (broken water/floor plane). Rebuild water: aqua base, roughness 0, coat, ripple bump + meniscus ring, dark reflection of the wall so it reads as liquid. Hide the thin second white wire ending in the air near the plug at 0.0.
2. S4 5.12-5.6: show the contact: the dryer nozzle breaking the water surface, ripple rings, 6-10 drops >=30 px.
3. S11a 19.1-19.5: a turquoise cap (>=40 px) falls from the bottle and hits TEST exactly at 19.35; RESET stays in.
4. S7 10.72-13.77: continuous motion (slow push >=3%/s); no freeze at 12.98-13.77. Counter material: real granite/quartz (no printed circles that look like bubbles) everywhere.
5. S10 17.48-18.9: the chrome faucet from S1/S15 (not the black short one); a clear drop with reflection >=30 px that really falls; a camera move.
6. S14 25.3-25.5: RESET pops out 3 mm in 6 frames with overshoot at 25.44.
7. 15.25-15.75: "7 YEARS" fully in or fully out. "= HAZARD" renders as a box: change the text to "IS A HAZARD" (wording approved: "a dryer without it is a hazard").
8. 30.35-30.6: "SECRET LAB" ends before x 940.
9. 24.1: no burnt highlight stripes on the upper tiles.
SOUND (sound-designer):
10. Paper flaps and soap slides: filtered noise only (paper 2-6 kHz, soap friction 300 Hz-3 kHz), no shared tonal resonances (870/1470/2490 Hz). Every SFX checked against the picture +-0.15 s after the new frames land; splash_in only if the contact is visible (else -16 dB).
PRODUCER: phone file <= 28 MB.
