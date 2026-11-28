# 05 — VFX, Compositing & Color Grading

VFX and color must integrate elements into a single believable photographic world. Never layer heavy effects over uncalibrated footage.

## Color Correction & Grading Pipeline

Always grade in strict order—never jump straight to creative LUTs:

### Step 1: Color Management & Technical Transform
- Identify source gamma/gamut (Rec.709, S-Log3, C-Log, V-Log, Apple Log, Blender `AgX`/`ACEScg`).
- Apply proper Color Space Transform (CST) or input LUT first so downstream wheels behave predictably.

### Step 2: Primary Balance (Scopes Over Eyeballs)
- **Waveform / Parade**: Set black point cleanly above crushing (`~2–5 IRE` unless intentional noir silhouette) and roll off highlights smoothly below `95–100 IRE` without hard clipping.
- **White Balance**: Neutralize gray/white references on RGB Parade before adding creative warmth or coolness.
- **Skin Tone Integrity**: Open the **Vectorscope with Skin Tone Indicator (I-Line)**. Isolate talent skin temporarily with a mask/qualifier; confirm skin hues sit along or parallel to the I-Line (`~10:30–11:00` angle) and luminance stays roughly `40–70 IRE` (adjusted naturally for complexion and scene lighting).

### Step 3: Shot Matching
- Match exposure, contrast, and shadow tint across adjacent cuts in the same scene so cuts feel continuous.

### Step 4: Creative Look (Selective & Tasteful)
- Split-toning (subtle cool shadows / warm skin highlights), gentle filmic S-curve, localized vignette (`-0.3` to `-0.7` stops feather-wide) to guide the eye.
- **Strict Bans**: Avoid crushed muddy blacks, neon radioactive skin, blown-out fake "HDR" sharpening halos, and over-saturated teal-and-orange clichés.

## VFX & Compositing Standards

### 1. Chroma Keying (Green / Blue Screen)
- **Dual-Pass Matte Strategy**: Pull a clean *Core Matte* (solid interior) separately from a soft *Edge Matte* (hair/motion blur detail), rather than cranking one aggressive threshold that eats edges.
- **Despill**: Remove green/blue bounce contamination on skin, hair, and clothing edges before color matching foreground to background.
- **Light Wrap**: Composite subtle blurred background luminance (`3–8%` additive/screen) around foreground edges so the subject sits *inside* the new environment rather than pasted on top.

### 2. Rotoscoping & Tracking
- **Planar Tracking (Mocha AE / Resolve Planar Tracker)**: Prefer planar tracking for screens, signs, walls, and product labels; apply corner-pin + matching motion blur + subtle screen glare reflection so replacements look physical.
- **3D Camera Tracking**: Place 3D text/HUDs/CGI assets on tracked ground/wall nulls with matching focal length, shadow catchers, and depth blur.
- **Rotoscoping**: Use spline/Roto Brush matte refinement with `1–3px` feathering and edge chatter suppression; check matte alpha channel directly before compositing.

### 3. Atmospheric Polish (Use Selectively)
- **Glow & Bloom**: Threshold high-intensity highlights only (`Sapphire S_Glow`, AE `Glow` stacked wide+tight, or Blender `Fog Glow`)—never smear midtones into milky fog.
- **Film Grain & Lens Imperfections**: Apply subtle fine grain (`1.5–4%`) *after* compositing CGI/graphics onto live plates so digital layers share the exact noise floor as camera footage. Use microscopic chromatic aberration (`0.5–1.5px` edge radial) sparingly on cinematic/3D shots.
