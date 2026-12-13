# video-replication

Reverse-engineer a reference short video into executable Muse Video prompts — with measured numbers instead of guessed adjectives.

Source: Eric (@LiEvancool), X post 2026-12-07 — https://x.com/LiEvancool/status/2129942885785325971. Ten Douyin viral samples dissected, 23 prompt checks. All Muse limits below are the author's tested claims from Dec 2026; verify against current Muse behavior before relying on them.

Complements `muse-video-prompt-skill` (six-part prompt template, multi-segment stitching, frame verification). Use this skill when you have a reference video to replicate; use muse-video-prompt-skill when writing the prompt itself.

## Core idea

Never hand a video to a multimodal chat and ask "reverse this video's prompt". The model summarizes with adjectives ("gorgeous", "cinematic", "smooth") that a video model cannot execute, so it fills the gaps randomly: face drift, random cuts, unwanted slow motion. Translate everything into camera and physics instructions.

## Translation table: abstract praise → executable instruction

| Abstract word | Write this instead |
|---|---|
| 高级感 / cinematic quality | 35mm depth-of-field falloff, single soft window light, neutral slightly cool white balance, detail kept in shadows, light high-ISO grain |
| 氛围感 / dreamy | Dusk blue-grey window light + 3200K warm bedside lamp, evening breeze moving two strands of hair at the cheek, bokeh light spots in background |
| 绝美 / 精致五官 / 网红脸 | Soft oval face, horizontally spread almond eyes with natural under-eye bags (卧蚕), shallow narrow double eyelids, straight narrow nose bridge, light coral-pink thin lips |
| 动作流畅 / strong tension | Real-time 1x speed, no slow motion, weight landing on the stride, crisp beat then 180° turn with hair flick, fast moves with slight motion blur |
| 超写实 8K / very realistic | Phone front-camera straight-out look, 720p light compression, visible micro-pores on the nose wing, slight handheld breathing drift, no HDR sharpening |

## Step 1 — Measure hard numbers first

Never estimate duration by eye or rhythm by ear; half a second off breaks the cuts and the beat.

Get these four before writing anything:
1. Real resolution, fps, exact duration (`ffprobe`).
2. One continuous shot or multi-cut.
3. Timestamped frame contact sheet (`ffmpeg` extract frames, tile into a grid).
4. Separated audio track with rhythm peaks (BPM and beat timestamps).

Example from the source: a 6s clip measured as 1080×1920, 30fps, exactly 6.0s; audio 120 BPM, 0.50s per beat, +9.9 dB peaks at 2.00s and 4.00s matching two mouse-click outfit changes.

Download: `yt-dlp` works for public X/YouTube videos. Douyin in-app links check fresh cookies and block direct pulls — save the MP4 manually on the phone/computer instead. Never use anyone else's cookies or credentials.

## Step 2 — Read coordinates and real flaws

- Overlay a 10% grid on key frames (ffmpeg `drawgrid`) and read positions as percentages of frame height/width. Example: at 0s the head top sits at ~2% of frame height and the eye line at 26–31%; at 3.5s the head top is at 20% — the tripod never moved, the framing change is the person leaning forward and back.
- Write "fixed camera, no digital zoom" and one constant anchor (e.g. a thin black strap visible on the shoulder) so the model stops drifting the face or clipping limbs.
- Start direction sentences with "all left/right are from the viewer's perspective" to prevent mirrored hands.
- Reverse-engineer imaging flaws to kill the plastic look: high-ISO grain in shadows, slight motion blur on fast hands, uneven blink intervals, which side nose/chin shadows fall on.
- Natural motion order: eyeballs move first, eyelids follow half a beat later, head turns, shoulders follow, hair and clothing lag half a beat.
- First-frame traps (where image-to-video fails most):
  1. The source frame carries a watermark or mosaic sticker (e.g. green mosaic top-right, platform watermark on the last frame) — the model paints it into the whole clip. Regenerate a clean first frame first: an 80–120 word English photography description in Muse Image or Nano Banana Pro, then feed that frame in.
  2. A mid-segment frame can land on a blink. The source case: 5.50s frame was a half-closed-eye blink, 5.43s was clean. Always eyeball every first frame for black screen, closed eyes, or motion blur before uploading.

