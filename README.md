# Pro Video Production Skill

An end-to-end studio-grade skill for **Google Antigravity** (and compatible Agent Skills runtimes) that transforms AI-assisted video work from generic Python/HTML slideshows into real editorial, motion graphics, VFX, sound design, and 3D production.

## Key Capabilities

- **Mandatory Creative Consultation ("Grill Me First")**: Aligns on platform, aspect ratio, pacing, visual direction, typography, references, and sound design before touching a timeline.
- **Hardware & Software Detection**: Probes Adobe After Effects (plus plugins like Boris FX Sapphire/Continuum & RSMB), Premiere Pro, DaVinci Resolve, Blender, CapCut, Filmora, Antigravity MCP servers (`ae-kumo`, `after-effects`, `premiere-pro`, `remotion-media`, `yutu`), CLI tools (`ffmpeg`, `ffprobe`, `yt-dlp`, `whisper`), fonts, RAM, and GPU/VRAM.
- **Anti-Slop & Editable-First Standards**: Prohibits quote-card templates and primitive 3D stand-ins; preserves native `.aep`, `.prproj`, `.drp`, `.blend`, and `.otio` project files.
- **Five Deep Production Disciplines**: Dedicated manuals for Editorial & Genre Pacing, Motion Graphics & Typography, VFX & Color Grading, Sound Design & LUFS Mixing, and Blender 3D (`AgX`/PBR/Geometry Nodes).
- **Automated + Visual QC**: `qc_video_audit.py` checks stream integrity, black/frozen frames, True Peak (`dBTP`), integrated `LUFS`, and outputs a PNG contact sheet for frame inspection.

## Installation

### Global Antigravity Skills Directory

Place or symlink the `pro-video-production` folder inside:

```
C:\Users\ayush\.agents\skills\pro-video-production\
```

### Programmatic Loading via Google Antigravity SDK

```python
from google.antigravity import Agent, LocalAgentConfig

config = LocalAgentConfig(
    skills_paths=[r"C:\Users\ayush\.agents\skills\pro-video-production"]
)
```

See [examples/antigravity_sdk_runner.py](examples/antigravity_sdk_runner.py) for a complete runnable script.

## Helper Scripts

All scripts require only **Python 3.10+** and **`ffmpeg` / `ffprobe`** on `PATH`:

```bash
# 1. Audit local creative apps, plugins, MCPs, GPU, and fonts
python scripts/detect_studio_env.py --json

# 2. Create a portable 6-folder project workspace
python scripts/scaffold_video_project.py ./my-commercial

# 3. Inspect source footage, loudness, silence, and beat timestamps
python scripts/analyze_media_and_beats.py ./02_AUDIO/track.mp3 --beats

# 4. Run full technical QC + generate visual contact sheet after rendering
python scripts/qc_video_audit.py ./06_FINAL_DELIVERY/master.mp4 --target-lufs -14 --contact-sheet ./05_RENDERS_PREVIEWS/qc_sheet.png
```

## Example Prompts

- *"Edit a 30-second viral YouTube Short from these talking-head clips and screen recordings with kinetic captions and beat-synced SFX."*
- *"Build a 20-second photorealistic 3D luxury watch commercial in Blender and composite titles in After Effects."*
- *"Cut a 60-second cinematic documentary trailer from this archival folder with J/L cuts, sound risers, and a filmic grade."*
