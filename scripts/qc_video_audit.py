#!/usr/bin/env python3
"""
Post-render Quality Control (QC) Auditor for video deliverables.
Verifies stream geometry/FPS, scans for black & frozen frames, measures LUFS & True Peak,
checks audio clipping, and builds an evenly-spaced PNG contact sheet for visual inspection.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


def require_ffmpeg() -> tuple[str, str]:
    ffmpeg = shutil.which("ffmpeg")
    ffprobe = shutil.which("ffprobe")
    if not ffmpeg or not ffprobe:
        raise RuntimeError("ffmpeg and ffprobe must be installed and available on PATH.")
    return ffmpeg, ffprobe


def probe_streams(ffprobe: str, video_path: Path) -> dict[str, Any]:
    cmd = [
        ffprobe,
        "-v",
        "quiet",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        str(video_path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        raise RuntimeError(f"ffprobe error: {proc.stderr}")
    data = json.loads(proc.stdout or "{}")
    fmt = data.get("format", {})
    streams = data.get("streams", [])
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)

    duration = float(fmt.get("duration") or 0)
    v_info = None
    if v_stream:
        fps_str = v_stream.get("avg_frame_rate") or v_stream.get("r_frame_rate") or "0/1"
        num, den = (fps_str.split("/") + ["1"])[:2]
        fps = round(float(num) / float(den), 3) if float(den) else 0.0
        v_info = {
            "codec": v_stream.get("codec_name"),
            "width": int(v_stream.get("width") or 0),
            "height": int(v_stream.get("height") or 0),
            "fps": fps,
            "pix_fmt": v_stream.get("pix_fmt"),
            "sar": v_stream.get("sample_aspect_ratio") or "1:1",
            "dar": v_stream.get("display_aspect_ratio"),
        }

    a_info = None
    if a_stream:
        a_info = {
            "codec": a_stream.get("codec_name"),
            "sample_rate": int(a_stream.get("sample_rate") or 0),
            "channels": int(a_stream.get("channels") or 0),
        }

    return {"duration_sec": round(duration, 3), "video": v_info, "audio": a_info}


def scan_video_defects(ffmpeg: str, video_path: Path) -> dict[str, Any]:
    cmd = [
        ffmpeg,
        "-hide_banner",
        "-i",
        str(video_path),
        "-an",
        "-vf",
        "blackdetect=d=0.1:pix_th=0.10,freezedetect=n=-60dB:d=0.6",
        "-f",
        "null",
        "-",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    stderr = proc.stderr or ""

    black_segments: list[dict[str, float]] = []
    for m in re.finditer(
        r"black_start:([0-9.]+)\s+black_end:([0-9.]+)\s+black_duration:([0-9.]+)",
        stderr,
    ):
        black_segments.append(
            {
                "start_sec": round(float(m.group(1)), 3),
                "end_sec": round(float(m.group(2)), 3),
                "duration_sec": round(float(m.group(3)), 3),
            }
        )

    freeze_segments: list[dict[str, float]] = []
    cur_freeze: float | None = None
    for line in stderr.splitlines():
        ms = re.search(r"freeze_start:\s*([0-9.]+)", line)
        me = re.search(r"freeze_end:\s*([0-9.]+)", line)
        md = re.search(r"freeze_duration:\s*([0-9.]+)", line)
        if ms:
            cur_freeze = float(ms.group(1))
        elif md and cur_freeze is not None:
            dur = float(md.group(1))
            freeze_segments.append({"start_sec": round(cur_freeze, 3), "duration_sec": round(dur, 3)})
            if not me:
                cur_freeze = None
        elif me:
            cur_freeze = None

    return {"black_segments": black_segments, "freeze_segments": freeze_segments}


def scan_audio_qc(ffmpeg: str, video_path: Path) -> dict[str, Any]:
    cmd = [
        ffmpeg,
        "-hide_banner",
        "-i",
        str(video_path),
        "-vn",
        "-af",
        "ebur128=peak=true",
        "-f",
        "null",
        "-",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    stderr = proc.stderr or ""
    lufs = re.findall(r"I:\s*(-?\d+(?:\.\d+)?)\s*LUFS", stderr)
    lra = re.findall(r"LRA:\s*(-?\d+(?:\.\d+)?)\s*LU", stderr)
    peak = re.findall(r"Peak:\s*(-?\d+(?:\.\d+)?)\s*dBFS", stderr)
    return {
        "integrated_lufs": float(lufs[-1]) if lufs else None,
        "loudness_range_lu": float(lra[-1]) if lra else None,
        "true_peak_dbfs": float(peak[-1]) if peak else None,
    }


def build_contact_sheet(
    ffmpeg: str,
    video_path: Path,
    duration_sec: float,
    out_path: Path,
    cols: int = 4,
    rows: int = 3,
    thumb_width: int = 480,
) -> str:
    total = max(1, cols * rows)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fps_val = total / max(duration_sec, 0.5)
    vf = (
        f"fps={fps_val:.6f},"
        f"scale={thumb_width}:-2,"
        f"drawtext=text='%{{pts\\:hms}}':x=8:y=8:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.65,"
        f"tile={cols}x{rows}"
    )
    cmd = [
        ffmpeg,
        "-hide_banner",
        "-y",
        "-i",
        str(video_path),
        "-frames:v",
        "1",
        "-vf",
        vf,
        str(out_path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        # Retry without drawtext if libfreetype/fontconfig is absent
        vf_fallback = f"fps={fps_val:.6f},scale={thumb_width}:-2,tile={cols}x{rows}"
        subprocess.run(
            [ffmpeg, "-hide_banner", "-y", "-i", str(video_path), "-frames:v", "1", "-vf", vf_fallback, str(out_path)],
            capture_output=True,
            check=True,
        )
    return str(out_path)


def evaluate_qc(
    streams: dict[str, Any],
    v_defects: dict[str, Any],
    a_qc: dict[str, Any] | None,
    target_lufs: float,
    max_peak_db: float,
) -> dict[str, Any]:
    failures: list[str] = []
    warnings: list[str] = []

    if not streams["video"]:
        failures.append("Missing video stream.")
    else:
        v = streams["video"]
        if v["width"] < 640 or v["height"] < 640:
            warnings.append(f"Low resolution detected: {v['width']}x{v['height']}")
        if v["sar"] not in {"1:1", "N/A", ""}:
            warnings.append(f"Non-square pixel aspect ratio (SAR={v['sar']}); check for stretch.")

    if streams["duration_sec"] <= 0.1:
        failures.append("Video duration is <= 0.1s.")

    if v_defects["black_segments"]:
        warnings.append(f"Detected {len(v_defects['black_segments'])} black segment(s); verify intentionality.")
    if v_defects["freeze_segments"]:
        warnings.append(f"Detected {len(v_defects['freeze_segments'])} frozen frame segment(s) (>=0.6s).")

    if a_qc:
        lufs = a_qc.get("integrated_lufs")
        peak = a_qc.get("true_peak_dbfs")
        if peak is not None and peak > max_peak_db:
            failures.append(f"Audio True Peak {peak} dBFS exceeds ceiling {max_peak_db} dBFS (clipping risk).")
        if lufs is not None and abs(lufs - target_lufs) > 2.5:
            warnings.append(f"Integrated loudness {lufs} LUFS deviates >2.5 LU from target {target_lufs} LUFS.")

    status = "FAIL" if failures else ("WARN" if warnings else "PASS")
    return {"status": status, "failures": failures, "warnings": warnings}


def main() -> int:
    parser = argparse.ArgumentParser(description="Run post-render technical QC and contact-sheet generation.")
    parser.add_argument("video_path", help="Rendered video file to inspect.")
    parser.add_argument("--target-lufs", type=float, default=-14.0, help="Target integrated LUFS (default: -14.0).")
    parser.add_argument("--max-peak-db", type=float, default=-1.0, help="Max True Peak dBFS (default: -1.0).")
    parser.add_argument("--contact-sheet", help="Optional output PNG path for 4x3 visual inspection sheet.")
    args = parser.parse_args()

    video_path = Path(args.video_path)
    if not video_path.exists():
        print(f"Error: video file not found: {video_path}", file=sys.stderr)
        return 1

    ffmpeg, ffprobe = require_ffmpeg()
    streams = probe_streams(ffprobe, video_path)
    v_defects = scan_video_defects(ffmpeg, video_path) if streams["video"] else {"black_segments": [], "freeze_segments": []}
    a_qc = scan_audio_qc(ffmpeg, video_path) if streams["audio"] else None

    sheet_path = None
    if args.contact_sheet and streams["video"]:
        sheet_path = build_contact_sheet(
            ffmpeg,
            video_path,
            streams["duration_sec"],
            Path(args.contact_sheet),
        )

    verdict = evaluate_qc(streams, v_defects, a_qc, args.target_lufs, args.max_peak_db)
    report = {
        "file": str(video_path),
        "streams": streams,
        "video_defects": v_defects,
        "audio_qc": a_qc,
        "contact_sheet": sheet_path,
        "verdict": verdict,
    }
    print(json.dumps(report, indent=2))
    return 1 if verdict["status"] == "FAIL" else 0


if __name__ == "__main__":
    sys.exit(main())
