"""
SportsVision AI - Clean & Readable 8-Slide Presentation Generator
Generates SportsVision_AI_Presentation.pptx with crisp card borders (no uneven lines),
tight content-matched card heights, larger readable fonts (11-12pt body), and concise
presenter-friendly talking points across 8 widescreen slides.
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

    # High-Contrast Dark Theme Palette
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

        cat_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.20), Inches(9.5), Inches(0.28))
        p_cat = cat_box.text_frame.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.size = Pt(9.5)
        p_cat.font.bold = True
        p_cat.font.color.rgb = ACCENT_GREEN

        pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(11.35), Inches(0.20), Inches(1.38), Inches(0.34))
        pill.adjustments[0] = 0.25
        pill.fill.solid()
        pill.fill.fore_color.rgb = CARD_ALT
        pill.line.color.rgb = ACCENT_BLUE
        pill.line.width = Pt(1.2)
        ptf = pill.text_frame
        ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
        pp = ptf.paragraphs[0]
        pp.text = f"PAGE {page_num} / 8"
        pp.alignment = PP_ALIGN.CENTER
        pp.font.size = Pt(9.5)
        pp.font.bold = True
        pp.font.color.rgb = ACCENT_BLUE

        title_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.46), Inches(10.6), Inches(0.54))
        tf = title_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.size = Pt(21.5)
        p.font.bold = True
        p.font.color.rgb = TEXT_LIGHT

        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(1.04), Inches(12.133), Inches(0.02))
        bar.fill.solid()
        bar.fill.fore_color.rgb = BORDER_SLATE
        bar.line.fill.background()

        f_box = slide.shapes.add_textbox(Inches(0.6), Inches(7.14), Inches(12.133), Inches(0.26))
        fp = f_box.text_frame.paragraphs[0]
        fp.text = "Lovely Professional University (CSE)  •  Sangam Thakur (12403852) & Viren (12409626)  •  github.com/SangamThakur07/SportsVision-ai"
        fp.font.size = Pt(9)
        fp.font.color.rgb = TEXT_MUTED

    def add_card(slide, left, top, width, height, title, items, accent=ACCENT_GREEN, font_size=11.0, space_after=5.5, title_size=13.5):
        # Clean rounded card with subtle corner radius and uniform colored border (no overhanging line!)
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.adjustments[0] = 0.035
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = accent
        card.line.width = Pt(1.4)

        # Small crisp vertical accent pill next to title
        accent_bar = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left + Inches(0.18), top + Inches(0.18), Inches(0.07), Inches(0.26))
        accent_bar.adjustments[0] = 0.5
        accent_bar.fill.solid()
        accent_bar.fill.fore_color.rgb = accent
        accent_bar.line.fill.background()

        # Title box
        ttb = slide.shapes.add_textbox(left + Inches(0.32), top + Inches(0.13), width - Inches(0.48), Inches(0.36))
        ttf = ttb.text_frame
        ttf.word_wrap = True
        p0 = ttf.paragraphs[0]
        p0.text = title
        p0.font.size = Pt(title_size)
        p0.font.bold = True
        p0.font.color.rgb = accent

        # Body content box
        tb = slide.shapes.add_textbox(left + Inches(0.20), top + Inches(0.54), width - Inches(0.38), height - Inches(0.66))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.TOP

        for idx, item in enumerate(items):
            p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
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

    def add_kpi_pill(slide, left, top, width, height, value, label, accent=ACCENT_GREEN, val_size=22):
        box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        box.adjustments[0] = 0.08
        box.fill.solid()
        box.fill.fore_color.rgb = CARD_ALT
        box.line.color.rgb = accent
        box.line.width = Pt(1.5)

        tb = slide.shapes.add_textbox(left + Inches(0.1), top + Inches(0.12), width - Inches(0.2), height - Inches(0.22))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p1 = tf.paragraphs[0]
        p1.text = value
        p1.alignment = PP_ALIGN.CENTER
        p1.font.size = Pt(val_size)
        p1.font.bold = True
        p1.font.color.rgb = accent

        p2 = tf.add_paragraph()
        p2.text = label
        p2.alignment = PP_ALIGN.CENTER
        p2.font.size = Pt(10)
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

    hero = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.65), Inches(0.45), Inches(12.033), Inches(4.55))
    hero.adjustments[0] = 0.035
    hero.fill.solid()
    hero.fill.fore_color.rgb = CARD_BG
    hero.line.color.rgb = ACCENT_GREEN
    hero.line.width = Pt(1.6)

    ubadge = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(0.75), Inches(6.4), Inches(0.38))
    ubadge.adjustments[0] = 0.25
    ubadge.fill.solid()
    ubadge.fill.fore_color.rgb = CARD_ALT
    ubadge.line.color.rgb = ACCENT_BLUE
    ubadge.line.width = Pt(1.2)
    utf = ubadge.text_frame
    utf.vertical_anchor = MSO_ANCHOR.MIDDLE
    up = utf.paragraphs[0]
    up.text = "LOVELY PROFESSIONAL UNIVERSITY  •  DEPT. OF CSE  •  CAPSTONE 2026"
    up.alignment = PP_ALIGN.CENTER
    up.font.size = Pt(10)
    up.font.bold = True
    up.font.color.rgb = ACCENT_BLUE

    p1_pill = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(11.15), Inches(0.75), Inches(1.2), Inches(0.36))
    p1_pill.adjustments[0] = 0.25
    p1_pill.fill.solid()
    p1_pill.fill.fore_color.rgb = CARD_ALT
    p1_pill.line.color.rgb = ACCENT_GREEN
    p1_pill.line.width = Pt(1.2)
    p1tf = p1_pill.text_frame
    p1tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p1p = p1tf.paragraphs[0]
    p1p.text = "PAGE 1 / 8"
    p1p.alignment = PP_ALIGN.CENTER
    p1p.font.size = Pt(9.5)
    p1p.font.bold = True
    p1p.font.color.rgb = ACCENT_GREEN

    tb1 = s1.shapes.add_textbox(Inches(1.0), Inches(1.30), Inches(11.3), Inches(3.45))
    tf1 = tb1.text_frame
    tf1.word_wrap = True

    t_main = tf1.paragraphs[0]
    t_main.text = "SportsVision AI"
    t_main.font.size = Pt(42)
    t_main.font.bold = True
    t_main.font.color.rgb = ACCENT_GREEN
    t_main.space_after = Pt(6)

    t_sub = tf1.add_paragraph()
    t_sub.text = "Broadcast Football Video Analytics using YOLOv8, ByteTrack MOT,\nResNet-18 Team Clustering, Tactical 22-Player Roster & Spatial Kinematics"
    t_sub.font.size = Pt(15.5)
    t_sub.font.color.rgb = TEXT_LIGHT
    t_sub.space_after = Pt(18)

    t_auth_lbl = tf1.add_paragraph()
    t_auth_lbl.text = "PROJECT AUTHORS & RESEARCH TEAM"
    t_auth_lbl.font.size = Pt(10)
    t_auth_lbl.font.bold = True
    t_auth_lbl.font.color.rgb = ACCENT_AMBER
    t_auth_lbl.space_after = Pt(4)

    t_auth = tf1.add_paragraph()
    t_auth.text = "• Sangam Thakur  |  Reg No: 12403852  |  thakursangam07@gmail.com\n• Viren                  |  Reg No: 12409626  |  viren.lpu@gmail.com"
    t_auth.font.size = Pt(12)
    t_auth.font.bold = True
    t_auth.font.color.rgb = TEXT_SOFT
    t_auth.space_after = Pt(12)

    t_repo = tf1.add_paragraph()
    t_repo.text = "GitHub & Live Deployment: https://github.com/SangamThakur07/SportsVision-ai.git"
    t_repo.font.size = Pt(10.5)
    t_repo.font.color.rgb = ACCENT_BLUE

    kpis = [
        ("94.8%", "ResNet-18 Team Accuracy\n(+12.4% vs HSV Baseline)", ACCENT_GREEN),
        ("0.882", "YOLOv8 Player mAP@0.5\n(89.4% Prec | 0.784 IoU)", ACCENT_BLUE),
        ("100%", "Sideline Staff Pruned\n(Calibrated 78% Pitch ROI)", ACCENT_AMBER),
        ("28.4 FPS", "Real-Time GPU Speed\n(19 / 19 Tests Passing)", ACCENT_PURPLE),
    ]
    for idx, (val, lbl, col) in enumerate(kpis):
        add_kpi_pill(s1, Inches(0.65 + idx * 3.06), Inches(5.22), Inches(2.85), Inches(1.58), val, lbl, col)

    # ==========================================================================
    # SLIDE 2: Problem Statement, Research Objectives & Scope
    # ==========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_bg(s2)
    add_header_footer(s2, 2, "Problem Statement, Research Objectives & Scope", "01 • Motivation & Problem Formulation")

    challenges = [
        ("1. Dynamic Camera Pan", [
            "Cameras pan, tilt & zoom rapidly.",
            "Distant players appear compressed.",
            "Static background subtraction fails."
        ], ACCENT_BLUE),
        ("2. Player Occlusions", [
            "Players overlap in tackles & boxes.",
            "Standard trackers drop active IDs.",
            "Causes broken trails & ID switches."
        ], ACCENT_AMBER),
        ("3. Sideline Noise", [
            "Coaches, cameramen & staff visible.",
            "YOLO tags all as Class 0 (Person).",
            "Inflates count to 26–36 vs true 22."
        ], ACCENT_RED),
        ("4. Raw ID Inflation", [
            "MOT assigns random IDs (#24, #58).",
            "Coaches expect 11v11 lineups.",
            "Needs GK (#1) → ST (#11) mapping."
        ], ACCENT_PURPLE),
    ]
    for i, (ctitle, citems, ccol) in enumerate(challenges):
        add_card(s2, Inches(0.6 + i * 3.06), Inches(1.22), Inches(2.94), Inches(2.22), ctitle, citems, ccol, font_size=10.8, space_after=5, title_size=13)

    add_card(s2, Inches(0.6), Inches(3.64), Inches(7.75), Inches(3.26),
             "Core Project Objectives (O1–O6)",
             [
                 ("O1 Detection:", "Localize players (Class 0) & ball (Class 32) at mAP@0.5 ≥ 0.85."),
                 ("O2 Persistent MOT:", "Maintain IDs across occlusions using ByteTrack two-stage matching."),
                 ("O3 Sideline Pruning:", "Filter 100% of non-pitch staff via calibrated 78% ROI gate."),
                 ("O4 22-Player Roster:", "Map fragmented IDs into 11 White vs 11 Red (GK → ST)."),
                 ("O5 Jersey Clustering:", "Use ResNet-18 embeddings for ≥ 90% team accuracy."),
                 ("O6 Cloud & XAI:", "Deploy Streamlit dashboard with Grad-CAM & IEEE export.")
             ], ACCENT_GREEN, font_size=11.0, space_after=5.5)

    add_card(s2, Inches(8.55), Inches(3.64), Inches(4.18), Inches(3.26),
             "Scope & Boundaries",
             [
                 ("In-Scope:", "Single-camera broadcast MP4 video"),
                 ("Kinematics:", "Speed (km/h) & distance (m)"),
                 ("Heatmaps:", "2D Gaussian KDE pitch density"),
                 ("Possession:", "Proximity ball share & spread"),
                 ("Reports:", "Automated IEEE PDF & CSV/JSON"),
                 ("Future Work:", "3D offside lines & multi-cam stitching")
             ], ACCENT_BLUE, font_size=11.0, space_after=5.5)

    # ==========================================================================
    # SLIDE 3: 3-Tier System Architecture & Streamlit Cloud Deployment
    # ==========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_bg(s3)
    add_header_footer(s3, 3, "3-Tier System Architecture & Cloud Deployment", "02 • Architecture & Engineering")

    stages = [
        ("1. Video I/O", "OpenCV Stream", ACCENT_BLUE),
        ("2. YOLOv8", "Person & Ball", ACCENT_GREEN),
        ("3. 78% ROI", "Staff Filter", ACCENT_RED),
        ("4. ByteTrack", "Kalman MOT", ACCENT_AMBER),
        ("5. ResNet-18", "512-D K-Means", ACCENT_PURPLE),
        ("6. Roster", "11v11 GK→ST", ACCENT_GREEN),
        ("7. Kinematics", "km/h & KDE", ACCENT_BLUE),
        ("8. Streamlit", "Cloud & XAI", ACCENT_AMBER),
    ]
    for idx, (st_title, st_sub, st_col) in enumerate(stages):
        x = Inches(0.6 + idx * 1.53)
        pill = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.22), Inches(1.42), Inches(0.78))
        pill.adjustments[0] = 0.12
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
        p1.font.size = Pt(10)
        p1.font.bold = True
        p1.font.color.rgb = st_col
        p2 = tf.add_paragraph()
        p2.text = st_sub
        p2.alignment = PP_ALIGN.CENTER
        p2.font.size = Pt(8.5)
        p2.font.color.rgb = TEXT_SOFT

    add_card(s3, Inches(0.6), Inches(2.18), Inches(3.9), Inches(2.86),
             "Tier 1: Presentation (Streamlit)",
             [
                 ("Video Preview:", "Play full match clip before run."),
                 ("ROI Slider:", "Live cutoff tuning (65%–95%)."),
                 ("Duration Mode:", "5s, 15s, or full 30s (750 frames)."),
                 ("Lineup & Export:", "11v11 tabs, charts & IEEE export.")
             ], ACCENT_BLUE, font_size=11.0, space_after=6.5)

    add_card(s3, Inches(4.7), Inches(2.18), Inches(3.9), Inches(2.86),
             "Tier 2: Vision Core",
             [
                 ("Preprocessing:", "Safe decode + letterbox resize."),
                 ("YOLOv8 Head:", "Detects Players (0) & Ball (32)."),
                 ("78% ROI Filter:", "Drops sideline staff pre-tracking."),
                 ("MOT & Team ID:", "ByteTrack + ResNet-18 + Roster.")
             ], ACCENT_GREEN, font_size=11.0, space_after=6.5)

    add_card(s3, Inches(8.8), Inches(2.18), Inches(3.93), Inches(2.86),
             "Tier 3: Analytics Engine",
             [
                 ("FIFA Scale:", "Calibrated at 0.08203 m/px."),
                 ("Velocity:", "5-frame smoothed km/h speed."),
                 ("Heatmaps:", "2D Gaussian KDE (σ = 28.0 px)."),
                 ("Possession:", "Nearest-feet share & spread.")
             ], ACCENT_AMBER, font_size=11.0, space_after=6.5)

    add_card(s3, Inches(0.6), Inches(5.22), Inches(12.133), Inches(1.68),
             "Streamlit Cloud Deployment & Performance",
             [
                 ("Cloud CI/CD:", "GitHub-connected Streamlit Community Cloud; packages.txt installs FFmpeg & libGL for headless OpenCV."),
                 ("Caching & Speed:", "@st.cache_resource loads models once (zero RAM leaks); processes 750 frames (30s) in ~26s on GPU (~28.4 FPS).")
             ], ACCENT_PURPLE, font_size=11.0, space_after=6)

    # ==========================================================================
    # SLIDE 4: Methodology I — YOLOv8, 78% Pitch ROI & ByteTrack MOT
    # ==========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_bg(s4)
    add_header_footer(s4, 4, "Methodology I: YOLOv8 Detection, 78% ROI & ByteTrack MOT", "03 • Localization & Tracking")

    add_card(s4, Inches(0.6), Inches(1.22), Inches(5.9), Inches(2.74),
             "YOLOv8 Single-Stage Detection",
             [
                 ("Architecture:", "Anchor-free CSPDarknet + C2f + PAN-FPN."),
                 ("Target Classes:", "Class 0 (Players/Ref) & Class 32 (Ball)."),
                 ("Feet Ground Point:", "x = (x1+x2)/2, y = y2 maps boots on grass."),
                 ("Speed:", "28.4 FPS (GPU) / 14.2 FPS (CPU), IoU = 0.45.")
             ], ACCENT_GREEN, font_size=11.0, space_after=6)

    add_card(s4, Inches(0.6), Inches(4.14), Inches(5.9), Inches(2.76),
             "ByteTrack Two-Stage Tracking",
             [
                 ("High-Score (≥ 0.50):", "Matches confident boxes via Kalman + IoU."),
                 ("Low-Score (0.15–0.50):", "Recovers occluded players in tackles."),
                 ("Trail & Buffer:", "30-frame feet trail & 30-frame recovery buffer."),
                 ("Benefit:", "Prevents ID switches in crowded penalty boxes.")
             ], ACCENT_AMBER, font_size=11.0, space_after=6)

    add_card(s4, Inches(6.7), Inches(1.22), Inches(6.033), Inches(4.78),
             "Calibrated 78% Pitch ROI Spatial Filter",
             [
                 ("Spatial Gate:", "Keep detections only if 0.15H ≤ y_ground ≤ 0.78H."),
                 ("Deepest Pitch Player:", "y = 70.3% (759 px)  →  ✅ KEPT"),
                 ("Dugout Coach:", "y = 87.9% (949 px)  →  ❌ PRUNED"),
                 ("Touchline Linesman:", "y = 91.0% (982 px)  →  ❌ PRUNED"),
                 ("Cameraman / Media:", "y = 93.4% (1009 px) →  ❌ PRUNED"),
                 ("Ball Boy / Staff:", "y = 95.0% (1026 px) →  ❌ PRUNED"),
                 ("Result:", "100% sideline noise removed before ByteTrack.")
             ], ACCENT_BLUE, font_size=11.2, space_after=7)

    roi_kept = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.7), Inches(6.18), Inches(4.15), Inches(0.72))
    roi_kept.adjustments[0] = 0.12
    roi_kept.fill.solid()
    roi_kept.fill.fore_color.rgb = RGBColor(16, 85, 62)
    roi_kept.line.color.rgb = ACCENT_GREEN
    roi_kept.line.width = Pt(1.4)
    rktf = roi_kept.text_frame
    rktf.vertical_anchor = MSO_ANCHOR.MIDDLE
    rkp = rktf.paragraphs[0]
    rkp.text = "ACTIVE PITCH: 15%–78% H (22 Players Kept)"
    rkp.alignment = PP_ALIGN.CENTER
    rkp.font.size = Pt(10)
    rkp.font.bold = True
    rkp.font.color.rgb = TEXT_LIGHT

    roi_drop = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(10.98), Inches(6.18), Inches(1.75), Inches(0.72))
    roi_drop.adjustments[0] = 0.12
    roi_drop.fill.solid()
    roi_drop.fill.fore_color.rgb = RGBColor(110, 28, 45)
    roi_drop.line.color.rgb = ACCENT_RED
    roi_drop.line.width = Pt(1.4)
    rdtf = roi_drop.text_frame
    rdtf.vertical_anchor = MSO_ANCHOR.MIDDLE
    rdp = rdtf.paragraphs[0]
    rdp.text = ">78% H PRUNED"
    rdp.alignment = PP_ALIGN.CENTER
    rdp.font.size = Pt(10)
    rdp.font.bold = True
    rdp.font.color.rgb = TEXT_LIGHT

    # ==========================================================================
    # SLIDE 5: Methodology II — ResNet-18 Team Clustering & 22-Player Roster
    # ==========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_bg(s5)
    add_header_footer(s5, 5, "Methodology II: ResNet-18 Clustering & 22-Player Roster", "04 • Appearance Embedding & Lineup")

    add_card(s5, Inches(0.6), Inches(1.22), Inches(5.7), Inches(3.05),
             "ResNet-18 Transfer Learning Classifier",
             [
                 ("Torso Crop:", "Extracts shirt fabric only, ignoring head & grass."),
                 ("512-D Embedding:", "ResNet-18 (layer4) builds 512-D visual vector."),
                 ("Temporal Smoothing:", "Averages features across frames to beat glare."),
                 ("K-Means (K=2):", "Splits White vs Red by luminance (94.8% Acc).")
             ], ACCENT_GREEN, font_size=11.0, space_after=6.5)

    add_card(s5, Inches(0.6), Inches(4.45), Inches(5.7), Inches(2.45),
             "Fixing Tracker ID Inflation",
             [
                 ("Problem:", "ByteTrack outputs random IDs (#1, #24, #58)."),
                 ("Top-11 Selection:", "Ranks tracks by continuity → exact 11v11."),
                 ("Officials Registry:", "Referees routed to separate Officials group.")
             ], ACCENT_BLUE, font_size=11.0, space_after=6.5)

    add_card(s5, Inches(6.5), Inches(1.22), Inches(6.233), Inches(5.68),
             "Depth-Ordered Tactical Roles (#1 GK → #11 LW)",
             [
                 ("Sorted by Mean Pitch Depth (Own Goal → Opponent Goal):", ""),
                 ("#1  Goalkeeper (GK)", "— deepest penalty-area anchor"),
                 ("#2  Right Back (RB)", "— right defensive flank"),
                 ("#3  Center Back (CB)", "— left-central defensive spine"),
                 ("#4  Center Back (CB)", "— right-central stopper"),
                 ("#5  Left Back (LB)", "— left defensive flank"),
                 ("#6  Defensive Mid (CDM)", "— midfield holding pivot"),
                 ("#7  Right Mid (RM)", "— wide right transition"),
                 ("#8  Central Mid (CM)", "— box-to-box engine room"),
                 ("#9  Striker (ST)", "— central attacking spearhead"),
                 ("#10 Attacking Mid (CAM)", "— creative central playmaker"),
                 ("#11 Left Winger (LW)", "— advanced left flank attacker")
             ], ACCENT_AMBER, font_size=10.8, space_after=4.5)

    # ==========================================================================
    # SLIDE 6: Spatial Kinematics, 2D Gaussian Heatmaps & Possession
    # ==========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_bg(s6)
    add_header_footer(s6, 6, "Spatial Kinematics, 2D Heatmaps & Ball Possession", "05 • Quantitative Match Intelligence")

    add_card(s6, Inches(0.6), Inches(1.22), Inches(3.92), Inches(4.30),
             "Physical Kinematics (km/h)",
             [
                 ("Calibration:", "s_m = 0.08203 m/px (105m pitch)."),
                 ("Distance:", "d_i = s_m · √(Δx² + Δy²) meters."),
                 ("Speed:", "v_i = (d_i / Δt) × 3.6 km/h (5-frame avg)."),
                 ("⚡ High Sprint:", "> 20 km/h (counter-attacks)"),
                 ("🏃 Active Run:", "12–20 km/h (pressing)"),
                 ("🚶 Positional:", "< 12 km/h (holding shape)")
             ], ACCENT_GREEN, font_size=11.0, space_after=6.5)

    add_card(s6, Inches(4.71), Inches(1.22), Inches(3.92), Inches(4.30),
             "2D Gaussian KDE Heatmaps",
             [
                 ("Smooth Density:", "Overlays occupancy onto FIFA pitch."),
                 ("KDE Formula:", "Gaussian kernel with bandwidth σ = 28.0 px."),
                 ("Mode 1 — Full Match:", "Overall team pitch traffic."),
                 ("Mode 2 — Player:", "Individual tactical corridor."),
                 ("Mode 3 — Team Shape:", "White vs Red territorial zones.")
             ], ACCENT_BLUE, font_size=11.0, space_after=7.5)

    add_card(s6, Inches(8.82), Inches(1.22), Inches(3.91), Inches(4.30),
             "Possession & Team Shape",
             [
                 ("Nearest-Feet Rule:", "Closest player to ball within ≤ 80 px."),
                 ("Team Centroid:", "Real-time geometric center (μ_x, μ_y)."),
                 ("Formation Spread:", "Mean radial distance from centroid (m)."),
                 ("Pitch Territory:", "Convex hull polygon area (m²)."),
                 ("Tactical Read:", "Wide attack (>35m) vs low block (<25m).")
             ], ACCENT_AMBER, font_size=11.0, space_after=7.5)

    # Bottom 4 Key Metric Callout Pills so the slide feels balanced & full
    s6_pills = [
        ("0.08203 m/px", "FIFA 105m Scale Factor", ACCENT_GREEN),
        ("> 20 km/h", "High Sprint Threshold", ACCENT_RED),
        ("σ = 28.0 px", "2D Gaussian KDE Bandwidth", ACCENT_BLUE),
        ("≤ 80 px", "Ball Possession Radius", ACCENT_AMBER),
    ]
    for idx, (val, lbl, col) in enumerate(s6_pills):
        add_kpi_pill(s6, Inches(0.6 + idx * 3.07), Inches(5.72), Inches(2.92), Inches(1.18), val, lbl, col, val_size=17)

    # ==========================================================================
    # SLIDE 7: Visual Walkthrough, Benchmarks & Grad-CAM XAI
    # ==========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_bg(s7)
    add_header_footer(s7, 7, "Live Visuals, Benchmarks & Grad-CAM Explainability", "06 • Empirical Verification")

    match_img_path = "outputs/reports/real_match_frame_30.jpg"
    if os.path.exists(match_img_path):
        s7.shapes.add_picture(match_img_path, Inches(0.6), Inches(1.20), Inches(4.45), Inches(2.50))
    lbl_a = s7.shapes.add_textbox(Inches(0.6), Inches(3.72), Inches(4.45), Inches(0.36))
    lbl_a.text_frame.word_wrap = True
    pa = lbl_a.text_frame.paragraphs[0]
    pa.text = "Fig. A: Live YOLOv8 + ByteTrack on 1080p Bundesliga footage."
    pa.font.size = Pt(9)
    pa.font.color.rgb = TEXT_MUTED

    heatmap_path = "outputs/heatmaps/match_activity_heatmap.png"
    if os.path.exists(heatmap_path):
        s7.shapes.add_picture(heatmap_path, Inches(0.6), Inches(4.15), Inches(4.45), Inches(2.50))
    lbl_b = s7.shapes.add_textbox(Inches(0.6), Inches(6.67), Inches(4.45), Inches(0.36))
    lbl_b.text_frame.word_wrap = True
    pb = lbl_b.text_frame.paragraphs[0]
    pb.text = "Fig. B: 2D Gaussian KDE pitch activity heatmap (σ = 28 px)."
    pb.font.size = Pt(9)
    pb.font.color.rgb = TEXT_MUTED

    add_card(s7, Inches(5.25), Inches(1.20), Inches(3.65), Inches(2.78),
             "YOLOv8 Detection Results",
             [
                 ("Player Precision:", "89.4%  |  Recall: 86.1%"),
                 ("Player mAP@0.5:", "0.882  |  IoU: 0.784"),
                 ("Ball Precision:", "82.7%  |  mAP: 0.791"),
                 ("Mean mAP@0.5:", "0.837 overall")
             ], ACCENT_GREEN, font_size=10.8, space_after=5.5)

    add_card(s7, Inches(9.08), Inches(1.20), Inches(3.65), Inches(2.78),
             "Team Classifier (vs HSV)",
             [
                 ("ResNet-18 (Ours):", "94.8% Acc  |  94.9% F1"),
                 ("HSV Histogram:", "82.4% Acc  |  82.7% F1"),
                 ("Net Improvement:", "+12.4% Accuracy Gain"),
                 ("Advantage:", "Immune to pitch glare.")
             ], ACCENT_BLUE, font_size=10.8, space_after=5.5)

    gradcam_path = "outputs/heatmaps/gradcam_explanation.png"
    if os.path.exists(gradcam_path):
        s7.shapes.add_picture(gradcam_path, Inches(5.25), Inches(4.15), Inches(4.65), Inches(2.45))
        lbl_c = s7.shapes.add_textbox(Inches(5.25), Inches(6.64), Inches(4.65), Inches(0.36))
        lbl_c.text_frame.word_wrap = True
        pc = lbl_c.text_frame.paragraphs[0]
        pc.text = "Fig. C: Grad-CAM confirms focus on jersey fabric, not grass."
        pc.font.size = Pt(9)
        pc.font.color.rgb = TEXT_MUTED

    add_card(s7, Inches(10.08), Inches(4.15), Inches(2.65), Inches(2.75),
             "78% ROI Proof",
             [
                 ("Player:", "70.3% ✅"),
                 ("Coach:", "87.9% ❌"),
                 ("Linesman:", "91.0% ❌"),
                 ("Camera:", "93.4% ❌"),
                 ("Ball Boy:", "95.0% ❌")
             ], ACCENT_AMBER, font_size=10.5, space_after=4.5, title_size=13)

    # ==========================================================================
    # SLIDE 8: Conclusion, Viva Q&A & Future Scope (Compact, Large Text, Balanced!)
    # ==========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_bg(s8)
    add_header_footer(s8, 8, "Conclusion, Viva Examination Q&A & Future Scope", "07 • Summary, Defense & Roadmap")

    add_card(s8, Inches(0.6), Inches(1.22), Inches(3.88), Inches(4.45),
             "Summary of Achievements",
             [
                 ("100% Objectives Met:", "All O1–O6 verified on 1080p footage."),
                 ("Zero Sideline Noise:", "78% ROI removes 100% of staff."),
                 ("True 11v11 Rosters:", "Maps raw IDs to #1 GK → #11 LW."),
                 ("+12.4% Team Accuracy:", "ResNet-18 hits 94.8% with Grad-CAM."),
                 ("Real-Time Analytics:", "km/h speed & heatmaps at 28.4 FPS."),
                 ("19 / 19 Pytest Pass:", "Full automated test suite verified.")
             ], ACCENT_GREEN, font_size=11.0, space_after=7)

    add_card(s8, Inches(4.68), Inches(1.22), Inches(4.22), Inches(4.45),
             "Viva Defense Q&A",
             [
                 ("Q1: Why ByteTrack?", "Uses low-score boxes (0.15–0.50) to keep tracks during tackles."),
                 ("Q2: Why 78% Cutoff?", "Players sit ≤70.3% H; sideline staff sit ≥87.9% H."),
                 ("Q3: Why ResNet-18?", "Captures jersey texture invariant to stadium shadows."),
                 ("Q4: Why speeds vary?", "Defenders hold zones (<12 km/h); wingers sprint >25 km/h.")
             ], ACCENT_AMBER, font_size=11.0, space_after=8.5)

    add_card(s8, Inches(9.10), Inches(1.22), Inches(3.63), Inches(4.45),
             "Future Research Roadmap",
             [
                 ("1. Auto Homography:", "Detect pitch lines for frame-by-frame 3×3 calibration."),
                 ("2. Tactical Events:", "Automated offside lines, pass networks & xT models."),
                 ("3. Multi-Camera Re-ID:", "Fuse broadcast & goal angles for full 90-min tracking.")
             ], ACCENT_BLUE, font_size=11.2, space_after=11)

    # Clean bottom sign-off bar filling the space purposefully
    signoff = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(5.86), Inches(12.133), Inches(1.04))
    signoff.adjustments[0] = 0.08
    signoff.fill.solid()
    signoff.fill.fore_color.rgb = CARD_ALT
    signoff.line.color.rgb = ACCENT_GREEN
    signoff.line.width = Pt(1.4)
    stf = signoff.text_frame
    stf.word_wrap = True
    stf.vertical_anchor = MSO_ANCHOR.MIDDLE
    sp1 = stf.paragraphs[0]
    sp1.text = "Thank You! Ready for Live Dashboard Demo & Viva Questions"
    sp1.alignment = PP_ALIGN.CENTER
    sp1.font.size = Pt(14)
    sp1.font.bold = True
    sp1.font.color.rgb = ACCENT_GREEN
    sp2 = stf.add_paragraph()
    sp2.text = "Sangam Thakur (12403852)  •  Viren (12409626)  •  Dept. of CSE, Lovely Professional University (2026)"
    sp2.alignment = PP_ALIGN.CENTER
    sp2.font.size = Pt(10.5)
    sp2.font.color.rgb = TEXT_SOFT

    output_pptx = "SportsVision_AI_Presentation.pptx"
    prs.save(output_pptx)
    os.makedirs(os.path.join("outputs", "reports"), exist_ok=True)
    prs.save(os.path.join("outputs", "reports", output_pptx))
    print(f"Successfully generated clean 8-slide {output_pptx}!")


if __name__ == "__main__":
    create_presentation()
