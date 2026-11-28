# 02 — Software Detection, Tool Selection & Pipelines

Always run `python scripts/detect_studio_env.py --json` before designing the execution pipeline. Select the strongest available real creative toolchain suited to the project and hardware.

## Primary Application Routing Matrix

| Task Domain | Primary Choice (If Installed) | Strongest Real Alternatives | Strict Fallback Rule |
|---|---|---|---|
| **Motion Graphics, Kinetic Type, HUDs, Compositing** | **Adobe After Effects** (`ae-kumo` / `after-effects` MCP, ExtendScript `.jsx`, `aerender`) + installed VFX plugins (Sapphire, Continuum, RSMB) | **DaVinci Resolve Fusion** (`DaVinciResolveScript` / Fusion macros) or **Blender** Compositor/Grease Pencil | Only use Remotion / Motion Canvas for *data-driven/UI-native* motion—never as a fake slideshow |
| **Multi-Track Editorial, Dialogue, J/L Cuts, Reels/Trailers** | **Premiere Pro** (`premiere-pro` MCP, ExtendScript, MOGRTs) or **DaVinci Resolve** (Python API + Fairlight) | **After Effects** pre-comped timeline + **OpenTimelineIO** (`.otio`) or **Filmora / CapCut** project export | Use `ffmpeg` *only* for transcoding, proxies, muxing, and QC—never as the primary creative editor |
| **Color Grading & Scopes** | **DaVinci Resolve** (Color Page, ACES/RCM, Qualifiers, Power Windows) | **Premiere Pro Lumetri** or **After Effects 32-bpc** (Lumetri / Colorama / Curves + scopes) | Never skip grading on log/flat footage |
| **3D Scenes, Product Visualization, CGI Environments** | **Blender** (`bpy` headless `--background --python` + GUI `.blend`, Cycles / EEVEE Next, Geometry Nodes, `AgX`) | **Cinema 4D** (if installed) | Never substitute CSS 3D boxes or 2D SVG shapes for requested 3D scenes |
| **Audio Mixing, Mastering & Loudness** | **DaVinci Resolve Fairlight** / **Adobe Audition** / **Premiere Essential Sound** | **FFmpeg** precision filtergraphs (`loudnorm`, `sidechaincompress`, `acompressor`, `alimiter`, `equalizer`) | Always measure post-render `ebur128` LUFS & True Peak |

## Controlling Installed Applications Properly

### 1. Adobe After Effects (`ae-kumo` / `after-effects` MCP + ExtendScript + `aerender`)
- **Interactive / Live Session**: Prefer `ae-kumo` (`ae_catalog` -> `ae_do` with `batch.run` for single-undo-group atomic execution, `ae_render_frame` for visual checks) or `after-effects` MCP tools (`create_composition`, `add_text_layer_advanced`, `set_temporal_ease`, `apply_effect`, `render_frame`).
- **Headless / Batch Rendering**: Build or populate `.aep` via ExtendScript (`.jsx`), save the editable `.aep` in `04_PROJECT_FILES/`, and render via `aerender.exe -project <file.aep> -comp <CompName> -output <out.mov>`.
- **Installed Plugin Leverage**: Check `detect_studio_env.py` output for third-party plugins (e.g., **Sapphire** `S_Glow`/`S_BlurMoCurves`, **Continuum** `BCC`, **RSMB** `ReelSmart Motion Blur`) before referencing them in scripts or expressions.

### 2. Premiere Pro (`premiere-pro` MCP + MOGRTs)
- Inspect live bridge health first (`verify_premiere_connection` / `get_premiere_state`).
- Use `premiere-pro` tools for sequence creation, beat-marker placement (`detect_beats`, `add_markers_batch`), dialogue tightening (`plan_silence_review_markers`, `plan_emphasis_zoom_keyframes`), audio ducking (`setup_ducking`), MOGRT handoff (`apply_mogrt_premiere_handoff`), and delivery QC.
- If the Premiere Pro desktop binary is missing on the host, do **not** pretend Premiere tools succeeded—route timeline assembly to Resolve, After Effects, or editable `.otio` + FFmpeg finishing.

### 3. DaVinci Resolve (`DaVinciResolveScript`)
- Check `Resolve.exe` and `fusionscript.dll` / `DaVinciResolveScript.py`.
- Use Python API (`bmd.scriptapp("Resolve")`) for Media Pool ingest, timeline creation, LUT application, and Deliver presets; use `.drp` exports for editable handoff.

### 4. Blender (`bpy` CLI & GUI `.blend`)
- On Windows, Blender is often absent from `PATH` (e.g., `C:\Program Files\Blender Foundation\Blender 4.2\blender.exe` or `4.5`). Always resolve the full binary path from `detect_studio_env.py`.
- Build scenes via clean `bpy` Python scripts (`blender -b -P build_scene.py`), **save the `.blend` file** in `04_PROJECT_FILES/` with packed or relative textures, render multi-frame previews (`-f 1`, `-f 60`) for visual inspection, and only then render the animation sequence (EXR/PNG sequence -> video mux).

### 5. Strategic Code Usage (When Code Is Right)
Code is encouraged when it:
- Automates NLE timelines, expressions, MOGRTs, or Blender `bpy` scene assembly.
- Analyzes beats, transients, silence, loudness (`ebur128`), or scene cuts.
- Generates data-driven visualizations or HUD telemetry composited over real footage/3D renders.
- Transcodes proxies (`ProRes Proxy` / `DNxHR LB` / intraframe H.264) and masters deliverables.

## Hardware-Tier Adaptation Profiles

Adapt render quality, caching, and proxy strategy to the machine reported by `detect_studio_env.py`:

| Hardware Tier | Typical Spec | Production Adaptation |
|---|---|---|
| **Tier A — Constrained / iGPU** | `<= 16 GB RAM` or `<= 4 GB VRAM` (e.g., Ryzen 5600G iGPU, 2 GB VRAM) | Generate `1080p` / `720p` edit proxies for 4K footage; prefer **Blender EEVEE Next** or **Cycles CPU/HIP at 64–128 samples + OIDN** with persistent data off for heavy scenes; render PNG/EXR image sequences instead of direct MP4 so crashes never lose frames; close unused browser/app RAM hogs before `aerender`. |
| **Tier B — Midrange Workstation** | `32 GB RAM`, `6–8 GB VRAM` RTX/Radeon | Native 1080p/4K editing; Cycles GPU `128–256` samples + OIDN; AE multi-frame rendering enabled at 75% RAM cap. |
| **Tier C — Heavy Studio Node** | `64+ GB RAM`, `12+ GB VRAM` | Full 4K/6K ACEScg pipelines, heavy 3D volumetrics/simulations, simultaneous AE + Resolve workflows. |
