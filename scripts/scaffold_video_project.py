#!/usr/bin/env python3
"""
Scaffold a portable, studio-grade video/motion/3D project folder structure
with CREATIVE_BRIEF.md and project_manifest.json without overwriting existing files.
"""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
import sys


SUBDIRS = [
    "01_FOOTAGE/raw",
    "01_FOOTAGE/proxies",
    "01_FOOTAGE/stock_archival",
    "02_AUDIO/vo_dialogue",
    "02_AUDIO/music",
    "02_AUDIO/sfx",
    "02_AUDIO/ambience",
    "03_GRAPHICS_3D/textures_hdris",
    "03_GRAPHICS_3D/3d_assets",
    "03_GRAPHICS_3D/overlays_fonts",
    "04_PROJECT_FILES/ae",
    "04_PROJECT_FILES/premiere",
    "04_PROJECT_FILES/resolve",
    "04_PROJECT_FILES/blender",
    "04_PROJECT_FILES/scripts",
    "05_RENDERS_PREVIEWS/wip",
    "05_RENDERS_PREVIEWS/qc",
    "06_FINAL_DELIVERY/masters",
    "06_FINAL_DELIVERY/social_cuts",
]

BRIEF_TEMPLATE = """# Creative Brief — {project_name}

## 1. Objective & Logline
- **Project**: {project_name}
- **Platform & Aspect Ratio**: [e.g., YouTube Shorts 9:16 1080x1920 / YouTube 16:9 3840x2160]
- **Frame Rate & Duration**: [e.g., 60 fps / 30s]
- **Target Audience**: [Who is watching and what should they feel/do?]

## 2. Visual Direction & Color Palette
- **Style Lane**: [e.g., Cinematic Moody / High-Retention Kinetic / Clean Luxury / Tech HUD]
- **Reference Notes**: [Techniques/pacing studied—never copied frame-for-frame]
- **Color Palette**: [Primary / Accent / Background hex codes & grading look]

## 3. Typography & Caption System
- **Display Font**: [Verified installed font]
- **Body / Caption Font**: [Verified installed font]
- **Caption Behavior**: [Word-pop kinetic / minimal editorial / none]
- **Safe Zones**: [Mobile 9:16 top 10%, bottom 22%, right 14% clear]

## 4. Editorial & Sound Architecture
- **Opening Hook (0–3s)**: [Exact visual + audio interrupt]
- **Beat / Act Map**: [Act 1 -> Act 2 -> Climax -> CTA]
- **Music & Target Loudness**: [-14 LUFS / -1.0 dBTP for web]
- **SFX Layers**: [Whooshes, risers, sub-impacts, UI foley, room tone]

## 5. Selected Software Pipeline & Editable Deliverables
- **Primary Tools**: [After Effects / Blender / DaVinci Resolve / Premiere Pro]
- **Preserved Editable Files**: [`04_PROJECT_FILES/...`]
"""


def scaffold_project(root: Path, project_name: str, force: bool = False) -> dict[str, object]:
    root = root.resolve()
    created_dirs: list[str] = []
    created_files: list[str] = []

    for rel in SUBDIRS:
        target = root / rel
        if not target.exists():
            target.mkdir(parents=True, exist_ok=True)
            created_dirs.append(rel)

    brief_path = root / "CREATIVE_BRIEF.md"
    if not brief_path.exists() or force:
        brief_path.write_text(BRIEF_TEMPLATE.format(project_name=project_name), encoding="utf-8")
        created_files.append("CREATIVE_BRIEF.md")

    manifest_path = root / "project_manifest.json"
    if not manifest_path.exists() or force:
        manifest = {
            "project_name": project_name,
            "created_utc": datetime.now(timezone.utc).isoformat(),
            "structure_version": "1.0",
            "assets": [],
            "editable_projects": [],
            "deliverables": [],
        }
        manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        created_files.append("project_manifest.json")

    return {
        "project_root": str(root),
        "created_dirs": created_dirs,
        "created_files": created_files,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Scaffold a studio video production workspace.")
    parser.add_argument("directory", help="Target project directory path.")
    parser.add_argument("--name", help="Project display name (defaults to directory name).")
    parser.add_argument("--force", action="store_true", help="Overwrite CREATIVE_BRIEF.md and manifest if present.")
    args = parser.parse_args()

    target = Path(args.directory)
    proj_name = args.name or target.name
    result = scaffold_project(target, proj_name, force=args.force)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
