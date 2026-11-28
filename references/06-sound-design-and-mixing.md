# 06 — Sound Design, Beat Sync & Loudness Mixing

Audio dictates half of perceived production value. Great visuals paired with flat, clipping, or off-beat audio still fail.

## The 5-Layer Sonic Architecture

Build timelines with dedicated, color-coded audio buses:

1. **Bus A1 — Dialogue / Voiceover (Anchor)**: Crisp, centered mono/stereo, de-essed, high-passed (`75–90 Hz` to strip rumble), lightly compressed (`2.5:1–4:1`) for consistent presence.
2. **Bus A2 — Hard Foley & UI SFX**: Tactile clicks, keyboard taps, footsteps, cloth rustle, camera shutters, mechanical switches synchronized frame-accurately (`±1 frame`) to visual actions.
3. **Bus A3 — Cinematic Transitions & Impacts**: Risers leading *into* cuts, crisp whooshes sweeping *across* motion, sub-bass drops/hits landing *on* hero reveals, subtle glitch stings for digital transitions.
4. **Bus A4 — Ambience / Room Tone**: Subtle air, city murmur, wind, or studio hum underneath cuts so dialogue edits never drop into jarring digital dead silence.
5. **Bus A5 — Music Bed**: Emotionally aligned score or beat, sculpted with gentle EQ dip (`-2 to -4 dB` around `1–4 kHz` vocal presence band) and dynamic ducking beneath speech.

## Beat Synchronization Workflow

1. Run `python scripts/analyze_media_and_beats.py <music_file> --beats` (or `detect_beats` in Premiere MCP) to extract BPM, downbeats, and transient peaks.
2. Place **Beat & Drop Markers** on the timeline before placing B-roll.
3. **Cutting Rhythm**:
   - Cut high-energy montages on strong transients/snares or **1 frame prior** so visual perception aligns with audio impact.
   - Start riser SFX `1.0–2.5s` before major drops; cut BGM or drop to sub-bass hit cleanly at climaxes.

## Audio Ducking & Mixing Rules

- **Never Hardcode Blind Percentages Across All Projects**: Use `40–50%` normalized level *only* as a rough mental starting point when previewing, then mix by **dB headroom and LUFS**:
  - Dialogue peak target: `-6 dBFS` to `-3 dBFS` (averaged around `-16` to `-14 LUFS` short-term).
  - Music under active speech: typically `-22 dBFS` to `-16 dBFS` (roughly `12–18 dB` below dialogue, driven via sidechain compression or smooth `150–300 ms` attack/release ducking keyframes).
  - Music solo / montage sections: swell smoothly back up to `-10` to `-6 dBFS` to fill emotional space.
- **No Abrupt Edges**: Apply `10–30 ms` micro-fades on every cut audio clip to eliminate clicks/pops, and `0.5–2.0s` musical tail/reverb fade-outs at endings.

## Platform Loudness Standards (`LUFS` & True Peak)

| Delivery Target | Integrated Loudness | Max True Peak |
|---|---|---|
| **YouTube / Shorts / Instagram Reels / TikTok** | `-14 LUFS` (±1 LU) | `-1.0 dBTP` |
| **Apple Podcasts / Mobile Streaming** | `-16 LUFS` | `-1.0 dBTP` |
| **Spotify / Loud Music Video** | `-14 LUFS` (normalized) | `-1.0 dBTP` (or `-2.0 dBTP` if dense) |
| **Broadcast Europe (EBU R128)** | `-23 LUFS` (±0.5 LU) | `-1.0 dBTP` |
| **Broadcast US (ATSC A/85)** | `-24 LKFS` (±2 LU) | `-2.0 dBTP` |

Verify every final render with `qc_video_audit.py` (`ffmpeg ebur128`) before delivery.

## Audio Licensing Verification

- Never assume an online track or SFX pack is royalty-free or cleared for commercial/monetized distribution.
- Record license source, attribution requirements, and usage tier in `project_manifest.json` (`02_AUDIO/`).
