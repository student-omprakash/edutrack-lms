#!/usr/bin/env python3
"""
Generate EduTrack_LMS_DevOps_Presentation.pptx matching the exact editorial
style, typography (Rockwell + Avenir Next), color palette, layout templates,
icons, and diagrams from the user's reference PDF, populated with strong
project-specific DevOps & AWS content (EC2 machines, Control vs Managed nodes,
exact Terraform/Ansible/Nagios files, Continuous Enforcement, and Live Proof).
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

# Exact Color Palette from Reference Slides
RGB_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
RGB_INK = RGBColor(0x22, 0x28, 0x31)
RGB_BODY = RGBColor(0x2D, 0x33, 0x3B)
RGB_TEAL = RGBColor(0x1F, 0x6E, 0x7D)
RGB_GOLD = RGBColor(0xB5, 0x89, 0x3D)
RGB_OCHRE = RGBColor(0x9A, 0x5B, 0x25)
RGB_GRAY_LINE = RGBColor(0xD9, 0xD9, 0xD9)
RGB_GRAY_TEXT = RGBColor(0x5A, 0x62, 0x70)
RGB_PAGE_NUM = RGBColor(0x9C, 0xA3, 0xAF)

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

    # 10. Circular 4-Chevron Ring Diagram (Slide 9)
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


def add_slide_header(slide, eyebrow, title, page_num=None, title_color=RGB_INK, title_size=33, gold_bar_top=Inches(2.15)):
    set_white_bg(slide)
    add_text_box(slide, Inches(0.75), Inches(0.58), Inches(11.0), Inches(0.32),
                 eyebrow.upper(), font_name=FONT_SANS, font_size=11.5, color=RGB_OCHRE)
    add_text_box(slide, Inches(0.75), Inches(0.92), Inches(11.83), Inches(1.25),
                 title, font_name=FONT_SERIF, font_size=title_size, bold=True, color=title_color, line_spacing=1.10)
    add_gold_bar(slide, Inches(0.75), gold_bar_top)
    if page_num is not None:
        add_text_box(slide, Inches(0.75), Inches(7.02), Inches(1.0), Inches(0.3),
                     page_num, font_name=FONT_SANS, font_size=12, color=RGB_PAGE_NUM)


def add_arch_node(slide, left, top, width, height, label, font_size=13.5, border_color=RGB_INK, bold=False, radius=0.14):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.adjustments[0] = radius
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGB_WHITE
    shape.line.color.rgb = border_color
    shape.line.width = Pt(1.25)
    tf = shape.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = label
    r.font.name = FONT_SANS
    r.font.size = Pt(font_size)
    r.font.bold = bold
    r.font.color.rgb = RGB_INK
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
    blank_layout = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1 — COVER SLIDE (Same Clean Editorial Style + Student & Stack Info)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_white_bg(s1)
    add_text_box(s1, Inches(0.75), Inches(1.05), Inches(8.0), Inches(0.32),
                 "B.TECH CSE PROJECT  •  SECTION K2O2314",
                 font_name=FONT_SANS, font_size=12, color=RGB_OCHRE)
    add_text_box(s1, Inches(0.75), Inches(1.42), Inches(8.5), Inches(1.0),
                 "EduTrack", font_name=FONT_SERIF, font_size=56, bold=True, color=RGB_INK, line_spacing=1.0)
    add_text_box(
        s1, Inches(0.75), Inches(2.44), Inches(7.5), Inches(1.85),
        "Cloud-Automated Smart Learning\nManagement System on AWS EC2\nwith Terraform, Ansible & Nagios",
        font_name=FONT_SERIF, font_size=24, bold=True, color=RGB_INK, line_spacing=1.18
    )
    add_gold_bar(s1, Inches(0.75), Inches(4.48), width=Inches(0.68), height=Inches(0.04))
    add_text_box(
        s1, Inches(0.75), Inches(4.78), Inches(7.8), Inches(1.85),
        "Presented by Om Prakash Kewatiya (Reg: 12316999)\n"
        "Faculty Guide: Dr. Harpreet Kaur\n"
        "AWS Region: ap-south-1 (Mumbai)  •  1 Control Node → 2 EC2 Managed Nodes",
        font_name=FONT_SANS, font_size=16, color=RGB_BODY, line_spacing=1.42
    )

    # =========================================================================
    # SLIDE 2 — THE PROBLEM & STRONG DEVOPS MOTIVATION
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_slide_header(
        s2,
        "THE PROBLEM & DEVOPS SOLUTION",
        "Why replace manual server setup\nwith cloud and DevOps automation?",
        page_num="02", title_size=33, gold_bar_top=Inches(2.15)
    )

    rows_s2 = [
        ("01", "Configuration Drift & Manual Server Work",
         "Hand-installed packages via ad-hoc SSH break consistency across servers. Ansible idempotency & continuous enforcement guarantee identical state.", Inches(2.58)),
        ("02", "Unmonitored Peak-Period Outages",
         "Sudden traffic spikes during quizzes or fee deadlines crash WSGI workers silently. A dedicated Nagios EC2 server monitors 9 live metrics 24/7.", Inches(4.02)),
        ("03", "Slow Rebuild & Exposed Credentials",
         "Manual recovery wastes hours and risks leaking keys. Terraform rebuilds 2 EC2 machines in <2 minutes while .env isolates secrets from GitHub.", Inches(5.46)),
    ]
    for idx, (num, heading, body, y) in enumerate(rows_s2):
        add_num_box(s2, Inches(0.75), y, num)
        add_text_box(s2, Inches(1.65), y - Inches(0.02), Inches(10.8), Inches(0.40),
                     heading, font_name=FONT_SERIF, font_size=19, bold=True, color=RGB_TEAL)
        add_text_box(s2, Inches(1.65), y + Inches(0.42), Inches(10.9), Inches(0.55),
                     body, font_name=FONT_SANS, font_size=15.5, color=RGB_BODY)
        if idx < 2:
            add_hline(s2, Inches(0.75), y + Inches(1.14), Inches(11.83))

    # =========================================================================
    # SLIDE 3 — CONTROL NODE vs MANAGED NODES & EC2 MACHINES CREATED
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_slide_header(
        s3,
        "CONTROL NODE VS MANAGED NODES  •  WHERE TOOLS LIVE",
        "One central Control Node orchestrates\ntwo agentless AWS EC2 Managed Nodes",
        page_num="03", title_color=RGB_TEAL, title_size=28.5, gold_bar_top=Inches(2.00)
    )

    cols_s3 = [
        ("icon_deploy.png", "Control Node\n(Local Mac)",
         "Central master machine.\nTerraform, Ansible & AWS CLI\nare installed here along with\nedutrack-key.pem."),
        ("icon_cloud.png", "Managed Node 1:\nApp Server EC2",
         "edutrack-lms-app-server\n(13.203.86.239 | t3.micro)\nRuns Nginx (:80), Gunicorn,\nDjango LMS & NRPE (:5666)."),
        ("icon_hand_heart.png", "Managed Node 2:\nMonitoring EC2",
         "edutrack-lms-monitoring\n(13.233.158.69 | t3.micro)\nRuns Nagios Core 4.4 & Apache\ndashboard at /nagios/."),
        ("icon_layers.png", "Why 2 Servers &\nAgentless SSH",
         "Neither Terraform nor Ansible\nis installed on EC2. Separate\nmonitoring stays alive even if\nthe App Server crashes."),
    ]
    col_w = Inches(2.96)
    for i, (icon_f, head, desc) in enumerate(cols_s3):
        x = Inches(0.75) + i * col_w
        s3.shapes.add_picture(os.path.join(ASSET_DIR, icon_f), x + Inches(0.20), Inches(2.35),
                              width=Inches(0.62), height=Inches(0.62))
        add_text_box(s3, x + Inches(0.20), Inches(3.12), Inches(2.55), Inches(0.78),
                     head, font_name=FONT_SERIF, font_size=17, bold=True, color=RGB_TEAL, line_spacing=1.15)
        add_text_box(s3, x + Inches(0.20), Inches(3.96), Inches(2.55), Inches(2.35),
                     desc, font_name=FONT_SANS, font_size=15, color=RGB_BODY, line_spacing=1.26)
        if i > 0:
            add_vline(s3, x, Inches(2.15), Inches(4.55))

    # =========================================================================
    # SLIDE 4 — SYSTEM ARCHITECTURE DIAGRAM (WITH EXACT NODE & EC2 DETAILS)
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_slide_header(
        s4,
        "SYSTEM ARCHITECTURE  •  AWS AP-SOUTH-1 (MUMBAI)",
        "Where Control Node, EC2 machines,\nand security groups connect",
        page_num="04", title_size=33, gold_bar_top=Inches(2.15)
    )

    # Outer AWS VPC container
    vpc_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.65), Inches(2.54), Inches(5.82), Inches(4.06))
    vpc_box.adjustments[0] = 0.04
    vpc_box.fill.solid()
    vpc_box.fill.fore_color.rgb = RGB_WHITE
    vpc_box.line.color.rgb = RGB_INK
    vpc_box.line.width = Pt(1.5)
    add_text_box(s4, Inches(6.88), Inches(2.62), Inches(3.8), Inches(0.30),
                 "AWS VPC (ap-south-1)", font_name=FONT_SANS, font_size=13.5, bold=True, color=RGB_INK)

    # Security Groups dashed inner container
    sg_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.88), Inches(2.98), Inches(5.36), Inches(3.42))
    sg_box.adjustments[0] = 0.04
    sg_box.fill.solid()
    sg_box.fill.fore_color.rgb = RGB_WHITE
    sg_box.line.color.rgb = RGB_GRAY_TEXT
    sg_box.line.width = Pt(1.25)
    sg_box.line.dash_style = MSO_LINE.DASH
    add_text_box(s4, Inches(7.06), Inches(3.06), Inches(4.5), Inches(0.28),
                 "Security Groups (app-sg & monitoring-sg)", font_name=FONT_SANS, font_size=13, bold=True, color=RGB_INK)

    # Application EC2 inner gold box
    app_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.06), Inches(3.42), Inches(4.92), Inches(1.24))
    app_box.adjustments[0] = 0.08
    app_box.fill.solid()
    app_box.fill.fore_color.rgb = RGB_WHITE
    app_box.line.color.rgb = RGB_GOLD
    app_box.line.width = Pt(1.6)
    add_text_box(s4, Inches(7.06), Inches(3.48), Inches(4.92), Inches(0.28),
                 "App EC2  •  13.203.86.239 (t3.micro)",
                 font_name=FONT_SANS, font_size=13.5, bold=True, color=RGB_INK, align=PP_ALIGN.CENTER)
    add_text_box(s4, Inches(7.06), Inches(3.76), Inches(4.92), Inches(0.24),
                 "Request Path (Ports 80 / 8000)",
                 font_name=FONT_SANS, font_size=11.5, italic=True, color=RGB_GRAY_TEXT, align=PP_ALIGN.CENTER)

    add_arch_node(s4, Inches(7.24), Inches(4.08), Inches(1.26), Inches(0.44), "Nginx :80", font_size=13)
    add_straight_arrow(s4, Inches(8.52), Inches(4.30), Inches(8.88), Inches(4.30))
    add_arch_node(s4, Inches(8.90), Inches(4.08), Inches(1.36), Inches(0.44), "Gunicorn", font_size=13)
    add_straight_arrow(s4, Inches(10.28), Inches(4.30), Inches(10.62), Inches(4.30))
    add_arch_node(s4, Inches(10.64), Inches(4.08), Inches(1.18), Inches(0.44), "Django", font_size=13)

    # Monitoring Path label
    add_text_box(s4, Inches(7.06), Inches(4.74), Inches(4.92), Inches(0.24),
                 "Monitoring Path (NRPE Port 5666 & HTTP)",
                 font_name=FONT_SANS, font_size=11.5, italic=True, color=RGB_GRAY_TEXT, align=PP_ALIGN.CENTER)

    # Monitoring EC2 inner box
    mon_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.06), Inches(5.04), Inches(4.62), Inches(1.18))
    mon_box.adjustments[0] = 0.08
    mon_box.fill.solid()
    mon_box.fill.fore_color.rgb = RGB_WHITE
    mon_box.line.color.rgb = RGB_GRAY_TEXT
    mon_box.line.width = Pt(1.25)
    add_text_box(s4, Inches(7.06), Inches(5.10), Inches(4.62), Inches(0.28),
                 "Monitoring EC2  •  13.233.158.69 (t3.micro)",
                 font_name=FONT_SANS, font_size=13.5, bold=True, color=RGB_INK, align=PP_ALIGN.CENTER)

    add_arch_node(s4, Inches(7.30), Inches(5.52), Inches(1.88), Inches(0.46), "Nagios Core", font_size=13)
    add_straight_arrow(s4, Inches(9.20), Inches(5.75), Inches(9.62), Inches(5.75))
    add_arch_node(s4, Inches(9.64), Inches(5.52), Inches(1.48), Inches(0.46), "check_nrpe", font_size=13)

    # Right-angle monitoring arrow from Monitoring EC2 up into App EC2
    t = Inches(0.016)
    h_seg = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(11.12), Inches(5.75) - t / 2, Inches(0.70), t)
    h_seg.fill.solid()
    h_seg.fill.fore_color.rgb = RGB_INK
    h_seg.line.fill.background()
    add_straight_arrow(s4, Inches(11.82), Inches(5.75), Inches(11.82), Inches(4.66), color=RGB_INK)

    # Left side Top row: Control Node (Mac) -> GitHub -> Terraform -> AWS VPC
    add_arch_node(s4, Inches(0.75), Inches(2.58), Inches(1.68), Inches(0.62), "Control Node\n(Mac)", font_size=13)
    add_straight_arrow(s4, Inches(2.45), Inches(2.89), Inches(2.82), Inches(2.89))
    add_arch_node(s4, Inches(2.84), Inches(2.58), Inches(1.56), Inches(0.62), "GitHub\nRepo", font_size=13)
    add_straight_arrow(s4, Inches(4.42), Inches(2.89), Inches(4.80), Inches(2.89))
    add_arch_node(s4, Inches(4.82), Inches(2.58), Inches(1.56), Inches(0.62), "Terraform\n& AWS CLI", font_size=13)
    add_straight_arrow(s4, Inches(6.40), Inches(2.89), Inches(6.65), Inches(2.89))

    # Left side Middle row: Ansible -> SSH -> Application EC2
    add_arch_node(s4, Inches(0.75), Inches(3.84), Inches(1.68), Inches(0.62), "Ansible\n(Control Node)", font_size=13)
    add_straight_arrow(s4, Inches(2.45), Inches(4.15), Inches(2.82), Inches(4.15))
    add_arch_node(s4, Inches(2.84), Inches(3.84), Inches(1.70), Inches(0.62), "Agentless SSH\n(Port 22 .pem)", font_size=13)
    add_straight_arrow(s4, Inches(4.56), Inches(4.15), Inches(7.06), Inches(4.15))

    # =========================================================================
    # SLIDE 5 — TOOL OWNERSHIP (WHAT EACH TOOL DOES)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_slide_header(
        s5,
        "WHAT EACH TOOL DOES",
        "Each tool owns one dedicated\nlayer of the AWS DevOps stack",
        page_num="05", title_size=33, gold_bar_top=Inches(2.15)
    )

    cols_s5 = [
        ("icon_git.png", "Git & GitHub",
         "Maintains EduTrack LMS\n& devops/ code cleanly\nin student-omprakash/\nedutrack-lms without\nexposing .env secrets."),
        ("icon_bridge.png", "Terraform + CLI",
         "Runs on Control Node;\nprovisions key pair\nedutrack-key, Security\nGroups & both EC2 VMs\nin ap-south-1."),
        ("icon_gear_wrench.png", "Ansible",
         "Runs on Control Node;\ninstalls Python, pulls repo,\nruns migrate/collectstatic\n& enforces Gunicorn/Nginx\nstate over SSH."),
        ("icon_cloud.png", "Nginx & Gunicorn",
         "Run on App EC2; Nginx\nserves 131 static files fast\nand proxies traffic to 3\nGunicorn WSGI workers."),
    ]
    for i, (icon_f, head, desc) in enumerate(cols_s5):
        x = Inches(0.75) + i * col_w
        if i < 3:
            frame = s5.shapes.add_shape(MSO_SHAPE.RECTANGLE, x + Inches(0.20), Inches(2.52), Inches(0.72), Inches(0.72))
            frame.fill.solid()
            frame.fill.fore_color.rgb = RGB_WHITE
            frame.line.color.rgb = RGB_GOLD
            frame.line.width = Pt(1.25)
            s5.shapes.add_picture(os.path.join(ASSET_DIR, icon_f), x + Inches(0.26), Inches(2.58),
                                  width=Inches(0.60), height=Inches(0.60))
        else:
            s5.shapes.add_picture(os.path.join(ASSET_DIR, icon_f), x + Inches(0.20), Inches(2.56),
                                  width=Inches(0.66), height=Inches(0.66))

        add_text_box(s5, x + Inches(0.20), Inches(3.48), Inches(2.50), Inches(0.45),
                     head, font_name=FONT_SERIF, font_size=18, bold=True, color=RGB_TEAL)
        add_text_box(s5, x + Inches(0.20), Inches(4.02), Inches(2.55), Inches(2.35),
                     desc, font_name=FONT_SANS, font_size=15, color=RGB_BODY, line_spacing=1.26)
        if i > 0:
            add_vline(s5, x, Inches(2.50), Inches(4.25))

    # =========================================================================
    # SLIDE 6 — EXACT TERRAFORM FILES USED TO CREATE EC2 INSTANCES
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_slide_header(
        s6,
        "INFRASTRUCTURE AS CODE  •  DEVOPS/TERRAFORM/",
        "Exact Terraform files used to\ncreate AWS EC2 instances & rules",
        page_num="06", title_size=31.5, gold_bar_top=Inches(2.15)
    )

    cols_s6 = [
        ("01", "main.tf",
         "Declares AWS provider\n(ap-south-1), dynamic\nUbuntu 22.04 AMI lookup,\nand app_server +\nmonitoring_server EC2."),
        ("02", "security_groups.tf",
         "Creates edutrack-app-sg\n(ports 22, 80, 443, 5666)\nand monitoring-sg\n(ports 22, 80)."),
        ("03", "variables & outputs",
         "variables.tf sets t3.micro\n& edutrack-key; outputs.tf\nprints both public IPs\n& SSH commands."),
        ("04", "Lifecycle & CLI",
         "init -> plan -> apply\nprovisions VMs in <2 min;\nterraform destroy tears\ndown billing cleanly."),
    ]
    for i, (num, head, desc) in enumerate(cols_s6):
        x = Inches(0.75) + i * col_w
        add_num_box(s6, x + Inches(0.20), Inches(2.58), num, width=Inches(0.56), height=Inches(0.42), font_size=15)
        add_hline(s6, x + Inches(0.20), Inches(3.18), Inches(2.50), color=RGB_GOLD, thickness=Inches(0.015))
        add_text_box(s6, x + Inches(0.20), Inches(3.38), Inches(2.55), Inches(0.45),
                     head, font_name=FONT_SERIF, font_size=17.5, bold=True, color=RGB_TEAL)
        add_text_box(s6, x + Inches(0.20), Inches(3.90), Inches(2.55), Inches(2.30),
                     desc, font_name=FONT_SANS, font_size=15, color=RGB_BODY, line_spacing=1.26)
        if i > 0:
            add_vline(s6, x, Inches(2.58), Inches(3.65))

    add_text_box(s6, Inches(0.75), Inches(6.52), Inches(11.5), Inches(0.35),
                 "AWS credentials reside in gitignored terraform.tfvars; instances provisioned in default VPC vpc-0de85227f93784240.",
                 font_name=FONT_SANS, font_size=13, italic=True, color=RGB_BODY)

    # =========================================================================
    # SLIDE 7 — ANSIBLE FILES, IDEMPOTENCY & CONTINUOUS ENFORCEMENT
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_slide_header(
        s7,
        "ANSIBLE AUTOMATION & CONTINUOUS ENFORCEMENT",
        "Exact playbooks and roles that\ndeploy and enforce production state",
        page_num="07", title_size=33, gold_bar_top=Inches(2.15)
    )

    grid_s7 = [
        ("01", "inventory.ini", "Maps Managed Node IPs\n(13.203.86.239 & .69)\nwith edutrack-key.pem."),
        ("02", "deploy.yml", "Main playbook running\ndjango, gunicorn & nginx\nroles cleanly over SSH."),
        ("03", "Role: django", "Clones GitHub, sets\nvenv, runs migrate &\ncollectstatic (131 files)."),
        ("04", "Role: gunicorn", "Configures systemd unit\n(3 workers on :8000)\nwith 3s auto-restart."),
        ("05", "Role: nginx", "Serves /static/ directly\n& reverse-proxies\nDjango traffic safely."),
        ("06", "Idempotency", "Running 1x or 100x\nkeeps exact state &\npreserves DB data."),
        ("07", "Continuous\nEnforcement", "Cron / ansible-pull /\nNagios handlers stop\nconfiguration drift."),
        ("08", "Monitoring\nPlaybooks", "setup_nrpe.yml &\nsetup_nagios.yml deploy\nfull 24/7 observability."),
    ]
    add_hline(s7, Inches(0.75), Inches(4.68), Inches(11.83), color=RGB_GRAY_LINE, thickness=Inches(0.015))
    for i in range(1, 4):
        add_vline(s7, Inches(0.75) + i * col_w, Inches(2.58), Inches(4.12), color=RGB_GRAY_LINE, thickness=Inches(0.014))

    for idx, (num, head, desc) in enumerate(grid_s7):
        row = idx // 4
        col = idx % 4
        x = Inches(0.75) + col * col_w
        y = Inches(2.62) if row == 0 else Inches(4.90)

        add_num_box(s7, x + Inches(0.16), y, num, width=Inches(0.54), height=Inches(0.40), font_size=14.5)
        add_text_box(s7, x + Inches(0.84), y - Inches(0.02), Inches(1.98), Inches(0.62),
                     head, font_name=FONT_SERIF, font_size=16.5, bold=True, color=RGB_TEAL, line_spacing=1.08)
        desc_y = y + (Inches(0.58) if "\n" in head else Inches(0.40))
        add_text_box(s7, x + Inches(0.84), desc_y, Inches(2.00), Inches(1.30),
                     desc, font_name=FONT_SANS, font_size=14.5, color=RGB_BODY, line_spacing=1.22)

    # =========================================================================
    # SLIDE 8 — COMPLETE DEPLOYMENT WORKFLOW (DEVOPS PIPELINE STEPS)
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_slide_header(
        s8,
        "COMPLETE DEVOPS WORKFLOW",
        "Eight automated steps from local\ncode to live monitored AWS service",
        page_num="08", title_size=33, gold_bar_top=Inches(2.15)
    )

    grid_s8 = [
        ("01", "Test Locally", "8 Django apps verified;\n13/13 unit tests pass."),
        ("02", "Push GitHub", "Push clean repo; .env &\n*.pem stay gitignored."),
        ("03", "Provision EC2", "Terraform / AWS CLI launches\n2 Ubuntu t3.micro VMs."),
        ("04", "SSH Auth", "Control Node connects using\nedutrack-key.pem (:22)."),
        ("05", "Build App", "Ansible sets venv, .env,\nmigrations & staticfiles."),
        ("06", "Reload WSGI", "Gunicorn systemd serves\n3 workers on 127.0.0.1."),
        ("07", "Serve HTTP", "Nginx responds HTTP 200\nat http://13.203.86.239/."),
        ("08", "Watch 24/7", "Nagios at 13.233.158.69\nverifies all 9 checks."),
    ]
    for idx, (num, head, desc) in enumerate(grid_s8):
        row = idx // 4
        col = idx % 4
        x = Inches(0.75) + col * col_w
        y = Inches(2.58) if row == 0 else Inches(4.78)
        add_num_box(s8, x, y, num, width=Inches(0.56), height=Inches(0.42), font_size=15)
        add_text_box(s8, x, y + Inches(0.58), Inches(2.60), Inches(0.42),
                     head, font_name=FONT_SERIF, font_size=18, bold=True, color=RGB_TEAL)
        add_text_box(s8, x, y + Inches(1.02), Inches(2.65), Inches(1.10),
                     desc, font_name=FONT_SANS, font_size=15, color=RGB_BODY, line_spacing=1.25)

    # =========================================================================
    # SLIDE 9 — NAGIOS OBSERVABILITY & CHAOS TEST (EXACT 4-QUADRANT DIAGRAM)
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_slide_header(
        s9,
        "OBSERVABILITY  •  DEVOPS/NAGIOS/ (HOSTS, SERVICES & COMMANDS.CFG)",
        "Nagios Core: observe, alert, recover",
        page_num="09", title_size=33, gold_bar_top=Inches(1.62)
    )

    s9.shapes.add_picture(os.path.join(ASSET_DIR, "cycle_ring.png"),
                          Inches(2.52), Inches(2.96), width=Inches(2.40), height=Inches(2.40))

    add_text_box(s9, Inches(0.75), Inches(2.22), Inches(1.68), Inches(0.36),
                 "Observe", font_name=FONT_SERIF, font_size=16.5, bold=True, color=RGB_INK, align=PP_ALIGN.RIGHT)
    add_text_box(s9, Inches(0.75), Inches(2.62), Inches(1.68), Inches(1.40),
                 "Monitoring EC2\npolls App EC2\nvia NRPE (:5666)\nevery 3–5 mins.",
                 font_name=FONT_SANS, font_size=14, color=RGB_BODY, align=PP_ALIGN.RIGHT, line_spacing=1.22)

    add_text_box(s9, Inches(5.00), Inches(2.22), Inches(1.68), Inches(0.36),
                 "Compare", font_name=FONT_SERIF, font_size=16.5, bold=True, color=RGB_INK, align=PP_ALIGN.LEFT)
    add_text_box(s9, Inches(5.00), Inches(2.62), Inches(1.68), Inches(1.30),
                 "services.cfg\ntests Warn &\nCritical limits.",
                 font_name=FONT_SANS, font_size=14, color=RGB_BODY, align=PP_ALIGN.LEFT, line_spacing=1.22)

    add_text_box(s9, Inches(0.75), Inches(4.56), Inches(1.68), Inches(0.36),
                 "Recover", font_name=FONT_SERIF, font_size=16.5, bold=True, color=RGB_INK, align=PP_ALIGN.RIGHT)
    add_text_box(s9, Inches(0.75), Inches(4.96), Inches(1.68), Inches(1.30),
                 "Restart Gunicorn,\nverify Nagios\nreturns to OK.",
                 font_name=FONT_SANS, font_size=14, color=RGB_BODY, align=PP_ALIGN.RIGHT, line_spacing=1.22)

    add_text_box(s9, Inches(5.00), Inches(4.56), Inches(1.68), Inches(0.36),
                 "Alert", font_name=FONT_SERIF, font_size=16.5, bold=True, color=RGB_INK, align=PP_ALIGN.LEFT)
    add_text_box(s9, Inches(5.00), Inches(4.96), Inches(1.68), Inches(1.40),
                 "Chaos test:\nstop Gunicorn\n-> CRITICAL red.",
                 font_name=FONT_SANS, font_size=14, color=RGB_BODY, align=PP_ALIGN.LEFT, line_spacing=1.22)

    # Right Half: Nine operational health checks with live observed proof
    add_text_box(s9, Inches(6.90), Inches(2.22), Inches(5.7), Inches(0.45),
                 "Nine verified live health checks", font_name=FONT_SERIF, font_size=20.5, bold=True, color=RGB_TEAL)

    add_text_box(s9, Inches(6.90), Inches(2.84), Inches(2.75), Inches(0.68),
                 "Infrastructure\nchecks (NRPE)", font_name=FONT_SERIF, font_size=16.5, bold=True, color=RGB_TEAL, line_spacing=1.15)
    add_text_box(s9, Inches(6.90), Inches(3.60), Inches(2.75), Inches(2.3),
                 "• CPU load: 0.00–0.14\n  (Warn 80% / Crit 90%)\n• RAM: 31% via check_mem\n  (Warn 85% / Crit 95%)\n• Disk: 87% free (80/90%)\n• Ping & SSH (:22)",
                 font_name=FONT_SANS, font_size=14.5, color=RGB_BODY, line_spacing=1.30)

    add_text_box(s9, Inches(9.85), Inches(2.84), Inches(2.75), Inches(0.68),
                 "Service checks\n(Web & App)", font_name=FONT_SERIF, font_size=16.5, bold=True, color=RGB_TEAL, line_spacing=1.15)
    add_text_box(s9, Inches(9.85), Inches(3.60), Inches(2.75), Inches(2.3),
                 "• HTTP Nginx (:80)\n• Django LMS / (200 OK)\n• Nginx: 3 active procs\n• Gunicorn: 4 WSGI procs\n• Dashboard: /nagios/",
                 font_name=FONT_SANS, font_size=14.5, color=RGB_BODY, line_spacing=1.30)

    # =========================================================================
    # SLIDE 10 — SECURITY + LIVE DEPLOYMENT KPI SUMMARY
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_slide_header(
        s10,
        "SECURITY + LIVE AWS RESULTS",
        "Production security and live AWS\ndeployment verified end to end",
        page_num=None, title_size=33, gold_bar_top=Inches(2.15)
    )

    cols_s10 = [
        ("icon_globe_leaf.png", "Zero Secrets in GitHub",
         "SECRET_KEY, DEBUG=False,\nand ALLOWED_HOSTS live\nin server .env; terraform.tfvars\n& *.pem stay gitignored.",
         "1 Mac", "CENTRAL CONTROL NODE"),
        ("icon_key.png", "Least-Privilege AWS",
         "Gunicorn hides on 127.0.0.1\nbehind Nginx; Security Groups\nopen only 22, 80, 443 & 5666\nwith edutrack-key.pem.",
         "2 EC2", "MANAGED NODES (APP + NAGIOS)"),
        ("icon_deploy.png", "Live Endpoints & Cleanup",
         "LMS live at 13.203.86.239 &\nNagios at 13.233.158.69;\nverify_deployment.sh & destroy\nscripts ensure safe teardown.",
         "9 OK", "LIVE VERIFIED HEALTH CHECKS"),
    ]
    col3_w = Inches(3.94)
    for i, (icon_f, head, desc, stat_val, stat_lbl) in enumerate(cols_s10):
        x = Inches(0.75) + i * col3_w
        s10.shapes.add_picture(os.path.join(ASSET_DIR, icon_f), x + Inches(0.24), Inches(2.50),
                               width=Inches(0.62), height=Inches(0.62))
        add_text_box(s10, x + Inches(0.24), Inches(3.28), Inches(3.45), Inches(0.45),
                     head, font_name=FONT_SERIF, font_size=17.5, bold=True, color=RGB_TEAL)
        add_text_box(s10, x + Inches(0.24), Inches(3.82), Inches(3.45), Inches(1.85),
                     desc, font_name=FONT_SANS, font_size=15, color=RGB_BODY, line_spacing=1.26)

        if i > 0:
            add_vline(s10, x, Inches(2.52), Inches(3.15))

        add_text_box(s10, x, Inches(5.88), col3_w, Inches(0.65),
                     stat_val, font_name=FONT_SERIF, font_size=36, bold=True, color=RGB_INK, align=PP_ALIGN.CENTER)
        add_text_box(s10, x, Inches(6.60), col3_w, Inches(0.32),
                     stat_lbl, font_name=FONT_SANS, font_size=10.5, color=RGB_OCHRE, align=PP_ALIGN.CENTER)

    prs.save(output_path)
    print(f"Presentation saved successfully: {output_path} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    output_file = "/Users/omprakashkewatiya/Desktop/LMS(Django)/EduTrack_LMS_DevOps_Presentation.pptx"
    create_presentation(output_file)
