# Blueprint 2 — 20s Photorealistic 3D Product Commercial (Blender + After Effects)

Demonstrates building a studio-lit 3D commercial using **Blender `bpy`** (real geometry, PBR roughness breakup, HDRI + area softboxes, `AgX`, Cryptomatte) composited with typography and sound design in **After Effects**.

## Hardware-Aware Pipeline Choice
For Tier A hardware (e.g., `14–16 GB RAM`, `2 GB VRAM` iGPU):
- Use **Blender 4.5** via `blender -b -P build_hero_watch.py`.
- Render `1920x1080` **PNG/EXR sequence** using **EEVEE Next (Raytraced GI)** for rapid iteration previews, or **Cycles CPU/HIP at `96` samples + OpenImageDenoise (`OIDN`)** for final glass/metallic caustics—never 4096-sample 4K frames that OOM the host.

## Stage 5 — Blender 3D Craft Rules (`build_hero_watch.py`)
1. **Real-World Scale (`1u = 1m`)**: Hero timepiece modeled at `0.042m` case diameter with chamfered lugs (`Bevel` modifier `segments=4, width=0.0004`), sapphire crystal (`IOR 1.77`, `Transmission 1.0`, `Roughness 0.015`), knurled crown, and brushed titanium housing.
2. **PBR Roughness Breakup**: Brushed metal uses anisotropic/directional noise mapped to `Roughness` (`0.18–0.34`) and subtle micro-bump (`distance=0.0002`). Matte studio pedestal clamped to linear albedo `0.04` (never `0.0`).
3. **Photometric Studio Lighting**:
   - Subtle studio `.exr` HDRI (`strength 0.35`) for natural specular reflections.
   - Two large **Area Lights** (overhead softbox strip `4000K` + rim kicker `6500K`) sculpted to trace clean metallic highlights across the bezel.
4. **Camera & `AgX` Color Management**:
   - `85mm` macro lens, `f/2.8` Depth of Field focused on an animated Empty tracking the dial, smooth Bezier arc dolly (`frame 1 -> 120`).
   - `view_transform = 'AgX'`, `look = 'AgX - Medium High Contrast'`.
5. **Save Editable `.blend` & Preview First**:
   - Save `04_PROJECT_FILES/blender/hero_watch.blend`.
   - Render single preview frames (`-f 1`, `-f 60`, `-f 110`) and inspect via `read_file` before rendering the full sequence.

## Stage 5B — After Effects Finish & Sound Design
- Import PNG/EXR sequence into After Effects (`ae-kumo` / `.jsx`).
- Add `Cormorant Garamond` + tracked uppercase `Inter` spec callouts anchored to 2D-tracked feature points with clean `1px` leader lines.
- Layer metallic watch tick foley, low silk whooshes on camera whips, sub-bass bloom on brand lockup, and master to `-14 LUFS / -1.0 dBTP`.
- Save `04_PROJECT_FILES/ae/watch_commercial_comp.aep` and run `qc_video_audit.py`.
