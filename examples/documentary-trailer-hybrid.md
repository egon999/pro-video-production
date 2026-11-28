# Blueprint 3 — 60s Cinematic Documentary Trailer (Hybrid Editorial + Sound Arc)

Demonstrates multi-act narrative pacing, factual verification, J/L cuts, archival treatment, and 3-act sound design for a `16:9` (`1920x1080` or `3840x2160`, `24fps`) documentary trailer.

## Stage 3 — Fact & Archive Verification
- Verify every date, name, quote, and statistic appearing in narration or lower thirds against primary sources.
- Audit archival images/footage for resolution (`>= 1080p` or upscaled cleanly without blurry compression artifacts) and licensing/public-domain status in `project_manifest.json`.
- For still archival photos, **never** leave static flat slides: separate foreground/background plates (depth map / mask) for subtle `2.5D` parallax camera drift + archival film gate texture + motivated lens flare.

## Stage 5 — 3-Act Editorial & Audio Structure (`24fps`)

| Act | Timecode | Visual Pacing | Sound Architecture |
|---|---|---|---|
| **Act I: Mystery & Setup** | `00:00–00:18` | Wide establishing shots (`3–4.5s` holds), slow push-ins, clean `1.85:1` / `2.39:1` framing | Low analog drone + room tone + sparse piano pulse + `J-cut` VO entry |
| **Act II: Escalation** | `00:18–00:44` | Cuts tighten (`1.0–1.8s`), `L-cut` interview bites bridging archival evidence, bold editorial title cards | Strings/percussion pulse builds; riser SFX sweeps (`1.5s`) into act pivot at `00:32` |
| **Act III: Climax & Title** | `00:44–01:00` | Rapid montage (`0.35–0.7s` cuts) -> **0.5s hard silence drop at `00:52`** -> hero title reveal + release date | Massive sub-impact + tail reverb ring-out -> clean `-14 LUFS` resolve |

## Color & Grading Discipline
- Match archival news/interview clips using Color Balance + Curves (bring lifted blacks down slightly without crushing shadows; verify skin tones on Vectorscope I-Line).
- Apply unified subtle `35mm` fine grain (`2%`) across archival + modern digital shots so the timeline feels cohesive.

## Stage 6 — QC Verification
Run `qc_video_audit.py` on the `24fps` master, verify `00:52` intentional silence drop does not create an unintended black-frame glitch, check lower-third legibility on `qc_sheet.png`, and confirm `-14 LUFS` / `<= -1.0 dBTP`.
