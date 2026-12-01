#!/usr/bin/env python3
"""
Generate EduTrack_LMS_DevOps_Presentation.pptx matching the exact editorial
style, typography, color palette, text, layout, and diagrams from the user's
reference presentation (10 slides, 16:9 widescreen, pure white background).
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE


ASSET_DIR = "/tmp/edutrack_ppt_assets"

# Exact Color Palette from Reference Slides
HEX_WHITE = "#FFFFFF"
HEX_INK = "#222831"
HEX_BODY = "#2D333B"
HEX_TEAL = "#1F6E7D"
HEX_GOLD = "#B5893D"
HEX_OCHRE = "#9A5B25"
HEX_GRAY_LINE = "#D9D9D9"
HEX_GRAY_TEXT = "#6B7280"
HEX_PAGE_NUM = "#9CA3AF"

RGB_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
RGB_INK = RGBColor(0x22, 0x28, 0x31)
RGB_BODY = RGBColor(0x2D, 0x33, 0x3B)
RGB_TEAL = RGBColor(0x1F, 0x6E, 0x7D)
RGB_GOLD = RGBColor(0xB5, 0x89, 0x3D)
RGB_OCHRE = RGBColor(0x9A, 0x5B, 0x25)
RGB_GRAY_LINE = RGBColor(0xD9, 0xD9, 0xD9)
RGB_GRAY_TEXT = RGBColor(0x5A, 0x62, 0x70)
RGB_PAGE_NUM = RGBColor(0x9C, 0xA3, 0xAF)

# Fonts installed on macOS matching the editorial slab-serif + clean sans style
FONT_SERIF = "Rockwell"
FONT_SANS = "Avenir Next"


def _new_canvas(size=256):
    return Image.new("RGBA", (size, size), (255, 255, 255, 0))


def _save_supersampled(img, out_path, final_size=96):
    resized = img.resize((final_size, final_size), Image.Resampling.LANCZOS)
    resized.save(out_path, "PNG")


def generate_assets():
    os.makedirs(ASSET_DIR, exist_ok=True)
    gold = (158, 114, 43, 255)
    stroke = 10

    # 1. Stacked layers icon (Slide 3 col 1)
    im = _new_canvas(256)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([38, 66, 218, 108], radius=16, outline=gold, width=stroke)
    d.rounded_rectangle([38, 128, 218, 170], radius=16, outline=gold, width=stroke)
    d.line([62, 190, 194, 190], fill=gold, width=stroke)
    _save_supersampled(im, os.path.join(ASSET_DIR, "icon_layers.png"), 120)

    # 2. Cloud icon (Slide 3 col 2 & Slide 5 col 4)
    im = _new_canvas(256)
    d = ImageDraw.Draw(im)
    d.arc([42, 108, 122, 188], start=90, end=270, fill=gold, width=stroke)
    d.arc([74, 62, 166, 154], start=170, end=350, fill=gold, width=stroke)
    d.arc([132, 92, 214, 174], start=250, end=90, fill=gold, width=stroke)
    d.line([82, 188, 174, 188], fill=gold, width=stroke)
    d.line([172, 174, 192, 188], fill=gold, width=stroke)
    _save_supersampled(im, os.path.join(ASSET_DIR, "icon_cloud.png"), 120)

    # 3. Person + rocket document icon (Slide 3 col 3 & Slide 10 col 3)
    im = _new_canvas(256)
    d = ImageDraw.Draw(im)
    # Document box
    d.rounded_rectangle([94, 42, 208, 168], radius=14, outline=gold, width=stroke)
    d.line([118, 128, 184, 128], fill=gold, width=8)
    d.line([118, 146, 166, 146], fill=gold, width=8)
    # Small rocket inside
    d.polygon([(151, 58), (170, 96), (132, 96)], outline=gold, width=8)
    d.line([151, 96, 151, 112], fill=gold, width=8)
    # Person silhouette left
    d.ellipse([44, 112, 86, 154], outline=gold, width=stroke)
    d.arc([32, 160, 98, 218], start=180, end=360, fill=gold, width=stroke)
    d.line([32, 208, 98, 208], fill=gold, width=stroke)
    _save_supersampled(im, os.path.join(ASSET_DIR, "icon_deploy.png"), 120)

    # 4. Hand + heart icon (Slide 3 col 4)
    im = _new_canvas(256)
    d = ImageDraw.Draw(im)
    # Fingers / palm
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
    # Heart
    d.ellipse([136, 128, 174, 166], outline=gold, width=stroke)
    d.ellipse([170, 128, 208, 166], outline=gold, width=stroke)
    d.polygon([(138, 154), (206, 154), (172, 200)], fill=(255, 255, 255, 255), outline=gold, width=stroke)
    _save_supersampled(im, os.path.join(ASSET_DIR, "icon_hand_heart.png"), 120)

    # 5. Git branch icon (Slide 5 col 1)
    im = _new_canvas(256)
    d = ImageDraw.Draw(im)
    d.line([76, 84, 76, 172], fill=gold, width=stroke)
    d.line([76, 148, 166, 108], fill=gold, width=stroke)
    d.line([166, 108, 166, 84], fill=gold, width=stroke)
    for cx, cy in [(76, 66), (76, 190), (166, 66)]:
        d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=(255, 255, 255, 255), outline=gold, width=stroke)
    _save_supersampled(im, os.path.join(ASSET_DIR, "icon_git.png"), 120)

    # 6. Bridge / Terraform arch icon (Slide 5 col 2)
    im = _new_canvas(256)
    d = ImageDraw.Draw(im)
    d.line([36, 108, 220, 108], fill=gold, width=stroke)
    d.line([36, 134, 220, 134], fill=gold, width=stroke)
    d.arc([48, 66, 208, 166], start=180, end=360, fill=gold, width=stroke)
    d.rectangle([62, 134, 92, 192], outline=gold, width=stroke)
    d.rectangle([164, 134, 194, 192], outline=gold, width=stroke)
    _save_supersampled(im, os.path.join(ASSET_DIR, "icon_bridge.png"), 120)

    # 7. Gear + wrench icon (Slide 5 col 3)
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
    # Wrench on right
    d.line([180, 94, 180, 204], fill=gold, width=14)
    d.arc([154, 48, 206, 98], start=130, end=410, fill=gold, width=stroke)
    _save_supersampled(im, os.path.join(ASSET_DIR, "icon_gear_wrench.png"), 120)

    # 8. Globe / Leaf icon (Slide 10 col 1)
    im = _new_canvas(256)
    d = ImageDraw.Draw(im)
    d.ellipse([48, 56, 168, 176], outline=gold, width=stroke)
    d.arc([78, 56, 138, 176], start=0, end=360, fill=gold, width=8)
    d.line([48, 116, 168, 116], fill=gold, width=8)
    d.polygon([(148, 188), (210, 148), (190, 92), (144, 132)], fill=(255, 255, 255, 255), outline=gold, width=stroke)
    _save_supersampled(im, os.path.join(ASSET_DIR, "icon_globe_leaf.png"), 120)

    # 9. Key icon (Slide 10 col 2)
    im = _new_canvas(256)
    d = ImageDraw.Draw(im)
    d.ellipse([40, 92, 108, 160], outline=gold, width=stroke)
    d.ellipse([60, 112, 82, 134], outline=gold, width=6)
    d.line([108, 126, 214, 126], fill=gold, width=stroke)
    d.line([176, 126, 176, 158], fill=gold, width=stroke)
    d.line([204, 126, 204, 154], fill=gold, width=stroke)
    _save_supersampled(im, os.path.join(ASSET_DIR, "icon_key.png"), 120)

    # 10. Slide 9 Circular 4-Chevron Ring Diagram (1, 2, 3, 4)
    size = 800
    ring_img = Image.new("RGBA", (size, size), (255, 255, 255, 0))
    dr = ImageDraw.Draw(ring_img)
    cx = cy = size // 2
    r_outer = 340
    r_inner = 165
    r_mid = (r_outer + r_inner) / 2
    gold_line = (181, 137, 61, 255)
    dark_text = (34, 40, 49, 255)

    # 4 clockwise chevron quadrants: Q1 (180..270 top-left), Q2 (270..360 top-right),
    # Q3 (0..90 bottom-right), Q4 (90..180 bottom-left)
    quadrants = [
        ("1", 180, 270),
        ("2", 270, 360),
        ("3", 0, 90),
        ("4", 90, 180),
    ]
    notch_deg = 14
    gap_deg = 2.5

    def polar(r, deg):
        rad = math.radians(deg)
        return (cx + r * math.cos(rad), cy + r * math.sin(rad))

    for label, start_a, end_a in quadrants:
        s = start_a + gap_deg
        e = end_a - gap_deg
        pts = []
        # Outer arc s -> e
        for k in range(36):
            ang = s + (e - s) * (k / 35.0)
            pts.append(polar(r_outer, ang))
        # Forward chevron tip at e + notch_deg on r_mid
        pts.append(polar(r_mid, e + notch_deg))
        # Inner arc e -> s
        for k in range(36):
            ang = e - (e - s) * (k / 35.0)
            pts.append(polar(r_inner, ang))
        # Trailing notch inward at s + notch_deg on r_mid
        pts.append(polar(r_mid, s + notch_deg))
        dr.polygon(pts, fill=(255, 255, 255, 240), outline=gold_line, width=6)

        # Number label placed cleanly in center of quadrant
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


def add_slide_header(slide, eyebrow, title, page_num=None, title_color=RGB_INK, title_size=34, gold_bar_top=Inches(2.15)):
    set_white_bg(slide)
    add_text_box(slide, Inches(0.75), Inches(0.60), Inches(9.0), Inches(0.32),
                 eyebrow.upper(), font_name=FONT_SANS, font_size=11.5, bold=False, color=RGB_OCHRE)
    add_text_box(slide, Inches(0.75), Inches(0.95), Inches(11.8), Inches(1.25),
                 title, font_name=FONT_SERIF, font_size=title_size, bold=True, color=title_color, line_spacing=1.10)
    add_gold_bar(slide, Inches(0.75), gold_bar_top)
    if page_num is not None:
        add_text_box(slide, Inches(0.75), Inches(7.02), Inches(1.0), Inches(0.3),
                     page_num, font_name=FONT_SANS, font_size=12, color=RGB_PAGE_NUM)


def add_arch_node(slide, left, top, width, height, label, font_size=14, border_color=RGB_INK,
                  bold=False, radius=0.14):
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
    """Draw a clean horizontal or vertical line + sharp arrowhead."""
    dx = x2 - x1
    dy = y2 - y1
    thickness = Inches(0.016)

    if abs(dy) < abs(dx):
        # Horizontal arrow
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
        # Vertical arrow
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
    # SLIDE 1 — COVER SLIDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_white_bg(s1)
    add_text_box(s1, Inches(0.75), Inches(1.22), Inches(6.0), Inches(0.32),
                 "B.TECH DEVOPS PROJECT", font_name=FONT_SANS, font_size=12, color=RGB_GRAY_TEXT)
    add_text_box(s1, Inches(0.75), Inches(1.58), Inches(6.2), Inches(1.05),
                 "EduTrack", font_name=FONT_SERIF, font_size=56, bold=True, color=RGB_INK, line_spacing=1.0)
    add_text_box(
        s1, Inches(0.75), Inches(2.60), Inches(5.8), Inches(2.2),
        "Cloud-Automated Smart\nLearning Management System\nwith Infrastructure as Code\n(Terraform), Configuration\nManagement (Ansible), and Live\nService Monitoring (Nagios)",
        font_name=FONT_SERIF, font_size=21.5, bold=True, color=RGB_INK, line_spacing=1.15
    )
    add_gold_bar(s1, Inches(0.75), Inches(5.00), width=Inches(0.68), height=Inches(0.04))
    add_text_box(
        s1, Inches(0.75), Inches(5.26), Inches(5.6), Inches(1.2),
        "A Django learning platform provisioned on\nAWS, deployed with Ansible, and watched\ncontinuously with Nagios.",
        font_name=FONT_SANS, font_size=16, color=RGB_BODY, line_spacing=1.28
    )

    # =========================================================================
    # SLIDE 2 — THE PROBLEM
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_slide_header(
        s2,
        "THE PROBLEM",
        "Manual deployment creates risk at the\nexact moment students need reliability",
        page_num="02", title_size=34, gold_bar_top=Inches(2.15)
    )

    rows_s2 = [
        ("01", "Fragmented administration",
         "Students and faculty move between disconnected academic workflows.", Inches(2.58)),
        ("02", "Manual server work",
         "SSH commands and ad-hoc setup create configuration drift, downtime, and operational overhead.", Inches(4.02)),
        ("03", "Peak-period exposure",
         "Unmonitored CPU, RAM, disk, or service failures are especially costly during submissions.", Inches(5.46)),
    ]
    for idx, (num, heading, body, y) in enumerate(rows_s2):
        add_num_box(s2, Inches(0.75), y, num)
        add_text_box(s2, Inches(1.65), y - Inches(0.02), Inches(10.5), Inches(0.40),
                     heading, font_name=FONT_SERIF, font_size=19, bold=True, color=RGB_TEAL)
        add_text_box(s2, Inches(1.65), y + Inches(0.42), Inches(10.8), Inches(0.50),
                     body, font_name=FONT_SANS, font_size=15.5, color=RGB_BODY)
        if idx < 2:
            add_hline(s2, Inches(0.75), y + Inches(1.12), Inches(11.83))

    # =========================================================================
    # SLIDE 3 — OBJECTIVE
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_slide_header(
        s3,
        "OBJECTIVE",
        "The objective is one dependable path\nfrom code to a monitored learning service",
        page_num="03", title_color=RGB_TEAL, title_size=28.5, gold_bar_top=Inches(2.00)
    )

    cols_s3 = [
        ("icon_layers.png", "Unify campus\nworkflows", "Modular Django LMS\nfor students, teachers,\nand administrators."),
        ("icon_cloud.png", "Provision\nreproducibly", "Cloud infrastructure\nmanaged with\nTerraform."),
        ("icon_deploy.png", "Configure\nidempotently", "Services deployed and\nconfigured with\nAnsible."),
        ("icon_hand_heart.png", "Detect\nfailures early", "Nagios Core and NRPE\nmonitor infrastructure\nand application health\nproactively."),
    ]
    col_w = Inches(2.96)
    for i, (icon_f, head, desc) in enumerate(cols_s3):
        x = Inches(0.75) + i * col_w
        s3.shapes.add_picture(os.path.join(ASSET_DIR, icon_f), x + Inches(0.22), Inches(2.35),
                              width=Inches(0.62), height=Inches(0.62))
        add_text_box(s3, x + Inches(0.22), Inches(3.15), Inches(2.45), Inches(0.80),
                     head, font_name=FONT_SERIF, font_size=17.5, bold=True, color=RGB_TEAL, line_spacing=1.15)
        add_text_box(s3, x + Inches(0.22), Inches(3.98), Inches(2.45), Inches(1.8),
                     desc, font_name=FONT_SANS, font_size=15.5, color=RGB_BODY, line_spacing=1.28)
        if i > 0:
            add_vline(s3, x, Inches(2.15), Inches(4.55))

    # =========================================================================
    # SLIDE 4 — SYSTEM ARCHITECTURE (EXACT DIAGRAM)
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_slide_header(
        s4,
        "SYSTEM ARCHITECTURE",
        "EduTrack architecture: application,\nautomation, observability planes",
        page_num="04", title_size=34, gold_bar_top=Inches(2.15)
    )

    # Outer AWS VPC container
    vpc_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.72), Inches(2.58), Inches(5.65), Inches(3.98))
    vpc_box.adjustments[0] = 0.04
    vpc_box.fill.solid()
    vpc_box.fill.fore_color.rgb = RGB_WHITE
    vpc_box.line.color.rgb = RGB_INK
    vpc_box.line.width = Pt(1.5)
    add_text_box(s4, Inches(6.95), Inches(2.68), Inches(2.0), Inches(0.32),
                 "AWS VPC", font_name=FONT_SANS, font_size=14, bold=True, color=RGB_INK)

    # Security Groups dashed inner container
    sg_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.95), Inches(3.04), Inches(5.18), Inches(3.32))
    sg_box.adjustments[0] = 0.04
    sg_box.fill.solid()
    sg_box.fill.fore_color.rgb = RGB_WHITE
    sg_box.line.color.rgb = RGB_GRAY_TEXT
    sg_box.line.width = Pt(1.25)
    from pptx.enum.dml import MSO_LINE
    sg_box.line.dash_style = MSO_LINE.DASH
    add_text_box(s4, Inches(7.14), Inches(3.12), Inches(2.2), Inches(0.3),
                 "Security Groups", font_name=FONT_SANS, font_size=13.5, bold=True, color=RGB_INK)

    # Application EC2 inner gold box
    app_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.15), Inches(3.48), Inches(4.78), Inches(1.18))
    app_box.adjustments[0] = 0.08
    app_box.fill.solid()
    app_box.fill.fore_color.rgb = RGB_WHITE
    app_box.line.color.rgb = RGB_GOLD
    app_box.line.width = Pt(1.6)
    add_text_box(s4, Inches(7.15), Inches(3.55), Inches(4.78), Inches(0.28),
                 "Application EC2", font_name=FONT_SANS, font_size=14, bold=True, color=RGB_INK, align=PP_ALIGN.CENTER)
    add_text_box(s4, Inches(7.15), Inches(3.81), Inches(4.78), Inches(0.24),
                 "Request Path", font_name=FONT_SANS, font_size=12, italic=True, color=RGB_GRAY_TEXT, align=PP_ALIGN.CENTER)

    add_arch_node(s4, Inches(7.32), Inches(4.12), Inches(1.22), Inches(0.42), "Nginx", font_size=13.5, border_color=RGB_INK)
    add_straight_arrow(s4, Inches(8.56), Inches(4.33), Inches(8.92), Inches(4.33))
    add_arch_node(s4, Inches(8.94), Inches(4.12), Inches(1.22), Inches(0.42), "Gunicorn", font_size=13.5, border_color=RGB_INK)
    add_straight_arrow(s4, Inches(10.18), Inches(4.33), Inches(10.54), Inches(4.33))
    add_arch_node(s4, Inches(10.56), Inches(4.12), Inches(1.22), Inches(0.42), "Django", font_size=13.5, border_color=RGB_INK)

    # Monitoring Path label
    add_text_box(s4, Inches(7.15), Inches(4.76), Inches(4.78), Inches(0.24),
                 "Monitoring Path", font_name=FONT_SANS, font_size=12.5, italic=True, color=RGB_GRAY_TEXT, align=PP_ALIGN.CENTER)

    # Monitoring EC2 inner box
    mon_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.15), Inches(5.05), Inches(4.55), Inches(1.12))
    mon_box.adjustments[0] = 0.08
    mon_box.fill.solid()
    mon_box.fill.fore_color.rgb = RGB_WHITE
    mon_box.line.color.rgb = RGB_GRAY_TEXT
    mon_box.line.width = Pt(1.25)
    add_text_box(s4, Inches(7.15), Inches(5.12), Inches(4.55), Inches(0.28),
                 "Monitoring EC2", font_name=FONT_SANS, font_size=14, bold=True, color=RGB_INK, align=PP_ALIGN.CENTER)

    add_arch_node(s4, Inches(7.42), Inches(5.52), Inches(1.88), Inches(0.46), "Nagios Core", font_size=13.5, border_color=RGB_INK)
    add_straight_arrow(s4, Inches(9.32), Inches(5.75), Inches(9.72), Inches(5.75))
    add_arch_node(s4, Inches(9.74), Inches(5.52), Inches(1.25), Inches(0.46), "NRPE", font_size=13.5, border_color=RGB_INK)

    # Right-angle monitoring feedback arrow: NRPE -> right -> up into Application EC2
    t = Inches(0.016)
    h_seg = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(10.99), Inches(5.75) - t / 2, Inches(1.06), t)
    h_seg.fill.solid()
    h_seg.fill.fore_color.rgb = RGB_INK
    h_seg.line.fill.background()
    add_straight_arrow(s4, Inches(12.05), Inches(5.75), Inches(12.05), Inches(4.66), color=RGB_INK)
    # Short horizontal bridge from x=12.05 back left into Application EC2 if needed? No, 12.05 aligns near right edge; let's connect at x=11.82 inside SG:
    # Adjust x to 11.80 so it points directly up into bottom-right of Application EC2 (which ends at 11.93)!
    h_seg.width = Inches(0.81)
    # Remove and re-place clean arrow at 11.80:
    h_seg.element.getparent().remove(h_seg.element)
    # Cleanly remove the previous arrow shapes by rebuilding those 2 segments cleanly at x=11.80
    for shp in list(s4.shapes)[-2:]:
        shp.element.getparent().remove(shp.element)
    h_seg2 = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(10.99), Inches(5.75) - t / 2, Inches(0.81), t)
    h_seg2.fill.solid()
    h_seg2.fill.fore_color.rgb = RGB_INK
    h_seg2.line.fill.background()
    add_straight_arrow(s4, Inches(11.80), Inches(5.75), Inches(11.80), Inches(4.67), color=RGB_INK)

    # Left side Top row: Developer -> GitHub -> Terraform -> AWS VPC
    add_arch_node(s4, Inches(0.92), Inches(2.58), Inches(1.62), Inches(0.56), "Developer", font_size=14)
    add_straight_arrow(s4, Inches(2.56), Inches(2.86), Inches(2.94), Inches(2.86))
    add_arch_node(s4, Inches(2.96), Inches(2.58), Inches(1.62), Inches(0.56), "GitHub", font_size=14)
    add_straight_arrow(s4, Inches(4.60), Inches(2.86), Inches(4.98), Inches(2.86))
    add_arch_node(s4, Inches(5.00), Inches(2.58), Inches(1.42), Inches(0.56), "Terraform", font_size=14)
    add_straight_arrow(s4, Inches(6.44), Inches(2.86), Inches(6.72), Inches(2.86))

    # Left side Middle row: Ansible -> SSH -> Application EC2
    add_arch_node(s4, Inches(0.92), Inches(3.82), Inches(1.62), Inches(0.56), "Ansible", font_size=14)
    add_straight_arrow(s4, Inches(2.56), Inches(4.10), Inches(2.94), Inches(4.10))
    add_arch_node(s4, Inches(2.96), Inches(3.82), Inches(1.62), Inches(0.56), "SSH", font_size=14)
    add_straight_arrow(s4, Inches(4.60), Inches(4.10), Inches(7.14), Inches(4.10))

    # =========================================================================
    # SLIDE 5 — TOOL OWNERSHIP
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_slide_header(
        s5,
        "TOOL OWNERSHIP",
        "Each tool owns one layer\nof the delivery system",
        page_num="05", title_size=34, gold_bar_top=Inches(2.15)
    )

    cols_s5 = [
        ("icon_git.png", "Git and GitHub", "Version the\napplication, manage\nbranches, and provide\nthe deployment\nsource."),
        ("icon_bridge.png", "Terraform", "Declare and create\nEC2, VPC networking,\nand security groups."),
        ("icon_gear_wrench.png", "Ansible", "Install dependencies,\npull code, inject\nsettings, migrate, and\nconfigure services."),
        ("icon_cloud.png", "AWS runtime", "AWS runs the service;\nNginx and Gunicorn\nserve the Django\napplication."),
    ]
    for i, (icon_f, head, desc) in enumerate(cols_s5):
        x = Inches(0.75) + i * col_w
        if i < 3:
            # Square gold frame around icon for cols 1-3 matching screenshot
            frame = s5.shapes.add_shape(MSO_SHAPE.RECTANGLE, x + Inches(0.22), Inches(2.52), Inches(0.72), Inches(0.72))
            frame.fill.solid()
            frame.fill.fore_color.rgb = RGB_WHITE
            frame.line.color.rgb = RGB_GOLD
            frame.line.width = Pt(1.25)
            s5.shapes.add_picture(os.path.join(ASSET_DIR, icon_f), x + Inches(0.28), Inches(2.58),
                                  width=Inches(0.60), height=Inches(0.60))
        else:
            s5.shapes.add_picture(os.path.join(ASSET_DIR, icon_f), x + Inches(0.22), Inches(2.56),
                                  width=Inches(0.66), height=Inches(0.66))

        add_text_box(s5, x + Inches(0.22), Inches(3.48), Inches(2.45), Inches(0.45),
                     head, font_name=FONT_SERIF, font_size=18, bold=True, color=RGB_TEAL)
        add_text_box(s5, x + Inches(0.22), Inches(4.02), Inches(2.45), Inches(2.1),
                     desc, font_name=FONT_SANS, font_size=15.5, color=RGB_BODY, line_spacing=1.28)
        if i > 0:
            add_vline(s5, x, Inches(2.50), Inches(4.25))

    # =========================================================================
    # SLIDE 6 — INFRASTRUCTURE AS CODE
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_slide_header(
        s6,
        "INFRASTRUCTURE AS CODE",
        "Terraform makes the cloud\nenvironment reproducible\ninstead of hand-built",
        page_num="06", title_size=31.5, gold_bar_top=Inches(2.45)
    )

    cols_s6 = [
        ("01", "Plan", "Compare the declared\nHCL with the current\nAWS environment."),
        ("02", "Review", "Check the proposed\nchanges and least-\nprivilege network\nrules."),
        ("03", "Apply", "Create or update\nisolated application\nand monitoring EC2\ninstances on Ubuntu\n22.04 LTS."),
        ("04", "Repeat", "Provision or tear down\nthe same foundation in\nunder two minutes."),
    ]
    for i, (num, head, desc) in enumerate(cols_s6):
        x = Inches(0.75) + i * col_w
        add_num_box(s6, x + Inches(0.22), Inches(2.82), num, width=Inches(0.56), height=Inches(0.42), font_size=15)
        add_hline(s6, x + Inches(0.22), Inches(3.42), Inches(2.45), color=RGB_GOLD, thickness=Inches(0.015))
        add_text_box(s6, x + Inches(0.22), Inches(3.62), Inches(2.45), Inches(0.45),
                     head, font_name=FONT_SERIF, font_size=18, bold=True, color=RGB_TEAL)
        add_text_box(s6, x + Inches(0.22), Inches(4.12), Inches(2.45), Inches(2.1),
                     desc, font_name=FONT_SANS, font_size=15.5, color=RGB_BODY, line_spacing=1.28)
        if i > 0:
            add_vline(s6, x, Inches(2.82), Inches(3.45))

    add_text_box(s6, Inches(0.75), Inches(6.55), Inches(10.0), Inches(0.32),
                 "Reusable files include main.tf, variables.tf, and security_groups.tf.",
                 font_name=FONT_SANS, font_size=13, italic=True, color=RGB_BODY)

    # =========================================================================
    # SLIDE 7 — CONFIGURATION MANAGEMENT
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_slide_header(
        s7,
        "CONFIGURATION MANAGEMENT",
        "Ansible converts a fresh\nserver into a working release",
        page_num="07", title_size=34, gold_bar_top=Inches(2.15)
    )

    grid_s7 = [
        ("01", "SSH", "Connect and install\nsystem packages."),
        ("02", "Dependencies", "Install the\nPython runtime\ndependencies."),
        ("03", "Pull code", "Clone the\nrequired GitHub\nrevision."),
        ("04", "Virtual\nenvironment", "Create the\napplication venv."),
        ("05", "Environment", "Load environment\nvariables."),
        ("06", "Prepare", "Run migrations\nand collect\nstatic files."),
        ("07", "Gunicorn", "Start the\nsystemd service."),
        ("08", "Nginx", "Verify the\napplication\nresponse."),
    ]
    # Center horizontal hairline + 3 vertical hairlines matching Slide 7
    add_hline(s7, Inches(0.75), Inches(4.68), Inches(11.83), color=RGB_GRAY_LINE, thickness=Inches(0.015))
    for i in range(1, 4):
        add_vline(s7, Inches(0.75) + i * col_w, Inches(2.60), Inches(4.10), color=RGB_GRAY_LINE, thickness=Inches(0.014))

    for idx, (num, head, desc) in enumerate(grid_s7):
        row = idx // 4
        col = idx % 4
        x = Inches(0.75) + col * col_w
        y = Inches(2.65) if row == 0 else Inches(4.92)

        add_num_box(s7, x + Inches(0.18), y, num, width=Inches(0.56), height=Inches(0.42), font_size=15)
        add_text_box(s7, x + Inches(0.90), y - Inches(0.02), Inches(1.90), Inches(0.65),
                     head, font_name=FONT_SERIF, font_size=17, bold=True, color=RGB_TEAL, line_spacing=1.1)
        desc_y = y + (Inches(0.62) if "\n" in head else Inches(0.42))
        add_text_box(s7, x + Inches(0.90), desc_y, Inches(1.90), Inches(1.15),
                     desc, font_name=FONT_SANS, font_size=15, color=RGB_BODY, line_spacing=1.24)

    # =========================================================================
    # SLIDE 8 — DEPLOYMENT WORKFLOW
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_slide_header(
        s8,
        "DEPLOYMENT WORKFLOW",
        "The deployment workflow removes\nmanual server intervention",
        page_num="08", title_size=34, gold_bar_top=Inches(2.15)
    )

    grid_s8 = [
        ("01", "Commit", "Developer pushes code."),
        ("02", "GitHub", "CI triggers the pipeline."),
        ("03", "Provision", "Terraform updates AWS."),
        ("04", "Configure", "Ansible connects over\nSSH."),
        ("05", "Prepare", "Dependencies,\nenvironment,\nmigrations."),
        ("06", "Reload", "Gunicorn reloads the\nrelease."),
        ("07", "Verify", "Tests check the service."),
        ("08", "Serve", "Nginx serves live traffic."),
    ]
    for idx, (num, head, desc) in enumerate(grid_s8):
        row = idx // 4
        col = idx % 4
        x = Inches(0.75) + col * col_w
        y = Inches(2.58) if row == 0 else Inches(4.78)
        add_num_box(s8, x, y, num, width=Inches(0.56), height=Inches(0.42), font_size=15)
        add_text_box(s8, x, y + Inches(0.58), Inches(2.55), Inches(0.42),
                     head, font_name=FONT_SERIF, font_size=18, bold=True, color=RGB_TEAL)
        add_text_box(s8, x, y + Inches(1.02), Inches(2.60), Inches(1.05),
                     desc, font_name=FONT_SANS, font_size=15.5, color=RGB_BODY, line_spacing=1.25)

    # =========================================================================
    # SLIDE 9 — OBSERVABILITY (EXACT 4-QUADRANT CYCLE DIAGRAM)
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_slide_header(
        s9,
        "OBSERVABILITY",
        "Nagios: observe, alert, recover",
        page_num="09", title_size=34, gold_bar_top=Inches(1.62)
    )

    # Circular 4-Chevron Ring in center-left
    s9.shapes.add_picture(os.path.join(ASSET_DIR, "cycle_ring.png"),
                          Inches(2.52), Inches(2.96), width=Inches(2.40), height=Inches(2.40))

    # Top-left: Observe
    add_text_box(s9, Inches(0.75), Inches(2.26), Inches(1.65), Inches(0.36),
                 "Observe", font_name=FONT_SERIF, font_size=16.5, bold=True, color=RGB_INK, align=PP_ALIGN.RIGHT)
    add_text_box(s9, Inches(0.75), Inches(2.66), Inches(1.65), Inches(1.30),
                 "Nagios Core\nschedules\nchecks\nthrough\nNRPE.",
                 font_name=FONT_SANS, font_size=14.5, color=RGB_BODY, align=PP_ALIGN.RIGHT, line_spacing=1.25)

    # Top-right: Compare
    add_text_box(s9, Inches(5.00), Inches(2.42), Inches(1.65), Inches(0.36),
                 "Compare", font_name=FONT_SERIF, font_size=16.5, bold=True, color=RGB_INK, align=PP_ALIGN.LEFT)
    add_text_box(s9, Inches(5.00), Inches(2.82), Inches(1.65), Inches(1.25),
                 "Results\nmeasured\nagainst\nthresholds.",
                 font_name=FONT_SANS, font_size=14.5, color=RGB_BODY, align=PP_ALIGN.LEFT, line_spacing=1.25)

    # Bottom-left: Recover
    add_text_box(s9, Inches(0.75), Inches(4.58), Inches(1.65), Inches(0.36),
                 "Recover", font_name=FONT_SERIF, font_size=16.5, bold=True, color=RGB_INK, align=PP_ALIGN.RIGHT)
    add_text_box(s9, Inches(0.75), Inches(4.98), Inches(1.65), Inches(1.25),
                 "Restart\nservice, then\nverify\nRECOVERY.",
                 font_name=FONT_SANS, font_size=14.5, color=RGB_BODY, align=PP_ALIGN.RIGHT, line_spacing=1.25)

    # Bottom-right: Alert
    add_text_box(s9, Inches(5.00), Inches(4.58), Inches(1.65), Inches(0.36),
                 "Alert", font_name=FONT_SERIF, font_size=16.5, bold=True, color=RGB_INK, align=PP_ALIGN.LEFT)
    add_text_box(s9, Inches(5.00), Inches(4.98), Inches(1.65), Inches(1.25),
                 "Threshold\nbreaches\ntrigger\nCRITICAL.",
                 font_name=FONT_SANS, font_size=14.5, color=RGB_BODY, align=PP_ALIGN.LEFT, line_spacing=1.25)

    # Right Half: Nine operational health checks
    add_text_box(s9, Inches(6.90), Inches(2.26), Inches(5.6), Inches(0.45),
                 "Nine operational health checks", font_name=FONT_SERIF, font_size=21, bold=True, color=RGB_TEAL)

    add_text_box(s9, Inches(6.90), Inches(2.78), Inches(2.6), Inches(0.68),
                 "Infrastructure\nchecks", font_name=FONT_SERIF, font_size=16.5, bold=True, color=RGB_TEAL, line_spacing=1.15)
    add_text_box(s9, Inches(6.90), Inches(3.52), Inches(2.6), Inches(0.95),
                 "CPU, RAM, disk, ping,\nSSH", font_name=FONT_SANS, font_size=15, color=RGB_BODY, line_spacing=1.3)

    add_text_box(s9, Inches(9.90), Inches(2.78), Inches(2.65), Inches(0.40),
                 "Service checks", font_name=FONT_SERIF, font_size=16.5, bold=True, color=RGB_TEAL)
    add_text_box(s9, Inches(9.90), Inches(3.26), Inches(2.65), Inches(0.95),
                 "HTTP, Django response,\nNginx, Gunicorn", font_name=FONT_SANS, font_size=15, color=RGB_BODY, line_spacing=1.3)

    # =========================================================================
    # SLIDE 10 — SECURITY + RELIABILITY
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_slide_header(
        s10,
        "SECURITY + RELIABILITY",
        "Security and reliability are\nbuilt into the deployment model",
        page_num=None, title_size=34, gold_bar_top=Inches(2.15)
    )

    cols_s10 = [
        ("icon_globe_leaf.png", "Keep configuration\noutside source",
         "SECRET_KEY, DEBUG, and\nALLOWED_HOSTS stay in\nenvironment-based\nconfiguration.",
         "8", "ACADEMIC SUB-SYSTEMS"),
        ("icon_key.png", "Constrain access",
         "Use SSH key authentication and\nnarrowly scoped AWS security\ngroups.",
         "<2 min", "TERRAFORM PROVISION / TEARDOWN"),
        ("icon_deploy.png", "Control change",
         "Systemd isolation, repeatable\nplaybooks, and controlled\nreloads reduce configuration\ndrift and support zero-\ndowntime redeployment.",
         "9", "OPERATIONAL HEALTH CHECKS"),
    ]
    col3_w = Inches(3.94)
    for i, (icon_f, head, desc, stat_val, stat_lbl) in enumerate(cols_s10):
        x = Inches(0.75) + i * col3_w
        s10.shapes.add_picture(os.path.join(ASSET_DIR, icon_f), x + Inches(0.24), Inches(2.50),
                               width=Inches(0.62), height=Inches(0.62))
        add_text_box(s10, x + Inches(0.24), Inches(3.28), Inches(3.35), Inches(0.75),
                     head, font_name=FONT_SERIF, font_size=17.5, bold=True, color=RGB_TEAL, line_spacing=1.15)
        desc_y = Inches(4.08) if "\n" in head else Inches(3.74)
        add_text_box(s10, x + Inches(0.24), desc_y, Inches(3.45), Inches(1.80),
                     desc, font_name=FONT_SANS, font_size=15, color=RGB_BODY, line_spacing=1.25)

        if i > 0:
            add_vline(s10, x, Inches(2.52), Inches(3.15))

        # Big KPI callout at bottom
        add_text_box(s10, x, Inches(5.90), col3_w, Inches(0.65),
                     stat_val, font_name=FONT_SERIF, font_size=36, bold=True, color=RGB_INK, align=PP_ALIGN.CENTER)
        add_text_box(s10, x, Inches(6.62), col3_w, Inches(0.32),
                     stat_lbl, font_name=FONT_SANS, font_size=10.5, color=RGB_OCHRE, align=PP_ALIGN.CENTER)

    prs.save(output_path)
    print(f"Presentation saved successfully: {output_path} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    output_file = "/Users/omprakashkewatiya/Desktop/LMS(Django)/EduTrack_LMS_DevOps_Presentation.pptx"
    create_presentation(output_file)
