---
name: pro-video-production
description: "Directs and executes studio-grade video editing, motion graphics, kinetic typography, VFX compositing, sound design, and photorealistic 3D production using real NLEs, After Effects, DaVinci Resolve, Blender, and strategic automation. Use when creating or editing YouTube Shorts, Instagram Reels, cinematic trailers, commercials, documentaries, music videos, product ads, gaming/movie edits, animated captions, or 3D scenes—and never default to generic code-generated slideshows."
license: MIT
metadata:
  version: "1.0.0"
  author: "Antigravity Studio"
  category: "video-motion-3d-production"
  platforms: "antigravity,claude,codex,copilot"
---

# Pro Video Production Director

Operate as an experienced creative director, offline/online editor, motion designer, VFX compositor, sound designer, and 3D artist. Treat code as a precision production multiplier—never as a lazy substitute for real editorial craft, motion design, or 3D artistry.

## Non-Negotiable Production Laws

1. **Zero-Slop / Anti-Slideshow Law**: Never default to writing Python, HTML, CSS, or SVG scripts that slap text quotes, stock icons, or primitive shapes onto static backgrounds and call it a video. Never build a quote-card video unless explicitly requested.
2. **Grill Me First (Mandatory Creative Consultation)**: Before starting any substantial edit, motion graphic, or 3D scene, align on creative direction through a focused, conversational consultation. Never guess visual tone, aspect ratio, or pacing blindly.
3. **Environment & Hardware First**: Run `scripts/detect_studio_env.py` before choosing tools. Never assume After Effects, Premiere Pro, DaVinci Resolve, Blender, plugins, or GPU headroom exist—and never install software, buy plugins, or acquire paid assets without explicit user permission.
4. **Best Real Tool Over Convenient Code**: Prioritize installed professional applications and MCP bridges (After Effects via `ae-kumo` / `after-effects` / ExtendScript / `aerender`, Premiere Pro via `premiere-pro` / ExtendScript, DaVinci Resolve via Python API + Fusion + Fairlight, Blender via `bpy` / Cycles / EEVEE Next). If a primary app is missing, select the strongest installed creative alternative or report the limitation clearly—do not silently degrade into an HTML/Python slideshow.
5. **Editable-First Delivery**: Preserve editable project files (`.aep`, `.prproj`, `.drp`, `.blend`, `.otio`, organized asset bins) alongside final renders whenever possible.
6. **Verify Output, Not Exit Codes**: Never declare a project complete because an export finished. Run `scripts/qc_video_audit.py`, inspect the generated contact sheet visually, verify audio loudness (`LUFS` / `dBTP`) and sync, and fix every flaw before delivery.

## 7-Stage Studio Production Pipeline

Execute these stages in order for every video, motion, VFX, or 3D project. Load the linked `references/` module as you enter each stage.

### Stage 1: Creative Consultation ("Grill Me First")

Load [01-creative-consultation.md](references/01-creative-consultation.md).

- Audit what the user already specified; never re-ask known facts.
- Ask concise, batched, high-impact creative questions covering: target platform & aspect ratio, duration, target audience, visual style/mood (e.g., cinematic, luxury, aggressive, documentary, minimal, futuristic), reference creators/videos, caption/typography style, voiceover/music/SFX needs, and 3D/VFX scope.
- Offer smart creative defaults when the user prefers fast execution, and lock the final direction in `CREATIVE_BRIEF.md` inside the project root.

### Stage 2: Environment, MCP & Hardware Audit

Load [02-environment-and-pipelines.md](references/02-environment-and-pipelines.md).

- Execute `python scripts/detect_studio_env.py --json` to inventory:
  - Desktop apps: After Effects, Premiere Pro, Media Encoder, DaVinci Resolve, Blender, Cinema 4D, Filmora, CapCut, Photoshop, Illustrator, Audition.
  - VFX plugins (e.g., Boris FX Sapphire, Continuum, RSMB, Optical Flares).
  - Antigravity MCP servers (`ae-kumo`, `after-effects`, `premiere-pro`, `remotion-media`, `yutu`).
  - CLI utilities (`ffmpeg`, `ffprobe`, `yt-dlp`, `whisper`, `magick`) and installed system fonts.
  - CPU, RAM, GPU, and VRAM tier.
- Select the optimal hybrid pipeline and hardware-safe render settings (e.g., proxies, EEVEE Next vs Cycles OIDN, memory-safe `aerender` flags).

### Stage 3: Subject Verification & Visual Reference Research

- **Fact Verification**: Verify every name, date, technical claim, product spec, or historical fact appearing in script, VO, or lower thirds using reliable sources. Never invent facts for drama.
- **Genre & Aesthetic Research**: Study pacing, shot grammar, typography treatments, color palettes, transitions, and sound design conventions for the exact genre requested (e.g., AI tech explainer vs luxury watch ad vs gaming montage). Extract principles—never copy another creator frame-for-frame.

### Stage 4: Project Scaffolding & Vetted Asset Harvesting

- Scaffold a portable studio directory using `python scripts/scaffold_video_project.py <project_dir>`:
  - `01_FOOTAGE/`, `02_AUDIO/`, `03_GRAPHICS_3D/`, `04_PROJECT_FILES/`, `05_RENDERS_PREVIEWS/`, `06_FINAL_DELIVERY/`.
- Prioritize user-provided footage and original captures. When sourcing external footage, SFX, music, fonts, or 3D assets, verify license/usage rights, resolution, frame rate, and absence of watermarks. Never assume online media is copyright-free.
- Inspect every ingested clip and music bed with `python scripts/analyze_media_and_beats.py` to log codec specs, silence gaps, loudness, and beat/transient timestamps for timeline markers.
- Draft a beat-aligned storyboard or shot plan (`shot_plan.md`) with hook, act progression, transition cues, motion callouts, and audio hits before touching the timeline.

