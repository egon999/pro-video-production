# Blueprint 1 — 30s High-Retention Vertical Short (After Effects + Beat Sync)

Demonstrates how to turn raw talking-head footage + screen captures + music bed into a studio-grade `9:16` (`1080x1920`, `60fps`) YouTube Short / Instagram Reel without falling back to a Python/HTML slideshow.

## Stage 1 — Creative Consultation Summary
- **Format**: `9:16` (`1080x1920`), `60fps`, `28–32s`
- **Visual Lane**: High-energy tech creator (dark slate + electric cyan `#00F0FF` accent + punchy yellow keyword pops)
- **Typography**: `Montserrat ExtraBold` (verified installed) for kinetic captions; `JetBrains Mono` for UI metric callouts
- **Safe Zones**: Captions centered in `y: 1100–1380` (above bottom `22%` UI overlay, clear of right `14%` action rail)

## Stage 2 — Environment Audit
Run `python scripts/detect_studio_env.py --json`:
- Detected **Adobe After Effects 2025** + `aerender.exe` + **Boris FX Sapphire** + **RSMB v6** + `ae-kumo` / `after-effects` MCP + `ffmpeg`.
- Selected Pipeline: **After Effects** (`ae-kumo` `batch.run` / ExtendScript `.jsx` + `aerender`) + `analyze_media_and_beats.py` + `qc_video_audit.py`.

## Stage 3 & 4 — Scaffolding & Beat Analysis
```bash
python scripts/scaffold_video_project.py ./projects/ai-workflow-short
python scripts/analyze_media_and_beats.py ./projects/ai-workflow-short/01_FOOTAGE/raw/a_roll.mp4
python scripts/analyze_media_and_beats.py ./projects/ai-workflow-short/02_AUDIO/music/bed.mp3 --beats --markers-out ./projects/ai-workflow-short/04_PROJECT_FILES/scripts/beat_markers.json
```

## Stage 5 — Execution (Real AE Timeline, Not Slides)
1. **Dead-Air Removal & Hook (`0.0s–2.5s`)**:
   - Trim silence segments identified by `analyze_media_and_beats.py` (`silence_segments`).
   - Start mid-sentence on frame 0 with a `100% -> 114%` Speed-Graph punch-in + subtle `S_Glow` flash + `whoosh_in.wav` + `sub_hit.wav`.
2. **2–3s Visual Stimulus Cadence**:
   - Alternate A-roll (`100%` / `116%` punch-in), tracked UI screen captures with `3D` subtle `12deg` perspective tilt + drop shadow + animated cursor highlight, and real B-roll overlays.
   - Apply **RSMB** (or AE Pixel Motion Blur) to fast scale/pan transitions.
3. **Word-Synced Kinetic Captions**:
   - Generate `1–3` word chunks timed to actual speech onset.
   - Apply Speed Graph ease (`80%` incoming velocity influence) + subtle damped overshoot expression (`amp=0.035`), `4px` dark outer stroke, and soft drop shadow (`opacity 75%`).
4. **5-Layer Sound Mix & Mastering**:
   - Bus A1 VO compressed & normalized; Bus A2 UI clicks on screen callouts; Bus A3 whooshes/riser into `12s` pivot; Bus A5 music bed ducked `-14 dB` under speech.
   - Export editable `04_PROJECT_FILES/ae/ai_workflow_short.aep` + master `06_FINAL_DELIVERY/masters/short_master.mp4` (`-14 LUFS`, `<= -1.0 dBTP`).

## Stage 6 — Post-Render QC
```bash
python scripts/qc_video_audit.py ./projects/ai-workflow-short/06_FINAL_DELIVERY/masters/short_master.mp4 --target-lufs -14 --contact-sheet ./projects/ai-workflow-short/05_RENDERS_PREVIEWS/qc/short_qc.png
```
Inspect `short_qc.png` + individual hook (`0.2s`), dense caption (`14.0s`), and end frames via `read_file` before delivery.