## Step 3 — Pick a template by shot type

Prompt length is not "more is better" — it depends on the shot.

- **Micro-physiology** (close-up / selfie, one continuous shot ≤10s, micro-expressions, phone front-camera): 1,200–3,500 words. Weight on micro-expression, skin texture, breathing.
- **Strong-verb** (full-body dance, multi-cut, outfit changes, >10s segmented): 500–1,200 words per segment. Weight on body movement and cut rhythm.

Do not copy the close-up texture dump onto a dance clip: attention gets eaten by face detail and the dance shrinks and stiffens, and the beat is lost.

If the first frame has a sticker or you don't want the original face, regenerate a clean first frame (Step 2, trap 1) and run the image-to-video flow with it.

Full copy-paste text for both templates is in the Appendix below.


## Appendix

Agent prompts and templates extracted from the original article are not redistributed here. Source: Eric (@LiEvancool), https://x.com/LiEvancool/status/2129942885785325971

## Step 4 — Five tested Muse pitfalls

1. **Chinese characters in the reference image filename** → upstream HTTP 400, never reaches the queue. Use ASCII letters/digits/underscores only (e.g. `v01_first_frame.png`) and upload image before text.
2. **Single clip hard cap 10s.** A 11s or 15s original forced into one prompt gets fast-forwarded, drops dance steps, or breaks motion. Split into segments ≤10s, preferably at the original's cut points. The next segment starts from the previous segment's last frame, and the subject paragraph is reused word-for-word.
3. **Sound: native audio, but not the original song.** Omit the sound layer and the model invents unfitting music or strange noises; naming a Douyin song title won't reproduce it. Always write an explicit sound layer (quiet clips too: room tone, breathing, no music). For Chinese/Cantonese copyright hits, hold the beat with same-BPM pure rhythm, then paste the original audio in CapCut (剪映) after.
4. **Native quality cap 720p/24fps.** Don't waste prompt weight asking for 4K/60fps from a 4K/60fps original. Write motion rhythm to real seconds, judge by 720p/24fps, upscale in post if needed.
5. **Intense dance + small bag / corner mirrors.** A small handbag teleports and deforms mid-turn; a big corner mirror renders a second, unsynced body. Remove the small bag, avoid big mirror walls; write same-color safety shorts explicitly for spinning skirts.

Rejoin segments: a `list.txt` with `file 'seg1.mp4'` / `file 'seg2.mp4'`, ffmpeg concat demuxer, then align the original audio to the first beat in CapCut.

## When NOT to use this method

- Long Mandarin voiceover / dialogue: Muse's Mandarin pronunciation is weak; long lines come out odd or with drifting lip sync. Use closed-mouth micro-expressions or silent lip movement, then sync Chinese audio separately.
- Over 20s of complex multi-person dance: face, costume, and perspective drift accumulate across 3+ segments. Cut 6–10s highlight slices instead, or hide seams with real cut rhythm.
- Big mirror reflections + complex close-up hand magic: reflections desync, fast finger crossings clip through. Avoid big mirror backgrounds and simplify finger interaction to large body movements.
- Native 4K/60fps commercial delivery: use this to test viral ideas, validate an account, or make animatics; shoot or use a higher-res model for final delivery.

## Tools

- `ffmpeg` / `ffprobe` (already installed, 8.1.2) for measuring, frame extraction, grids, and concat.
- `yt-dlp` (installed in `~/workspace/tools/yt-dlp-venv/`, run `~/workspace/tools/yt-dlp-venv/bin/yt-dlp`) for public-platform reference downloads only. Douyin: save manually. Never paste cookies or credentials.
