#!/usr/bin/env python3
"""
Analyze source video/audio assets using ffprobe + ffmpeg:
- Video/audio stream technical metadata
- Integrated LUFS & True Peak (ebur128)
- Silence regions for dead-air removal (silencedetect)
- Optional shot/scene change timestamps (--scenes)
- Optional audio transient / beat & BPM estimation (--beats) via pure Python stdlib PCM energy flux
"""

from __future__ import annotations

import argparse
import array
import json
import math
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


def probe_media(ffprobe: str, media_path: Path) -> dict[str, Any]:
    cmd = [
        ffprobe,
        "-v",
        "quiet",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        str(media_path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        raise RuntimeError(f"ffprobe failed for {media_path}: {proc.stderr}")
    data = json.loads(proc.stdout or "{}")
    fmt = data.get("format", {})
    streams = data.get("streams", [])
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)

    summary: dict[str, Any] = {
        "file": str(media_path),
        "duration_sec": round(float(fmt.get("duration", 0) or 0), 3),
        "size_mb": round(int(fmt.get("size", 0) or 0) / (1024 * 1024), 2),
        "has_video": v_stream is not None,
        "has_audio": a_stream is not None,
    }
    if v_stream:
        fps_str = v_stream.get("avg_frame_rate") or v_stream.get("r_frame_rate") or "0/1"
        num, den = (fps_str.split("/") + ["1"])[:2]
        fps = round(float(num) / float(den), 3) if float(den) else 0.0
        summary["video"] = {
            "codec": v_stream.get("codec_name"),
            "width": v_stream.get("width"),
            "height": v_stream.get("height"),
            "fps": fps,
            "pix_fmt": v_stream.get("pix_fmt"),
            "sar": v_stream.get("sample_aspect_ratio", "1:1"),
            "color_space": v_stream.get("color_space"),
        }
    if a_stream:
        summary["audio"] = {
            "codec": a_stream.get("codec_name"),
            "sample_rate": int(a_stream.get("sample_rate") or 0),
            "channels": a_stream.get("channels"),
        }
    return summary


def analyze_audio_loudness_and_silence(ffmpeg: str, media_path: Path) -> dict[str, Any]:
    cmd = [
        ffmpeg,
        "-hide_banner",
        "-i",
        str(media_path),
        "-vn",
        "-af",
        "ebur128=peak=true,silencedetect=noise=-38dB:d=0.35",
        "-f",
        "null",
        "-",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    stderr = proc.stderr or ""

    lufs_match = re.findall(r"I:\s*(-?\d+(?:\.\d+)?)\s*LUFS", stderr)
    lra_match = re.findall(r"LRA:\s*(-?\d+(?:\.\d+)?)\s*LU", stderr)
    peak_match = re.findall(r"Peak:\s*(-?\d+(?:\.\d+)?)\s*dBFS", stderr)

    silences: list[dict[str, float]] = []
    cur_start: float | None = None
    for line in stderr.splitlines():
        m_start = re.search(r"silence_start:\s*([0-9.]+)", line)
        m_end = re.search(r"silence_end:\s*([0-9.]+)\s*\|\s*silence_duration:\s*([0-9.]+)", line)
        if m_start:
            cur_start = float(m_start.group(1))
        elif m_end and cur_start is not None:
            silences.append(
                {
                    "start_sec": round(cur_start, 3),
                    "end_sec": round(float(m_end.group(1)), 3),
                    "duration_sec": round(float(m_end.group(2)), 3),
                }
            )
            cur_start = None

    return {
        "integrated_lufs": float(lufs_match[-1]) if lufs_match else None,
        "loudness_range_lu": float(lra_match[-1]) if lra_match else None,
        "true_peak_dbfs": float(peak_match[-1]) if peak_match else None,
        "silence_segments": silences,
    }


def detect_scene_cuts(ffmpeg: str, media_path: Path, threshold: float = 0.35) -> list[float]:
    cmd = [
        ffmpeg,
        "-hide_banner",
        "-i",
        str(media_path),
        "-an",
        "-vf",
        f"select='gt(scene,{threshold})',showinfo",
        "-f",
        "null",
        "-",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    cuts: list[float] = []
    for line in (proc.stderr or "").splitlines():
        m = re.search(r"pts_time:([0-9.]+)", line)
        if m:
            cuts.append(round(float(m.group(1)), 3))
    return cuts


def estimate_beats(ffmpeg: str, media_path: Path, min_gap_sec: float = 0.25) -> dict[str, Any]:
    sample_rate = 11025
    hop = 512  # ~46.4 ms per energy frame
    cmd = [
        ffmpeg,
        "-hide_banner",
        "-v",
        "error",
        "-i",
        str(media_path),
        "-vn",
        "-ac",
        "1",
        "-ar",
        str(sample_rate),
        "-f",
        "s16le",
        "-",
    ]
    proc = subprocess.run(cmd, capture_output=True)
    if proc.returncode != 0 or not proc.stdout:
        return {"estimated_bpm": None, "beat_timestamps_sec": []}

    samples = array.array("h")
    samples.frombytes(proc.stdout[: len(proc.stdout) - (len(proc.stdout) % 2)])
    if len(samples) < hop * 4:
        return {"estimated_bpm": None, "beat_timestamps_sec": []}

    energies: list[float] = []
    for i in range(0, len(samples) - hop, hop):
        chunk = samples[i : i + hop]
        rms = math.sqrt(sum(s * s for s in chunk) / hop)
        energies.append(rms)

    # Compute positive energy onset flux
    flux = [0.0]
    for i in range(1, len(energies)):
        flux.append(max(0.0, energies[i] - energies[i - 1]))

    win = 15
    min_frames = max(1, int(min_gap_sec * sample_rate / hop))
    peaks: list[float] = []
    last_idx = -min_frames

    for i in range(1, len(flux) - 1):
        lo = max(0, i - win)
        hi = min(len(flux), i + win + 1)
        local = flux[lo:hi]
        mean_val = sum(local) / len(local)
        std_val = math.sqrt(sum((x - mean_val) ** 2 for x in local) / len(local))
        thresh = mean_val + 1.35 * std_val
        if (
            flux[i] > thresh
            and flux[i] > 200.0
            and flux[i] >= flux[i - 1]
            and flux[i] > flux[i + 1]
            and (i - last_idx) >= min_frames
        ):
            peaks.append(round((i * hop) / sample_rate, 3))
            last_idx = i

    estimated_bpm = None
    if len(peaks) >= 4:
        intervals = [peaks[i] - peaks[i - 1] for i in range(1, len(peaks)) if 0.25 <= (peaks[i] - peaks[i - 1]) <= 1.5]
        if intervals:
            intervals.sort()
            median_ioi = intervals[len(intervals) // 2]
            bpm = 60.0 / median_ioi
            while bpm < 70:
                bpm *= 2
            while bpm > 175:
                bpm /= 2
            estimated_bpm = round(bpm, 1)

    return {
        "estimated_bpm": estimated_bpm,
        "transient_count": len(peaks),
        "beat_timestamps_sec": peaks,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze media specs, loudness, silences, cuts, and beat transients.")
    parser.add_argument("media_path", help="Path to video or audio file.")
    parser.add_argument("--beats", action="store_true", help="Estimate BPM and beat transient timestamps.")
    parser.add_argument("--scenes", action="store_true", help="Detect visual scene-cut timestamps.")
    parser.add_argument("--markers-out", help="Optional JSON output path for timeline markers.")
    args = parser.parse_args()

    media_path = Path(args.media_path)
    if not media_path.exists():
        print(f"Error: file not found: {media_path}", file=sys.stderr)
        return 1

    ffmpeg, ffprobe = require_ffmpeg()
    report = probe_media(ffprobe, media_path)

    if report["has_audio"]:
        report["audio_analysis"] = analyze_audio_loudness_and_silence(ffmpeg, media_path)
        if args.beats:
            report["beat_analysis"] = estimate_beats(ffmpeg, media_path)

    if args.scenes and report["has_video"]:
        report["scene_cuts_sec"] = detect_scene_cuts(ffmpeg, media_path)

    if args.markers_out:
        Path(args.markers_out).write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
