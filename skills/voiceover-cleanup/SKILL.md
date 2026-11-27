---
name: "voiceover-cleanup"
description: "Use when Yariv sends a voice recording for an ad or video and wants it to sound like a studio voiceover."
---

# Voiceover Cleanup

Turn a phone recording into broadcast-ready narration with ffmpeg (free, local). Reply in Hebrew.

## Recording tips to give before he records
- Small room with fabric (open closet / under a blanket), phone 15-20 cm from mouth, slightly off-axis.
- 2 seconds of silence at the start (noise profile), 2-3 takes per line, smile while speaking.

## Processing chain (ffmpeg)
1. Convert to 48 kHz mono WAV.
2. Noise reduction: `afftdn` (or `arnndn` if a model is available), tuned from the silent lead-in.
3. High-pass ~80 Hz, gentle low-mid cut ~300 Hz if boxy, presence boost ~3-5 kHz, de-ess ~6-8 kHz.
4. Compression (`acompressor`, ratio 3-4:1) and limiter.
5. Optional slight pitch down (max ~1 semitone via `rubberband` or `asetrate`+`atempo`) for a deeper voice. Never more: it sounds robotic.
6. Loudness: `loudnorm` to -16 LUFS for social, -23 LUFS for TV.
7. Pick the best take per line, trim breaths/silences, export WAV + AAC.

## Limits to state honestly
Cannot turn his voice into a different person (woman, old man, celebrity). That needs voice cloning, which isn't available here.