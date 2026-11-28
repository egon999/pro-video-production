# 07 — Professional 3D Production & Blender Workflows

Reject primitive stand-ins completely. Never pass off cylinders-and-cones as trees, untextured cubes as buildings, or raw flat shaders as cinematic 3D.

## Anti-Primitive 3D Standards

- **Silhouette & Secondary Detail**: Every hero and mid-ground asset must have believable proportions, beveled edges (`Bevel` modifier or shader bevel so edges catch specular highlights), structural fasteners/seams, and organic irregularity.
- **Organic Assets (Trees, Rocks, Foliage, Terrain)**: Build multi-level branching trunks, varied leaf cards/clusters with translucency (`SSS`/Transmission), displaced bark/rock normal maps, and Geometry Nodes instancing with per-instance scale, rotation, and hue variation.
- **When Procedural Isn't Enough**: If hero characters, vehicles, or intricate props exceed what `bpy` procedural modeling can convincingly deliver within scope, use properly licensed high-detail meshes/HDRIs/PBR packs (e.g., user assets, Poly Haven CC0, vetted studio libraries) rather than crude geometric approximations.

## Scene Architecture & Real-World Scale

1. **Metric Precision**: Build at `1 Blender unit = 1 meter`. Cycles light attenuation ($1/d^2$), depth of field, and volumetric scatter only behave physically at real-world scale.
2. **Collection Hierarchy**: Organize every `.blend` cleanly into `00_CAMERAS`, `01_LIGHTING_HDRI`, `02_HERO_ASSETS`, `03_ENVIRONMENT`, `04_FX_SIMS`, `99_REF`.
3. **Preserve `.blend`**: Always save the editable `.blend` file inside `04_PROJECT_FILES/` with relative/packed textures before rendering previews or sequences.

## PBR Materials & Surface Realism

Use **Principled BSDF** (Metallic/Roughness workflow) with physical constraints:
- **Albedo Discipline**: Clamp diffuse base colors between `0.02` (deepest charcoal/soot—never `0.0`) and `0.80` (brightest snow/chalk—never `1.0`) in linear space.
- **Roughness Breakup (Critical)**: Never leave roughness at a uniform single float. Multiply subtle procedural `Noise` / `Musgrave` / smudge maps (`ColorRamp` mapped to realistic ranges like `0.15–0.42` for brushed metal or `0.45–0.75` for matte plastic) into `Roughness`.
- **Correct Color Space on Maps**: Set `Base Color` / `Emission` textures to `sRGB`; set `Roughness`, `Metallic`, `Normal`, `Bump`, and `Displacement` maps strictly to **`Non-Color`**.
- **Subsurface Scattering (SSS)**: Enable subtle `Subsurface Weight` for wax, skin, marble, leaves, and frosted plastics.

## Photometric Lighting & Camera Craft

- **HDRI + Key/Fill/Rim**: Use a high-dynamic-range `.exr` HDRI for realistic ambient bounce and reflections, shaped by physical **Area Lights** (softbox/strip reflections) and optional gobo texture projections (`Noise`/image masked emission) for dappled light. Avoid harsh default point lights.
- **Atmospherics**: Use subtle localized `Principled Volume` (low density `0.005–0.03`, positive anisotropy `0.4–0.65`) or Z-depth haze in Compositor for depth separation.
- **Camera**: Set realistic focal lengths (`24–35mm` environmental scale, `50–85mm` product/portrait hero), physical **Depth of Field** focused on an Empty target, subtle damped camera ease (never robotic linear pans), and shutter-accurate Motion Blur (`0.5` shutter).

## Color Management & Render Strategy

- **Color Management**: Set View Transform to **`AgX`** (Blender 4.x default—superior highlight roll-off without neon clipping; use `AgX - Medium High Contrast` or `Punchy` look) or **`ACEScg`** for multi-app VFX pipelines.
- **Hardware-Aware Engine Selection**:
  - **Cycles + OpenImageDenoise (OIDN)**: Preferred for photoreal hero shots, glass, caustics, and architectural/product accuracy. Enable **Cryptomatte** (Object/Material) and render to **16-bit half-float MultiLayer EXR** or **PNG sequence** first, then assemble to video.
  - **EEVEE Next** (Blender 4.2+ raytraced GI): Ideal on constrained iGPU/2GB VRAM hardware (`<= 16 GB RAM`) for fast motion graphics, stylized 3D, or multi-minute animations—enable raytracing, soft shadows, and ambient occlusion.
- **Compositor Pass**: Add restrained `Glare (Fog Glow)` on bright speculars/emissions, microscopic lens dispersion (`0.002–0.006`), and subtle grain before encoding.
- **Inspect Before Full Render**: Always render and visually inspect `frame_001` + mid-action keyframe (`render_preview.png` via `read_file`) before committing to a full frame sequence.
