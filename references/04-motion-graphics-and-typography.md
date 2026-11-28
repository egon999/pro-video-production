# 04 — Motion Graphics, Animation Curves & Typography

Motion graphics must look deliberately art-directed—never like default CSS linear keyframes or template PowerPoint slides.

## Animation Physics & Graph Editor Discipline

1. **Ban Linear Keyframes for Organic Motion**: Only use linear interpolation for constant-speed scrolling, camera dollies, or mechanical loops.
2. **Speed Graph vs Value Graph (After Effects)**:
   - Use the **Speed Graph** to sculpt snappy arrivals/departures (high initial velocity spike tapering to a smooth `75–90%` ease-in tail for crisp modern UI/kinetic moves).
   - Use the **Value Graph** when managing separated X/Y positions, overshoots, or multi-axis spatial curves.
3. **Core Disney / Motion Principles**:
   - **Anticipation**: Subtle `2–4 frame` counter-move before major exits or launches.
   - **Overshoot & Settle**: Slight `3–8%` travel past target followed by damped settle—never jarring rubbery bouncing on luxury/corporate brands.
   - **Follow-Through & Stagger**: Offset child elements (`2–4 frames` per line/word/icon) instead of moving whole blocks simultaneously.
   - **Motion Continuity**: Preserve velocity direction across cuts (`exit left -> enter from right` or `scale punch-out -> next element punches in`).

## Essential After Effects Expression Toolkit

Always write **universalized, index/property-safe** expressions when building reusable comps or MOGRTs:

### Responsive Auto-Sizing Text Box (`sourceRectAtTime`)
Apply to a Shape Layer Rectangle Size (with Anchor Point centered):
```javascript
var padX = 48;
var padY = 24;
var t = thisComp.layer("TITLE_TEXT");
var r = t.sourceRectAtTime(time, false);
[r.width + padX * 2, r.height + padY * 2];
```
And on the Shape Layer Rectangle Position / Anchor alignment:
```javascript
var r = thisComp.layer("TITLE_TEXT").sourceRectAtTime(time, false);
[r.left + r.width / 2, r.top + r.height / 2];
```

### Clean Damped Inertial Overshoot (Keyframed Motion)
```javascript
var n = 0;
if (numKeys > 0) {
  n = nearestKey(time).index;
  if (key(n).time > time) n--;
}
if (n > 0) {
  var t = time - key(n).time;
  if (t < 1.0) {
    var v = velocityAtTime(key(n).time - thisComp.frameDuration / 10);
    var amp = 0.045;
    var freq = 3.2;
    var decay = 6.5;
    value + v * amp * Math.sin(freq * t * 2 * Math.PI) / Math.exp(decay * t);
  } else { value; }
} else { value; }
```

### Subtle Handheld Camera Drift (2D/3D)
```javascript
var f = 1.2; // Hz
var a = 6.0; // px
[value[0] + (wiggle(f, a)[0] - value[0]), value[1] + (wiggle(f, a)[1] - value[1])];
```

## Professional Typography System

### What Is Strictly Banned
- Thin, low-contrast default system fonts (`Arial`, `Calibri`, `Times New Roman`, default `Roboto Light`) floating bare over busy footage.
- Slapping identical centered white quote boxes on dark blurred backgrounds for every video.

### Curated Type Archetypes (Verify Installed Fonts First via `detect_studio_env.py`)

| Visual Lane | Display / Headline Voice | Secondary / Label Voice | Treatment Notes |
|---|---|---|---|
| **High-Retention Shorts / Viral** | `Montserrat Black/ExtraBold`, `Anton`, `Bebas Neue`, `Poppins ExtraBold`, `Impact` (stylized) | `Inter SemiBold`, `DM Sans` | Tight tracking (`-20` to `-40`), heavy weight, high-contrast accent keyword pops (`#FFD400`, `#00F0FF`, `#FF3B5C`), subtle dark outer stroke/drop shadow |
| **Luxury / Editorial / Cinema** | `Cormorant Garamond`, `Playfair Display`, `Cinzel`, `Bodoni`, `Didot` | `Inter`, `Helvetica Neue`, `Futura` | Wide letter spacing (`+80` to `+250` tracking) on small uppercase labels; clean fade/mask-wipe reveals; zero bounce |
| **Tech / Futuristic / HUD** | `Space Grotesk`, `Syne`, `Orbitron`, `Rajdhani`, `Eurostile` | `JetBrains Mono`, `IBM Plex Mono` | Tabular numerals for counters/timers, hairlines (`1–2px`), corner brackets, masked scanline/type-on reveals |
| **Documentary / Investigative** | `Oswald`, `Franklin Gothic`, `Din Condensed`, `Merriweather` | `Source Sans 3`, `IBM Plex Sans` | Crisp lower-third backing bars (subtle frosted/dark gradient, `75–85%` opacity), clean left-aligned hierarchy |

## Kinetic Caption Architecture

1. **Chunking**: Display `1–3 words` per beat for high-energy Shorts/Reels, or `4–6 words` max for calmer explainers—never full multi-sentence paragraphs.
2. **Word-Level Timing**: Anchor word appearance/highlight to actual speech onset timestamps (`whisper` / transcript / Premiere transcription / audio waveform), never uniform artificial intervals.
3. **Visual Contrast & Hierarchy**:
   - Active spoken word: scale `108–115%` or accent color shift or subtle pill highlight.
   - Legibility floor: soft drop shadow (`distance 4–8px`, `softness 12–24px`, `opacity 65–85%`) or subtle `3–6px` dark stroke so text reads cleanly over bright highlights.
4. **MOGRTs & Responsive Design**: When delivering templates from After Effects to Premiere Pro, expose only essential controls (Text, Accent Color, Scale, Padding) in the Essential Graphics Panel and wrap intro/outro animations in **Responsive Design - Time** protected regions.
