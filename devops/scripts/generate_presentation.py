#!/usr/bin/env python3
"""
Generate EduTrack_LMS_DevOps_Presentation.pptx (17 slides, 16:9 widescreen)
using the clean light editorial theme (Rockwell + Avenir Next, pure white
background, charcoal ink, deep teal subheadings, warm gold accents, and crisp
vector/native diagrams), containing the complete technical walkthrough,
DevOps Data Flow Diagram (DFD), AWS EC2 & Node architecture, Terraform/Ansible/
Nagios files, 4 live practical proofs, security, and future scope.
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.dml import MSO_LINE
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE


ASSET_DIR = "/tmp/edutrack_ppt_assets"
TOTAL_SLIDES = 17

# Exact Color Palette
RGB_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
RGB_INK = RGBColor(0x22, 0x28, 0x31)
RGB_BODY = RGBColor(0x2D, 0x33, 0x3B)
RGB_TEAL = RGBColor(0x1F, 0x6E, 0x7D)
RGB_GOLD = RGBColor(0xB5, 0x89, 0x3D)
RGB_OCHRE = RGBColor(0x9A, 0x5B, 0x25)
RGB_GRAY_LINE = RGBColor(0xD9, 0xD9, 0xD9)
RGB_GRAY_TEXT = RGBColor(0x5A, 0x62, 0x70)
RGB_PAGE_NUM = RGBColor(0x9C, 0xA3, 0xAF)
RGB_SOFT_BG = RGBColor(0xF8, 0xFA, 0xFC)
RGB_GREEN = RGBColor(0x15, 0x80, 0x3D)
RGB_RED = RGBColor(0xB9, 0x1C, 0x1C)

FONT_SERIF = "Rockwell"
FONT_SANS = "Avenir Next"


def _new_canvas(size=256):
    return Image.new("RGBA", (size, size), (255, 255, 255, 0))


def _save_supersampled(img, out_path, final_size=120):
    resized = img.resize((final_size, final_size), Image.Resampling.LANCZOS)
    resized.save(out_path, "PNG")


def generate_assets():
    os.makedirs(ASSET_DIR, exist_ok=True)
    gold = (158, 114, 43, 255)
    stroke = 10

    # 1. Stacked layers icon
    im = _new_canvas(256)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([38, 66, 218, 108], radius=16, outline=gold, width=stroke)
    d.rounded_rectangle([38, 128, 218, 170], radius=16, outline=gold, width=stroke)
    d.line([62, 190, 194, 190], fill=gold, width=stroke)
    _save_supersampled(im, os.path.join(ASSET_DIR, "icon_layers.png"))

    # 2. Cloud icon
    im = _new_canvas(256)
    d = ImageDraw.Draw(im)
    d.arc([42, 108, 122, 188], start=90, end=270, fill=gold, width=stroke)
    d.arc([74, 62, 166, 154], start=170, end=350, fill=gold, width=stroke)
    d.arc([132, 92, 214, 174], start=250, end=90, fill=gold, width=stroke)
    d.line([82, 188, 174, 188], fill=gold, width=stroke)
    d.line([172, 174, 192, 188], fill=gold, width=stroke)
    _save_supersampled(im, os.path.join(ASSET_DIR, "icon_cloud.png"))

    # 3. Person + rocket document icon
    im = _new_canvas(256)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([94, 42, 208, 168], radius=14, outline=gold, width=stroke)
    d.line([118, 128, 184, 128], fill=gold, width=8)
    d.line([118, 146, 166, 146], fill=gold, width=8)
    d.polygon([(151, 58), (170, 96), (132, 96)], outline=gold, width=8)
    d.line([151, 96, 151, 112], fill=gold, width=8)
    d.ellipse([44, 112, 86, 154], outline=gold, width=stroke)
    d.arc([32, 160, 98, 218], start=180, end=360, fill=gold, width=stroke)
    d.line([32, 208, 98, 208], fill=gold, width=stroke)
    _save_supersampled(im, os.path.join(ASSET_DIR, "icon_deploy.png"))

    # 4. Hand + heart icon
    im = _new_canvas(256)
    d = ImageDraw.Draw(im)
    d.line([54, 162, 54, 72], fill=gold, width=stroke)
    d.line([54, 72, 76, 72], fill=gold, width=stroke)
    d.line([76, 130, 76, 54], fill=gold, width=stroke)
    d.line([76, 54, 100, 54], fill=gold, width=stroke)
    d.line([100, 126, 100, 48], fill=gold, width=stroke)
    d.line([100, 48, 124, 48], fill=gold, width=stroke)
    d.line([124, 126, 124, 62], fill=gold, width=stroke)
    d.line([124, 62, 148, 62], fill=gold, width=stroke)
    d.line([148, 62, 148, 130], fill=gold, width=stroke)
    d.arc([54, 136, 146, 204], start=0, end=180, fill=gold, width=stroke)
    d.ellipse([136, 128, 174, 166], outline=gold, width=stroke)
    d.ellipse([170, 128, 208, 166], outline=gold, width=stroke)
    d.polygon([(138, 154), (206, 154), (172, 200)], fill=(255, 255, 255, 255), outline=gold, width=stroke)
    _save_supersampled(im, os.path.join(ASSET_DIR, "icon_hand_heart.png"))

    # 5. Git branch icon
    im = _new_canvas(256)
    d = ImageDraw.Draw(im)
    d.line([76, 84, 76, 172], fill=gold, width=stroke)
    d.line([76, 148, 166, 108], fill=gold, width=stroke)
    d.line([166, 108, 166, 84], fill=gold, width=stroke)
    for cx, cy in [(76, 66), (76, 190), (166, 66)]:
        d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=(255, 255, 255, 255), outline=gold, width=stroke)
    _save_supersampled(im, os.path.join(ASSET_DIR, "icon_git.png"))

    # 6. Bridge / Terraform icon
    im = _new_canvas(256)
    d = ImageDraw.Draw(im)
    d.line([36, 108, 220, 108], fill=gold, width=stroke)
    d.line([36, 134, 220, 134], fill=gold, width=stroke)
    d.arc([48, 66, 208, 166], start=180, end=360, fill=gold, width=stroke)
    d.rectangle([62, 134, 92, 192], outline=gold, width=stroke)
    d.rectangle([164, 134, 194, 192], outline=gold, width=stroke)
    _save_supersampled(im, os.path.join(ASSET_DIR, "icon_bridge.png"))

    # 7. Gear + wrench icon
    im = _new_canvas(256)
    d = ImageDraw.Draw(im)
    cx, cy = 96, 128
    d.ellipse([cx - 38, cy - 38, cx + 38, cy + 38], outline=gold, width=stroke)
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], outline=gold, width=8)
    for ang in range(0, 360, 45):
        rad = math.radians(ang)
        x1, y1 = cx + 38 * math.cos(rad), cy + 38 * math.sin(rad)
        x2, y2 = cx + 52 * math.cos(rad), cy + 52 * math.sin(rad)
        d.line([x1, y1, x2, y2], fill=gold, width=14)
    d.line([180, 94, 180, 204], fill=gold, width=14)
    d.arc([154, 48, 206, 98], start=130, end=410, fill=gold, width=stroke)
    _save_supersampled(im, os.path.join(ASSET_DIR, "icon_gear_wrench.png"))

    # 8. Globe / Leaf icon
    im = _new_canvas(256)
    d = ImageDraw.Draw(im)
    d.ellipse([48, 56, 168, 176], outline=gold, width=stroke)
    d.arc([78, 56, 138, 176], start=0, end=360, fill=gold, width=8)
    d.line([48, 116, 168, 116], fill=gold, width=8)
    d.polygon([(148, 188), (210, 148), (190, 92), (144, 132)], fill=(255, 255, 255, 255), outline=gold, width=stroke)
    _save_supersampled(im, os.path.join(ASSET_DIR, "icon_globe_leaf.png"))

    # 9. Key icon
    im = _new_canvas(256)
    d = ImageDraw.Draw(im)
    d.ellipse([40, 92, 108, 160], outline=gold, width=stroke)
    d.ellipse([60, 112, 82, 134], outline=gold, width=6)
    d.line([108, 126, 214, 126], fill=gold, width=stroke)
    d.line([176, 126, 176, 158], fill=gold, width=stroke)
    d.line([204, 126, 204, 154], fill=gold, width=stroke)
    _save_supersampled(im, os.path.join(ASSET_DIR, "icon_key.png"))

    # 10. Circular 4-Chevron Ring Diagram
    size = 800
    ring_img = Image.new("RGBA", (size, size), (255, 255, 255, 0))
    dr = ImageDraw.Draw(ring_img)
    cx = cy = size // 2
    r_outer = 340
    r_inner = 165
    r_mid = (r_outer + r_inner) / 2
    gold_line = (181, 137, 61, 255)
    dark_text = (34, 40, 49, 255)

    quadrants = [("1", 180, 270), ("2", 270, 360), ("3", 0, 90), ("4", 90, 180)]
    notch_deg = 14
    gap_deg = 2.5

    def polar(r, deg):
        rad = math.radians(deg)
        return (cx + r * math.cos(rad), cy + r * math.sin(rad))

    for label, start_a, end_a in quadrants:
        s = start_a + gap_deg
        e = end_a - gap_deg
        pts = []
        for k in range(36):
            ang = s + (e - s) * (k / 35.0)
            pts.append(polar(r_outer, ang))
        pts.append(polar(r_mid, e + notch_deg))
        for k in range(36):
            ang = e - (e - s) * (k / 35.0)
            pts.append(polar(r_inner, ang))
        pts.append(polar(r_mid, s + notch_deg))
        dr.polygon(pts, fill=(255, 255, 255, 240), outline=gold_line, width=6)

        mid_a = (start_a + end_a) / 2 + 4
        lx, ly = polar(r_mid, mid_a)
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Rockwell.ttc", 78)
        except Exception:
            font = ImageFont.load_default()
        bbox = dr.textbbox((0, 0), label, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        dr.text((lx - tw / 2, ly - th / 2 - 12), label, fill=dark_text, font=font)

    ring_final = ring_img.resize((420, 420), Image.Resampling.LANCZOS)
    ring_final.save(os.path.join(ASSET_DIR, "cycle_ring.png"), "PNG")


def set_white_bg(slide):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = RGB_WHITE


def add_text_box(slide, left, top, width, height, text, font_name=FONT_SANS, font_size=15,
                 bold=False, italic=False, color=RGB_BODY, align=PP_ALIGN.LEFT, line_spacing=1.18):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tb.fill.background()
    tb.line.fill.background()
    tb.shadow.inherit = False
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    lines = text.split("\n")
    for idx, ln in enumerate(lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        r = p.add_run()
        r.text = ln
        r.font.name = font_name
        r.font.size = Pt(font_size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = color
    return tb


def add_gold_bar(slide, left, top, width=Inches(0.68), height=Inches(0.04)):
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    bar.fill.solid()
    bar.fill.fore_color.rgb = RGB_GOLD
    bar.line.fill.background()
    return bar


def add_hline(slide, left, top, width, color=RGB_GRAY_LINE, thickness=Inches(0.015)):
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, thickness)
    line.fill.solid()
    line.fill.fore_color.rgb = color
    line.line.fill.background()
    return line


def add_vline(slide, left, top, height, color=RGB_GOLD, thickness=Inches(0.014)):
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, thickness, height)
    line.fill.solid()
    line.fill.fore_color.rgb = color
    line.line.fill.background()
    return line


def add_num_box(slide, left, top, num_str, width=Inches(0.68), height=Inches(0.50), font_size=18):
    box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    box.fill.solid()
    box.fill.fore_color.rgb = RGB_WHITE
    box.line.color.rgb = RGB_GOLD
    box.line.width = Pt(1.5)
    tf = box.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = num_str
    r.font.name = FONT_SERIF
    r.font.size = Pt(font_size)
    r.font.bold = True
    r.font.color.rgb = RGB_GOLD
    return box


def add_slide_header(slide, eyebrow, title, page_num=None, title_color=RGB_INK, title_size=32, gold_bar_top=Inches(2.12)):
    set_white_bg(slide)
    add_text_box(slide, Inches(0.75), Inches(0.55), Inches(11.5), Inches(0.32),
                 eyebrow.upper(), font_name=FONT_SANS, font_size=11.5, color=RGB_OCHRE)
    add_text_box(slide, Inches(0.75), Inches(0.88), Inches(11.83), Inches(1.25),
                 title, font_name=FONT_SERIF, font_size=title_size, bold=True, color=title_color, line_spacing=1.10)
    add_gold_bar(slide, Inches(0.75), gold_bar_top)
    if page_num is not None:
        add_text_box(slide, Inches(0.75), Inches(7.02), Inches(1.4), Inches(0.3),
                     f"{page_num:02d} / {TOTAL_SLIDES}", font_name=FONT_SANS, font_size=11.5, color=RGB_PAGE_NUM)


def add_arch_node(slide, left, top, width, height, label, font_size=13, border_color=RGB_INK,
                  bold=False, radius=0.14, fill_color=RGB_WHITE, text_color=RGB_INK):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.adjustments[0] = radius
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.color.rgb = border_color
    shape.line.width = Pt(1.3)
    tf = shape.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    lines = label.split("\n")
    for idx, ln in enumerate(lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = ln
        r.font.name = FONT_SANS
        r.font.size = Pt(font_size)
        r.font.bold = bold
        r.font.color.rgb = text_color
    return shape


def add_straight_arrow(slide, x1, y1, x2, y2, color=RGB_BODY):
    dx = x2 - x1
    dy = y2 - y1
    thickness = Inches(0.016)
    if abs(dy) < abs(dx):
        going_right = dx > 0
        lx = min(x1, x2)
        lw = abs(dx) - Inches(0.06)
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, lx if going_right else lx + Inches(0.06),
                                      y1 - thickness / 2, lw, thickness)
        line.fill.solid()
        line.fill.fore_color.rgb = color
        line.line.fill.background()

        head = slide.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE,
                                      x2 - Inches(0.09) if going_right else x2,
                                      y1 - Inches(0.055), Inches(0.09), Inches(0.11))
        head.rotation = 90 if going_right else 270
        head.fill.solid()
        head.fill.fore_color.rgb = color
        head.line.fill.background()
    else:
        going_down = dy > 0
        ly = min(y1, y2)
        lh = abs(dy) - Inches(0.06)
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x1 - thickness / 2,
                                      ly if going_down else ly + Inches(0.06), thickness, lh)
        line.fill.solid()
        line.fill.fore_color.rgb = color
        line.line.fill.background()

        head = slide.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE,
                                      x1 - Inches(0.055),
                                      y2 - Inches(0.09) if going_down else y2, Inches(0.11), Inches(0.09))
        head.rotation = 180 if going_down else 0
        head.fill.solid()
        head.fill.fore_color.rgb = color
        head.line.fill.background()


def create_presentation(output_path):
    generate_assets()

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]
    col_w = Inches(2.96)

    # =========================================================================
    # SLIDE 1 — COVER SLIDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    set_white_bg(s1)
    add_text_box(s1, Inches(0.75), Inches(1.00), Inches(9.0), Inches(0.32),
                 "B.TECH CSE PROJECT  •  SECTION K2O2314",
                 font_name=FONT_SANS, font_size=12, color=RGB_OCHRE)
    add_text_box(s1, Inches(0.75), Inches(1.38), Inches(9.5), Inches(1.0),
                 "EduTrack", font_name=FONT_SERIF, font_size=56, bold=True, color=RGB_INK, line_spacing=1.0)
    add_text_box(
        s1, Inches(0.75), Inches(2.42), Inches(8.6), Inches(1.85),
        "Cloud-Automated Smart Learning\nManagement System on AWS EC2\nwith Terraform, Ansible & Nagios",
        font_name=FONT_SERIF, font_size=24, bold=True, color=RGB_INK, line_spacing=1.18
    )
    add_gold_bar(s1, Inches(0.75), Inches(4.48), width=Inches(0.68), height=Inches(0.04))
    add_text_box(
        s1, Inches(0.75), Inches(4.78), Inches(8.8), Inches(1.85),
        "Presented by Om Prakash Kewatiya (Reg: 12316999)\n"
        "Faculty Guide: Dr. Harpreet Kaur\n"
        "AWS Region: ap-south-1 (Mumbai)  •  1 Control Node → 2 EC2 Managed Nodes",
        font_name=FONT_SANS, font_size=16, color=RGB_BODY, line_spacing=1.42
    )

    # =========================================================================
    # SLIDE 2 — TWO-FOLD PROJECT PURPOSE
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    add_slide_header(
        s2,
        "PROJECT PURPOSE",
        "EduTrack serves two clear purposes:\nacademic unification & cloud reliability",
        page_num=2, title_size=32, gold_bar_top=Inches(2.12)
    )
    rows_s2 = [
        ("01", "Functional Purpose — Unified Campus LMS",
         "Combine Courses, Interactive Quizzes, Attendance, Timetables, Hostels, and Fees into one real-time Django web platform.", Inches(2.54)),
        ("02", "Engineering Purpose — End-to-End DevOps Automation",
         "Eliminate manual SSH setup, configuration drift, and unmonitored downtime using Terraform, Ansible, and Nagios Core.", Inches(3.98)),
        ("03", "Verified Outcome — Proven Live on AWS EC2",
         "All 4 practical proofs—repeatable Ansible deploys, port isolation, real-time LMS workflows, and chaos alert recovery—run live.", Inches(5.42)),
    ]
    for idx, (num, head, body, y) in enumerate(rows_s2):
        add_num_box(s2, Inches(0.75), y, num)
        add_text_box(s2, Inches(1.65), y - Inches(0.02), Inches(10.8), Inches(0.40),
                     head, font_name=FONT_SERIF, font_size=19, bold=True, color=RGB_TEAL)
        add_text_box(s2, Inches(1.65), y + Inches(0.42), Inches(10.9), Inches(0.55),
                     body, font_name=FONT_SANS, font_size=15.5, color=RGB_BODY)
        if idx < 2:
            add_hline(s2, Inches(0.75), y + Inches(1.14), Inches(11.83))

    # =========================================================================
    # SLIDE 3 — PROBLEM SOLVED & PROJECT OBJECTIVES
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    add_slide_header(
        s3,
        "PROBLEM & OBJECTIVES",
        "One dependable path from local code\nto a monitored cloud learning service",
        page_num=3, title_color=RGB_TEAL, title_size=29, gold_bar_top=Inches(1.98)
    )
    cols_s3 = [
        ("icon_layers.png", "Unify Campus\nWorkflows",
         "Replace disconnected\nacademic spreadsheets with\n8 integrated Django apps."),
        ("icon_cloud.png", "Provision AWS\nReproducibly",
         "Use Terraform HCL to\ncreate 2 EC2 VMs & firewalls\nin under 2 minutes."),
        ("icon_deploy.png", "Deploy & Enforce\nIdempotently",
         "Ansible configures Nginx,\nGunicorn & Django via SSH\nwith zero config drift."),
        ("icon_hand_heart.png", "Detect Outages\nProactively",
         "Dedicated Nagios server\nchecks 17 metrics 24/7\nfor instant alerting."),
    ]
    for i, (icon_f, head, desc) in enumerate(cols_s3):
        x = Inches(0.75) + i * col_w
        s3.shapes.add_picture(os.path.join(ASSET_DIR, icon_f), x + Inches(0.20), Inches(2.35),
                              width=Inches(0.62), height=Inches(0.62))
        add_text_box(s3, x + Inches(0.20), Inches(3.15), Inches(2.55), Inches(0.78),
                     head, font_name=FONT_SERIF, font_size=17.5, bold=True, color=RGB_TEAL, line_spacing=1.15)
        add_text_box(s3, x + Inches(0.20), Inches(4.02), Inches(2.55), Inches(1.9),
                     desc, font_name=FONT_SANS, font_size=15.5, color=RGB_BODY, line_spacing=1.28)
        if i > 0:
            add_vline(s3, x, Inches(2.15), Inches(4.55))

    # =========================================================================
    # SLIDE 4 — APPLICATION LAYER (8 DJANGO MODULES)
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    add_slide_header(
        s4,
        "APPLICATION LAYER  •  PYTHON DJANGO 6.1",
        "Eight modular LMS subsystems verified\nwith 13/13 automated unit tests",
        page_num=4, title_size=32, gold_bar_top=Inches(2.12)
    )
    grid_s4 = [
        ("01", "Accounts", "Custom roles: Student,\nTeacher & Admin portals\n+ digital report cards."),
        ("02", "Courses", "Course catalog, syllabus\nlessons & AJAX progress\ncompletion tracking."),
        ("03", "Quizzes", "Timed MCQ exams,\nauto-grading logic &\nlive class leaderboards."),
        ("04", "Assignments", "File upload submissions,\ndeadline tracking &\nfaculty grading."),
        ("05", "Academics", "Departments, timetables\n& student attendance\npercentage standing."),
        ("06", "Hostels", "Hostel buildings, rooms\n& real-time bed\nallocation workflow."),
        ("07", "Fees", "Fee categories, invoices\n& instant Quick-Pay\nAJAX receipts."),
        ("08", "Dashboard", "Dynamic Chart.js quiz\nmastery & attendance\nanalytics."),
    ]
    add_hline(s4, Inches(0.75), Inches(4.65), Inches(11.83), color=RGB_GRAY_LINE, thickness=Inches(0.015))
    for i in range(1, 4):
        add_vline(s4, Inches(0.75) + i * col_w, Inches(2.55), Inches(4.12), color=RGB_GRAY_LINE, thickness=Inches(0.014))

    for idx, (num, head, desc) in enumerate(grid_s4):
        row = idx // 4
        col = idx % 4
        x = Inches(0.75) + col * col_w
        y = Inches(2.60) if row == 0 else Inches(4.88)
        add_num_box(s4, x + Inches(0.16), y, num, width=Inches(0.54), height=Inches(0.40), font_size=14.5)
        add_text_box(s4, x + Inches(0.84), y - Inches(0.02), Inches(1.98), Inches(0.40),
                     head, font_name=FONT_SERIF, font_size=17, bold=True, color=RGB_TEAL)
        add_text_box(s4, x + Inches(0.84), y + Inches(0.42), Inches(2.00), Inches(1.30),
                     desc, font_name=FONT_SANS, font_size=14.5, color=RGB_BODY, line_spacing=1.22)

    # =========================================================================
    # SLIDE 5 — CONTROL NODE vs MANAGED NODES (WHY CENTRAL NODE IS LOCAL)
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    add_slide_header(
        s5,
        "CONTROL NODE VS MANAGED NODES",
        "Why the central Control Node runs locally\nwhile Managed Nodes run in AWS",
        page_num=5, title_size=32, gold_bar_top=Inches(2.12)
    )
    cols_s5 = [
        ("01", "1 Control Node",
         "Local Mac acts as central\ncontroller. Terraform 1.x,\nAnsible 15.0 & AWS CLI\nrun only here."),
        ("02", "2 Managed Nodes",
         "App EC2 (13.126.100.213)\n& Monitor EC2 (65.2.127.102).\nNO Terraform or Ansible\ninstalled on EC2."),
        ("03", "Why Local Control?",
         "1) Bootstraps AWS before\nVMs exist.\n2) Keeps .pem & IAM keys\noff cloud servers."),
        ("04", "Quota & CI/CD Ready",
         "Avoids burning AWS vCPU\nlimit on an idle 3rd VM;\nsame code runs in GitHub\nActions later."),
    ]
    for i, (num, head, desc) in enumerate(cols_s5):
        x = Inches(0.75) + i * col_w
        add_num_box(s5, x + Inches(0.20), Inches(2.56), num, width=Inches(0.56), height=Inches(0.42), font_size=15)
        add_hline(s5, x + Inches(0.20), Inches(3.16), Inches(2.50), color=RGB_GOLD, thickness=Inches(0.015))
        add_text_box(s5, x + Inches(0.20), Inches(3.36), Inches(2.55), Inches(0.45),
                     head, font_name=FONT_SERIF, font_size=17.5, bold=True, color=RGB_TEAL)
        add_text_box(s5, x + Inches(0.20), Inches(3.88), Inches(2.55), Inches(2.40),
                     desc, font_name=FONT_SANS, font_size=15, color=RGB_BODY, line_spacing=1.26)
        if i > 0:
            add_vline(s5, x, Inches(2.56), Inches(3.75))

    add_text_box(s5, Inches(0.75), Inches(6.52), Inches(11.8), Inches(0.35),
                 "Communication: Control Node authenticates to both EC2 Managed Nodes via agentless SSH (Port 22) using ~/.ssh/edutrack-key.pem.",
                 font_name=FONT_SANS, font_size=13, italic=True, color=RGB_BODY)

    # =========================================================================
    # SLIDE 6 — TWO AWS EC2 MACHINES & WHY SEPARATE SERVERS
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    add_slide_header(
        s6,
        "AWS CLOUD COMPUTE  •  REGION AP-SOUTH-1 (MUMBAI)",
        "Two dedicated EC2 machines created\nand what each machine handles",
        page_num=6, title_size=32, gold_bar_top=Inches(2.12)
    )
    rows_s6 = [
        ("01", "EC2 #1: edutrack-lms-app-server  (13.126.100.213  •  t3.micro  •  Ubuntu 22.04)",
         "Runs Nginx (:80), Gunicorn (127.0.0.1:8000, 3 WSGI workers), EduTrack Django LMS + SQLite, and NRPE agent (:5666).", Inches(2.54)),
        ("02", "EC2 #2: edutrack-lms-monitoring-server  (65.2.127.102  •  t3.micro  •  Ubuntu 22.04)",
         "Runs Nagios Core 4.4.14, Nagios Plugins 2.4.6, check_nrpe, Apache2 dashboard (/nagios/), and 1 GB swap memory.", Inches(3.98)),
        ("03", "Why 2 Separate EC2 Servers Instead of 1?",
         "Fault Isolation ('Who monitors the monitor?'): if the App EC2 crashes under load, Nagios stays alive externally to alert you without taxing app CPU.", Inches(5.42)),
    ]
    for idx, (num, head, body, y) in enumerate(rows_s6):
        add_num_box(s6, Inches(0.75), y, num)
        add_text_box(s6, Inches(1.65), y - Inches(0.02), Inches(10.8), Inches(0.40),
                     head, font_name=FONT_SERIF, font_size=18.5, bold=True, color=RGB_TEAL)
        add_text_box(s6, Inches(1.65), y + Inches(0.42), Inches(10.9), Inches(0.55),
                     body, font_name=FONT_SANS, font_size=15.5, color=RGB_BODY)
        if idx < 2:
            add_hline(s6, Inches(0.75), y + Inches(1.14), Inches(11.83))

    # =========================================================================
    # SLIDE 7 — SYSTEM ARCHITECTURE DIAGRAM
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    add_slide_header(
        s7,
        "SYSTEM ARCHITECTURE  •  CONTROL, APPLICATION & MONITORING PLANES",
        "EduTrack cloud architecture across\nControl Node, VPC, and EC2 planes",
        page_num=7, title_size=32, gold_bar_top=Inches(2.12)
    )
    vpc_box = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.65), Inches(2.52), Inches(5.82), Inches(4.08))
    vpc_box.adjustments[0] = 0.04
    vpc_box.fill.solid()
    vpc_box.fill.fore_color.rgb = RGB_WHITE
    vpc_box.line.color.rgb = RGB_INK
    vpc_box.line.width = Pt(1.5)
    add_text_box(s7, Inches(6.88), Inches(2.60), Inches(4.0), Inches(0.30),
                 "AWS VPC (vpc-0de85227  •  ap-south-1)", font_name=FONT_SANS, font_size=13, bold=True, color=RGB_INK)

    sg_box = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.88), Inches(2.96), Inches(5.36), Inches(3.44))
    sg_box.adjustments[0] = 0.04
    sg_box.fill.solid()
    sg_box.fill.fore_color.rgb = RGB_WHITE
    sg_box.line.color.rgb = RGB_GRAY_TEXT
    sg_box.line.width = Pt(1.25)
    sg_box.line.dash_style = MSO_LINE.DASH
    add_text_box(s7, Inches(7.06), Inches(3.04), Inches(4.8), Inches(0.28),
                 "Security Groups (edutrack-app-sg & monitoring-sg)", font_name=FONT_SANS, font_size=12.5, bold=True, color=RGB_INK)

    app_box = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.06), Inches(3.40), Inches(4.92), Inches(1.24))
    app_box.adjustments[0] = 0.08
    app_box.fill.solid()
    app_box.fill.fore_color.rgb = RGB_WHITE
    app_box.line.color.rgb = RGB_GOLD
    app_box.line.width = Pt(1.6)
    add_text_box(s7, Inches(7.06), Inches(3.46), Inches(4.92), Inches(0.28),
                 "App EC2  •  13.126.100.213 (t3.micro)",
                 font_name=FONT_SANS, font_size=13.5, bold=True, color=RGB_INK, align=PP_ALIGN.CENTER)
    add_text_box(s7, Inches(7.06), Inches(3.74), Inches(4.92), Inches(0.24),
                 "Request Path (Port 80 -> 127.0.0.1:8000)",
                 font_name=FONT_SANS, font_size=11.5, italic=True, color=RGB_GRAY_TEXT, align=PP_ALIGN.CENTER)

    add_arch_node(s7, Inches(7.24), Inches(4.06), Inches(1.26), Inches(0.44), "Nginx :80", font_size=13)
    add_straight_arrow(s7, Inches(8.52), Inches(4.28), Inches(8.88), Inches(4.28))
    add_arch_node(s7, Inches(8.90), Inches(4.06), Inches(1.36), Inches(0.44), "Gunicorn", font_size=13)
    add_straight_arrow(s7, Inches(10.28), Inches(4.28), Inches(10.62), Inches(4.28))
    add_arch_node(s7, Inches(10.64), Inches(4.06), Inches(1.18), Inches(0.44), "Django", font_size=13)

    add_text_box(s7, Inches(7.06), Inches(4.74), Inches(4.92), Inches(0.24),
                 "Monitoring Path (ICMP, HTTP, SSH & NRPE :5666)",
                 font_name=FONT_SANS, font_size=11.5, italic=True, color=RGB_GRAY_TEXT, align=PP_ALIGN.CENTER)

    mon_box = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.06), Inches(5.04), Inches(4.62), Inches(1.18))
    mon_box.adjustments[0] = 0.08
    mon_box.fill.solid()
    mon_box.fill.fore_color.rgb = RGB_WHITE
    mon_box.line.color.rgb = RGB_GRAY_TEXT
    mon_box.line.width = Pt(1.25)
    add_text_box(s7, Inches(7.06), Inches(5.10), Inches(4.62), Inches(0.28),
                 "Monitoring EC2  •  65.2.127.102 (t3.micro)",
                 font_name=FONT_SANS, font_size=13.5, bold=True, color=RGB_INK, align=PP_ALIGN.CENTER)

    add_arch_node(s7, Inches(7.30), Inches(5.52), Inches(1.88), Inches(0.46), "Nagios Core", font_size=13)
    add_straight_arrow(s7, Inches(9.20), Inches(5.75), Inches(9.62), Inches(5.75))
    add_arch_node(s7, Inches(9.64), Inches(5.52), Inches(1.48), Inches(0.46), "check_nrpe", font_size=13)

    t = Inches(0.016)
    h_seg = s7.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(11.12), Inches(5.75) - t / 2, Inches(0.70), t)
    h_seg.fill.solid()
    h_seg.fill.fore_color.rgb = RGB_INK
    h_seg.line.fill.background()
    add_straight_arrow(s7, Inches(11.82), Inches(5.75), Inches(11.82), Inches(4.64), color=RGB_INK)

    add_arch_node(s7, Inches(0.75), Inches(2.58), Inches(1.68), Inches(0.62), "Control Node\n(Mac)", font_size=13)
    add_straight_arrow(s7, Inches(2.45), Inches(2.89), Inches(2.82), Inches(2.89))
    add_arch_node(s7, Inches(2.84), Inches(2.58), Inches(1.56), Inches(0.62), "GitHub\nRepo", font_size=13)
    add_straight_arrow(s7, Inches(4.42), Inches(2.89), Inches(4.80), Inches(2.89))
    add_arch_node(s7, Inches(4.82), Inches(2.58), Inches(1.56), Inches(0.62), "Terraform\n& AWS CLI", font_size=13)
    add_straight_arrow(s7, Inches(6.40), Inches(2.89), Inches(6.65), Inches(2.89))

    add_arch_node(s7, Inches(0.75), Inches(3.84), Inches(1.68), Inches(0.62), "Ansible\n(Control Node)", font_size=13)
    add_straight_arrow(s7, Inches(2.45), Inches(4.15), Inches(2.82), Inches(4.15))
    add_arch_node(s7, Inches(2.84), Inches(3.84), Inches(1.70), Inches(0.62), "Agentless SSH\n(Port 22 .pem)", font_size=13)
    add_straight_arrow(s7, Inches(4.56), Inches(4.15), Inches(7.06), Inches(4.15))

    # =========================================================================
    # SLIDE 8 — DEVOPS DATA FLOW DIAGRAM (DFD)
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    add_slide_header(
        s8,
        "DEVOPS DATA FLOW DIAGRAM (DFD)",
        "How code, secrets, HTTP requests,\nand health telemetry flow in EduTrack",
        page_num=8, title_size=31.5, gold_bar_top=Inches(2.12)
    )

    dfd_lanes = [
        ("CODE FLOW", Inches(2.46), RGB_TEAL,
         [("Local LMS\nCode", Inches(2.45)), ("Git Push\n(No Secrets)", Inches(4.65)),
          ("GitHub\nmain Branch", Inches(6.85)), ("Ansible\ngit pull", Inches(9.05)), ("App EC2\n/edutrack-lms", Inches(11.15))]),
        ("INFRA & SECRETS", Inches(3.52), RGB_GOLD,
         [("Terraform\ntfvars (Local)", Inches(2.45)), ("AWS EC2\nAPI Calls", Inches(4.65)),
          ("2 EC2 VMs\n+ App/Mon SG", Inches(6.85)), ("Ansible\nenv.j2", Inches(9.05)), ("Server .env\nDEBUG=False", Inches(11.15))]),
        ("USER TRAFFIC", Inches(4.58), RGB_INK,
         [("Student\nBrowser", Inches(2.45)), ("HTTP :80\nedutrack-app-sg", Inches(4.65)),
          ("Nginx Reverse\nProxy + Static", Inches(6.85)), ("Gunicorn\n127.0.0.1:8000", Inches(9.05)), ("Django LMS\n& db.sqlite3", Inches(11.15))]),
        ("TELEMETRY FLOW", Inches(5.64), RGB_OCHRE,
         [("Nagios Core\n65.2.127.102", Inches(2.45)), ("ICMP / HTTP\n& NRPE :5666", Inches(4.65)),
          ("App EC2\nNRPE Agent", Inches(6.85)), ("thresholds\nservices.cfg", Inches(9.05)), ("17 OK / Alert\nDashboard", Inches(11.15))]),
    ]

    for lane_lbl, y, border_col, nodes in dfd_lanes:
        # Lane tag on far left
        add_text_box(s8, Inches(0.75), y + Inches(0.24), Inches(1.55), Inches(0.45),
                     lane_lbl, font_name=FONT_SANS, font_size=11.5, bold=True, color=border_col)
        for idx, (n_lbl, nx) in enumerate(nodes):
            add_arch_node(s8, nx, y, Inches(1.50), Inches(0.74), n_lbl,
                          font_size=11.5, border_color=border_col, bold=(idx == 0))
            if idx < len(nodes) - 1:
                next_x = nodes[idx + 1][1]
                add_straight_arrow(s8, nx + Inches(1.52), y + Inches(0.37), next_x - Inches(0.02), y + Inches(0.37), color=border_col)

    add_text_box(s8, Inches(0.75), Inches(6.62), Inches(11.8), Inches(0.30),
                 "Strict Separation: Secrets never enter Code Flow; Student Traffic only enters via Port 80; Telemetry stays isolated on 65.2.127.102.",
                 font_name=FONT_SANS, font_size=12.5, italic=True, color=RGB_BODY)

    # =========================================================================
    # SLIDE 9 — TOOL OWNERSHIP (WHAT EACH TOOL DOES)
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    add_slide_header(
        s9,
        "TOOL OWNERSHIP",
        "Each tool owns one dedicated layer\nof the automated delivery system",
        page_num=9, title_size=32, gold_bar_top=Inches(2.12)
    )
    cols_s9 = [
        ("icon_git.png", "Git & GitHub",
         "Stores EduTrack LMS &\ndevops/ configs cleanly in\nstudent-omprakash/\nedutrack-lms with secrets\nexcluded."),
        ("icon_bridge.png", "Terraform + CLI",
         "Runs on Control Node;\nprovisions edutrack-key,\nSecurity Groups & both\nUbuntu t3.micro VMs."),
        ("icon_gear_wrench.png", "Ansible",
         "Runs on Control Node;\ninstalls Python, pulls repo,\nmigrates DB & configures\nGunicorn & Nginx."),
        ("icon_cloud.png", "AWS Runtime",
         "Nginx serves 131 static\nfiles fast on :80 and proxies\ndynamic requests to 3\nGunicorn workers."),
    ]
    for i, (icon_f, head, desc) in enumerate(cols_s9):
        x = Inches(0.75) + i * col_w
        if i < 3:
            frame = s9.shapes.add_shape(MSO_SHAPE.RECTANGLE, x + Inches(0.20), Inches(2.50), Inches(0.72), Inches(0.72))
            frame.fill.solid()
            frame.fill.fore_color.rgb = RGB_WHITE
            frame.line.color.rgb = RGB_GOLD
            frame.line.width = Pt(1.25)
            s9.shapes.add_picture(os.path.join(ASSET_DIR, icon_f), x + Inches(0.26), Inches(2.56),
                                  width=Inches(0.60), height=Inches(0.60))
        else:
            s9.shapes.add_picture(os.path.join(ASSET_DIR, icon_f), x + Inches(0.20), Inches(2.54),
                                  width=Inches(0.66), height=Inches(0.66))

        add_text_box(s9, x + Inches(0.20), Inches(3.46), Inches(2.50), Inches(0.45),
                     head, font_name=FONT_SERIF, font_size=18, bold=True, color=RGB_TEAL)
        add_text_box(s9, x + Inches(0.20), Inches(4.00), Inches(2.55), Inches(2.35),
                     desc, font_name=FONT_SANS, font_size=15, color=RGB_BODY, line_spacing=1.26)
        if i > 0:
            add_vline(s9, x, Inches(2.48), Inches(4.25))

    # =========================================================================
    # SLIDE 10 — EXACT TERRAFORM FILES (DEVOPS/TERRAFORM/)
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    add_slide_header(
        s10,
        "INFRASTRUCTURE AS CODE  •  DEVOPS/TERRAFORM/",
        "Exact Terraform files used to create\nboth EC2 instances and security rules",
        page_num=10, title_size=31.5, gold_bar_top=Inches(2.12)
    )
    cols_s10 = [
        ("01", "main.tf",
         "Defines AWS provider\n(ap-south-1), dynamic\nUbuntu 22.04 AMI lookup\n(data \"aws_ami\"), and\napp_server + monitor VMs."),
        ("02", "security_groups.tf",
         "Creates edutrack-app-sg\n(22, 80, 443, 5666, ICMP)\nand monitoring-sg\n(ports 22, 80)."),
        ("03", "variables & outputs",
         "variables.tf parameterizes\nt3.micro & edutrack-key;\noutputs.tf prints public IPs\nand SSH commands."),
        ("04", "Terraform Lifecycle",
         "init -> plan -> apply\ncreates cloud stack in <2m;\nterraform destroy tears\ndown billing cleanly."),
    ]
    for i, (num, head, desc) in enumerate(cols_s10):
        x = Inches(0.75) + i * col_w
        add_num_box(s10, x + Inches(0.20), Inches(2.56), num, width=Inches(0.56), height=Inches(0.42), font_size=15)
        add_hline(s10, x + Inches(0.20), Inches(3.16), Inches(2.50), color=RGB_GOLD, thickness=Inches(0.015))
        add_text_box(s10, x + Inches(0.20), Inches(3.36), Inches(2.55), Inches(0.45),
                     head, font_name=FONT_SERIF, font_size=17.5, bold=True, color=RGB_TEAL)
        add_text_box(s10, x + Inches(0.20), Inches(3.88), Inches(2.55), Inches(2.35),
                     desc, font_name=FONT_SANS, font_size=15, color=RGB_BODY, line_spacing=1.26)
        if i > 0:
            add_vline(s10, x, Inches(2.56), Inches(3.75))

    add_text_box(s10, Inches(0.75), Inches(6.52), Inches(11.5), Inches(0.35),
                 "AWS keys reside strictly in gitignored terraform.tfvars; resources deploy inside VPC vpc-0de85227f93784240.",
                 font_name=FONT_SANS, font_size=13, italic=True, color=RGB_BODY)

    # =========================================================================
    # SLIDE 11 — ANSIBLE INVENTORY VS PLAYBOOKS (WHY BOTH ARE NEEDED)
    # =========================================================================
    s11 = prs.slides.add_slide(blank)
    add_slide_header(
        s11,
        "ANSIBLE DESIGN  •  INVENTORY.INI VS PLAYBOOKS",
        "Why EduTrack uses both an Inventory\nfile and modular Ansible Playbooks",
        page_num=11, title_size=32, gold_bar_top=Inches(2.12)
    )
    rows_s11 = [
        ("01", "inventory.ini  ('WHO & WHERE' — Target Server Address Book)",
         "Maps [app_servers] (13.126.100.213) & [monitoring_servers] (65.2.127.102) with ansible_user=ubuntu & edutrack-key.pem. Excluded via .gitignore.", Inches(2.54)),
        ("02", "deploy.yml, setup_nrpe.yml & setup_nagios.yml  ('WHAT TO DO' — Automation Blueprint)",
         "deploy.yml targets hosts: app_servers (django, gunicorn, nginx roles); setup_nagios.yml targets hosts: monitoring_servers independently.", Inches(3.98)),
        ("03", "Why Separate Them? Reusability + Dynamic AWS IP Updates",
         "When AWS EC2 restarts with new IPs, we only update inventory.ini—zero edits to playbooks. Command: ansible-playbook -i inventory.ini playbooks/deploy.yml.", Inches(5.42)),
    ]
    for idx, (num, head, body, y) in enumerate(rows_s11):
        add_num_box(s11, Inches(0.75), y, num)
        add_text_box(s11, Inches(1.65), y - Inches(0.02), Inches(10.8), Inches(0.40),
                     head, font_name=FONT_SERIF, font_size=18.5, bold=True, color=RGB_TEAL)
        add_text_box(s11, Inches(1.65), y + Inches(0.42), Inches(10.9), Inches(0.55),
                     body, font_name=FONT_SANS, font_size=15.5, color=RGB_BODY)
        if idx < 2:
            add_hline(s11, Inches(0.75), y + Inches(1.14), Inches(11.83))

    # =========================================================================
    # SLIDE 12 — ANSIBLE ROLES, IDEMPOTENCY & CONTINUOUS ENFORCEMENT
    # =========================================================================
    s12 = prs.slides.add_slide(blank)
    add_slide_header(
        s12,
        "CONFIGURATION MANAGEMENT  •  DEVOPS/ANSIBLE/",
        "Ansible turns a fresh EC2 instance\ninto an enforced production server",
        page_num=12, title_size=32, gold_bar_top=Inches(2.12)
    )
    grid_s12 = [
        ("01", "SSH & Packages", "Connects as ubuntu;\ninstalls python3, pip,\nvenv, git & nginx."),
        ("02", "Git & Venv", "Clones GitHub main;\ninstalls requirements.txt\nin isolated venv."),
        ("03", "Env & Migrate", "Generates .env safely,\nupdates ALLOWED_HOSTS\n& runs migrate."),
        ("04", "Static Files", "Runs collectstatic (131\nfiles) & sets 0755 perms\nfor Nginx."),
        ("05", "Gunicorn Unit", "Systemd service runs 3\nworkers on 127.0.0.1:8000\nwith 3s auto-restart."),
        ("06", "Nginx Proxy", "Serves /static/ & /media/,\nreverse-proxies traffic\nto Gunicorn."),
        ("07", "Idempotency", "Running 1x or 100x keeps\nexact state & never\nwipes DB or sessions."),
        ("08", "Continuous\nEnforcement", "Scheduled cron / ansible-\npull / Nagios handlers\nstop config drift."),
    ]
    add_hline(s12, Inches(0.75), Inches(4.65), Inches(11.83), color=RGB_GRAY_LINE, thickness=Inches(0.015))
    for i in range(1, 4):
        add_vline(s12, Inches(0.75) + i * col_w, Inches(2.55), Inches(4.12), color=RGB_GRAY_LINE, thickness=Inches(0.014))

    for idx, (num, head, desc) in enumerate(grid_s12):
        row = idx // 4
        col = idx % 4
        x = Inches(0.75) + col * col_w
        y = Inches(2.60) if row == 0 else Inches(4.88)
        add_num_box(s12, x + Inches(0.16), y, num, width=Inches(0.54), height=Inches(0.40), font_size=14.5)
        add_text_box(s12, x + Inches(0.84), y - Inches(0.02), Inches(1.98), Inches(0.62),
                     head, font_name=FONT_SERIF, font_size=16.5, bold=True, color=RGB_TEAL, line_spacing=1.08)
        desc_y = y + (Inches(0.58) if "\n" in head else Inches(0.40))
        add_text_box(s12, x + Inches(0.84), desc_y, Inches(2.00), Inches(1.30),
                     desc, font_name=FONT_SANS, font_size=14.5, color=RGB_BODY, line_spacing=1.22)

    # =========================================================================
    # SLIDE 13 — NAGIOS OBSERVABILITY & COMMANDS.CFG
    # =========================================================================
    s13 = prs.slides.add_slide(blank)
    add_slide_header(
        s13,
        "OBSERVABILITY  •  HOSTS.CFG, SERVICES.CFG & COMMANDS.CFG",
        "Nagios Core: observe, alert, recover",
        page_num=13, title_size=33, gold_bar_top=Inches(1.62)
    )
    s13.shapes.add_picture(os.path.join(ASSET_DIR, "cycle_ring.png"),
                           Inches(2.52), Inches(2.96), width=Inches(2.40), height=Inches(2.40))

    add_text_box(s13, Inches(0.75), Inches(2.22), Inches(1.68), Inches(0.36),
                 "Observe", font_name=FONT_SERIF, font_size=16.5, bold=True, color=RGB_INK, align=PP_ALIGN.RIGHT)
    add_text_box(s13, Inches(0.75), Inches(2.62), Inches(1.68), Inches(1.40),
                 "hosts.cfg points to\n13.126.100.213 via\nNRPE (:5666).",
                 font_name=FONT_SANS, font_size=14, color=RGB_BODY, align=PP_ALIGN.RIGHT, line_spacing=1.24)

    add_text_box(s13, Inches(5.00), Inches(2.22), Inches(1.68), Inches(0.36),
                 "Compare", font_name=FONT_SERIF, font_size=16.5, bold=True, color=RGB_INK, align=PP_ALIGN.LEFT)
    add_text_box(s13, Inches(5.00), Inches(2.62), Inches(1.68), Inches(1.30),
                 "commands.cfg maps\n$HOSTADDRESS$ &\nservices.cfg limits.",
                 font_name=FONT_SANS, font_size=14, color=RGB_BODY, align=PP_ALIGN.LEFT, line_spacing=1.24)

    add_text_box(s13, Inches(0.75), Inches(4.56), Inches(1.68), Inches(0.36),
                 "Recover", font_name=FONT_SERIF, font_size=16.5, bold=True, color=RGB_INK, align=PP_ALIGN.RIGHT)
    add_text_box(s13, Inches(0.75), Inches(4.96), Inches(1.68), Inches(1.30),
                 "Restart Gunicorn;\nNagios returns to\nGREEN (OK).",
                 font_name=FONT_SANS, font_size=14, color=RGB_BODY, align=PP_ALIGN.RIGHT, line_spacing=1.24)

    add_text_box(s13, Inches(5.00), Inches(4.56), Inches(1.68), Inches(0.36),
                 "Alert", font_name=FONT_SERIF, font_size=16.5, bold=True, color=RGB_INK, align=PP_ALIGN.LEFT)
    add_text_box(s13, Inches(5.00), Inches(4.96), Inches(1.68), Inches(1.40),
                 "Threshold breach\ntriggers RED\nCRITICAL state.",
                 font_name=FONT_SANS, font_size=14, color=RGB_BODY, align=PP_ALIGN.LEFT, line_spacing=1.24)

    add_text_box(s13, Inches(6.90), Inches(2.22), Inches(5.7), Inches(0.45),
                 "17/17 checks verified OK (0 Problems)", font_name=FONT_SERIF, font_size=20.5, bold=True, color=RGB_TEAL)

    add_text_box(s13, Inches(6.90), Inches(2.84), Inches(2.75), Inches(0.68),
                 "App EC2 Infra\nchecks (NRPE)", font_name=FONT_SERIF, font_size=16, bold=True, color=RGB_TEAL, line_spacing=1.15)
    add_text_box(s13, Inches(6.90), Inches(3.60), Inches(2.75), Inches(2.5),
                 "• CPU load: 0.00–0.18\n  (Warn 80% / Crit 90%)\n• RAM: 32–34% (85/95%)\n• Disk: 86% free (80/90%)\n• ICMP Ping (0% loss)\n• SSH (:22 OpenSSH)",
                 font_name=FONT_SANS, font_size=14.2, color=RGB_BODY, line_spacing=1.28)

    add_text_box(s13, Inches(9.85), Inches(2.84), Inches(2.75), Inches(0.68),
                 "Service & Local\nchecks (OK)", font_name=FONT_SERIF, font_size=16, bold=True, color=RGB_TEAL, line_spacing=1.15)
    add_text_box(s13, Inches(9.85), Inches(3.60), Inches(2.75), Inches(2.5),
                 "• HTTP Nginx (200 OK)\n• Django LMS / (200 OK)\n• Nginx: 3 active procs\n• Gunicorn: 4 WSGI procs\n• Monitor Swap: 1023 MB\n  (100% free — OK)",
                 font_name=FONT_SANS, font_size=14.2, color=RGB_BODY, line_spacing=1.28)

    # =========================================================================
    # SLIDE 14 — PRACTICAL PROOFS 1 & 2 (LIVE AUTOMATION + PORT ISOLATION)
    # =========================================================================
    s14 = prs.slides.add_slide(blank)
    add_slide_header(
        s14,
        "PRACTICAL VERIFICATION  •  PROOFS 1 & 2",
        "Proving automated deployment and\nNginx-to-Gunicorn port isolation live",
        page_num=14, title_size=32, gold_bar_top=Inches(2.12)
    )

    # Left Card: Proof 1
    add_num_box(s14, Inches(0.75), Inches(2.56), "01", width=Inches(0.62), height=Inches(0.46), font_size=17)
    add_text_box(s14, Inches(1.52), Inches(2.54), Inches(4.6), Inches(0.75),
                 "Proof 1: Repeatable Zero-SSH\nDeployment (Ansible)",
                 font_name=FONT_SERIF, font_size=18, bold=True, color=RGB_TEAL, line_spacing=1.12)
    add_text_box(
        s14, Inches(0.75), Inches(3.48), Inches(5.4), Inches(3.2),
        "• Run from Control Node (Mac):\n"
        "  ansible-playbook -i inventory.ini playbooks/deploy.yml\n\n"
        "• Proves: GitHub pull, venv, .env ALLOWED_HOSTS,\n"
        "  migrations, collectstatic & Gunicorn/Nginx restart\n"
        "  complete automatically with failed=0.\n\n"
        "• Re-running preserves existing SQLite data cleanly.",
        font_name=FONT_SANS, font_size=15, color=RGB_BODY, line_spacing=1.28
    )

    add_vline(s14, Inches(6.48), Inches(2.54), Inches(4.10))

    # Right Card: Proof 2
    add_num_box(s14, Inches(6.82), Inches(2.56), "02", width=Inches(0.62), height=Inches(0.46), font_size=17)
    add_text_box(s14, Inches(7.58), Inches(2.54), Inches(4.95), Inches(0.75),
                 "Proof 2: Port 8000 Isolation\n(Nginx Reverse Proxy)",
                 font_name=FONT_SERIF, font_size=18, bold=True, color=RGB_TEAL, line_spacing=1.12)
    add_text_box(
        s14, Inches(6.82), Inches(3.48), Inches(5.7), Inches(3.2),
        "• Browser Test: http://13.126.100.213/ -> 200 OK,\n"
        "  while http://13.126.100.213:8000/ times out.\n\n"
        "• Server Socket Proof (ss -tulpn):\n"
        "  - Nginx listens publicly on 0.0.0.0:80\n"
        "  - Gunicorn binds ONLY to 127.0.0.1:8000\n\n"
        "• AWS edutrack-app-sg also blocks external Port 8000.",
        font_name=FONT_SANS, font_size=15, color=RGB_BODY, line_spacing=1.28
    )

    # =========================================================================
    # SLIDE 15 — PRACTICAL PROOFS 3 & 4 (LIVE LMS + CHAOS FAILURE & RECOVERY)
    # =========================================================================
    s15 = prs.slides.add_slide(blank)
    add_slide_header(
        s15,
        "PRACTICAL VERIFICATION  •  PROOFS 3 & 4",
        "Proving real-time campus workflows\nand live Nagios outage recovery",
        page_num=15, title_size=32, gold_bar_top=Inches(2.12)
    )

    add_num_box(s15, Inches(0.75), Inches(2.56), "03", width=Inches(0.62), height=Inches(0.46), font_size=17)
    add_text_box(s15, Inches(1.52), Inches(2.54), Inches(4.6), Inches(0.75),
                 "Proof 3: Real-Time LMS\nLive on AWS Cloud",
                 font_name=FONT_SERIF, font_size=18, bold=True, color=RGB_TEAL, line_spacing=1.12)
    add_text_box(
        s15, Inches(0.75), Inches(3.48), Inches(5.4), Inches(3.2),
        "• Open http://13.126.100.213/ and sign in:\n"
        "  student_alex / student123 (or teacher_sarah).\n\n"
        "• Interactive Transactions: Submit timed Quizzes,\n"
        "  pay pending Fee Invoices via Quick-Pay AJAX,\n"
        "  check Hostel room status & Attendance %.\n\n"
        "• Dashboard Chart.js graphs update in real time.",
        font_name=FONT_SANS, font_size=15, color=RGB_BODY, line_spacing=1.28
    )

    add_vline(s15, Inches(6.48), Inches(2.54), Inches(4.10))

    add_num_box(s15, Inches(6.82), Inches(2.56), "04", width=Inches(0.62), height=Inches(0.46), font_size=17)
    add_text_box(s15, Inches(7.58), Inches(2.54), Inches(4.95), Inches(0.75),
                 "Proof 4: Chaos Crash &\nInstant Nagios Recovery",
                 font_name=FONT_SERIF, font_size=18, bold=True, color=RGB_TEAL, line_spacing=1.12)
    add_text_box(
        s15, Inches(6.82), Inches(3.48), Inches(5.7), Inches(3.2),
        "1. Baseline: All 17 Nagios services green OK.\n"
        "2. Inject Crash: sudo systemctl stop gunicorn\n"
        "   -> Site returns 502 Bad Gateway.\n"
        "3. Nagios Alert: Re-schedule check -> Gunicorn &\n"
        "   Django services turn RED (CRITICAL).\n"
        "4. Recover: sudo systemctl start gunicorn\n"
        "   -> Nagios & LMS auto-return to GREEN (OK).",
        font_name=FONT_SANS, font_size=15, color=RGB_BODY, line_spacing=1.28
    )

    # =========================================================================
    # SLIDE 16 — SECURITY + LIVE METRICS SUMMARY
    # =========================================================================
    s16 = prs.slides.add_slide(blank)
    add_slide_header(
        s16,
        "SECURITY + LIVE METRICS",
        "Security, least-privilege access,\nand verified deployment summary",
        page_num=16, title_size=32, gold_bar_top=Inches(2.12)
    )
    cols_s16 = [
        ("icon_globe_leaf.png", "Zero Secrets Exposed",
         "SECRET_KEY, DEBUG=False,\nand ALLOWED_HOSTS live\nin server .env; terraform.tfvars\n& *.pem stay gitignored.",
         "1 Mac", "CENTRAL CONTROL NODE"),
        ("icon_key.png", "Least-Privilege AWS",
         "edutrack-app-sg opens only\n22, 80, 443, 5666 & ICMP;\nGunicorn hides on 127.0.0.1\nbehind Nginx.",
         "2 EC2", "MANAGED NODES (APP + NAGIOS)"),
        ("icon_deploy.png", "Cost & Clean Isolation",
         "All automation resides inside\ndevops/ without altering LMS\ncode; destroy_all.sh stops\nAWS charges anytime.",
         "17 OK", "LIVE NAGIOS SERVICES (0 PROBS)"),
    ]
    col3_w = Inches(3.94)
    for i, (icon_f, head, desc, stat_val, stat_lbl) in enumerate(cols_s16):
        x = Inches(0.75) + i * col3_w
        s16.shapes.add_picture(os.path.join(ASSET_DIR, icon_f), x + Inches(0.24), Inches(2.48),
                               width=Inches(0.62), height=Inches(0.62))
        add_text_box(s16, x + Inches(0.24), Inches(3.26), Inches(3.45), Inches(0.45),
                     head, font_name=FONT_SERIF, font_size=17.5, bold=True, color=RGB_TEAL)
        add_text_box(s16, x + Inches(0.24), Inches(3.80), Inches(3.45), Inches(1.85),
                     desc, font_name=FONT_SANS, font_size=15, color=RGB_BODY, line_spacing=1.26)

        if i > 0:
            add_vline(s16, x, Inches(2.50), Inches(3.15))

        add_text_box(s16, x, Inches(5.86), col3_w, Inches(0.65),
                     stat_val, font_name=FONT_SERIF, font_size=36, bold=True, color=RGB_INK, align=PP_ALIGN.CENTER)
        add_text_box(s16, x, Inches(6.58), col3_w, Inches(0.32),
                     stat_lbl, font_name=FONT_SANS, font_size=10.5, color=RGB_OCHRE, align=PP_ALIGN.CENTER)

    # =========================================================================
    # SLIDE 17 — FUTURE SCOPE & CONCLUSION / THANK YOU
    # =========================================================================
    s17 = prs.slides.add_slide(blank)
    add_slide_header(
        s17,
        "FUTURE SCOPE & CONCLUSION",
        "Built for institutional growth:\nfuture roadmap and live Q&A",
        page_num=None, title_size=32, gold_bar_top=Inches(2.12)
    )
    cols_s17 = [
        ("01", "CI/CD & HTTPS",
         "GitHub Actions triggers\ntests & Ansible on push;\nRoute 53 + Let's Encrypt\nenable SSL on Port 443."),
        ("02", "RDS, S3 & Auto-Scale",
         "Migrate SQLite to AWS RDS\nPostgreSQL (libpq-dev ready),\nmedia to S3 & scale EC2\nbehind an AWS ALB."),
        ("03", "Self-Healing & LMS",
         "Nagios Slack/Email alerts\n+ Ansible auto-remediation;\npayment gateway & REST\nAPIs for mobile apps."),
    ]
    for i, (num, head, desc) in enumerate(cols_s17):
        x = Inches(0.75) + i * col3_w
        add_num_box(s17, x + Inches(0.22), Inches(2.50), num, width=Inches(0.56), height=Inches(0.42), font_size=15)
        add_hline(s17, x + Inches(0.22), Inches(3.08), Inches(3.40), color=RGB_GOLD, thickness=Inches(0.015))
        add_text_box(s17, x + Inches(0.22), Inches(3.26), Inches(3.45), Inches(0.45),
                     head, font_name=FONT_SERIF, font_size=18, bold=True, color=RGB_TEAL)
        add_text_box(s17, x + Inches(0.22), Inches(3.78), Inches(3.45), Inches(1.85),
                     desc, font_name=FONT_SANS, font_size=15, color=RGB_BODY, line_spacing=1.26)
        if i > 0:
            add_vline(s17, x, Inches(2.50), Inches(3.10))

    # Clean bottom conclusion & Thank You bar
    add_hline(s17, Inches(0.75), Inches(5.82), Inches(11.83), color=RGB_GOLD, thickness=Inches(0.02))
    add_text_box(
        s17, Inches(0.75), Inches(5.98), Inches(7.5), Inches(0.95),
        "Thank You!  Questions & Live Demo Ready\n"
        "Om Prakash Kewatiya (12316999)  •  B.Tech CSE (K2O2314)  •  Guide: Dr. Harpreet Kaur",
        font_name=FONT_SERIF, font_size=16, bold=True, color=RGB_INK, line_spacing=1.32
    )
    add_text_box(
        s17, Inches(8.4), Inches(6.02), Inches(4.18), Inches(0.90),
        "LMS: http://13.126.100.213/\nNagios: http://65.2.127.102/nagios/",
        font_name=FONT_SANS, font_size=14.5, bold=True, color=RGB_TEAL, align=PP_ALIGN.RIGHT, line_spacing=1.35
    )

    prs.save(output_path)
    print(f"Presentation saved successfully: {output_path} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    output_file = "/Users/omprakashkewatiya/Desktop/LMS(Django)/EduTrack_LMS_DevOps_Presentation.pptx"
    create_presentation(output_file)
