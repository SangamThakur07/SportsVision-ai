"""
SportsVision AI - Executive 8-Slide Presentation Generator
Generates SportsVision_AI_Presentation.pptx using python-pptx with modern dark UI cards,
KPI metric pills, visual pipeline flow, ROI zone bars, embedded match/heatmap/Grad-CAM
screenshots, benchmark comparison bars, and university metadata (Lovely Professional University).
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE


def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Color Palette — High-Contrast Sports Broadcast Dark Theme
    BG_DARK = RGBColor(11, 17, 32)         # #0B1120
    CARD_BG = RGBColor(20, 30, 51)         # #141E33
    CARD_ALT = RGBColor(28, 41, 68)        # #1C2944
    ACCENT_GREEN = RGBColor(16, 185, 129)  # #10B981
    ACCENT_BLUE = RGBColor(56, 189, 248)   # #38BDF8
    ACCENT_AMBER = RGBColor(245, 158, 11)  # #F59E0B
    ACCENT_PURPLE = RGBColor(167, 139, 250)# #A78BFA
    ACCENT_RED = RGBColor(244, 63, 94)     # #F43F5E
    TEXT_LIGHT = RGBColor(248, 250, 252)   # #F8FAFC
    TEXT_SOFT = RGBColor(203, 213, 225)    # #CBD5E1
    TEXT_MUTED = RGBColor(148, 163, 184)   # #94A3B8
    BORDER_SLATE = RGBColor(51, 65, 85)    # #334155

    blank_layout = prs.slide_layouts[6]

    def set_bg(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_DARK
        bg.line.fill.background()
        return bg

    def add_header_footer(slide, page_num, title_text, category_text="SPORTSVISION AI | CAPSTONE RESEARCH 2026"):
        top_strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.06))
        top_strip.fill.solid()
        top_strip.fill.fore_color.rgb = ACCENT_GREEN
        top_strip.line.fill.background()

        cat_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.22), Inches(9.5), Inches(0.28))
        tf_cat = cat_box.text_frame
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.size = Pt(9.5)
        p_cat.font.bold = True
        p_cat.font.color.rgb = ACCENT_GREEN

        pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(11.35), Inches(0.22), Inches(1.38), Inches(0.34))
        pill.fill.solid()
        pill.fill.fore_color.rgb = CARD_ALT
        pill.line.color.rgb = ACCENT_BLUE
        pill.line.width = Pt(1)
        ptf = pill.text_frame
        ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
        pp = ptf.paragraphs[0]
        pp.text = f"PAGE {page_num} / 8"
        pp.alignment = PP_ALIGN.CENTER
        pp.font.size = Pt(9.5)
        pp.font.bold = True
        pp.font.color.rgb = ACCENT_BLUE

        title_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.48), Inches(10.6), Inches(0.55))
        tf = title_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.size = Pt(21)
        p.font.bold = True
        p.font.color.rgb = TEXT_LIGHT

        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(1.06), Inches(12.133), Inches(0.025))
        bar.fill.solid()
        bar.fill.fore_color.rgb = BORDER_SLATE
        bar.line.fill.background()

        f_box = slide.shapes.add_textbox(Inches(0.6), Inches(7.15), Inches(12.133), Inches(0.26))
        ftf = f_box.text_frame
        fp = ftf.paragraphs[0]
        fp.text = "Lovely Professional University (CSE)  •  Sangam Thakur (12403852) & Viren (12409626)  •  github.com/SangamThakur07/SportsVision-ai"
        fp.font.size = Pt(8.5)
        fp.font.color.rgb = TEXT_MUTED

    def add_card(slide, left, top, width, height, title, items, accent=ACCENT_GREEN, font_size=9.8, space_after=3.5):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = BORDER_SLATE
        card.line.width = Pt(1)

        stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left + Inches(0.12), top + Inches(0.02), width - Inches(0.24), Inches(0.05))
        stripe.fill.solid()
        stripe.fill.fore_color.rgb = accent
        stripe.line.fill.background()

        tb = slide.shapes.add_textbox(left + Inches(0.16), top + Inches(0.12), width - Inches(0.32), height - Inches(0.2))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.TOP

        p0 = tf.paragraphs[0]
        p0.text = title
        p0.font.size = Pt(12.5)
        p0.font.bold = True
        p0.font.color.rgb = accent
        p0.space_after = Pt(5)

        for item in items:
            p = tf.add_paragraph()
            if isinstance(item, tuple):
                lead, body = item
                r1 = p.add_run()
                r1.text = f"▸ {lead} "
                r1.font.size = Pt(font_size)
                r1.font.bold = True
                r1.font.color.rgb = TEXT_LIGHT
                r2 = p.add_run()
                r2.text = body
                r2.font.size = Pt(font_size)
                r2.font.color.rgb = TEXT_SOFT
            else:
                p.text = f"• {item}"
                p.font.size = Pt(font_size)
                p.font.color.rgb = TEXT_SOFT
            p.space_after = Pt(space_after)

    def add_kpi_pill(slide, left, top, width, height, value, label, accent=ACCENT_GREEN):
        box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        box.fill.solid()
        box.fill.fore_color.rgb = CARD_ALT
        box.line.color.rgb = accent
        box.line.width = Pt(1.5)

        tb = slide.shapes.add_textbox(left + Inches(0.1), top + Inches(0.12), width - Inches(0.2), height - Inches(0.2))
        tf = tb.text_frame
        tf.word_wrap = True
        p1 = tf.paragraphs[0]
        p1.text = value
        p1.alignment = PP_ALIGN.CENTER
        p1.font.size = Pt(22)
        p1.font.bold = True
        p1.font.color.rgb = accent

        p2 = tf.add_paragraph()
        p2.text = label
        p2.alignment = PP_ALIGN.CENTER
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = TEXT_SOFT

    # ==========================================================================
    # SLIDE 1: Executive Title & Key Performance Snapshot
    # ==========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_bg(s1)

    top_strip1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.08))
    top_strip1.fill.solid()
    top_strip1.fill.fore_color.rgb = ACCENT_GREEN
    top_strip1.line.fill.background()

    hero = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.65), Inches(0.45), Inches(12.033), Inches(4.65))
    hero.fill.solid()
    hero.fill.fore_color.rgb = CARD_BG
    hero.line.color.rgb = ACCENT_GREEN
    hero.line.width = Pt(1.8)

    ubadge = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(0.75), Inches(6.2), Inches(0.38))
    ubadge.fill.solid()
    ubadge.fill.fore_color.rgb = CARD_ALT
    ubadge.line.color.rgb = ACCENT_BLUE
    ubadge.line.width = Pt(1)
    utf = ubadge.text_frame
    utf.vertical_anchor = MSO_ANCHOR.MIDDLE
    up = utf.paragraphs[0]
    up.text = "LOVELY PROFESSIONAL UNIVERSITY  •  DEPT. OF CSE  •  CAPSTONE 2026"
    up.alignment = PP_ALIGN.CENTER
    up.font.size = Pt(9.5)
    up.font.bold = True
    up.font.color.rgb = ACCENT_BLUE

    p1_pill = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(11.15), Inches(0.75), Inches(1.2), Inches(0.36))
    p1_pill.fill.solid()
    p1_pill.fill.fore_color.rgb = CARD_ALT
    p1_pill.line.color.rgb = ACCENT_GREEN
    p1_pill.line.width = Pt(1)
    p1tf = p1_pill.text_frame
    p1tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p1p = p1tf.paragraphs[0]
    p1p.text = "PAGE 1 / 8"
    p1p.alignment = PP_ALIGN.CENTER
    p1p.font.size = Pt(9.5)
    p1p.font.bold = True
    p1p.font.color.rgb = ACCENT_GREEN

    tb1 = s1.shapes.add_textbox(Inches(1.0), Inches(1.3), Inches(11.3), Inches(3.55))
    tf1 = tb1.text_frame
    tf1.word_wrap = True

    t_main = tf1.paragraphs[0]
    t_main.text = "SportsVision AI"
    t_main.font.size = Pt(40)
    t_main.font.bold = True
    t_main.font.color.rgb = ACCENT_GREEN
    t_main.space_after = Pt(4)

    t_sub = tf1.add_paragraph()
    t_sub.text = "Computer Vision & Deep Learning Pipeline for Broadcast Football Video Analytics,\nMulti-Object Tracking, Tactical Roster Normalization, and Spatial Kinematics"
    t_sub.font.size = Pt(14.5)
    t_sub.font.color.rgb = TEXT_LIGHT
    t_sub.space_after = Pt(20)

    t_auth_lbl = tf1.add_paragraph()
    t_auth_lbl.text = "PROJECT AUTHORS & RESEARCH TEAM"
    t_auth_lbl.font.size = Pt(9.5)
    t_auth_lbl.font.bold = True
    t_auth_lbl.font.color.rgb = ACCENT_AMBER
    t_auth_lbl.space_after = Pt(4)

    t_auth = tf1.add_paragraph()
    t_auth.text = "• Sangam Thakur  |  Reg No: 12403852  |  thakursangam07@gmail.com\n• Viren                  |  Reg No: 12409626  |  viren.lpu@gmail.com"
    t_auth.font.size = Pt(11)
    t_auth.font.bold = True
    t_auth.font.color.rgb = TEXT_SOFT
    t_auth.space_after = Pt(12)

    t_repo = tf1.add_paragraph()
    t_repo.text = "Code & Live Deployment: https://github.com/SangamThakur07/SportsVision-ai.git"
    t_repo.font.size = Pt(10)
    t_repo.font.color.rgb = ACCENT_BLUE

    kpis = [
        ("94.8%", "ResNet-18 Team Acc (+12.4% vs HSV)", ACCENT_GREEN),
        ("0.882", "YOLOv8 Player mAP@0.5 (89.4% Prec)", ACCENT_BLUE),
        ("100%", "Sideline Staff Pruned (78% Pitch ROI)", ACCENT_AMBER),
        ("28.4 FPS", "Real-Time Inference (19/19 Tests Pass)", ACCENT_PURPLE),
    ]
    for idx, (val, lbl, col) in enumerate(kpis):
        add_kpi_pill(s1, Inches(0.65 + idx * 3.06), Inches(5.35), Inches(2.85), Inches(1.45), val, lbl, col)

    # ==========================================================================
    # SLIDE 2: Problem Statement, Project Objectives & Scope
    # ==========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_bg(s2)
    add_header_footer(s2, 2, "Problem Statement, Research Objectives & Project Scope", "01 • Motivation & Problem Formulation")

    challenges = [
        ("1. Dynamic Panning & Scale", [
            "Cameras pan, tilt & zoom unpredictably.",
            "Perspective compression shrinks far players.",
            "Breaks static stadium background subtraction."
        ], ACCENT_BLUE),
        ("2. Multi-Player Occlusions", [
            "Dense overlaps in tackles, headers & boxes.",
            "Standard trackers lose line-of-sight.",
            "Causes broken tracks & ID switches."
        ], ACCENT_AMBER),
        ("3. Sideline Non-Player Noise", [
            "Frames capture coaches, cameramen & ball boys.",
            "YOLO tags all as Class 0 ('Person').",
            "Inflates pitch counts to 26–36 instead of 22."
        ], ACCENT_RED),
        ("4. Tracker ID Inflation", [
            "MOT assigns raw counters (#1, #24, #58).",
            "Coaches expect structured 11 vs 11 lineups.",
            "Needs GK (#1) → Striker (#11) mapping."
        ], ACCENT_PURPLE),
    ]
    for i, (ctitle, citems, ccol) in enumerate(challenges):
        add_card(s2, Inches(0.6 + i * 3.06), Inches(1.22), Inches(2.94), Inches(2.38), ctitle, citems, ccol, font_size=9.2, space_after=2.5)

    add_card(s2, Inches(0.6), Inches(3.75), Inches(7.75), Inches(3.25),
             "Core Project Objectives (O1–O6)",
             [
                 ("O1 Object Detection:", "Deploy YOLOv8 for Player (Class 0) & Ball (Class 32) localization with mAP@0.5 ≥ 0.85."),
                 ("O2 Persistent MOT:", "Maintain continuous IDs across occlusions using ByteTrack two-stage Kalman association."),
                 ("O3 Sideline Filtering:", "Apply calibrated spatial ROI pruning to remove 100% of non-pitch staff (coaches, media)."),
                 ("O4 Tactical Normalization:", "Convert raw tracker IDs into authentic 22-player rosters (11 White vs 11 Red, GK → ST)."),
                 ("O5 Jersey Embedding:", "Use ImageNet-pretrained ResNet-18 transfer learning for team clustering with ≥ 90% accuracy."),
                 ("O6 Cloud & Explainability:", "Deploy Streamlit Cloud app with interactive controls, IEEE export & Grad-CAM verification.")
             ], ACCENT_GREEN, font_size=9.6, space_after=3.5)

    add_card(s2, Inches(8.55), Inches(3.75), Inches(4.18), Inches(3.25),
             "Scope & System Boundaries",
             [
                 ("IN-SCOPE:", "Single-camera broadcast MP4 analysis"),
                 ("Kinematics:", "Calibrated distance (m) & velocity (km/h)"),
                 ("Spatial KDE:", "2D Gaussian pitch heatmaps (σ=28 px)"),
                 ("Possession:", "Proximity ball control & formation spread"),
                 ("Reporting:", "Automated IEEE paper & CSV/JSON export"),
                 ("OUT-OF-SCOPE:", "3D VAR offside lines, wearable biometrics, multi-stadium camera stitching (future work)")
             ], ACCENT_BLUE, font_size=9.4, space_after=3.5)

    # ==========================================================================
    # SLIDE 3: 3-Tier System Architecture & Streamlit Cloud Deployment
    # ==========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_bg(s3)
    add_header_footer(s3, 3, "End-to-End 3-Tier System Architecture & Cloud Deployment", "02 • Architecture & Production Engineering")

    stages = [
        ("1. Video I/O", "OpenCV Stream", ACCENT_BLUE),
        ("2. YOLOv8", "Person & Ball", ACCENT_GREEN),
        ("3. 78% ROI", "Sideline Prune", ACCENT_RED),
        ("4. ByteTrack", "Kalman MOT", ACCENT_AMBER),
        ("5. ResNet-18", "512-D K-Means", ACCENT_PURPLE),
        ("6. Roster", "11v11 GK→ST", ACCENT_GREEN),
        ("7. Kinematics", "km/h & KDE", ACCENT_BLUE),
        ("8. Streamlit", "Cloud & XAI", ACCENT_AMBER),
    ]
    for idx, (st_title, st_sub, st_col) in enumerate(stages):
        x = Inches(0.6 + idx * 1.53)
        pill = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.2), Inches(1.42), Inches(0.75))
        pill.fill.solid()
        pill.fill.fore_color.rgb = CARD_ALT
        pill.line.color.rgb = st_col
        pill.line.width = Pt(1.4)
        tf = pill.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p1 = tf.paragraphs[0]
        p1.text = st_title
        p1.alignment = PP_ALIGN.CENTER
        p1.font.size = Pt(9.5)
        p1.font.bold = True
        p1.font.color.rgb = st_col
        p2 = tf.add_paragraph()
        p2.text = st_sub
        p2.alignment = PP_ALIGN.CENTER
        p2.font.size = Pt(8)
        p2.font.color.rgb = TEXT_SOFT

    add_card(s3, Inches(0.6), Inches(2.12), Inches(3.9), Inches(2.85),
             "Tier 1: Interactive Presentation (UI)",
             [
                 ("Video Preview:", "Full match source playback before AI run."),
                 ("ROI Cutoff Slider:", "Live tuning (65%–95%) per stadium angle."),
                 ("Duration Selector:", "5s quick demo, 15s sequence, or 30s (750 frames)."),
                 ("Team Tabs:", "Separate Team White (11) & Team Red (11) cards."),
                 ("Exports:", "CSV/JSON data, velocity charts & IEEE report.")
             ], ACCENT_BLUE, font_size=9.3, space_after=3)

    add_card(s3, Inches(4.7), Inches(2.12), Inches(3.9), Inches(2.85),
             "Tier 2: Vision Processing Core",
             [
                 ("Frame Generator:", "Memory-safe OpenCV decode + letterbox resize."),
                 ("YOLOv8 Head:", "Anchor-free detection (Class 0 & Class 32)."),
                 ("ROI Spatial Filter:", "Prunes detections below 78% vertical cutoff."),
                 ("ByteTrack MOT:", "2-stage Kalman + Hungarian association."),
                 ("ResNet-18 + Roster:", "512-D jersey clustering & 11v11 normalization.")
             ], ACCENT_GREEN, font_size=9.3, space_after=3)

    add_card(s3, Inches(8.8), Inches(2.12), Inches(3.93), Inches(2.85),
             "Tier 3: Analytics & Persistence",
             [
                 ("Metric Calibration:", "FIFA 105m pitch scale (0.08203 m/px)."),
                 ("Smoothed Speed:", "v = (Δd / Δt) × 3.6 across 5-frame window."),
                 ("Workrate Zones:", "⚡ Sprint >20 | 🏃 Run 12–20 | 🚶 Walk <12 km/h."),
                 ("KDE Heatmaps:", "2D Gaussian density (σ = 28.0 px)."),
                 ("Possession & Shape:", "Ball proximity (≤80px), spread & convex hull.")
             ], ACCENT_AMBER, font_size=9.3, space_after=3)

    add_card(s3, Inches(0.6), Inches(5.12), Inches(12.133), Inches(1.88),
             "Streamlit Community Cloud Deployment & Engineering Optimizations",
             [
                 ("CI/CD & Headless Stack:", "GitHub-linked Streamlit Cloud deployment; packages.txt provisions FFmpeg & libGL for headless OpenCV decoding."),
                 ("Resource Caching:", "@st.cache_resource loads YOLOv8 & ResNet-18 weights once; stateless per-frame pipeline prevents RAM leaks across tabs."),
                 ("Real-Time Throughput:", "Processes 750 frames (30s 1080p broadcast) in ~26 seconds on GPU (~28.4 FPS GPU / ~14.2 FPS multi-core CPU).")
             ], ACCENT_PURPLE, font_size=9.5, space_after=4)

    # ==========================================================================
    # SLIDE 4: Methodology Part I — YOLOv8, 78% Pitch ROI & ByteTrack MOT
    # ==========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_bg(s4)
    add_header_footer(s4, 4, "Methodology I: YOLOv8 Detection, 78% Pitch ROI & ByteTrack MOT", "03 • Spatial Localization & Multi-Object Tracking")

    add_card(s4, Inches(0.6), Inches(1.22), Inches(5.9), Inches(2.75),
             "YOLOv8 Single-Stage Anchor-Free Detection",
             [
                 ("Architecture:", "CSPDarknet backbone + C2f modules + PAN-FPN neck predicting direct box offsets."),
                 ("Classes:", "Class 0 (Players & Referees) and Class 32 (Sports Ball)."),
                 ("Ground-Contact Feet Point:", "x_ground = (x1+x2)/2,  y_ground = y2  — maps boots on grass, avoiding torso height bias."),
                 ("Speed:", "28.4 FPS (GPU) / 14.2 FPS (CPU) with NMS IoU threshold 0.45.")
             ], ACCENT_GREEN, font_size=9.4, space_after=3.5)

    add_card(s4, Inches(0.6), Inches(4.12), Inches(5.9), Inches(2.88),
             "ByteTrack Two-Stage Multi-Object Tracking",
             [
                 ("Stage 1 (High-Score ≥ 0.50):", "Matches confident detections with Kalman predictions via Hungarian IoU distance."),
                 ("Stage 2 (Low-Score 0.15–0.50):", "Recovers occluded players during tackles/headers where confidence drops temporarily."),
                 ("Trajectory & Recovery:", "Maintains 30-frame feet trail history & 30-frame occlusion buffer before terminating IDs."),
                 ("Result:", "Eliminates tracklet fragmentation in crowded penalty areas.")
             ], ACCENT_AMBER, font_size=9.4, space_after=3.5)

    add_card(s4, Inches(6.7), Inches(1.22), Inches(6.033), Inches(5.78),
             "Calibrated 78% Pitch ROI Spatial Pruning",
             [
                 ("Mathematical Gate:", "Ω_pitch = {(x,y) | 0.01W ≤ x ≤ 0.99W  ∧  0.15H ≤ y ≤ 0.78H} — detections with y_ground > 0.78H are pruned."),
                 ("Deepest Pitch Player:", "y = 70.3% (759 px)  →  ✅ PRESERVED (Active Pitch Zone)"),
                 ("Dugout Coach:", "y = 87.9% (949 px)  →  ❌ DISCARDED (Sideline Staff)"),
                 ("Touchline Linesman:", "y = 91.0% (982 px)  →  ❌ DISCARDED (Match Official)"),
                 ("Cameraman / Media:", "y = 93.4% (1009 px) →  ❌ DISCARDED (Media Crew)"),
                 ("Ball Boy / Staff:", "y = 95.0% (1026 px) →  ❌ DISCARDED (Sideline Staff)"),
                 ("Impact:", "100% of sideline noise eliminated before ByteTrack; zero false player inflation (22/22 pitch purity).")
             ], ACCENT_BLUE, font_size=9.6, space_after=4.5)

    roi_kept = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.95), Inches(6.18), Inches(3.85), Inches(0.55))
    roi_kept.fill.solid()
    roi_kept.fill.fore_color.rgb = RGBColor(16, 85, 62)
    roi_kept.line.color.rgb = ACCENT_GREEN
    rk_tf = roi_kept.text_frame
    rk_tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    rk_p = rk_tf.paragraphs[0]
    rk_p.text = "ACTIVE PITCH ZONE: 15% – 78% H (Kept: 22 Players)"
    rk_p.alignment = PP_ALIGN.CENTER
    rk_p.font.size = Pt(8.5)
    rk_p.font.bold = True
    rk_p.font.color.rgb = TEXT_LIGHT

    roi_drop = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(10.88), Inches(6.18), Inches(1.62), Inches(0.55))
    roi_drop.fill.solid()
    roi_drop.fill.fore_color.rgb = RGBColor(110, 28, 45)
    roi_drop.line.color.rgb = ACCENT_RED
    rd_tf = roi_drop.text_frame
    rd_tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    rd_p = rd_tf.paragraphs[0]
    rd_p.text = ">78% H PRUNED"
    rd_p.alignment = PP_ALIGN.CENTER
    rd_p.font.size = Pt(8.5)
    rd_p.font.bold = True
    rd_p.font.color.rgb = TEXT_LIGHT

    # ==========================================================================
    # SLIDE 5: Methodology Part II — ResNet-18 Team Clustering & 22-Player Roster
    # ==========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_bg(s5)
    add_header_footer(s5, 5, "Methodology II: ResNet-18 Jersey Clustering & 22-Player Roster", "04 • Deep Appearance Embedding & Domain Normalization")

    add_card(s5, Inches(0.6), Inches(1.22), Inches(5.7), Inches(3.15),
             "ResNet-18 Transfer Learning Team Classifier",
             [
                 ("Upper-Torso Crop:", "y ∈ [y1+0.12h, y1+0.55h], x ∈ [x1+0.15w, x2-0.15w] isolates shirt fabric and excludes head/grass."),
                 ("512-D Feature Vector:", "ImageNet-pretrained ResNet-18 truncated at layer4 produces embedding f_i ∈ R^512."),
                 ("Temporal Averaging:", "Aggregates player embeddings across frames to resist stadium glare and motion blur."),
                 ("K-Means (K=2) + Luminance:", "Clusters into Team White vs Team Red via Y = 0.299R + 0.587G + 0.114B (94.8% Acc).")
             ], ACCENT_GREEN, font_size=9.3, space_after=3.5)

    add_card(s5, Inches(0.6), Inches(4.52), Inches(5.7), Inches(2.48),
             "Resolving Raw Tracker ID Inflation",
             [
                 ("The Problem:", "ByteTrack increments IDs (#1, #24, #58) across occlusion restarts — confusing analysts."),
                 ("Continuity Selection:", "Ranks tracks per team by frame presence and locks the top 11 active pitch players each (11 + 11 = 22)."),
                 ("Officials Registry:", "Referees & short-lived track fragments route cleanly to 'Officials & Peripheral'.")
             ], ACCENT_BLUE, font_size=9.3, space_after=3.5)

    add_card(s5, Inches(6.5), Inches(1.22), Inches(6.233), Inches(5.78),
             "Depth-Ordered Positional Roles (#1 GK → #11 LW)",
             [
                 ("Longitudinal Sorting:", "Sorts each team's 11 players along mean x_pitch from own goal line to opponent goal:"),
                 ("#1  Goalkeeper (GK)", "— deepest anchor inside defensive penalty area"),
                 ("#2  Right Back (RB)", "— defensive third right flank coverage"),
                 ("#3  Center Back (CB)", "— left-central defensive spine"),
                 ("#4  Center Back (CB)", "— right-central defensive stopper"),
                 ("#5  Left Back (LB)", "— defensive third left flank coverage"),
                 ("#6  Defensive Midfielder (CDM)", "— deep-lying midfield holding pivot"),
                 ("#7  Right Midfielder (RM)", "— wide right transition & progression"),
                 ("#8  Central Midfielder (CM)", "— box-to-box engine room controller"),
                 ("#9  Center Forward / Striker (ST)", "— highest central attacking spearhead"),
                 ("#10 Attacking Midfielder (CAM)", "— central creative playmaker"),
                 ("#11 Left Winger (LW)", "— advanced left attacking flank")
             ], ACCENT_AMBER, font_size=9.3, space_after=2.8)

    # ==========================================================================
    # SLIDE 6: Spatial Kinematics, 2D Gaussian Heatmaps & Possession
    # ==========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_bg(s6)
    add_header_footer(s6, 6, "Spatial Kinematics, 2D Pitch Heatmaps & Ball Possession", "05 • Quantitative Match Intelligence")

    add_card(s6, Inches(0.6), Inches(1.22), Inches(3.92), Inches(5.78),
             "Physical Kinematics (m & km/h)",
             [
                 ("FIFA Metric Calibration:", "Scaled to 105m standard pitch on 1280px canvas: s_m = 0.08203 m/pixel."),
                 ("Euclidean Distance:", "d_i = s_m · √(Δx² + Δy²)  [meters]"),
                 ("Smoothed Speed:", "v_i = (d_i / Δt) · 3.6  [km/h], smoothed over 5-frame rolling window to suppress jitter."),
                 ("Workrate Classification:", "Categorizes player intensity per frame:"),
                 ("⚡ High Sprint:", "> 20 km/h (counter-attacks, recovery runs)"),
                 ("🏃 Active Running:", "12 – 20 km/h (pressing & transitions)"),
                 ("🚶 Positional Zone:", "< 12 km/h (holding shape, set pieces)")
             ], ACCENT_GREEN, font_size=9.5, space_after=5)

    add_card(s6, Inches(4.71), Inches(1.22), Inches(3.92), Inches(5.78),
             "2D Gaussian KDE Pitch Heatmaps",
             [
                 ("Continuous Spatial Density:", "Models player occupancy over time as a smooth probability surface on a calibrated FIFA pitch canvas."),
                 ("Bivariate KDE Formulation:", "f̂(x,y) = (1 / 2πσ²N) · Σ exp( -((x-x_n)² + (y-y_n)²) / 2σ² )"),
                 ("Kernel Bandwidth:", "Calibrated Gaussian spread σ = 28.0 px highlights pressing traps & flank overloads."),
                 ("Mode 1 — Full Match:", "Overall team pitch utilization & midfield traffic."),
                 ("Mode 2 — Player Corridor:", "Individual tactical movement footprint."),
                 ("Mode 3 — Team Shape:", "Team White vs Team Red territorial density.")
             ], ACCENT_BLUE, font_size=9.5, space_after=5)

    add_card(s6, Inches(8.82), Inches(1.22), Inches(3.91), Inches(5.78),
             "Ball Possession & Team Geometry",
             [
                 ("Nearest-Feet Rule:", "k*(t) = argmin_k || p_ball(t) - p_k(t) || across active on-pitch players."),
                 ("Control Threshold:", "Possession credited to player's team when ball-to-foot distance ≤ 80 px."),
                 ("Team Centroid:", "Real-time geometric center (μ_x, μ_y) of each 11-player unit."),
                 ("Formation Spread (m):", "Mean radial distance of players from their team centroid."),
                 ("Pitch Territory (m²):", "Convex hull polygon area occupied by each team."),
                 ("Tactical Insight:", "Distinguishes wide attacking shape (>35m) from compact low block (<25m).")
             ], ACCENT_AMBER, font_size=9.5, space_after=5)

    # ==========================================================================
    # SLIDE 7: Visual Walkthrough, Experimental Benchmarks & Grad-CAM XAI
    # ==========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_bg(s7)
    add_header_footer(s7, 7, "Live System Walkthrough, Benchmarks & Grad-CAM XAI", "06 • Empirical Verification & Visual Results")

    match_img_path = "outputs/reports/real_match_frame_30.jpg"
    if os.path.exists(match_img_path):
        s7.shapes.add_picture(match_img_path, Inches(0.6), Inches(1.2), Inches(4.5), Inches(2.53))
    lbl_a = s7.shapes.add_textbox(Inches(0.6), Inches(3.75), Inches(4.5), Inches(0.38))
    lbl_a.text_frame.word_wrap = True
    pa = lbl_a.text_frame.paragraphs[0]
    pa.text = "Fig. A: YOLOv8 + ByteTrack on 1080p Bundesliga footage (HUD, persistent IDs, feet markers)."
    pa.font.size = Pt(8.2)
    pa.font.color.rgb = TEXT_MUTED

    heatmap_path = "outputs/heatmaps/match_activity_heatmap.png"
    if os.path.exists(heatmap_path):
        s7.shapes.add_picture(heatmap_path, Inches(0.6), Inches(4.2), Inches(4.5), Inches(2.53))
    lbl_b = s7.shapes.add_textbox(Inches(0.6), Inches(6.75), Inches(4.5), Inches(0.35))
    lbl_b.text_frame.word_wrap = True
    pb = lbl_b.text_frame.paragraphs[0]
    pb.text = "Fig. B: 2D Gaussian KDE pitch activity heatmap (σ = 28 px) showing midfield congestion."
    pb.font.size = Pt(8.2)
    pb.font.color.rgb = TEXT_MUTED

    add_card(s7, Inches(5.3), Inches(1.2), Inches(3.6), Inches(2.85),
             "YOLOv8 Detection Benchmarks",
             [
                 ("Player Precision:", "89.4%  |  Recall: 86.1%"),
                 ("Player mAP@0.5:", "0.882  |  Mean IoU: 0.784"),
                 ("Sports Ball Prec:", "82.7%  |  Ball mAP: 0.791"),
                 ("Overall mAP@0.5:", "0.837 across match frames"),
                 ("Sideline Pruning:", "100% staff removed (y > 78%)")
             ], ACCENT_GREEN, font_size=9.2, space_after=3)

    add_card(s7, Inches(9.05), Inches(1.2), Inches(3.68), Inches(2.85),
             "Team Classifier: ResNet-18 vs HSV",
             [
                 ("ResNet-18 (Ours):", "94.8% Accuracy  |  94.9% F1"),
                 ("HSV Color Hist:", "82.4% Accuracy  |  82.7% F1"),
                 ("Accuracy Gain:", "+12.4% over color baseline"),
                 ("Shadow Immunity:", "ResNet conv textures resist stadium glare & pitch shadows.")
             ], ACCENT_BLUE, font_size=9.2, space_after=3)

    gradcam_path = "outputs/heatmaps/gradcam_explanation.png"
    if os.path.exists(gradcam_path):
        s7.shapes.add_picture(gradcam_path, Inches(5.3), Inches(4.2), Inches(4.65), Inches(2.45))
        lbl_c = s7.shapes.add_textbox(Inches(5.3), Inches(6.7), Inches(4.65), Inches(0.38))
        lbl_c.text_frame.word_wrap = True
        pc = lbl_c.text_frame.paragraphs[0]
        pc.text = "Fig. C: ResNet-18 Grad-CAM saliency confirms focus on jersey fabric, ignoring grass."
        pc.font.size = Pt(8.2)
        pc.font.color.rgb = TEXT_MUTED

    add_card(s7, Inches(10.1), Inches(4.2), Inches(2.63), Inches(2.8),
             "ROI Proof Summary",
             [
                 ("Deepest Player:", "70.3% ✅"),
                 ("Coach:", "87.9% ❌"),
                 ("Linesman:", "91.0% ❌"),
                 ("Cameraman:", "93.4% ❌"),
                 ("Ball Boy:", "95.0% ❌")
             ], ACCENT_AMBER, font_size=9.0, space_after=3.5)

    # ==========================================================================
    # SLIDE 8: Conclusion, Viva Examination Q&A & Future Scope
    # ==========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_bg(s8)
    add_header_footer(s8, 8, "Conclusion, Viva Examination Q&A & Future Scope", "07 • Summary, Defense & Roadmap")

    add_card(s8, Inches(0.6), Inches(1.22), Inches(3.85), Inches(5.78),
             "Summary of Achievements",
             [
                 ("100% Objectives Met:", "All 6 research objectives (O1–O6) verified on real 1080p Bundesliga footage."),
                 ("Zero Sideline Leakage:", "Calibrated 78% ROI filter eliminates 100% of dugout coaches, linesmen & camera crew."),
                 ("True 22-Player Rosters:", "Tactical normalizer maps noisy IDs into clean 11 White vs 11 Red (#1 GK → #11 LW)."),
                 ("+12.4% Classification Gain:", "ResNet-18 reaches 94.8% team accuracy vs 82.4% HSV baseline with Grad-CAM proof."),
                 ("Real-Time Kinematics:", "Smoothed km/h speed, 2D KDE pitch heatmaps & proximity possession at 28.4 FPS."),
                 ("19/19 Automated Tests:", "100% pytest suite pass rate across all modules.")
             ], ACCENT_GREEN, font_size=9.3, space_after=4)

    add_card(s8, Inches(4.65), Inches(1.22), Inches(4.25), Inches(5.78),
             "Viva Examination Defense Q&A",
             [
                 ("Q1: Why ByteTrack over DeepSORT?", "A: ByteTrack associates low-confidence boxes (0.15–0.50), preventing ID switches during aerial duels & box congestion."),
                 ("Q2: Why 78% Pitch Cutoff?", "A: Deepest active player sits at y = 70.3%, whereas sideline staff sit at y ≥ 87.9%; 78% provides a clean safety margin."),
                 ("Q3: Why ResNet-18 over HSV?", "A: HSV collapses under stadium shadows & floodlights; ResNet-18 layer4 captures lighting-invariant jersey texture."),
                 ("Q4: Why varied player distances?", "A: Defenders hold tactical zones (<12 km/h) in short sequences while wingers & strikers execute 25+ km/h sprints.")
             ], ACCENT_AMBER, font_size=9.2, space_after=4.5)

    add_card(s8, Inches(9.1), Inches(1.22), Inches(3.63), Inches(5.78),
             "Future Research Roadmap",
             [
                 ("1. Automated 3×3 Homography:", "Detect pitch line & circle intersections to compute frame-by-frame homography matrices under camera pan/zoom."),
                 ("2. Tactical Event Detection:", "Automated offside line projection, pass-network graphs, pressing traps & xT threat models."),
                 ("3. Multi-Camera Re-ID:", "Fuse wide-angle & behind-goal feeds for continuous 90-minute player tracking."),
                 ("Thank You! Questions?", "Sangam Thakur (12403852) & Viren (12409626) • Dept. of CSE, Lovely Professional University (2026)")
             ], ACCENT_BLUE, font_size=9.3, space_after=5)

    output_pptx = "SportsVision_AI_Presentation.pptx"
    prs.save(output_pptx)
    os.makedirs(os.path.join("outputs", "reports"), exist_ok=True)
    prs.save(os.path.join("outputs", "reports", output_pptx))
    print(f"Successfully generated 8-slide {output_pptx} and outputs/reports/{output_pptx}!")


if __name__ == "__main__":
    create_presentation()