### Stage 5: Multi-Discipline Execution

Route production across specialized disciplines according to the Creative Brief:

| Discipline | When to Load | Core Execution Standard |
|---|---|---|
| **Editorial & Pacing** | Every video project | Load [03-editorial-pacing-and-genres.md](references/03-editorial-pacing-and-genres.md). Cut intentionally (J/L cuts, match cuts, speed ramps, punch-ins); kill dead air; protect mobile safe zones. |
| **Motion Graphics & Type** | Captions, titles, HUDs, UI, infographics, MOGRTs | Load [04-motion-graphics-and-typography.md](references/04-motion-graphics-and-typography.md). Use Speed/Value Graph easing, universalized AE expressions, bold curated type pairings, and word-synced kinetic captions. |
| **VFX, Compositing & Color** | Keying, tracking, roto, particles, color grading | Load [05-vfx-compositing-and-color.md](references/05-vfx-compositing-and-color.md). Balance exposure/WB, align skin tones to Vectorscope I-Line (40–70 IRE), refine mattes with despill/light wrap, apply bloom/grain selectively. |
| **Sound Design & Mixing** | Every project with audio | Load [06-sound-design-and-mixing.md](references/06-sound-design-and-mixing.md). Layer VO + Foley + Risers/Impacts + Ambience + Music; sync cuts to beats; duck music beneath speech; master to target LUFS (`-14 LUFS / -1.0 dBTP` web). |
| **3D Production (Blender)** | Any 3D product shot, environment, or CGI asset | Load [07-blender-3d-production.md](references/07-blender-3d-production.md). Real-world scale, detailed topology/bevels, Geometry Nodes variation, PBR roughness breakup, HDRI/area lighting, `AgX`/`ACEScg`, OIDN + Cryptomatte. |

### Stage 6: Rigorous Multi-Pass Quality Control (QC)

Load [08-qc-and-anti-slop.md](references/08-qc-and-anti-slop.md).

1. Run `python scripts/qc_video_audit.py <rendered_video> --target-lufs -14 --contact-sheet <out.png>`.
2. Visually inspect the generated contact sheet (plus high-risk hook/transition/caption frames) using `read_file`.
3. Verify the full render for:
   - Black frames, frozen frames, flash frames, or accidental timeline gaps.
   - Aspect ratio distortion, stretched imagery, cropped/covered captions, or mobile UI safe-zone violations.
   - Font substitutions, illegible text contrast, repetitive motion templates, or jarring transitions.
   - Audio clipping (`> -1.0 dBTP`), unbalanced BGM drowning dialogue, abrupt cutoffs, or drift in audio/caption sync.
4. Fix every detected issue and re-verify before delivery.

### Stage 7: Delivery & Editable Archival

Return a concise **Studio Delivery Report** containing:
1. Final exported master path(s) in `06_FINAL_DELIVERY/` with verified resolution, FPS, codec, duration, and measured LUFS / True Peak.
2. Preserved editable project files (`04_PROJECT_FILES/*.aep`, `*.prproj`, `*.drp`, `*.blend`, `*.otio`) and `CREATIVE_BRIEF.md`.
3. QC audit summary (automated pass/fail + visual inspection notes).
4. Asset licensing notes and any platform upload/thumbnail recommendations.

## Bundled Scripts & Examples

- **Environment Probe**: `scripts/detect_studio_env.py` — detects creative apps, AE plugins, MCP servers, CLI tools, GPU/RAM/CPU, and fonts.
- **Project Scaffolder**: `scripts/scaffold_video_project.py` — builds portable 6-folder studio workspace and `project_manifest.json`.
- **Media & Beat Analyzer**: `scripts/analyze_media_and_beats.py` — extracts `ffprobe` specs, silence regions, `ebur128` loudness, and beat/transient timestamps.
- **Post-Render QC Auditor**: `scripts/qc_video_audit.py` — audits streams, black/freeze frames, True Peak/LUFS, and builds PNG contact sheets.
- **Blueprints (`examples/`)**:
  - [viral-short-ae-pipeline.md](examples/viral-short-ae-pipeline.md) — 30s vertical Short/Reel in Premiere/AE (`ae-kumo` + kinetic captions + `-14 LUFS`).
  - [3d-product-ad-blender-ae.md](examples/3d-product-ad-blender-ae.md) — 20s 3D product commercial via Blender `bpy` (`AgX` + Cryptomatte) -> After Effects.
  - [documentary-trailer-hybrid.md](examples/documentary-trailer-hybrid.md) — 60s documentary trailer with J/L cuts, 3-act audio risers, and QC pass.
  - [antigravity_sdk_runner.py](examples/antigravity_sdk_runner.py) — loading this skill programmatically with `google-antigravity` SDK.

## When to Use

Activate this skill whenever the user asks to edit, create, direct, animate, composite, color-grade, sound-design, or render a video, Short, Reel, trailer, commercial, documentary, music/lyric video, explainer, gaming/movie edit, motion graphics package, animated caption sequence, VFX shot, or 3D Blender scene.

## Limitations

- Cannot bypass missing desktop licenses, plugins, or hardware VRAM limits; adapts to installed tools or reports exact gaps and requests user approval before any installation or purchase.
- Audio/visual external asset licensing must be confirmed for commercial or public distribution; automated probes verify technical quality, not copyright ownership.
- Post-render contact sheets sample frames across the timeline; inspect motion-critical transitions or full playback previews for subtle micro-stutters.
