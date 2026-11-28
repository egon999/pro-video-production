#!/usr/bin/env python3
"""
Detect installed creative software, VFX plugins, CLI media tools, Antigravity MCP servers,
system fonts, and hardware capacity for studio video/motion/3D pipeline routing.

Strictly read-only. Never installs packages or modifies system state.
"""

from __future__ import annotations

import argparse
import glob
import importlib.util
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


CURATED_STUDIO_FONTS = [
    "Montserrat",
    "Inter",
    "Bebas Neue",
    "Anton",
    "Poppins",
    "Space Grotesk",
    "Playfair Display",
    "Cormorant Garamond",
    "JetBrains Mono",
    "IBM Plex Sans",
    "Oswald",
    "Syne",
    "DM Sans",
    "Futura",
    "Helvetica Neue",
]


def _run_cmd(cmd: list[str], timeout: int = 10) -> str:
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            encoding="utf-8",
            errors="replace",
        )
        return (proc.stdout or "").strip()
    except Exception:
        return ""


def detect_hardware() -> dict[str, Any]:
    system = platform.system()
    info: dict[str, Any] = {
        "os": system,
        "os_release": platform.release(),
        "arch": platform.machine(),
        "cpu_cores_logical": os.cpu_count() or 1,
        "cpu_name": platform.processor() or "Unknown",
        "ram_gb": None,
        "gpus": [],
        "hardware_tier": "tier_a_constrained",
    }

    if system == "Windows":
        ps = (
            "$cs = Get-CimInstance Win32_ComputerSystem; "
            "$cpu = (Get-CimInstance Win32_Processor | Select-Object -First 1).Name; "
            "$gpus = Get-CimInstance Win32_VideoController | ForEach-Object { "
            "[PSCustomObject]@{ name = $_.Name; vram_mb = [math]::Round($_.AdapterRAM / 1MB) } }; "
            "[PSCustomObject]@{ cpu = $cpu; ram_gb = [math]::Round($cs.TotalPhysicalMemory / 1GB, 1); gpus = @($gpus) } | ConvertTo-Json -Compress"
        )
        raw = _run_cmd(["powershell", "-NoProfile", "-Command", ps], timeout=12)
        if raw:
            try:
                parsed = json.loads(raw)
                info["cpu_name"] = (parsed.get("cpu") or info["cpu_name"]).strip()
                info["ram_gb"] = parsed.get("ram_gb")
                gpus = parsed.get("gpus") or []
                if isinstance(gpus, dict):
                    gpus = [gpus]
                info["gpus"] = gpus
            except json.JSONDecodeError:
                pass
    elif system == "Darwin":
        mem_bytes = _run_cmd(["sysctl", "-n", "hw.memsize"])
        if mem_bytes.isdigit():
            info["ram_gb"] = round(int(mem_bytes) / (1024**3), 1)
        cpu_brand = _run_cmd(["sysctl", "-n", "machdep.cpu.brand_string"])
        if cpu_brand:
            info["cpu_name"] = cpu_brand
        sp_gpu = _run_cmd(["system_profiler", "SPDisplaysDataType", "-json"], timeout=12)
        if sp_gpu:
            try:
                data = json.loads(sp_gpu)
                for item in data.get("SPDisplaysDataType", []):
                    info["gpus"].append(
                        {
                            "name": item.get("sppci_model", "Apple GPU"),
                            "vram_mb": item.get("spdisplays_vram", "Shared"),
                        }
                    )
            except json.JSONDecodeError:
                pass
    else:
        meminfo = Path("/proc/meminfo")
        if meminfo.exists():
            for line in meminfo.read_text(errors="replace").splitlines():
                if line.startswith("MemTotal:"):
                    kb = int(line.split()[1])
                    info["ram_gb"] = round(kb / (1024**2), 1)
                    break
        nvidia = _run_cmd(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader,nounits"])
        if nvidia:
            for line in nvidia.splitlines():
                parts = [p.strip() for p in line.split(",")]
                if len(parts) == 2:
                    info["gpus"].append({"name": parts[0], "vram_mb": int(parts[1])})

    ram = float(info["ram_gb"] or 0)
    max_vram = 0
    for gpu in info["gpus"]:
        vram = gpu.get("vram_mb")
        if isinstance(vram, (int, float)):
            max_vram = max(max_vram, int(vram))

    if ram >= 48 and max_vram >= 10000:
        info["hardware_tier"] = "tier_c_studio"
    elif ram >= 24 and max_vram >= 5500:
        info["hardware_tier"] = "tier_b_midrange"
    else:
        info["hardware_tier"] = "tier_a_constrained"

    return info


def _glob_existing(patterns: list[Path]) -> list[str]:
    found: list[str] = []
    seen: set[str] = set()
    for pat in patterns:
        for match in sorted(glob.glob(str(pat))):
            if match not in seen and Path(match).exists():
                found.append(match)
                seen.add(match)
    return found


def detect_creative_apps() -> dict[str, Any]:
    system = platform.system()
    apps: dict[str, list[str]] = {
        "after_effects": [],
        "aerender": [],
        "premiere_pro": [],
        "media_encoder": [],
        "davinci_resolve": [],
        "blender": [],
        "cinema_4d": [],
        "photoshop": [],
        "illustrator": [],
        "audition": [],
        "capcut": [],
        "filmora": [],
        "obs_studio": [],
    }

    if system == "Windows":
        pf = Path(os.environ.get("ProgramFiles", r"C:\Program Files"))
        local_app = Path(os.environ.get("LOCALAPPDATA", ""))
        roaming_app = Path(os.environ.get("APPDATA", ""))

        apps["after_effects"] = _glob_existing(
            [pf / "Adobe" / "Adobe After Effects *" / "Support Files" / "AfterFX.exe"]
        )
        apps["aerender"] = _glob_existing(
            [pf / "Adobe" / "Adobe After Effects *" / "Support Files" / "aerender.exe"]
        )
        apps["premiere_pro"] = _glob_existing(
            [pf / "Adobe" / "Adobe Premiere Pro *" / "Adobe Premiere Pro.exe"]
        )
        apps["media_encoder"] = _glob_existing(
            [pf / "Adobe" / "Adobe Media Encoder *" / "Adobe Media Encoder.exe"]
        )
        apps["photoshop"] = _glob_existing(
            [pf / "Adobe" / "Adobe Photoshop *" / "Photoshop.exe"]
        )
        apps["illustrator"] = _glob_existing(
            [pf / "Adobe" / "Adobe Illustrator *" / "Support Files" / "Contents" / "Windows" / "Illustrator.exe"]
        )
        apps["audition"] = _glob_existing(
            [pf / "Adobe" / "Adobe Audition *" / "Adobe Audition.exe"]
        )
        apps["davinci_resolve"] = _glob_existing(
            [pf / "Blackmagic Design" / "DaVinci Resolve" / "Resolve.exe"]
        )
        apps["blender"] = _glob_existing(
            [
                pf / "Blender Foundation" / "Blender *" / "blender.exe",
                local_app / "Programs" / "Blender Foundation" / "Blender *" / "blender.exe",
            ]
        )
        apps["cinema_4d"] = _glob_existing(
            [pf / "Maxon Cinema 4D *" / "Cinema 4D.exe"]
        )
        apps["capcut"] = _glob_existing(
            [
                local_app / "CapCut" / "Apps" / "CapCut.exe",
                local_app / "CapCut" / "CapCut.exe",
            ]
        )
        apps["filmora"] = _glob_existing(
            [
                local_app / "Wondershare" / "Wondershare Filmora*" / "Wondershare Filmora*.exe",
                local_app / "Wondershare" / "Wondershare Filmora" / "*" / "Wondershare Filmora.exe",
                pf / "Wondershare" / "Wondershare Filmora*" / "Wondershare Filmora*.exe",
            ]
        )
        apps["obs_studio"] = _glob_existing(
            [pf / "obs-studio" / "bin" / "64bit" / "obs64.exe"]
        )
        _ = roaming_app
    elif system == "Darwin":
        app_dir = Path("/Applications")
        apps["after_effects"] = _glob_existing([app_dir / "Adobe After Effects *" / "Adobe After Effects *.app"])
        apps["aerender"] = _glob_existing([app_dir / "Adobe After Effects *" / "aerender"])
        apps["premiere_pro"] = _glob_existing([app_dir / "Adobe Premiere Pro *" / "Adobe Premiere Pro *.app"])
        apps["media_encoder"] = _glob_existing([app_dir / "Adobe Media Encoder *" / "Adobe Media Encoder *.app"])
        apps["davinci_resolve"] = _glob_existing([app_dir / "DaVinci Resolve" / "DaVinci Resolve.app"])
        apps["blender"] = _glob_existing([app_dir / "Blender.app" / "Contents" / "MacOS" / "Blender"])
        apps["cinema_4d"] = _glob_existing([app_dir / "Maxon Cinema 4D *" / "Cinema 4D.app"])
        apps["capcut"] = _glob_existing([app_dir / "CapCut.app"])
        apps["obs_studio"] = _glob_existing([app_dir / "OBS.app"])
    else:
        for key, binary in [
            ("blender", "blender"),
            ("davinci_resolve", "resolve"),
            ("obs_studio", "obs"),
        ]:
            resolved = shutil.which(binary)
            if resolved:
                apps[key].append(resolved)
        if Path("/opt/resolve/bin/resolve").exists():
            apps["davinci_resolve"].append("/opt/resolve/bin/resolve")

    # Add PATH fallback for blender if missed
    which_blender = shutil.which("blender")
    if which_blender and which_blender not in apps["blender"]:
        apps["blender"].append(which_blender)

    return apps


def detect_plugins() -> list[dict[str, str]]:
    found: list[dict[str, str]] = []
    system = platform.system()
    candidates: list[tuple[str, Path]] = []

    if system == "Windows":
        pf = Path(os.environ.get("ProgramFiles", r"C:\Program Files"))
        candidates = [
            ("Boris FX Continuum (AE)", pf / "BorisFX" / "ContinuumAE"),
            ("Boris FX Sapphire (AE)", pf / "GenArts" / "SapphireAE"),
            ("Boris FX Sapphire (OFX)", pf / "BorisFX" / "SapphireOFX"),
            ("ReelSmart Motion Blur (RSMB)", pf / "REVisionEffects" / "RSMB6AE"),
            ("Red Giant / Maxon", pf / "Red Giant"),
            ("Video Copilot (Common AE Plug-ins)", pf / "Adobe" / "Common" / "Plug-ins" / "7.0" / "MediaCore" / "VideoCopilot"),
        ]
        mediacore = pf / "Adobe" / "Common" / "Plug-ins" / "7.0" / "MediaCore"
        if mediacore.exists():
            for child in sorted(mediacore.iterdir()):
                if child.is_dir() or child.suffix.lower() in {".aex", ".prm"}:
                    found.append({"name": f"MediaCore: {child.name}", "path": str(child)})
    elif system == "Darwin":
        mediacore = Path("/Library/Application Support/Adobe/Common/Plug-ins/7.0/MediaCore")
        if mediacore.exists():
            for child in sorted(mediacore.iterdir()):
                found.append({"name": f"MediaCore: {child.name}", "path": str(child)})

    seen_paths = {item["path"] for item in found}
    for label, path in candidates:
        if path.exists() and str(path) not in seen_paths:
            found.append({"name": label, "path": str(path)})
            seen_paths.add(str(path))

    return found


def detect_cli_and_python() -> dict[str, Any]:
    cli_names = ["ffmpeg", "ffprobe", "yt-dlp", "whisper", "magick", "sox", "python", "node", "npx"]
    cli = {name: shutil.which(name) for name in cli_names}
    py_mods = {
        mod: (importlib.util.find_spec(mod) is not None)
        for mod in ["opentimelineio", "librosa", "PIL", "cv2", "numpy"]
    }
    return {"cli": cli, "python_modules": py_mods}


def detect_mcp_servers() -> list[str]:
    mcp_dir = Path.home() / ".gemini" / "antigravity" / "mcp"
    if not mcp_dir.exists():
        return []
    return sorted([p.name for p in mcp_dir.iterdir() if p.is_dir()])


def detect_fonts() -> dict[str, Any]:
    font_dirs: list[Path] = []
    system = platform.system()
    if system == "Windows":
        windir = Path(os.environ.get("WINDIR", r"C:\Windows"))
        local_app = Path(os.environ.get("LOCALAPPDATA", ""))
        font_dirs = [windir / "Fonts", local_app / "Microsoft" / "Windows" / "Fonts"]
    elif system == "Darwin":
        font_dirs = [Path("/System/Library/Fonts"), Path("/Library/Fonts"), Path.home() / "Library" / "Fonts"]
    else:
        font_dirs = [Path("/usr/share/fonts"), Path.home() / ".local" / "share" / "fonts"]

    font_files: list[str] = []
    for d in font_dirs:
        if d.exists():
            for p in d.rglob("*"):
                if p.suffix.lower() in {".ttf", ".otf", ".ttc"}:
                    font_files.append(p.stem.lower())

    available_curated = []
    for family in CURATED_STUDIO_FONTS:
        token = family.lower().replace(" ", "")
        if any(token in f.replace(" ", "").replace("-", "").replace("_", "") for f in font_files):
            available_curated.append(family)

    return {
        "total_font_files_scanned": len(font_files),
        "curated_studio_fonts_found": available_curated,
    }


def build_recommendations(env: dict[str, Any]) -> dict[str, str]:
    apps = env["apps"]
    mcps = set(env["mcp_servers"])
    tier = env["hardware"]["hardware_tier"]

    motion_tool = "Manual / Alternate"
    if apps["after_effects"] and ("ae-kumo" in mcps or "after-effects" in mcps):
        motion_tool = "After Effects (MCP + ExtendScript + aerender)"
    elif apps["after_effects"]:
        motion_tool = "After Effects (ExtendScript + aerender)"
    elif apps["davinci_resolve"]:
        motion_tool = "DaVinci Resolve Fusion"

    nle_tool = "Hybrid (After Effects + FFmpeg finishing)"
    if apps["premiere_pro"] and "premiere-pro" in mcps:
        nle_tool = "Premiere Pro (MCP + MOGRT)"
    elif apps["davinci_resolve"]:
        nle_tool = "DaVinci Resolve (Python API + Fairlight)"
    elif apps["after_effects"]:
        nle_tool = "After Effects timeline + OpenTimelineIO/FFmpeg assembly"

    three_d_tool = "Unavailable (notify user before 3D promises)"
    if apps["blender"]:
        engine = "EEVEE Next or Cycles+OIDN (64-128 samples)" if tier == "tier_a_constrained" else "Cycles+OIDN / AgX"
        three_d_tool = f"Blender CLI/GUI ({engine})"
    elif apps["cinema_4d"]:
        three_d_tool = "Cinema 4D"

    return {
        "editorial_pipeline": nle_tool,
        "motion_vfx_pipeline": motion_tool,
        "3d_pipeline": three_d_tool,
        "hardware_guidance": (
            "Use 1080p proxies, image sequences, and conservative Cycles/EEVEE Next settings."
            if tier == "tier_a_constrained"
            else "Full native resolution editing and GPU rendering supported."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Detect local studio video/motion/3D environment.")
    parser.add_argument("--json", action="store_true", help="Print full JSON report.")
    args = parser.parse_args()

    env: dict[str, Any] = {
        "hardware": detect_hardware(),
        "apps": detect_creative_apps(),
        "plugins": detect_plugins(),
        **detect_cli_and_python(),
        "mcp_servers": detect_mcp_servers(),
        "fonts": detect_fonts(),
    }
    env["recommendations"] = build_recommendations(env)

    if args.json:
        print(json.dumps(env, indent=2))
        return 0

    hw = env["hardware"]
    print("=== STUDIO ENVIRONMENT AUDIT ===")
    print(f"OS       : {hw['os']} {hw['os_release']} ({hw['arch']})")
    print(f"CPU      : {hw['cpu_name']} ({hw['cpu_cores_logical']} logical cores)")
    print(f"RAM      : {hw['ram_gb']} GB | Tier: {hw['hardware_tier']}")
    for gpu in hw["gpus"]:
        print(f"GPU      : {gpu.get('name')} (VRAM: {gpu.get('vram_mb')} MB)")

    print("\n--- Creative Applications ---")
    for name, paths in env["apps"].items():
        if paths:
            print(f"  [OK] {name}: {paths[0]}" + (f" (+{len(paths)-1} more)" if len(paths) > 1 else ""))

    if env["plugins"]:
        print("\n--- VFX / MediaCore Plugins ---")
        for pl in env["plugins"]:
            print(f"  [OK] {pl['name']}")

    print("\n--- CLI & MCP Bridges ---")
    cli_ok = [k for k, v in env["cli"].items() if v]
    cli_missing = [k for k, v in env["cli"].items() if not v]
    print(f"  CLI OK     : {', '.join(cli_ok) if cli_ok else 'none'}")
    print(f"  CLI Missing: {', '.join(cli_missing) if cli_missing else 'none'}")
    print(f"  MCP Servers: {', '.join(env['mcp_servers']) if env['mcp_servers'] else 'none'}")
    print(f"  Studio Fonts ({env['fonts']['total_font_files_scanned']} scanned): {', '.join(env['fonts']['curated_studio_fonts_found']) or 'none matched curated list'}")

    print("\n--- Recommended Studio Pipelines ---")
    for k, v in env["recommendations"].items():
        print(f"  {k}: {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
