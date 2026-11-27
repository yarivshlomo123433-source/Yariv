---
name: "aziza-in-ad"
description: "Use when Yariv wants Savta Aziza (or any AI presenter from Google Flow/Gemini) inserted into an ad or promo video."
---

# Aziza in an Ad

Combine an AI-generated presenter clip with motion graphics. Reply in Hebrew.

## 1. Sterile Flow prompt (prevents Flow from inventing things)
Ask for: chest-up shot, static locked camera, hands down and out of frame, no props, no phone, no objects, plain solid green screen background, even lighting, she is not wearing green, speaks directly to camera, exact Hebrew line in quotes. Tell him to generate 3-4 takes.

## 2. Getting the clip
Upload to chat or Google Drive (if connected). Never ask him to re-record what can be fixed in edit.

## 3. Edit (ffmpeg / Python)
- Chroma key: `chromakey`/`colorkey` + despill, slight edge blur.
- Hide Flow mistakes: crop to face, place her in a circle/card frame (bank-ad presenter style) so hands and background don't matter, cut bad seconds and cover with graphics or a transition, combine the best parts of several takes.
- Then build the ad around her with the motion-ad-maker approach.

## From a still image only
Cut out background (Adobe remove background only with OK if it costs credits, else local), animate with slide-in, breathing scale, bounce to the beat, speech bubbles. State clearly: the mouth will not move.

## Limits
Cannot remove an object from her hand across frames or create lip sync. Only cropping, covering and hiding.