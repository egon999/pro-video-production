# 08 — Quality Control & Anti-Slop Checklist

A render finishing with exit code `0` means nothing until both automated diagnostics and human-equivalent visual inspection pass.

## Slop vs. Studio Standard Rejection Table

Reject and redo your own output immediately if it resembles the left column:

| Failure Mode (REJECT) | Studio Production Standard (PASS) |
|---|---|
| Python/HTML/CSS slideshow of quoted text over blurred stock photos | Real NLE / AE / Blender composition with purposeful B-roll, visual progression, and layered motion |
| Primitive 3D cubes/cylinders/cones pretending to be architecture or trees | Detailed beveled geometry, Geometry Nodes variation, PBR roughness breakup, HDRI + area lighting, `AgX` |
| Generic `Arial` / `Roboto` centered text with zero hierarchy | Curated display/body type pairing, deliberate tracking/weight contrast, readable strokes/shadows, safe-zone compliance |
| Linear robotic keyframes moving whole UI blocks at once | Speed/Value Graph easing, overshoot/settle, staggered choreography, motion continuity |
| Transition effects (`zoom/glitch/spin`) slapped on every clip boundary | Clean intentional cuts + J/L cuts + selective motivated transitions on act/beat shifts |
| Flat ungraded log footage or blown-out fake-HDR orange skin | Balanced exposure/WB, skin tones on Vectorscope I-Line (`40–70 IRE`), consistent shot-matched grade |
| Unmixed music drowning dialogue or abrupt audio silence/clipping | 5-layer mix, ducked music beneath speech, micro-fades, verified `-14 LUFS` / `<= -1.0 dBTP` |
| Only flattened MP4 delivered with scripts deleted | Preserved editable `.aep` / `.prproj` / `.drp` / `.blend` / `.otio` + organized asset folders |

## Mandatory Post-Render QC Protocol

### Pass 1: Automated Technical Audit (`scripts/qc_video_audit.py`)
Run:
```bash
python scripts/qc_video_audit.py <output_video> --target-lufs -14 --contact-sheet <qc_sheet.png>
```
Verify:
- **Container & Streams**: Exact requested resolution (e.g., `1080x1920` or `3840x2160`), constant expected FPS (`24` / `30` / `60`), square pixels (`SAR 1:1`), `yuv420p` (or ProRes/master spec), valid audio stream (`48 kHz` stereo).
- **Black / Freeze Frame Scan**: Zero unintended black frames (`blackdetect`) or frozen/stalled frames (`freezedetect`).
- **Audio Engineering**: Integrated loudness within `±1.5 LU` of target (e.g., `-14 LUFS` for YouTube/Shorts/Reels), **True Peak `<= -1.0 dBTP`** (zero clipping).

### Pass 2: Visual Frame & Contact Sheet Inspection
1. Open the generated `qc_sheet.png` with `read_file`.
2. Also extract and inspect `1:1` full-res PNGs of:
   - Frame `0.2s` (the hook / first impression).
   - 2–3 dense kinetic caption / lower-third frames (verify font rendering, no missing glyphs, zero safe-zone overlap).
   - 1–2 complex VFX / 3D / transition frames (check keying edges, compositing seam, color consistency).
   - Final `0.5s` end-card / CTA frame.

### Pass 3: Editorial & Creative Self-Critique
Ask brutally before declaring done:
- Does the first 2 seconds earn attention without explaining itself?
- Are there any dead pauses, awkward cut jumps, stretched images, or repetitive visual beats?
- Does every sound effect match an on-screen visual event?
- Would a paying commercial client or experienced YouTube/cinema editor respect this output?

If any item fails, fix the source project (`.aep` / `.prproj` / `.drp` / `.blend` / timeline), re-render, and re-run QC.
