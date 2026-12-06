"""
Generates an ultra-attractive, genuinely interactive 8-page HTML presentation deck
(SportsVision_AI_Slides.html) with:
- Keyboard navigation (Left/Right, Space, keys 1-8, F for fullscreen)
- Interactive Pitch ROI Cutoff Simulator slider (65%-95%)
- Clickable 8-stage Pipeline Explorer
- Interactive 11v11 Team White / Team Red Formation & Roster Switcher
- Interactive Kinematics Speed & Workrate Calculator
- Click-to-Zoom Image Lightbox + Animated Benchmark Comparison Bars
- Expandable Viva Examination Q&A Cards
- Clean 8-page Landscape Print / Save-to-PDF layout
"""

import os
import base64


def get_base64_image(path: str, mime: str = "image/jpeg") -> str:
    if os.path.exists(path):
        with open(path, "rb") as f:
            return f"data:{mime};base64,{base64.b64encode(f.read()).decode('utf-8')}"
    return ""


img_match = get_base64_image("outputs/reports/real_match_frame_30.jpg", "image/jpeg")
img_heatmap = get_base64_image("outputs/heatmaps/match_activity_heatmap.png", "image/png")
img_gradcam = get_base64_image("outputs/heatmaps/gradcam_explanation.png", "image/png")

template = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SportsVision AI — Interactive 8-Page Presentation</title>
<style>
  :root {
    --bg: #070B14;
    --surface: #0F172A;
    --card: #162036;
    --card-alt: #1E293B;
    --border: #2E3D59;
    --green: #10B981;
    --blue: #38BDF8;
    --amber: #F59E0B;
    --purple: #A78BFA;
    --red: #F43F5E;
    --text: #F8FAFC;
    --soft: #CBD5E1;
    --muted: #94A3B8;
  }

  * { box-sizing: border-box; margin: 0; padding: 0; }

  body {
    background: radial-gradient(circle at top right, #111D38 0%, #070B14 55%);
    color: var(--text);
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 14px 16px 82px;
  }

  /* Top Progress & Quick Navigation Bar */
  .top-nav {
    width: 100%;
    max-width: 1180px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin-bottom: 12px;
    padding: 8px 14px;
    background: rgba(15, 23, 42, 0.85);
    backdrop-filter: blur(10px);
    border: 1px solid var(--border);
    border-radius: 14px;
  }
  .brand-mini {
    font-weight: 800;
    font-size: 13px;
    color: var(--green);
    letter-spacing: 0.4px;
    white-space: nowrap;
  }
  .page-pills {
    display: flex;
    gap: 6px;
    flex-wrap: wrap;
    justify-content: center;
  }
  .page-pill {
    background: var(--card);
    color: var(--muted);
    border: 1px solid var(--border);
    padding: 5px 10px;
    border-radius: 999px;
    font-size: 11.5px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.18s ease;
  }
  .page-pill:hover { color: var(--text); border-color: var(--blue); }
  .page-pill.active {
    background: linear-gradient(135deg, var(--green), #059669);
    color: #03150E;
    border-color: var(--green);
    box-shadow: 0 0 12px rgba(16, 185, 129, 0.35);
  }
  .progress-wrap {
    width: 100%;
    max-width: 1180px;
    height: 4px;
    background: var(--card);
    border-radius: 4px;
    overflow: hidden;
    margin-bottom: 12px;
  }
  .progress-fill {
    height: 100%;
    width: 12.5%;
    background: linear-gradient(90deg, var(--green), var(--blue));
    transition: width 0.25s ease;
  }

  /* Slide Container */
  .slide-container {
    width: 100%;
    max-width: 1180px;
    min-height: 645px;
    background: linear-gradient(180deg, #0F172A 0%, #0B1221 100%);
    border: 1px solid var(--border);
    border-top: 4px solid var(--green);
    border-radius: 16px;
    padding: 24px 30px 18px;
    box-shadow: 0 24px 50px rgba(0, 0, 0, 0.65);
    display: none;
    flex-direction: column;
    justify-content: space-between;
    animation: fadeSlide 0.25s ease;
  }
  .slide-container.active { display: flex; }

  @keyframes fadeSlide {
    from { opacity: 0; transform: translateY(6px); }
    to { opacity: 1; transform: translateY(0); }
  }

  .slide-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    border-bottom: 1px solid var(--border);
    padding-bottom: 10px;
    margin-bottom: 16px;
    gap: 12px;
  }
  .slide-category {
    color: var(--green);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.4px;
    text-transform: uppercase;
    margin-bottom: 3px;
  }
  .slide-title {
    color: var(--text);
    font-size: 22px;
    font-weight: 800;
    line-height: 1.2;
  }
  .page-badge {
    background: var(--card-alt);
    border: 1px solid var(--blue);
    color: var(--blue);
    font-size: 11px;
    font-weight: 700;
    padding: 5px 12px;
    border-radius: 999px;
    white-space: nowrap;
  }

  .slide-body {
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: 14px;
  }
  .row { display: flex; gap: 14px; flex: 1; }
  .grid-2 { display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; }
  .grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; }
  .grid-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }

  .card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 15px 17px;
    display: flex;
    flex-direction: column;
    position: relative;
    overflow: hidden;
  }
  .card::before {
    content: "";
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: var(--accent, var(--green));
  }
  .card.blue { --accent: var(--blue); }
  .card.amber { --accent: var(--amber); }
  .card.purple { --accent: var(--purple); }
  .card.red { --accent: var(--red); }

  .card-title {
    font-size: 14px;
    font-weight: 700;
    margin-bottom: 9px;
    color: var(--accent, var(--green));
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
  }
  ul { list-style: none; padding: 0; }
  li {
    font-size: 12.2px;
    line-height: 1.46;
    color: var(--soft);
    margin-bottom: 6px;
    padding-left: 14px;
    position: relative;
  }
  li::before {
    content: "▸";
    position: absolute;
    left: 0;
    color: var(--accent, var(--green));
    font-weight: bold;
  }
  li strong { color: var(--text); }

  .formula {
    background: #0A101F;
    border-left: 3px solid var(--blue);
    border-radius: 6px;
    padding: 7px 11px;
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 11.5px;
    color: #E2E8F0;
    margin: 6px 0;
  }

  .slide-footer {
    margin-top: 12px;
    padding-top: 8px;
    border-top: 1px solid rgba(46, 61, 89, 0.6);
    display: flex;
    justify-content: space-between;
    font-size: 10.5px;
    color: var(--muted);
  }

  /* Hero Cover (Page 1) */
  .hero-box {
    background: radial-gradient(circle at 85% 20%, rgba(16,185,129,0.14), transparent 50%),
                radial-gradient(circle at 15% 80%, rgba(56,189,248,0.12), transparent 45%),
                var(--card);
    border: 1px solid var(--green);
    border-radius: 14px;
    padding: 26px 32px;
  }
  .uni-pill {
    display: inline-block;
    background: rgba(56, 189, 248, 0.12);
    border: 1px solid var(--blue);
    color: var(--blue);
    padding: 5px 14px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.8px;
    margin-bottom: 14px;
  }
  .hero-title {
    font-size: 44px;
    font-weight: 900;
    letter-spacing: -0.5px;
    background: linear-gradient(90deg, #10B981, #38BDF8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 8px;
  }
  .hero-sub {
    font-size: 15.5px;
    color: var(--text);
    line-height: 1.45;
    max-width: 920px;
    margin-bottom: 18px;
  }
  .authors-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 12px;
    margin-bottom: 14px;
  }
  .author-chip {
    background: rgba(15, 23, 42, 0.7);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 10px 14px;
    font-size: 12.5px;
  }
  .kpi-card {
    background: var(--card-alt);
    border: 1px solid var(--border);
    border-top: 3px solid var(--accent, var(--green));
    border-radius: 12px;
    padding: 14px 12px;
    text-align: center;
    cursor: pointer;
    transition: transform 0.16s, border-color 0.16s;
  }
  .kpi-card:hover { transform: translateY(-3px); border-color: var(--accent, var(--green)); }
  .kpi-val { font-size: 26px; font-weight: 800; color: var(--accent, var(--green)); }
  .kpi-lbl { font-size: 11px; color: var(--soft); margin-top: 4px; line-height: 1.3; }

  /* Interactive Controls & Tabs inside Slides */
  .tab-bar { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 4px; }
  .tab-btn {
    background: var(--card-alt);
    color: var(--soft);
    border: 1px solid var(--border);
    padding: 5px 12px;
    border-radius: 8px;
    font-size: 11.5px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.15s;
  }
  .tab-btn:hover { border-color: var(--blue); color: var(--text); }
  .tab-btn.active {
    background: var(--blue);
    color: #06131E;
    border-color: var(--blue);
  }

  /* Pipeline Stages (Page 3) */
  .pipe-grid {
    display: grid;
    grid-template-columns: repeat(8, 1fr);
    gap: 8px;
  }
  .pipe-node {
    background: var(--card-alt);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 9px 6px;
    text-align: center;
    cursor: pointer;
    transition: all 0.15s;
  }
  .pipe-node:hover, .pipe-node.active {
    border-color: var(--green);
    background: rgba(16, 185, 129, 0.14);
    transform: translateY(-2px);
  }
  .pipe-node .pn-num { font-size: 10px; font-weight: 800; color: var(--green); }
  .pipe-node .pn-name { font-size: 11.5px; font-weight: 700; color: var(--text); margin: 2px 0; }
  .pipe-node .pn-sub { font-size: 9.5px; color: var(--muted); }
  .pipe-inspector {
    background: rgba(16, 185, 129, 0.08);
    border: 1px solid rgba(16, 185, 129, 0.4);
    border-radius: 10px;
    padding: 9px 14px;
    font-size: 12px;
    color: var(--text);
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
  }

  /* Interactive ROI Simulator (Page 4) */
  .roi-sim-box {
    background: #0A101F;
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 12px 14px;
    margin-top: 6px;
  }
  .roi-slider-row {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 10px;
    font-size: 12px;
  }
  input[type="range"] { accent-color: var(--green); cursor: pointer; flex: 1; }
  .roi-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 5px 10px;
    border-radius: 6px;
    font-size: 11.5px;
    margin-bottom: 5px;
    border: 1px solid transparent;
    transition: all 0.2s;
  }
  .roi-item.kept { background: rgba(16, 185, 129, 0.14); border-color: rgba(16, 185, 129, 0.4); color: #A7F3D0; }
  .roi-item.pruned { background: rgba(244, 63, 94, 0.14); border-color: rgba(244, 63, 94, 0.4); color: #FECDD3; }

  /* Roster Grid (Page 5) */
  .roster-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 6px;
  }
  .player-pill {
    background: #0B1222;
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 6px 10px;
    font-size: 11.3px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    cursor: pointer;
    transition: border-color 0.15s;
  }
  .player-pill:hover { border-color: var(--amber); }
  .j-num { font-weight: 800; color: var(--amber); margin-right: 6px; }

  /* Images & Benchmark Bars (Page 7) */
  .img-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 8px;
    text-align: center;
    cursor: zoom-in;
    transition: border-color 0.15s;
  }
  .img-card:hover { border-color: var(--green); }
  .img-card img {
    width: 100%;
    height: 155px;
    object-fit: cover;
    border-radius: 6px;
    display: block;
  }
  .img-cap { font-size: 10.5px; color: var(--muted); margin-top: 6px; line-height: 1.3; }

  .bar-row { margin-bottom: 9px; }
  .bar-lbl { display: flex; justify-content: space-between; font-size: 11.5px; margin-bottom: 3px; color: var(--soft); }
  .bar-track { height: 9px; background: #0A101F; border-radius: 99px; overflow: hidden; }
  .bar-fill { height: 100%; border-radius: 99px; transition: width 0.4s ease; }

  /* Viva Accordion (Page 8) */
  .viva-item {
    background: #0B1222;
    border: 1px solid var(--border);
    border-radius: 9px;
    margin-bottom: 8px;
    overflow: hidden;
  }
  .viva-q {
    width: 100%;
    text-align: left;
    background: transparent;
    border: none;
    color: var(--text);
    padding: 9px 12px;
    font-size: 12px;
    font-weight: 700;
    cursor: pointer;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  .viva-q:hover { background: rgba(245, 158, 11, 0.08); }
  .viva-a {
    padding: 0 12px 9px;
    font-size: 11.7px;
    color: var(--soft);
    line-height: 1.45;
    display: none;
  }
  .viva-item.open .viva-a { display: block; }
  .viva-item.open { border-color: var(--amber); }

  /* Floating Bottom Controls */
  .controls-bar {
    position: fixed;
    bottom: 14px;
    background: rgba(15, 23, 42, 0.94);
    backdrop-filter: blur(10px);
    border: 1px solid var(--border);
    padding: 8px 18px;
    border-radius: 999px;
    display: flex;
    align-items: center;
    gap: 12px;
    z-index: 1000;
    box-shadow: 0 12px 28px rgba(0, 0, 0, 0.65);
  }
  .nav-btn {
    background: var(--green);
    color: #03150E;
    border: none;
    font-weight: 700;
    padding: 7px 14px;
    border-radius: 999px;
    cursor: pointer;
    font-size: 12.5px;
    transition: transform 0.12s;
  }
  .nav-btn:hover { transform: scale(1.04); }
  .nav-btn.sec { background: var(--blue); color: #051624; }
  .nav-btn.ghost { background: var(--card-alt); color: var(--text); border: 1px solid var(--border); }
  .slide-counter { font-size: 12.5px; color: var(--soft); font-weight: 600; min-width: 85px; text-align: center; }

  /* Image Zoom Lightbox */
  .lightbox {
    position: fixed;
    inset: 0;
    background: rgba(4, 7, 15, 0.92);
    display: none;
    align-items: center;
    justify-content: center;
    flex-direction: column;
    z-index: 2000;
    padding: 24px;
    cursor: zoom-out;
  }
  .lightbox.open { display: flex; }
  .lightbox img { max-width: 92vw; max-height: 82vh; border-radius: 10px; border: 2px solid var(--green); }
  .lightbox p { color: var(--soft); margin-top: 12px; font-size: 13px; }

  /* Print as Exact 8 Landscape Pages */
  @media print {
    @page { size: A4 landscape; margin: 0.35cm; }
    body { background: #070B14 !important; padding: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
    .top-nav, .progress-wrap, .controls-bar, .lightbox, .no-print { display: none !important; }
    .slide-container {
      display: flex !important;
      page-break-after: always;
      break-after: page;
      margin: 0 auto 10px;
      min-height: 94vh;
      max-width: 100%;
      box-shadow: none;
    }
    .slide-container:last-of-type { page-break-after: auto; break-after: auto; }
    .viva-a { display: block !important; }
  }
</style>
</head>
<body>

<!-- TOP NAVIGATION -->
<div class="top-nav">
  <div class="brand-mini">⚽ SPORTSVISION AI • 8-PAGE DECK</div>
  <div class="page-pills" id="pagePills">
    <button class="page-pill active" onclick="showSlide(1)">1. Cover</button>
    <button class="page-pill" onclick="showSlide(2)">2. Problem & Scope</button>
    <button class="page-pill" onclick="showSlide(3)">3. Architecture & Cloud</button>
    <button class="page-pill" onclick="showSlide(4)">4. YOLO, ROI & ByteTrack</button>
    <button class="page-pill" onclick="showSlide(5)">5. ResNet & 22-Roster</button>
    <button class="page-pill" onclick="showSlide(6)">6. Kinematics & KDE</button>
    <button class="page-pill" onclick="showSlide(7)">7. Visuals & Benchmarks</button>
    <button class="page-pill" onclick="showSlide(8)">8. Conclusion & Viva</button>
  </div>
</div>
<div class="progress-wrap"><div class="progress-fill" id="progressFill"></div></div>

<!-- ==================== PAGE 1: COVER & KPI SNAPSHOT ==================== -->
<div class="slide-container active" id="slide-1">
  <div class="slide-body" style="justify-content: center;">
    <div class="hero-box">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <span class="uni-pill">LOVELY PROFESSIONAL UNIVERSITY • DEPT. OF CSE • CAPSTONE PROJECT 2026</span>
        <span class="page-badge">PAGE 1 / 8</span>
      </div>
      <div class="hero-title">SportsVision AI</div>
      <div class="hero-sub">
        Computer Vision &amp; Deep Learning Pipeline for Broadcast Football Video Analytics,
        Multi-Object Tracking, Tactical Roster Normalization, and Spatial Kinematics
      </div>
      <div class="authors-grid">
        <div class="author-chip">
          <strong style="color:var(--green);">Sangam Thakur</strong> &nbsp;|&nbsp; Reg No: <strong>12403852</strong><br>
          <span style="color:var(--muted);">thakursangam07@gmail.com</span>
        </div>
        <div class="author-chip">
          <strong style="color:var(--blue);">Viren</strong> &nbsp;|&nbsp; Reg No: <strong>12409626</strong><br>
          <span style="color:var(--muted);">viren.lpu@gmail.com</span>
        </div>
      </div>
      <div style="font-size:12px; color:var(--blue);">
        🔗 Repository &amp; Live App: <a href="https://github.com/SangamThakur07/SportsVision-ai.git" target="_blank" style="color:var(--blue);">https://github.com/SangamThakur07/SportsVision-ai.git</a>
      </div>
    </div>

    <div class="grid-4">
      <div class="kpi-card" style="--accent:var(--green);" onclick="showSlide(7)" title="Jump to Benchmarks">
        <div class="kpi-val">94.8%</div>
        <div class="kpi-lbl">ResNet-18 Team Accuracy<br><strong style="color:var(--green);">+12.4% vs HSV Baseline</strong></div>
      </div>
      <div class="kpi-card" style="--accent:var(--blue);" onclick="showSlide(7)" title="Jump to Detection Results">
        <div class="kpi-val">0.882</div>
        <div class="kpi-lbl">YOLOv8 Player mAP@0.5<br><strong style="color:var(--blue);">89.4% Precision | 0.784 IoU</strong></div>
      </div>
      <div class="kpi-card" style="--accent:var(--amber);" onclick="showSlide(4)" title="Try ROI Simulator">
        <div class="kpi-val">100%</div>
        <div class="kpi-lbl">Sideline Noise Eliminated<br><strong style="color:var(--amber);">Calibrated 78% Pitch ROI</strong></div>
      </div>
      <div class="kpi-card" style="--accent:var(--purple);" onclick="showSlide(3)" title="Explore Pipeline">
        <div class="kpi-val">28.4 FPS</div>
        <div class="kpi-lbl">Real-Time GPU Throughput<br><strong style="color:var(--purple);">19 / 19 Unit Tests Passing</strong></div>
      </div>
    </div>
  </div>
  <div class="slide-footer">
    <span>Tip: Use ← / → arrows, keys 1–8, or click any KPI card above to jump directly.</span>
    <span>SportsVision AI • Page 1 of 8</span>
  </div>
</div>

<!-- ==================== PAGE 2: PROBLEM, OBJECTIVES & SCOPE ==================== -->
<div class="slide-container" id="slide-2">
  <div class="slide-header">
    <div>
      <div class="slide-category">01 • Motivation &amp; Research Formulation</div>
      <div class="slide-title">Problem Statement, Core Objectives &amp; Project Scope</div>
    </div>
    <div style="display:flex; gap:8px; align-items:center;">
      <div class="tab-bar no-print">
        <button class="tab-btn active" onclick="filterP2('all', this)">All</button>
        <button class="tab-btn" onclick="filterP2('challenges', this)">Challenges</button>
        <button class="tab-btn" onclick="filterP2('objectives', this)">O1–O6 &amp; Scope</button>
      </div>
      <span class="page-badge">PAGE 2 / 8</span>
    </div>
  </div>

  <div class="slide-body">
    <div class="grid-4" id="p2-challenges">
      <div class="card blue">
        <div class="card-title">1. Dynamic Panning</div>
        <ul>
          <li>Cameras pan, tilt &amp; zoom fast during attacks.</li>
          <li>Perspective compression shrinks far players.</li>
          <li>Breaks static background subtraction.</li>
        </ul>
      </div>
      <div class="card amber">
        <div class="card-title">2. Severe Occlusions</div>
        <ul>
          <li>Players overlap in tackles, headers &amp; boxes.</li>
          <li>Standard trackers lose line-of-sight.</li>
          <li>Triggers broken tracks &amp; ID switches.</li>
        </ul>
      </div>
      <div class="card red">
        <div class="card-title">3. Sideline Noise</div>
        <ul>
          <li>Captures coaches, cameramen &amp; ball boys.</li>
          <li>YOLO tags all as Class 0 ('Person').</li>
          <li>Inflates pitch count to 26–36 vs 22.</li>
        </ul>
      </div>
      <div class="card purple">
        <div class="card-title">4. Raw ID Inflation</div>
        <ul>
          <li>MOT assigns raw IDs (#1, #24, #58) on restarts.</li>
          <li>Analysts expect structured 11v11 lineups.</li>
          <li>Requires GK (#1) → ST (#11) mapping.</li>
        </ul>
      </div>
    </div>

    <div class="row" id="p2-objectives">
      <div class="card" style="flex:1.75;">
        <div class="card-title">Core Project Objectives (O1–O6)</div>
        <div class="grid-2" style="gap:8px;">
          <ul>
            <li><strong>O1 — Object Detection:</strong> Deploy YOLOv8 for Player (Class 0) &amp; Ball (Class 32) with mAP@0.5 &ge; 0.85.</li>
            <li><strong>O2 — Persistent MOT:</strong> Maintain continuous IDs via ByteTrack two-stage Kalman association.</li>
            <li><strong>O3 — Sideline Filtering:</strong> Apply spatial ROI pruning to remove 100% of non-pitch staff.</li>
          </ul>
          <ul>
            <li><strong>O4 — Tactical Normalization:</strong> Convert raw IDs into 22-player rosters (11 White vs 11 Red, GK &rarr; ST).</li>
            <li><strong>O5 — Jersey Embedding:</strong> Apply ResNet-18 transfer learning for clustering (&ge; 90% accuracy).</li>
            <li><strong>O6 — Cloud &amp; XAI:</strong> Deploy Streamlit Cloud app with Grad-CAM verification &amp; IEEE export.</li>
          </ul>
        </div>
      </div>

      <div class="card blue" style="flex:1;">
        <div class="card-title">Scope &amp; Boundaries</div>
        <ul>
          <li><strong>IN-SCOPE:</strong> Single-camera broadcast MP4 analysis; calibrated speed (km/h) &amp; distance (m); 2D Gaussian KDE pitch heatmaps; proximity ball possession; automated IEEE report export.</li>
          <li><strong>OUT-OF-SCOPE (Future):</strong> Semi-automated 3D offside lines, wearable heart-rate telemetry, multi-stadium camera stitching.</li>
        </ul>
      </div>
    </div>
  </div>
  <div class="slide-footer">
    <span>Lovely Professional University (CSE) • Sangam Thakur (12403852) &amp; Viren (12409626)</span>
    <span>SportsVision AI • Page 2 of 8</span>
  </div>
</div>

<!-- ==================== PAGE 3: 3-TIER ARCHITECTURE & CLOUD DEPLOYMENT ==================== -->
<div class="slide-container" id="slide-3">
  <div class="slide-header">
    <div>
      <div class="slide-category">02 • End-to-End Architecture &amp; Cloud Deployment</div>
      <div class="slide-title">3-Tier Analytics Pipeline &amp; Interactive Streamlit Cloud</div>
    </div>
    <span class="page-badge">PAGE 3 / 8</span>
  </div>

  <div class="slide-body">
    <div>
      <div class="pipe-grid">
        <div class="pipe-node active" onclick="selectStage(0, this)"><div class="pn-num">STAGE 1</div><div class="pn-name">Video I/O</div><div class="pn-sub">OpenCV Stream</div></div>
        <div class="pipe-node" onclick="selectStage(1, this)"><div class="pn-num">STAGE 2</div><div class="pn-name">YOLOv8</div><div class="pn-sub">Detection Head</div></div>
        <div class="pipe-node" onclick="selectStage(2, this)"><div class="pn-num">STAGE 3</div><div class="pn-name">78% ROI</div><div class="pn-sub">Spatial Filter</div></div>
        <div class="pipe-node" onclick="selectStage(3, this)"><div class="pn-num">STAGE 4</div><div class="pn-name">ByteTrack</div><div class="pn-sub">Kalman MOT</div></div>
        <div class="pipe-node" onclick="selectStage(4, this)"><div class="pn-num">STAGE 5</div><div class="pn-name">ResNet-18</div><div class="pn-sub">512-D K-Means</div></div>
        <div class="pipe-node" onclick="selectStage(5, this)"><div class="pn-num">STAGE 6</div><div class="pn-name">Roster</div><div class="pn-sub">11v11 GK→ST</div></div>
        <div class="pipe-node" onclick="selectStage(6, this)"><div class="pn-num">STAGE 7</div><div class="pn-name">Kinematics</div><div class="pn-sub">km/h &amp; KDE</div></div>
        <div class="pipe-node" onclick="selectStage(7, this)"><div class="pn-num">STAGE 8</div><div class="pn-name">Streamlit</div><div class="pn-sub">Cloud &amp; XAI</div></div>
      </div>
      <div class="pipe-inspector" id="pipeInspector" style="margin-top:8px;">
        <span><strong style="color:var(--green);">Stage 1 — Video I/O:</strong> Memory-safe OpenCV frame generator + letterbox aspect-ratio preserving resize (BGR→RGB).</span>
        <span style="color:var(--blue); font-size:11px; white-space:nowrap;">src/video/video_loader.py</span>
      </div>
    </div>

    <div class="grid-3">
      <div class="card blue">
        <div class="card-title">Tier 1: Presentation (Streamlit UI)</div>
        <ul>
          <li><strong>Source Video Preview:</strong> Watch full match clip before inference.</li>
          <li><strong>ROI Boundary Slider (65%–95%):</strong> Tune sideline filtering per camera.</li>
          <li><strong>Duration Selector:</strong> 5s quick demo, 15s tactical, or 30s (750 frames).</li>
          <li><strong>Team Tabs &amp; Charts:</strong> Team White (11) vs Team Red (11) speed charts &amp; IEEE export.</li>
        </ul>
      </div>
      <div class="card">
        <div class="card-title">Tier 2: Vision Processing Core</div>
        <ul>
          <li><strong>YOLOv8 Localized Head:</strong> Anchor-free Class 0 (Player) &amp; Class 32 (Ball).</li>
          <li><strong>78% ROI Pruning:</strong> Eliminates dugout, cameramen &amp; linesmen pre-MOT.</li>
          <li><strong>ByteTrack MOT:</strong> 2-stage high/low-confidence Kalman association.</li>
          <li><strong>ResNet-18 + Roster:</strong> 512-D torso embeddings + 11v11 normalizer.</li>
        </ul>
      </div>
      <div class="card amber">
        <div class="card-title">Tier 3: Analytics &amp; Persistence</div>
        <ul>
          <li><strong>Metric Calibration:</strong> FIFA 105m scale (0.08203 m/px).</li>
          <li><strong>Kinematics:</strong> 5-frame smoothed speed (km/h) &amp; Workrate zones.</li>
          <li><strong>2D Gaussian KDE:</strong> Continuous spatial density heatmaps (σ=28 px).</li>
          <li><strong>Persistence:</strong> Tracking CSV, sample JSON &amp; IEEE Paper export.</li>
        </ul>
      </div>
    </div>

    <div class="card purple" style="padding:11px 16px;">
      <div class="card-title" style="margin-bottom:4px;">Streamlit Community Cloud Deployment &amp; Resource Optimizations</div>
      <div style="display:flex; gap:18px; font-size:12px; color:var(--soft);">
        <span><strong style="color:var(--text);">CI/CD &amp; Headless:</strong> Linked to GitHub; <code>packages.txt</code> installs FFmpeg &amp; libGL.</span>
        <span><strong style="color:var(--text);">Memory Safety:</strong> <code>@st.cache_resource</code> caches weights once; stateless loop prevents RAM leaks.</span>
        <span><strong style="color:var(--text);">Speed:</strong> 750 frames (30s) in ~26s on GPU (~28.4 FPS).</span>
      </div>
    </div>
  </div>
  <div class="slide-footer">
    <span>Interactive: Click any of the 8 pipeline stages above to inspect its module &amp; function.</span>
    <span>SportsVision AI • Page 3 of 8</span>
  </div>
</div>

<!-- ==================== PAGE 4: DETECTION, 78% ROI SIMULATOR & BYTETRACK ==================== -->
<div class="slide-container" id="slide-4">
  <div class="slide-header">
    <div>
      <div class="slide-category">03 • Spatial Localization &amp; Tracking</div>
      <div class="slide-title">YOLOv8 Detection, Interactive 78% Pitch ROI &amp; ByteTrack MOT</div>
    </div>
    <span class="page-badge">PAGE 4 / 8</span>
  </div>

  <div class="slide-body">
    <div class="row">
      <div style="flex:1; display:flex; flex-direction:column; gap:12px;">
        <div class="card">
          <div class="card-title">YOLOv8 Single-Stage Anchor-Free Detection</div>
          <ul>
            <li><strong>Backbone &amp; Neck:</strong> CSPDarknet + C2f modules + PAN-FPN predicting box offsets directly.</li>
            <li><strong>Target Classes:</strong> Class 0 (Players &amp; Referees) and Class 32 (Sports Ball).</li>
            <li><strong>Ground-Contact Feet Coordinates:</strong> Measures boots on grass rather than torso center:</li>
          </ul>
          <div class="formula">x_ground = (x1 + x2) / 2  |  y_ground = y2  (28.4 FPS GPU / 14.2 FPS CPU)</div>
        </div>

        <div class="card amber" style="flex:1;">
          <div class="card-title">ByteTrack Two-Stage Multi-Object Tracking</div>
          <ul>
            <li><strong>Stage 1 (High-Score &ge; 0.50):</strong> Associates high-confidence boxes with Kalman predictions via Hungarian IoU distance.</li>
            <li><strong>Stage 2 (Low-Score 0.15–0.50):</strong> Recovers occluded players in aerial duels &amp; penalty-box congestion where confidence drops.</li>
            <li><strong>Trails &amp; Buffer:</strong> Keeps 30-frame rolling feet trajectory trails and 30-frame occlusion buffer before terminating IDs.</li>
          </ul>
        </div>
      </div>

      <div class="card blue" style="flex:1.08;">
        <div class="card-title">Interactive Pitch ROI Cutoff Simulator (Default: 78% H)</div>
        <div class="formula">Ω_pitch = {(x, y) | 0.01W &le; x &le; 0.99W &and; 0.15H &le; y_ground &le; Cutoff}</div>
        <p style="font-size:11.8px; color:var(--soft); margin:4px 0 8px;">
          Drag the slider below to test how the spatial ROI gate separates pitch players from sideline personnel:
        </p>

        <div class="roi-sim-box">
          <div class="roi-slider-row">
            <strong style="color:var(--blue);">Pitch Cutoff Y:</strong>
            <input type="range" id="roiSlider" min="65" max="96" value="78" oninput="updateROI(this.value)">
            <span id="roiVal" style="font-weight:800; color:var(--green); min-width:44px;">78%</span>
            <button class="tab-btn" onclick="resetROI()" style="padding:3px 8px; font-size:10.5px;">Reset 78%</button>
          </div>
          <div id="roiList">
            <div class="roi-item kept" data-y="70.3"><span>⚽ Deepest Active Pitch Player</span><span>y = 70.3% (759 px) → <strong class="roi-status">✅ KEPT</strong></span></div>
            <div class="roi-item pruned" data-y="87.9"><span>🧥 Coach in Technical Dugout</span><span>y = 87.9% (949 px) → <strong class="roi-status">❌ PRUNED</strong></span></div>
            <div class="roi-item pruned" data-y="91.0"><span>🚩 Touchline Assistant Referee</span><span>y = 91.0% (982 px) → <strong class="roi-status">❌ PRUNED</strong></span></div>
            <div class="roi-item pruned" data-y="93.4"><span>📷 Sideline Broadcast Cameraman</span><span>y = 93.4% (1009 px) → <strong class="roi-status">❌ PRUNED</strong></span></div>
            <div class="roi-item pruned" data-y="95.0"><span>🏃 Ball Boy / Pitch Staff</span><span>y = 95.0% (1026 px) → <strong class="roi-status">❌ PRUNED</strong></span></div>
          </div>
          <div id="roiSummary" style="margin-top:8px; font-size:11.5px; font-weight:700; color:var(--green);">
            Result at 78%: 100% sideline noise eliminated • 100% pitch players preserved!
          </div>
        </div>
      </div>
    </div>
  </div>
  <div class="slide-footer">
    <span>Interactive: Drag the Pitch Cutoff slider to verify why 78% provides optimal separation safety margin.</span>
    <span>SportsVision AI • Page 4 of 8</span>
  </div>
</div>

<!-- ==================== PAGE 5: RESNET-18 & 22-PLAYER ROSTER ==================== -->
<div class="slide-container" id="slide-5">
  <div class="slide-header">
    <div>
      <div class="slide-category">04 • Deep Appearance Embedding &amp; Domain Normalization</div>
      <div class="slide-title">ResNet-18 Team Clustering &amp; Tactical 22-Player Roster</div>
    </div>
    <span class="page-badge">PAGE 5 / 8</span>
  </div>

  <div class="slide-body">
    <div class="row">
      <div style="flex:0.95; display:flex; flex-direction:column; gap:12px;">
        <div class="card">
          <div class="card-title">ResNet-18 Transfer Learning Classifier</div>
          <ul>
            <li><strong>Upper-Torso Crop:</strong> <code>y &isin; [y1+0.12h, y1+0.55h]</code>, <code>x &isin; [x1+0.15w, x2-0.15w]</code> isolates shirt &amp; removes head/grass.</li>
            <li><strong>512-D Embedding:</strong> ImageNet-pretrained ResNet-18 truncated at <code>layer4</code> produces feature vector <code>f_i &isin; R^512</code>.</li>
            <li><strong>Temporal Aggregation:</strong> Averages embeddings across frames per ID to eliminate floodlight glare.</li>
            <li><strong>K-Means (K=2):</strong> Splits teams using luminance <code>Y = 0.299R + 0.587G + 0.114B</code> (<strong>94.8% Accuracy</strong>).</li>
          </ul>
        </div>

        <div class="card blue" style="flex:1;">
          <div class="card-title">Resolving Tracker ID Inflation</div>
          <ul>
            <li><strong>CV Problem:</strong> ByteTrack increments counters (#1, #24, #58) on occlusion restarts.</li>
            <li><strong>Continuity Selection:</strong> Ranks tracklets per team by frame presence and selects top 11 active pitch players each (<strong>11 + 11 = 22</strong>).</li>
            <li><strong>Officials Registry:</strong> Referees &amp; fragments route cleanly to <em>Officials &amp; Peripheral</em>.</li>
          </ul>
        </div>
      </div>

      <div class="card amber" style="flex:1.15;">
        <div class="card-title">
          <span>Depth-Ordered Tactical Roster (#1 GK &rarr; #11 LW)</span>
          <div class="tab-bar no-print" style="margin:0;">
            <button class="tab-btn active" onclick="switchTeam('white', this)">Team White (11)</button>
            <button class="tab-btn" onclick="switchTeam('red', this)">Team Red (11)</button>
          </div>
        </div>
        <p style="font-size:11.5px; color:var(--soft); margin-bottom:8px;">
          Sorts each team's 11 players along mean pitch coordinate <code>x</code> from own goal line to opponent goal. Click any player to inspect role:
        </p>
        <div class="roster-grid" id="rosterGrid"></div>
        <div id="rosterDetail" style="margin-top:8px; background:#0A101F; border-left:3px solid var(--amber); padding:8px 12px; border-radius:6px; font-size:11.8px; color:var(--text);">
          Selected: <strong style="color:var(--amber);">White #9 (ST) — Center Forward</strong> | Highest central attacking spearhead • Avg Speed: 11.2 km/h • Top Sprint: 25.8 km/h
        </div>
      </div>
    </div>
  </div>
  <div class="slide-footer">
    <span>Interactive: Toggle Team White / Team Red and click any jersey pill (#1–#11) to view role details.</span>
    <span>SportsVision AI • Page 5 of 8</span>
  </div>
</div>

<!-- ==================== PAGE 6: KINEMATICS, KDE HEATMAPS & POSSESSION ==================== -->
<div class="slide-container" id="slide-6">
  <div class="slide-header">
    <div>
      <div class="slide-category">05 • Quantitative Match Intelligence</div>
      <div class="slide-title">Spatial Kinematics, 2D Gaussian Heatmaps &amp; Ball Possession</div>
    </div>
    <span class="page-badge">PAGE 6 / 8</span>
  </div>

  <div class="slide-body">
    <div class="grid-3">
      <div class="card">
        <div class="card-title">Physical Kinematics (m &amp; km/h)</div>
        <ul>
          <li><strong>FIFA Calibration:</strong> Scaled to 105m pitch on 1280px canvas: <code>s_m = 0.08203 m/px</code>.</li>
        </ul>
        <div class="formula">d_i = s_m &middot; &radic;(&Delta;x&sup2; + &Delta;y&sup2;) [m]<br>v_i = (d_i / &Delta;t) &times; 3.6 [km/h]</div>
        <ul>
          <li><strong>5-Frame Smoothing:</strong> Rolling average suppresses detection jitter.</li>
          <li><strong>⚡ Sprinting:</strong> &gt; 20 km/h (breakaways)</li>
          <li><strong>🏃 Active Run:</strong> 12–20 km/h (pressing)</li>
          <li><strong>🚶 Positional:</strong> &lt; 12 km/h (shape hold)</li>
        </ul>
      </div>

      <div class="card blue">
        <div class="card-title">2D Gaussian KDE Heatmaps</div>
        <ul>
          <li><strong>Continuous Density:</strong> Models spatial occupancy over calibrated FIFA pitch canvas.</li>
        </ul>
        <div class="formula">f&#770;(x,y) = (1/2&pi;&sigma;&sup2;N) &Sigma; exp(-((x-x_n)&sup2;+(y-y_n)&sup2;)/2&sigma;&sup2;)</div>
        <ul>
          <li><strong>Bandwidth Kernel:</strong> <code>&sigma; = 28.0 px</code> highlights pressing traps &amp; wing overloads.</li>
          <li><strong>Mode 1:</strong> Full Match Spatial Density</li>
          <li><strong>Mode 2:</strong> Individual Player Corridor</li>
          <li><strong>Mode 3:</strong> Team Shape &amp; Territory</li>
        </ul>
      </div>

      <div class="card amber">
        <div class="card-title">Ball Possession &amp; Formation</div>
        <ul>
          <li><strong>Nearest-Feet Rule:</strong> Assigns frame control to closest player feet within <code>80 px</code>:</li>
        </ul>
        <div class="formula">k*(t) = argmin_k || p_ball(t) - p_k(t) ||</div>
        <ul>
          <li><strong>Formation Spread:</strong> Mean distance of 11 players from team centroid (m).</li>
          <li><strong>Pitch Territory:</strong> Convex hull polygon area occupied on pitch (m&sup2;).</li>
          <li><strong>Tactical Insight:</strong> Wide attack (&gt;35m) vs compact defense (&lt;25m).</li>
        </ul>
      </div>
    </div>

    <!-- Interactive Kinematics Calculator -->
    <div class="card purple" style="padding:12px 16px;">
      <div class="card-title" style="margin-bottom:6px;">
        <span>⚡ Interactive Kinematics &amp; Workrate Simulator</span>
        <span id="calcBadge" style="background:rgba(16,185,129,0.2); color:var(--green); padding:3px 10px; border-radius:999px; font-size:11.5px;">⚡ High Sprint (25.8 km/h)</span>
      </div>
      <div style="display:grid; grid-template-columns: 1fr 1fr 1.2fr; gap:16px; align-items:center;">
        <div style="font-size:12px;">
          <div style="display:flex; justify-content:space-between;"><span>Pixel Displacement (&Delta;d_px per frame):</span><strong id="lblPx" style="color:var(--blue);">3.5 px</strong></div>
          <input type="range" id="pxSlider" min="0.5" max="5.5" step="0.1" value="3.5" oninput="calcKinematics()" style="width:100%;">
        </div>
        <div style="font-size:12px;">
          <div style="display:flex; justify-content:space-between;"><span>Broadcast Frame Rate (FPS):</span><strong id="lblFps" style="color:var(--amber);">25 FPS</strong></div>
          <input type="range" id="fpsSlider" min="15" max="60" step="5" value="25" oninput="calcKinematics()" style="width:100%;">
        </div>
        <div style="background:#0A101F; border:1px solid var(--border); border-radius:8px; padding:8px 12px; display:flex; justify-content:space-around; text-align:center;">
          <div><div style="font-size:10px; color:var(--muted);">STEP DIST</div><strong id="outDist" style="color:var(--text); font-size:14px;">0.287 m</strong></div>
          <div><div style="font-size:10px; color:var(--muted);">SPEED</div><strong id="outSpeed" style="color:var(--green); font-size:14px;">25.8 km/h</strong></div>
          <div><div style="font-size:10px; color:var(--muted);">30s DIST</div><strong id="out30s" style="color:var(--blue); font-size:14px;">215.3 m</strong></div>
        </div>
      </div>
    </div>
  </div>
  <div class="slide-footer">
    <span>Interactive: Adjust pixel movement &amp; FPS sliders to compute real-time FIFA metric speed and workrate tier.</span>
    <span>SportsVision AI • Page 6 of 8</span>
  </div>
</div>

<!-- ==================== PAGE 7: VISUALS, BENCHMARKS & GRAD-CAM ==================== -->
<div class="slide-container" id="slide-7">
  <div class="slide-header">
    <div>
      <div class="slide-category">06 • Empirical Verification &amp; Explainable AI</div>
      <div class="slide-title">Live Visual Walkthrough, Benchmarks &amp; Grad-CAM XAI</div>
    </div>
    <div style="display:flex; gap:8px; align-items:center;">
      <div class="tab-bar no-print">
        <button class="tab-btn active" onclick="switchP7('visuals', this)">Visual Evidence &amp; Benchmarks</button>
        <button class="tab-btn" onclick="switchP7('table', this)">Detailed Metric Comparison</button>
      </div>
      <span class="page-badge">PAGE 7 / 8</span>
    </div>
  </div>

  <div class="slide-body">
    <div id="p7-visuals">
      <div class="grid-3">
        <div class="img-card" onclick="openLightbox('IMG_MATCH_PLACEHOLDER', 'Fig. A: Live YOLOv8 + ByteTrack on 1080p Bundesliga broadcast with HUD, persistent IDs & feet points.')">
          <img src="IMG_MATCH_PLACEHOLDER" alt="Live Match Tracking">
          <div class="img-cap"><strong>Fig. A:</strong> Live YOLOv8 + ByteTrack on 1080p Bundesliga broadcast (click to zoom)</div>
        </div>
        <div class="img-card" onclick="openLightbox('IMG_HEATMAP_PLACEHOLDER', 'Fig. B: 2D Gaussian KDE pitch activity heatmap (σ = 28px) overlaid on FIFA pitch.')">
          <img src="IMG_HEATMAP_PLACEHOLDER" alt="Match Activity Heatmap">
          <div class="img-cap"><strong>Fig. B:</strong> 2D Gaussian KDE Pitch Heatmap (&sigma;=28px) (click to zoom)</div>
        </div>
        <div class="img-card" onclick="openLightbox('IMG_GRADCAM_PLACEHOLDER', 'Fig. C: ResNet-18 Grad-CAM saliency confirms focus on jersey torso, ignoring background grass.')">
          <img src="IMG_GRADCAM_PLACEHOLDER" alt="Grad-CAM Saliency">
          <div class="img-cap"><strong>Fig. C:</strong> ResNet-18 Grad-CAM Saliency Map (click to zoom)</div>
        </div>
      </div>

      <div class="row" style="margin-top:12px;">
        <div class="card" style="flex:1;">
          <div class="card-title">YOLOv8 Detection Benchmarks (Mean mAP@0.5: 0.837)</div>
          <div class="bar-row"><div class="bar-lbl"><span>Player Precision</span><strong>89.4%</strong></div><div class="bar-track"><div class="bar-fill" style="width:89.4%; background:var(--green);"></div></div></div>
          <div class="bar-row"><div class="bar-lbl"><span>Player mAP@0.5</span><strong>88.2%</strong></div><div class="bar-track"><div class="bar-fill" style="width:88.2%; background:var(--blue);"></div></div></div>
          <div class="bar-row"><div class="bar-lbl"><span>Player Recall / Mean IoU</span><strong>86.1% / 78.4%</strong></div><div class="bar-track"><div class="bar-fill" style="width:86.1%; background:var(--purple);"></div></div></div>
          <div class="bar-row" style="margin-bottom:0;"><div class="bar-lbl"><span>Sports Ball Precision / mAP@0.5</span><strong>82.7% / 79.1%</strong></div><div class="bar-track"><div class="bar-fill" style="width:82.7%; background:var(--amber);"></div></div></div>
        </div>

        <div class="card blue" style="flex:1;">
          <div class="card-title">Team Classification: ResNet-18 vs HSV (+12.4% Gain)</div>
          <div class="bar-row"><div class="bar-lbl"><span>Pretrained ResNet-18 (Ours) — 94.9% F1</span><strong style="color:var(--green);">94.8%</strong></div><div class="bar-track"><div class="bar-fill" style="width:94.8%; background:var(--green);"></div></div></div>
          <div class="bar-row"><div class="bar-lbl"><span>3D HSV Color Histogram — 82.7% F1</span><strong style="color:var(--amber);">82.4%</strong></div><div class="bar-track"><div class="bar-fill" style="width:82.4%; background:var(--amber);"></div></div></div>
          <ul style="margin-top:8px;">
            <li><strong>Why ResNet-18 Wins:</strong> Captures deep textural jersey features immune to stadium shadows &amp; floodlight glare.</li>
            <li><strong>78% ROI Efficacy:</strong> 100% sideline removal (Coach 87.9%, Linesman 91.0%, Camera 93.4%, Staff 95.0% pruned; Player 70.3% kept).</li>
          </ul>
        </div>
      </div>
    </div>

    <div id="p7-table" style="display:none;">
      <div class="card">
        <div class="card-title">Full Quantitative Evaluation Matrix</div>
        <table style="width:100%; border-collapse:collapse; font-size:12.5px; color:var(--soft);">
          <thead>
            <tr style="border-bottom:2px solid var(--border); color:var(--green); text-align:left;">
              <th style="padding:10px;">Module / Metric</th>
              <th style="padding:10px;">Target Class / Baseline</th>
              <th style="padding:10px;">SportsVision AI Score</th>
              <th style="padding:10px;">Technical Significance</th>
            </tr>
          </thead>
          <tbody>
            <tr style="border-bottom:1px solid var(--border);"><td style="padding:9px;">YOLOv8 Player Precision / Recall</td><td>Class 0 (Person)</td><td><strong>89.4% / 86.1%</strong></td><td>Robust multi-player localization under motion blur</td></tr>
            <tr style="border-bottom:1px solid var(--border);"><td style="padding:9px;">YOLOv8 Player mAP@0.5 / Mean IoU</td><td>Class 0 (Person)</td><td><strong>0.882 / 0.784</strong></td><td>Exceeds O1 objective threshold (&ge; 0.85)</td></tr>
            <tr style="border-bottom:1px solid var(--border);"><td style="padding:9px;">Sports Ball Precision / mAP@0.5</td><td>Class 32 (Sports Ball)</td><td><strong>82.7% / 0.791</strong></td><td>Tracks small fast-moving ball; Overall mAP@0.5 = <strong>0.837</strong></td></tr>
            <tr style="border-bottom:1px solid var(--border);"><td style="padding:9px;">Team Classification Accuracy</td><td>ResNet-18 vs HSV (82.4%)</td><td><strong>94.8% (F1: 94.9%)</strong></td><td><strong>+12.4%</strong> improvement; shadow &amp; glare invariant</td></tr>
            <tr style="border-bottom:1px solid var(--border);"><td style="padding:9px;">Sideline Noise Pruning</td><td>78% Spatial ROI Gate</td><td><strong>100% Removed</strong></td><td>Prunes Coach, Linesman, Cameraman, Ball Boy cleanly</td></tr>
            <tr><td style="padding:9px;">Inference &amp; Automated Tests</td><td>GPU / Pytest Suite</td><td><strong>28.4 FPS / 19 of 19</strong></td><td>30s (750 frames) processed in ~26s; 100% test pass</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
  <div class="slide-footer">
    <span>Interactive: Click any screenshot to zoom fullscreen, or toggle Detailed Metric Comparison above.</span>
    <span>SportsVision AI • Page 7 of 8</span>
  </div>
</div>

<!-- ==================== PAGE 8: CONCLUSION, VIVA Q&A & FUTURE SCOPE ==================== -->
<div class="slide-container" id="slide-8">
  <div class="slide-header">
    <div>
      <div class="slide-category">07 • Summary, Defense &amp; Future Roadmap</div>
      <div class="slide-title">Conclusion, Interactive Viva Q&amp;A &amp; Future Scope</div>
    </div>
    <div style="display:flex; gap:8px; align-items:center;">
      <button class="tab-btn no-print" onclick="toggleAllViva()">Toggle All Viva Answers</button>
      <span class="page-badge">PAGE 8 / 8</span>
    </div>
  </div>

  <div class="slide-body">
    <div class="grid-3">
      <div class="card">
        <div class="card-title">Summary of Achievements</div>
        <ul>
          <li><strong>100% Objectives Met:</strong> All 6 objectives (O1–O6) verified on 1080p Bundesliga footage.</li>
          <li><strong>Zero Sideline Leakage:</strong> Calibrated 78% ROI prunes 100% of coaches, linesmen &amp; camera crew.</li>
          <li><strong>True 22-Player Rosters:</strong> Maps noisy MOT counters into 11 White vs 11 Red (#1 GK &rarr; #11 LW).</li>
          <li><strong>+12.4% Team Gain:</strong> ResNet-18 achieves 94.8% accuracy vs 82.4% HSV with Grad-CAM proof.</li>
          <li><strong>Real-Time Analytics:</strong> Smoothed km/h speed, 2D KDE heatmaps &amp; possession at 28.4 FPS.</li>
          <li><strong>19 / 19 Tests Passing:</strong> Full automated pytest suite verified.</li>
        </ul>
      </div>

      <div class="card amber">
        <div class="card-title">Viva Examination Q&amp;A (Click to Reveal)</div>
        <div class="viva-item open">
          <button class="viva-q" onclick="toggleViva(this)">Q1: Why ByteTrack over DeepSORT? <span>▾</span></button>
          <div class="viva-a">ByteTrack associates low-confidence detections (0.15–0.50), preventing track loss and ID switches during aerial duels and penalty-box congestion.</div>
        </div>
        <div class="viva-item">
          <button class="viva-q" onclick="toggleViva(this)">Q2: Why 78% Pitch Cutoff? <span>▸</span></button>
          <div class="viva-a">The deepest active pitch player sits at y = 70.3%, whereas sideline staff sit at y &ge; 87.9%. 78% provides an optimal geometric safety margin.</div>
        </div>
        <div class="viva-item">
          <button class="viva-q" onclick="toggleViva(this)">Q3: Why ResNet-18 over HSV? <span>▸</span></button>
          <div class="viva-a">HSV fails under stadium shadows &amp; floodlight glare; ResNet-18 layer4 captures spatial jersey textures invariant to lighting shifts.</div>
        </div>
        <div class="viva-item" style="margin-bottom:0;">
          <button class="viva-q" onclick="toggleViva(this)">Q4: Why do some players move less? <span>▸</span></button>
          <div class="viva-a">Defenders hold compact tactical zones (&lt;12 km/h) during short clips while wingers &amp; strikers execute high-speed sprints (&gt;25 km/h).</div>
        </div>
      </div>

      <div class="card blue">
        <div class="card-title">Future Research Roadmap</div>
        <ul>
          <li><strong>1. Automated 3&times;3 Homography:</strong> Detect pitch line &amp; circle intersections to compute dynamic per-frame homography under camera pan/zoom.</li>
          <li><strong>2. Tactical Event Detection:</strong> Automated offside lines, passing network graphs, pressing traps, and counter-attack xT models.</li>
          <li><strong>3. Multi-Camera Re-ID:</strong> Fuse wide broadcast &amp; behind-goal angles for uninterrupted 90-minute stadium tracking.</li>
        </ul>
        <div style="margin-top:auto; background:#0A101F; border:1px solid var(--blue); border-radius:8px; padding:10px 12px; text-align:center;">
          <strong style="color:var(--green); font-size:13px;">Thank You! Ready for Evaluation &amp; Demo</strong><br>
          <span style="font-size:11px; color:var(--muted);">Sangam Thakur (12403852) &bull; Viren (12409626)<br>Lovely Professional University &bull; CSE 2026</span>
        </div>
      </div>
    </div>
  </div>
  <div class="slide-footer">
    <span>Interactive: Click any Viva question to test yourself, or click Print / Save 8-Page PDF below.</span>
    <span>SportsVision AI • Page 8 of 8</span>
  </div>
</div>

<!-- LIGHTBOX MODAL -->
<div class="lightbox" id="lightbox" onclick="this.classList.remove('open')">
  <img id="lbImg" src="" alt="Zoomed visual">
  <p id="lbCap"></p>
</div>

<!-- FLOATING CONTROLS -->
<div class="controls-bar">
  <button class="nav-btn" onclick="prevSlide()">&#10094; Prev</button>
  <span class="slide-counter" id="counter">Page 1 of 8</span>
  <button class="nav-btn" onclick="nextSlide()">Next &#10095;</button>
  <button class="nav-btn ghost" onclick="toggleFullscreen()">⛶ Fullscreen</button>
  <button class="nav-btn sec" onclick="window.print()">🖨️ Print / Save 8-Page PDF</button>
</div>

<script>
  let currentSlide = 1;
  const totalSlides = 8;

  function showSlide(n) {
    if (n < 1) n = 1;
    if (n > totalSlides) n = totalSlides;
    currentSlide = n;

    document.querySelectorAll('.slide-container').forEach(el => el.classList.remove('active'));
    document.getElementById('slide-' + currentSlide).classList.add('active');

    document.querySelectorAll('.page-pill').forEach((p, idx) => {
      p.classList.toggle('active', idx + 1 === currentSlide);
    });

    document.getElementById('counter').innerText = 'Page ' + currentSlide + ' of ' + totalSlides;
    document.getElementById('progressFill').style.width = ((currentSlide / totalSlides) * 100) + '%';
  }

  function nextSlide() { showSlide(currentSlide + 1); }
  function prevSlide() { showSlide(currentSlide - 1); }

  function toggleFullscreen() {
    if (!document.fullscreenElement) {
      document.documentElement.requestFullscreen().catch(() => {});
    } else {
      document.exitFullscreen().catch(() => {});
    }
  }

  document.addEventListener('keydown', (e) => {
    if (e.target.tagName === 'INPUT') return;
    if (e.key === 'ArrowRight' || e.key === ' ') { e.preventDefault(); nextSlide(); }
    if (e.key === 'ArrowLeft') prevSlide();
    if (e.key >= '1' && e.key <= '8') showSlide(parseInt(e.key, 10));
    if (e.key === 'f' || e.key === 'F') toggleFullscreen();
    if (e.key === 'Escape') document.getElementById('lightbox').classList.remove('open');
  });

  // Page 2 Filter
  function filterP2(mode, btn) {
    btn.parentElement.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    const ch = document.getElementById('p2-challenges');
    const ob = document.getElementById('p2-objectives');
    ch.style.display = (mode === 'all' || mode === 'challenges') ? 'grid' : 'none';
    ob.style.display = (mode === 'all' || mode === 'objectives') ? 'flex' : 'none';
  }

  // Page 3 Pipeline Explorer
  const pipeSpecs = [
    ['Stage 1 — Video I/O:', 'Memory-safe OpenCV frame generator + letterbox aspect-ratio preserving resize (BGR→RGB).', 'src/video/video_loader.py'],
    ['Stage 2 — YOLOv8 Detection:', 'Anchor-free CSPDarknet+C2f+PAN-FPN detecting Class 0 (Player) & Class 32 (Sports Ball) at 28.4 FPS.', 'src/detection/detector.py'],
    ['Stage 3 — 78% Pitch ROI:', 'Spatial boundary filter Ω_pitch pruning 100% of sideline coaches, cameramen & linesmen (y > 0.78H).', 'src/tracking/tracker.py'],
    ['Stage 4 — ByteTrack MOT:', 'Two-stage Kalman + Hungarian matching preserving occluded tracklets across 30-frame buffer.', 'config/sports_bytetrack.yaml'],
    ['Stage 5 — ResNet-18 Team ID:', 'Extracts 512-D upper-torso jersey embeddings and clusters Team White vs Team Red via K-Means (94.8%).', 'src/classification/team_classifier.py'],
    ['Stage 6 — Roster Normalizer:', 'Locks top 11 continuous tracks per team and orders #1 GK → #11 LW along longitudinal pitch depth.', 'src/analytics/roster.py'],
    ['Stage 7 — Kinematics & KDE:', 'Computes FIFA-calibrated distance (m), 5-frame speed (km/h), 2D Gaussian KDE (σ=28px) & possession.', 'src/analytics/movement.py'],
    ['Stage 8 — Streamlit & XAI:', 'Cloud UI with video preview, ROI slider, 22-player lineup cards, Grad-CAM XAI & IEEE export.', 'app.py']
  ];
  function selectStage(idx, el) {
    document.querySelectorAll('.pipe-node').forEach(n => n.classList.remove('active'));
    el.classList.add('active');
    const [t, d, f] = pipeSpecs[idx];
    document.getElementById('pipeInspector').innerHTML =
      '<span><strong style="color:var(--green);">' + t + '</strong> ' + d + '</span>' +
      '<span style="color:var(--blue); font-size:11px; white-space:nowrap;">' + f + '</span>';
  }

  // Page 4 ROI Cutoff Simulator
  function updateROI(val) {
    const cutoff = parseFloat(val);
    document.getElementById('roiVal').innerText = val + '%';
    let keptPlayers = 0, prunedStaff = 0, totalStaff = 4;
    document.querySelectorAll('#roiList .roi-item').forEach((item, idx) => {
      const y = parseFloat(item.dataset.y);
      const isKept = y <= cutoff;
      item.classList.toggle('kept', isKept);
      item.classList.toggle('pruned', !isKept);
      item.querySelector('.roi-status').innerText = isKept ? '✅ KEPT' : '❌ PRUNED';
      if (idx === 0 && isKept) keptPlayers = 1;
      if (idx > 0 && !isKept) prunedStaff++;
    });
    const sumEl = document.getElementById('roiSummary');
    if (keptPlayers === 1 && prunedStaff === totalStaff) {
      sumEl.style.color = 'var(--green)';
      sumEl.innerText = 'Result at ' + val + '%: 100% sideline noise eliminated • 100% pitch players preserved!';
    } else if (keptPlayers === 0) {
      sumEl.style.color = 'var(--red)';
      sumEl.innerText = 'Warning (' + val + '%): Cutoff too tight — active pitch players near touchline get clipped!';
    } else {
      sumEl.style.color = 'var(--amber)';
      sumEl.innerText = 'Warning (' + val + '%): ' + (totalStaff - prunedStaff) + ' sideline person(s) leak into player count!';
    }
  }
  function resetROI() {
    document.getElementById('roiSlider').value = 78;
    updateROI(78);
  }

  // Page 5 Tactical Roster Switcher
  const rosterData = {
    white: [
      ['#1', 'Goalkeeper (GK)', 'Deepest penalty-area anchor • Avg 3.1 km/h'],
      ['#2', 'Right Back (RB)', 'Defensive right flank • Top 19.2 km/h'],
      ['#3', 'Center Back (CB)', 'Left-central defensive spine • Avg 4.2 km/h'],
      ['#4', 'Center Back (CB)', 'Right-central stopper • Avg 3.9 km/h'],
      ['#5', 'Left Back (LB)', 'Overlapping left defender • Top 18.6 km/h'],
      ['#6', 'Defensive Mid (CDM)', 'Holding midfield pivot • Top 15.3 km/h'],
      ['#7', 'Right Mid (RM)', 'Wide transition sprint • Top 23.4 km/h'],
      ['#8', 'Central Mid (CM)', 'Box-to-box engine room • Top 17.8 km/h'],
      ['#9', 'Center Forward (ST)', 'Central attacking spearhead • Top 25.8 km/h'],
      ['#10', 'Attacking Mid (CAM)', 'Creative playmaker • Top 21.1 km/h'],
      ['#11', 'Left Winger (LW)', 'Fastest attacking flank • Top 26.4 km/h']
    ],
    red: [
      ['#1', 'Goalkeeper (GK)', 'Shot-stopper & sweep anchor • Avg 2.8 km/h'],
      ['#2', 'Right Back (RB)', 'Right defensive flank • Top 18.1 km/h'],
      ['#3', 'Center Back (CB)', 'Defensive zone organizer • Avg 4.5 km/h'],
      ['#4', 'Center Back (CB)', 'Central aerial stopper • Avg 4.3 km/h'],
      ['#5', 'Left Back (LB)', 'Left touchline recovery • Top 19.4 km/h'],
      ['#6', 'Defensive Mid (CDM)', 'Midfield screen & press • Top 16.2 km/h'],
      ['#7', 'Right Mid (RM)', 'Right flank counter runner • Top 22.8 km/h'],
      ['#8', 'Central Mid (CM)', 'Ball progression hub • Top 18.5 km/h'],
      ['#9', 'Center Forward (ST)', 'Target striker • Top 25.2 km/h'],
      ['#10', 'Attacking Mid (CAM)', 'Pocket playmaker • Top 20.8 km/h'],
      ['#11', 'Left Winger (LW)', 'Left wide attacker • Top 26.1 km/h']
    ]
  };
  let activeTeam = 'white';
  function renderRoster(team) {
    activeTeam = team;
    const grid = document.getElementById('rosterGrid');
    grid.innerHTML = rosterData[team].map(([num, role, info], i) => {
      const label = (team === 'white' ? 'White ' : 'Red ') + num;
      return `<div class="player-pill" onclick="selectPlayer('${label}', '${role}', '${info}')">
        <span><span class="j-num">${num}</span><strong>${role}</strong></span>
        <span style="color:var(--muted); font-size:10.5px;">${team === 'white' ? '⚪' : '🔴'} Inspect</span>
      </div>`;
    }).join('');
    const [n0, r0, i0] = rosterData[team][8];
    selectPlayer((team === 'white' ? 'White ' : 'Red ') + n0, r0, i0);
  }
  function switchTeam(team, btn) {
    btn.parentElement.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    renderRoster(team);
  }
  function selectPlayer(label, role, info) {
    document.getElementById('rosterDetail').innerHTML =
      `Selected: <strong style="color:var(--amber);">${label} — ${role}</strong> | ${info}`;
  }
  renderRoster('white');

  // Page 6 Kinematics Calculator
  function calcKinematics() {
    const px = parseFloat(document.getElementById('pxSlider').value);
    const fps = parseFloat(document.getElementById('fpsSlider').value);
    document.getElementById('lblPx').innerText = px.toFixed(1) + ' px';
    document.getElementById('lblFps').innerText = fps + ' FPS';
    const dStep = px * 0.08203;
    const vKmh = dStep * fps * 3.6;
    const dist30 = dStep * fps * 30;
    document.getElementById('outDist').innerText = dStep.toFixed(3) + ' m';
    document.getElementById('outSpeed').innerText = vKmh.toFixed(1) + ' km/h';
    document.getElementById('out30s').innerText = dist30.toFixed(1) + ' m';
    const badge = document.getElementById('calcBadge');
    if (vKmh > 20) {
      badge.style.background = 'rgba(16,185,129,0.2)'; badge.style.color = 'var(--green)';
      badge.innerText = '⚡ High Sprint (' + vKmh.toFixed(1) + ' km/h)';
    } else if (vKmh >= 12) {
      badge.style.background = 'rgba(56,189,248,0.2)'; badge.style.color = 'var(--blue)';
      badge.innerText = '🏃 Active Running (' + vKmh.toFixed(1) + ' km/h)';
    } else {
      badge.style.background = 'rgba(245,158,11,0.2)'; badge.style.color = 'var(--amber)';
      badge.innerText = '🚶 Positional Zone (' + vKmh.toFixed(1) + ' km/h)';
    }
  }
  calcKinematics();

  // Page 7 Tab Switcher & Lightbox
  function switchP7(view, btn) {
    btn.parentElement.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById('p7-visuals').style.display = view === 'visuals' ? 'block' : 'none';
    document.getElementById('p7-table').style.display = view === 'table' ? 'block' : 'none';
  }
  function openLightbox(src, cap) {
    document.getElementById('lbImg').src = src;
    document.getElementById('lbCap').innerText = cap + '  (Click anywhere or press Esc to close)';
    document.getElementById('lightbox').classList.add('open');
  }

  // Page 8 Viva Accordion
  function toggleViva(btn) {
    const item = btn.parentElement;
    item.classList.toggle('open');
    btn.querySelector('span').innerText = item.classList.contains('open') ? '▾' : '▸';
  }
  function toggleAllViva() {
    const items = document.querySelectorAll('.viva-item');
    const anyClosed = Array.from(items).some(i => !i.classList.contains('open'));
    items.forEach(i => {
      i.classList.toggle('open', anyClosed);
      i.querySelector('.viva-q span').innerText = anyClosed ? '▾' : '▸';
    });
  }
</script>
</body>
</html>
"""

html_final = template.replace("IMG_MATCH_PLACEHOLDER", img_match)
html_final = html_final.replace("IMG_HEATMAP_PLACEHOLDER", img_heatmap)
html_final = html_final.replace("IMG_GRADCAM_PLACEHOLDER", img_gradcam)


def main():
    os.makedirs("outputs/reports", exist_ok=True)
    with open("SportsVision_AI_Slides.html", "w", encoding="utf-8") as f:
        f.write(html_final)
    with open("outputs/reports/SportsVision_AI_Slides.html", "w", encoding="utf-8") as f:
        f.write(html_final)
    print("Successfully generated interactive 8-page SportsVision_AI_Slides.html!")


if __name__ == "__main__":
    main()
