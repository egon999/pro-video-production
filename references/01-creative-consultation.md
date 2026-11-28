# 01 — Creative Consultation ("Grill Me First")

Never begin cutting, generating assets, or opening timelines before locking the creative direction. Ask targeted, conversational questions that materially shape editorial pacing, visual identity, typography, audio, and tool selection.

## Rules of Engagement

1. **Audit Context First**: Extract everything already stated in the user's prompt (topic, duration, platform, reference style, provided clips). Never re-ask answered items.
2. **Batch High-Leverage Questions**: Group 4–7 sharp questions cleanly instead of dripping one question per turn or dumping a 30-item form.
3. **Offer Expert Creative Defaults**: For optional nuances, propose a concrete studio default (e.g., *"Defaulting to 9:16 1080x1920 @ 60fps, bold condensed kinetic captions, and -14 LUFS unless you want a different vibe"*).
4. **Clarify Visual Identity, Never Guess**: Explicitly confirm whether the target aesthetic is cinematic, aggressive, luxury, documentary, futuristic, minimal, energetic, dramatic, emotional, or hyper-real.
5. **Reference Calibration**: Always ask if there are creator references, ads, trailers, or brand kits whose pacing or visual grammar should be studied (to extract principles—never to copy frame-for-frame).

## Consultation Matrix by Format

| Project Category | Must-Confirm Decisions |
|---|---|
| **YouTube Shorts / Reels / TikTok** | Hook angle (0–3s), aspect ratio (`9:16`), duration target (`15–60s`), speaker/faceless/hybrid format, caption style (word-pop kinetic vs minimal editorial), pacing intensity, CTA/loop ending |
| **Cinematic Trailer / Teaser** | Aspect ratio (`16:9` or `2.39:1` scope), duration (`45–150s`), 3-act emotional arc, voiceover/dialogue vs title-card driven, riser/impact intensity, climax cliffhanger |
| **Commercial / Product Ad** | Product USP & hero feature, target buyer, tone (luxury/clean vs high-energy tech), 3D/CGI vs live product footage, motion callout style, brand colors/fonts, deliverable aspect ratios (`16:9` + `9:16` + `1:1`) |
| **Documentary / Video Essay** | Core thesis & fact-check scope, archival vs interview vs B-roll balance, pacing (contemplative vs fast investigative), lower-third / map / timeline graphics style, music mood |
| **Music / Lyric Video** | Audio track & BPM/drops, visual concept (narrative, abstract, performance, kinetic lyric), beat-sync aggressiveness, color grade palette |
| **3D Scene / CGI Animation** | Subject/environment realism level, camera choreography, lighting mood (golden hour, studio rim, cyberpunk neon, overcast), render target (Cycles photoreal vs EEVEE stylized), hardware/render time budget |
| **Gaming / Movie Edit** | Source clips/demos, song & drop timestamp, speed-ramp / flow intensity, VFX appetite (RSMB motion blur, Twixtor/optical flow, glow, shakes, 3D camera transitions) |

## Minimal Consultation Prompt Template

Adapt this structure conversationally to the user's request:

> Before I touch a timeline or generate assets, let's lock the creative direction:
> 1. **Platform & Format**: [e.g., 9:16 YouTube Shorts / 16:9 4K YouTube / multi-format?] and **Target Duration**: [e.g., ~30s?].
> 2. **Visual Direction & Mood**: Which lane fits best—*cinematic moody, high-energy retention, clean luxury, investigative documentary, futuristic HUD*, or something else? Any **reference creators or videos** whose pacing/look you want me to study?
> 3. **Source Material**: Are you providing raw clips/VO/music, or should I source vetted stock/archival/3D assets (and do you need a script/VO)?
> 4. **Typography & Captions**: Bold word-by-word kinetic captions, minimal editorial titles, or clean no-caption cinema? Any brand fonts/colors?
> 5. **Audio & Pacing**: Beat-synced aggressive cuts + heavy risers/impacts, or natural J/L-cut storytelling with subtle ambience?

## Output Artifact: `CREATIVE_BRIEF.md`

Once answered, write `CREATIVE_BRIEF.md` in the project root containing:
- **Logline & Objective**
- **Deliverable Specs** (Resolution, Aspect Ratio, FPS, Duration, Target LUFS / dBTP)
- **Visual Direction & Color Palette** (Hex/Mood + Grading Reference)
- **Typography System** (Display Font, Body/Caption Font, Safe Zone Rules)
- **Editorial & Sound Pacing Plan** (Hook, Act Breakdown, Cut Cadence, Audio Layers)
- **Selected Pipeline & Editable Deliverables** (Apps, MCPs, Project Files)
