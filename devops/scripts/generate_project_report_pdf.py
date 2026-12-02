#!/usr/bin/env python3
"""
Generate the complete Lovely Professional University Project Report PDF
for EduTrack: Cloud-Automated Smart Learning Management System,
matching the exact structure, visual formatting, typography, color-coded
diagrams, tables, and page numbering of the supplied university template.
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, Preformatted, Image as RLImage, KeepTogether
)
from reportlab.pdfgen import canvas


ASSET_DIR = "/tmp/edutrack_report_assets"
PROJECT_TITLE_SHORT = "EDUTRACK: SMART LEARNING MANAGEMENT SYSTEM"


def register_fonts():
    """Register Georgia serif fonts from macOS system fonts for crisp academic output."""
    font_dir = "/System/Library/Fonts/Supplemental"
    georgia_reg = os.path.join(font_dir, "Georgia.ttf")
    georgia_bold = os.path.join(font_dir, "Georgia Bold.ttf")
    georgia_ital = os.path.join(font_dir, "Georgia Italic.ttf")
    georgia_bi = os.path.join(font_dir, "Georgia Bold Italic.ttf")

    if all(os.path.exists(p) for p in [georgia_reg, georgia_bold, georgia_ital, georgia_bi]):
        pdfmetrics.registerFont(TTFont("Georgia", georgia_reg))
        pdfmetrics.registerFont(TTFont("Georgia-Bold", georgia_bold))
        pdfmetrics.registerFont(TTFont("Georgia-Italic", georgia_ital))
        pdfmetrics.registerFont(TTFont("Georgia-BoldItalic", georgia_bi))
        pdfmetrics.registerFontFamily(
            "Georgia",
            normal="Georgia",
            bold="Georgia-Bold",
            italic="Georgia-Italic",
            boldItalic="Georgia-BoldItalic",
        )
        return "Georgia", "Georgia-Bold", "Georgia-Italic"
    return "Times-Roman", "Times-Bold", "Times-Italic"


def create_lpu_logo():
    """Create a crisp monochrome Lovely Professional University emblem matching the cover page."""
    os.makedirs(ASSET_DIR, exist_ok=True)
    logo_path = os.path.join(ASSET_DIR, "lpu_logo.png")

    w, h = 1100, 320
    img = Image.new("RGBA", (w, h), (255, 255, 255, 255))
    d = ImageDraw.Draw(img)

    ink = (45, 45, 45, 255)
    gray_box = (115, 115, 115, 255)

    # Top and bottom double border bars
    d.rectangle([20, 12, w - 20, 18], fill=ink)
    d.rectangle([20, 24, w - 20, 27], fill=ink)
    d.rectangle([20, h - 27, w - 20, h - 24], fill=ink)
    d.rectangle([20, h - 18, w - 20, h - 12], fill=ink)

    # Vertical divider between circular seal and text
    d.line([360, 28, 360, h - 28], fill=ink, width=4)

    # Circular University Seal on the left
    cx, cy = 190, h // 2
    r_outer = 115
    r_inner = 78
    d.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], outline=ink, width=4)
    d.ellipse([cx - r_inner, cy - r_inner, cx + r_inner, cy + r_inner], outline=ink, width=3)

    # Sunburst rays inside inner circle
    for deg in range(195, 355, 22):
        rad = math.radians(deg)
        x1 = cx + 18 * math.cos(rad)
        y1 = (cy + 38) + 18 * math.sin(rad)
        x2 = cx + 74 * math.cos(rad)
        y2 = (cy + 38) + 74 * math.sin(rad)
        d.line([x1, y1, x2, y2], fill=ink, width=7)
    d.arc([cx - 32, cy + 12, cx + 32, cy + 68], start=180, end=360, fill=ink, width=5)
    d.line([cx - 58, cy + 42, cx + 58, cy + 42], fill=ink, width=4)

    try:
        seal_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 16)
        big_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 52)
    except Exception:
        seal_font = ImageFont.load_default()
        big_font = ImageFont.load_default()

    d.text((cx - 60, cy - 102), "LOVELY PROF. UNIV.", fill=ink, font=seal_font)
    d.text((cx - 52, cy + 84), "PUNJAB (INDIA)", fill=ink, font=seal_font)

    # Right side: [L] OVELY / [P] ROFESSIONAL / [U] NIVERSITY
    rows = [("L", "OVELY"), ("P", "ROFESSIONAL"), ("U", "NIVERSITY")]
    start_y = 48
    for idx, (initial, rest) in enumerate(rows):
        ry = start_y + idx * 78
        # Square gray box for first letter
        d.rectangle([395, ry, 455, ry + 60], fill=gray_box, outline=ink, width=3)
        d.text((409, ry + 4), initial, fill=(255, 255, 255, 255), font=big_font)
        d.text((472, ry + 4), rest, fill=ink, font=big_font)

    img_resized = img.resize((550, 160), Image.Resampling.LANCZOS)
    img_resized.save(logo_path, "PNG")
    return logo_path


class ReportCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_header_footer()
            super().showPage()
        super().save()

    def draw_header_footer(self):
        self.saveState()
        # Top-right header matching reference
        self.setFont("Times-Italic", 8.5)
        self.setFillColor(colors.HexColor("#111827"))
        self.drawRightString(A4[0] - 62, A4[1] - 42, PROJECT_TITLE_SHORT)

        # Bottom-center footer: Lovely Professional University | <page>
        self.setFont("Times-Roman", 10)
        self.setFillColor(colors.HexColor("#111827"))
        footer_text = f"Lovely Professional University  |  {self._pageNumber}"
        self.drawCentredString(A4[0] / 2.0, 40, footer_text)
        self.restoreState()


def build_report_pdf(output_path):
    SERIF, SERIF_BOLD, SERIF_ITALIC = register_fonts()
    SANS_BOLD = "Helvetica-Bold"
    MONO = "Courier"
    logo_path = create_lpu_logo()

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        leftMargin=68,
        rightMargin=68,
        topMargin=68,
        bottomMargin=66,
    )

    BLUE_HEAD = colors.HexColor("#2F5597")
    INK = colors.HexColor("#111827")
    BORDER = colors.HexColor("#4B5563")

    styles = getSampleStyleSheet()

    cover_title = ParagraphStyle(
        "CoverTitle", parent=styles["Normal"], fontName=SERIF_BOLD,
        fontSize=17, leading=22, textColor=INK, alignment=TA_CENTER, spaceAfter=8
    )
    cover_sub = ParagraphStyle(
        "CoverSub", parent=styles["Normal"], fontName=SERIF_BOLD,
        fontSize=12, leading=16, textColor=INK, alignment=TA_CENTER, spaceAfter=8
    )
    cover_proj = ParagraphStyle(
        "CoverProj", parent=styles["Normal"], fontName=SERIF_BOLD,
        fontSize=16, leading=21, textColor=INK, alignment=TA_CENTER, spaceAfter=10
    )
    cover_norm = ParagraphStyle(
        "CoverNorm", parent=styles["Normal"], fontName=SERIF,
        fontSize=11.5, leading=16, textColor=INK, alignment=TA_CENTER, spaceAfter=6
    )
    cover_bold = ParagraphStyle(
        "CoverBold", parent=styles["Normal"], fontName=SERIF_BOLD,
        fontSize=12, leading=16, textColor=INK, alignment=TA_CENTER, spaceAfter=6
    )

    h1_center = ParagraphStyle(
        "H1Center", parent=styles["Normal"], fontName=SANS_BOLD,
        fontSize=14.5, leading=19, textColor=BLUE_HEAD, alignment=TA_CENTER,
        spaceBefore=4, spaceAfter=14, keepWithNext=True
    )
    h2_blue = ParagraphStyle(
        "H2Blue", parent=styles["Normal"], fontName=SANS_BOLD,
        fontSize=12, leading=16, textColor=BLUE_HEAD, alignment=TA_LEFT,
        spaceBefore=12, spaceAfter=5, keepWithNext=True
    )
    h3_blue = ParagraphStyle(
        "H3Blue", parent=styles["Normal"], fontName=SANS_BOLD,
        fontSize=10.8, leading=14, textColor=BLUE_HEAD, alignment=TA_LEFT,
        spaceBefore=8, spaceAfter=4, keepWithNext=True
    )
    body = ParagraphStyle(
        "Body", parent=styles["Normal"], fontName=SERIF,
        fontSize=10.5, leading=15, textColor=INK, alignment=TA_JUSTIFY,
        spaceAfter=8
    )
    body_left = ParagraphStyle(
        "BodyLeft", parent=body, alignment=TA_LEFT
    )
    bullet = ParagraphStyle(
        "Bullet", parent=styles["Normal"], fontName=SERIF,
        fontSize=10.5, leading=14.5, textColor=INK, alignment=TA_LEFT,
        leftIndent=18, firstLineIndent=-12, spaceAfter=4
    )
    code_style = ParagraphStyle(
        "CodeStyle", parent=styles["Normal"], fontName=MONO,
        fontSize=9, leading=12.5, textColor=INK, leftIndent=18, spaceAfter=8
    )
    th_style = ParagraphStyle(
        "TH", parent=styles["Normal"], fontName=SERIF_BOLD,
        fontSize=9.5, leading=12.5, textColor=INK
    )
    td_style = ParagraphStyle(
        "TD", parent=styles["Normal"], fontName=SERIF,
        fontSize=9.3, leading=12.5, textColor=INK
    )
    diag_cell = ParagraphStyle(
        "DiagCell", parent=styles["Normal"], fontName=SERIF_BOLD,
        fontSize=9.5, leading=12.5, textColor=INK, alignment=TA_CENTER
    )
    diag_cell_plain = ParagraphStyle(
        "DiagCellPlain", parent=styles["Normal"], fontName=SERIF,
        fontSize=9.5, leading=12.5, textColor=INK, alignment=TA_CENTER
    )

    def make_table(data, col_widths, header_row=True):
        t = Table(data, colWidths=col_widths, repeatRows=1 if header_row else 0)
        style_cmds = [
            ("GRID", (0, 0), (-1, -1), 0.75, BORDER),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ]
        if header_row:
            style_cmds.append(("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#F3F4F6")))
        t.setStyle(TableStyle(style_cmds))
        return t

    story = []

    # =========================================================================
    # PAGE 1 — COVER PAGE
    # =========================================================================
    story.append(Spacer(1, 24))
    story.append(Paragraph("PROJECT REPORT", cover_title))
    story.append(Paragraph("ON", cover_sub))
    story.append(Paragraph("EDUTRACK: CLOUD-AUTOMATED SMART LEARNING<br/>MANAGEMENT SYSTEM", cover_proj))
    story.append(Paragraph("(Project Term: June-Dec 2026)", cover_norm))
    story.append(Spacer(1, 4))
    story.append(Paragraph("Submitted by", cover_bold))
    story.append(Paragraph("Om Prakash Kewatiya", cover_bold))
    story.append(Paragraph("Registration Number: 12316999", cover_norm))
    story.append(Paragraph("Course Code: INT-333", cover_norm))
    story.append(Spacer(1, 4))
    story.append(Paragraph("Under the Guidance Of", cover_bold))
    story.append(Paragraph("Dr. Harpreet Kaur", cover_bold))
    story.append(Spacer(1, 4))
    story.append(Paragraph("SCHOOL OF COMPUTER SCIENCE AND ENGINEERING", cover_bold))
    story.append(Paragraph("LOVELY PROFESSIONAL UNIVERSITY", cover_bold))
    story.append(Paragraph("PHAGWARA, PUNJAB", cover_bold))
    story.append(Spacer(1, 34))
    logo_img = RLImage(logo_path, width=3.9 * inch, height=1.13 * inch)
    logo_img.hAlign = "CENTER"
    story.append(logo_img)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 2 — DECLARATION
    # =========================================================================
    story.append(Paragraph("DECLARATION", h1_center))
    story.append(Paragraph(
        "I hereby declare that the project work entitled “EduTrack: Cloud-Automated Smart Learning Management "
        "System” is an authentic record of my own work carried out as part of the academic requirements for the "
        "award of the B.Tech degree in Computer Science And Engineering from Lovely Professional University, "
        "Phagwara, under the guidance of Dr. Harpreet Kaur, during June to December 2026.",
        body
    ))
    story.append(Paragraph(
        "The work presented in this report describes the design, implementation, cloud deployment, and live "
        "monitoring of a Django-based Learning Management System supported by Terraform, Ansible, AWS EC2, "
        "Nginx, Gunicorn, and Nagios Core. The information furnished in this report is based on the work "
        "performed for this project.",
        body
    ))
    story.append(Paragraph(
        "I further declare that this work, in whole or in part, has not been submitted to any other university "
        "or institution for the award of any degree or diploma.",
        body
    ))
    story.append(Spacer(1, 18))
    story.append(Paragraph(
        "Name of Student: Om Prakash Kewatiya<br/>"
        "Registration Number: 12316999<br/>"
        "Signature of Student: OM PRAKASH KEWATIYA<br/>"
        "Date: 02/12/2026",
        body_left
    ))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 3 — CERTIFICATE
    # =========================================================================
    story.append(Paragraph("CERTIFICATE", h1_center))
    story.append(Paragraph(
        "This is to certify that the declaration statement made by the student is correct to the best of my "
        "knowledge and belief. He has completed this Project under my guidance and supervision. The present "
        "work is the result of his original investigation, effort and study. No part of the work has ever been "
        "submitted for any other degree at any University. The Project is fit for the submission and partial "
        "fulfillment of the conditions for the award of B.Tech Degree in Computer Science and Engineering "
        "from Lovely Professional University, Phagwara.",
        body
    ))
    story.append(Spacer(1, 56))
    story.append(Paragraph(
        "Signature and Name of the Mentor<br/><br/>"
        "Dr. Harpreet Kaur<br/><br/>"
        "School of Computer Science and Engineering,<br/><br/>"
        "Lovely Professional University,<br/><br/>"
        "Phagwara, Punjab.<br/><br/>"
        "Date : 02/12/2026",
        body_left
    ))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 4 — ACKNOWLEDGEMENT
    # =========================================================================
    story.append(Paragraph("ACKNOWLEDGEMENT", h1_center))
    story.append(Paragraph(
        "I express my sincere gratitude to Lovely Professional University and the School of Computer Science "
        "and Engineering for providing the academic environment and resources required to undertake this "
        "project.",
        body
    ))
    story.append(Paragraph(
        "I am grateful to my faculty mentor, Dr. Harpreet Kaur, for guidance, feedback, and encouragement "
        "throughout the project. I also acknowledge the support of faculty members and peers whose suggestions "
        "helped me understand and apply concepts related to cloud infrastructure provisioning, configuration "
        "automation, reverse proxy deployment, and proactive service monitoring.",
        body
    ))
    story.append(Paragraph(
        "Finally, I would like to thank my family and everyone who supported me during the completion of this "
        "project.",
        body
    ))
    story.append(Spacer(1, 14))
    story.append(Paragraph("OM PRAKASH KEWATIYA", body_left))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 5 — TABLE OF CONTENTS
    # =========================================================================
    story.append(Paragraph("TABLE OF CONTENTS", h1_center))
    toc_entries = [
        ("Declaration", "i"),
        ("Certificate", "ii"),
        ("Acknowledgement", "iii"),
        ("Table of Contents", "iv"),
        ("1. INTRODUCTION", "6"),
        ("2. SCOPE OF THE STUDY (PROBLEM STATEMENT)", "7"),
        ("3. EXISTING SYSTEM", "8"),
        ("4. PROBLEM ANALYSIS", "9"),
        ("5. SOFTWARE REQUIREMENT ANALYSIS", "10"),
        ("6. DESIGN", "12"),
        ("7. TESTING", "15"),
        ("8. IMPLEMENTATION", "16"),
        ("9. PROJECT LEGACY", "17"),
        ("11. SOURCE CODE / SYSTEM SNAPSHOTS", "18"),
        ("12. BIBLIOGRAPHY", "19"),
    ]
    toc_style = ParagraphStyle("TOC", parent=body_left, fontSize=10.5, leading=15, spaceAfter=0)
    toc_num_style = ParagraphStyle("TOCNum", parent=toc_style, alignment=2)
    toc_rows = [[Paragraph(lbl, toc_style), Paragraph(pg, toc_num_style)] for lbl, pg in toc_entries]
    t_toc = Table(toc_rows, colWidths=[5.8 * inch, 0.6 * inch])
    t_toc.setStyle(TableStyle([
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("LINEBELOW", (0, 0), (-1, -1), 0.3, colors.HexColor("#E5E7EB")),
    ]))
    story.append(t_toc)
    story.append(Spacer(1, 10))
    story.append(Paragraph(
        "Note: Page references are indicative and correspond to the rendered document sections.",
        body_left
    ))
    story.append(PageBreak())

    # =========================================================================
    # 1. INTRODUCTION
    # =========================================================================
    story.append(Paragraph("1. INTRODUCTION", h1_center))
    story.append(Paragraph("1.1. Background", h2_blue))
    story.append(Paragraph(
        "Modern software delivery involves more than writing application code. Applications must be packaged "
        "consistently, deployed to reliable cloud infrastructure, configured securely, monitored continuously "
        "after deployment, and updated with minimal manual effort. DevOps combines development and operations "
        "practices through automation, repeatability, collaboration, and continuous feedback.",
        body
    ))
    story.append(Paragraph(
        "This project implements EduTrack, a Python Django-based Smart Learning Management System (LMS), "
        "paired with an automated cloud deployment and monitoring workflow on Amazon Web Services (AWS). "
        "The application unifies Courses, Quizzes, Assignments, Academics, Hostels, and Fees into one platform. "
        "Terraform provisions AWS EC2 infrastructure, Ansible automates server configuration and deployment "
        "of Gunicorn and Nginx over SSH, and Nagios Core with NRPE continuously monitors server health.",
        body
    ))

    story.append(Paragraph("1.2. Project Objectives", h2_blue))
    for obj in [
        "Develop a modular Python Django LMS covering 8 academic subsystems: Accounts, Courses, Quizzes, Assignments, Academics, Hostels, Fees, and Analytics Dashboard.",
        "Provision isolated AWS EC2 virtual machines and least-privilege Security Groups declaratively using Terraform in the ap-south-1 (Mumbai) region.",
        "Automate agentless server configuration, dependency setup, database migrations, and static asset collection using idempotent Ansible playbooks.",
        "Deploy the application cleanly behind an Nginx reverse proxy and a Gunicorn systemd WSGI service bound exclusively to 127.0.0.1:8000.",
        "Deploy Nagios Core 4.4 and NRPE on a separate monitoring EC2 instance to track 17 operational and infrastructure health checks continuously.",
        "Verify production deployment through HTTP checks, socket binding inspection, and live outage/recovery chaos testing.",
    ]:
        story.append(Paragraph(f"•  {obj}", bullet))

    story.append(Paragraph("1.3. Project Overview", h2_blue))
    story.append(Paragraph(
        "The solution follows a Control Node and Managed Nodes architecture. A single local machine acts as the "
        "central Control Node hosting the project repository, Terraform, Ansible, AWS CLI, and SSH private key "
        "(edutrack-key.pem). Two separate AWS EC2 t3.micro Ubuntu 22.04 instances act as agentless Managed Nodes: "
        "an Application Server (edutrack-lms-app-server) running Nginx, Gunicorn, Django LMS, and the NRPE agent, "
        "and a dedicated Monitoring Server (edutrack-lms-monitoring-server) running Nagios Core and Apache.",
        body
    ))

    story.append(Paragraph("1.4. Organization of the Report", h2_blue))
    story.append(Paragraph(
        "The report follows the supplied university structure: scope, existing-system analysis, feasibility and "
        "planning, requirements, system design, testing, implementation, project legacy, source-code or system "
        "evidence, and bibliography.",
        body
    ))

    # =========================================================================
    # 2. SCOPE OF THE STUDY (PROBLEM STATEMENT)
    # =========================================================================
    story.append(Paragraph("2. SCOPE OF THE STUDY (PROBLEM STATEMENT)", h1_center))
    story.append(Paragraph("2.1. Problem Statement", h2_blue))
    story.append(Paragraph(
        "Educational institutions often rely on fragmented campus tools alongside manually deployed servers. "
        "A manually deployed web application requires repeated server setup, package installation, file transfer, "
        "and manual verification. These manual steps cause configuration drift, human error, inconsistent "
        "environments, and silent service crashes during peak examination and fee submission windows.",
        body
    ))
    story.append(Paragraph(
        "This project addresses both challenges by unifying student and faculty workflows inside EduTrack LMS "
        "while automating cloud provisioning (Terraform), repeatable configuration enforcement (Ansible), "
        "secure WSGI/reverse-proxy serving (Gunicorn + Nginx), and proactive 24/7 health monitoring (Nagios Core).",
        body
    ))

    story.append(Paragraph("2.2. Scope", h2_blue))
    for sc in [
        "Provisioning two isolated AWS EC2 instances and security firewalls in ap-south-1 using Terraform and AWS CLI.",
        "Managing one central local Control Node for agentless SSH orchestration across both AWS Managed Nodes.",
        "Running EduTrack Django 6.1 LMS in production mode (DEBUG=False) with Gunicorn workers behind an Nginx reverse proxy.",
        "Serving static CSS/JS files directly via Nginx and persisting academic records in SQLite with automated migrations.",
        "Monitoring CPU, RAM, Disk, Ping, SSH, HTTP, Django response, Nginx processes, and Gunicorn processes via Nagios and NRPE.",
        "Maintaining all secrets outside version control using .env templates and gitignored configuration files.",
    ]:
        story.append(Paragraph(f"•  {sc}", bullet))

    story.append(Paragraph("2.3. Out of Scope", h2_blue))
    for oos in [
        "Container orchestration using Docker or Kubernetes; the deployment uses lightweight Linux VMs and systemd.",
        "Multi-region deployment, Application Load Balancer (ALB), and multi-node horizontal auto-scaling.",
        "Migration from SQLite to managed Amazon RDS PostgreSQL or offloading media files to Amazon S3.",
        "Custom domain registration (Route 53) and automated HTTPS SSL/TLS certificate issuance via Let's Encrypt.",
        "External online payment gateway integration (e.g., Razorpay/Stripe) for live financial fee settlement.",
    ]:
        story.append(Paragraph(f"•  {oos}", bullet))

    story.append(Paragraph("2.4. Expected Outcomes", h2_blue))
    story.append(Paragraph(
        "The expected outcome is a live, browser-accessible EduTrack LMS portal running on the application EC2 "
        "public IP over HTTP port 80, reproducible Terraform infrastructure scripts, idempotent Ansible playbooks "
        "capable of zero-manual-intervention redeployment, and a live Nagios monitoring dashboard confirming "
        "healthy HTTP 200 and system resource status across all 17 monitored checks.",
        body
    ))

    # =========================================================================
    # 3. EXISTING SYSTEM
    # =========================================================================
    story.append(Paragraph("3. EXISTING SYSTEM", h1_center))
    story.append(Paragraph("3.1. Introduction", h2_blue))
    story.append(Paragraph(
        "In a manual deployment model, an operator launches a virtual machine via the cloud console, configures "
        "firewall rules manually, connects over SSH, installs Python and system packages by hand, copies project "
        "files, starts Django's single-threaded development server (runserver), and verifies pages manually. "
        "While acceptable for local testing, this approach cannot be repeated reliably across deployments.",
        body
    ))

    story.append(Paragraph("3.2. Existing Software", h2_blue))
    t_exist = make_table(
        [
            [Paragraph("Software / Tool", th_style), Paragraph("Role", th_style)],
            [Paragraph("Linux / Ubuntu Server", td_style), Paragraph("Operating system for hosting the application.", td_style)],
            [Paragraph("SSH", td_style), Paragraph("Manual remote administration of the server.", td_style)],
            [Paragraph("Python and Django runserver", td_style), Paragraph("Development web server without production concurrency.", td_style)],
            [Paragraph("Manual shell commands", td_style), Paragraph("Ad-hoc dependency setup, file copy, and process startup.", td_style)],
            [Paragraph("Browser / curl", td_style), Paragraph("Manual page checking with no continuous failure alerting.", td_style)],
        ],
        [2.3 * inch, 4.1 * inch],
    )
    story.append(t_exist)
    story.append(Spacer(1, 8))
    story.append(Paragraph(
        "The proposed system retains Python, Django, and Ubuntu Server but integrates them with Infrastructure as "
        "Code, agentless configuration management, Gunicorn/Nginx production serving, and Nagios monitoring.",
        body
    ))

    story.append(Paragraph("3.3. DFD for Present System", h2_blue))
    story.append(Paragraph(
        "In the manual system, the developer directly provisions and configures the server. The browser connects "
        "directly to a development port, and service status is verified manually without automated telemetry.",
        body
    ))
    story.append(Paragraph(
        "Developer / Operator  ->  Manual server setup  ->  Copy Django project files<br/>"
        "Browser / curl  <-  Django runserver running manually on server",
        code_style
    ))

    story.append(Paragraph("3.4. Limitations of the Existing System", h2_blue))
    for lim in [
        "Server configuration depends heavily on undocumented manual SSH commands.",
        "Recreating a failed environment requires repeating every setup step from scratch.",
        "Configuration drift occurs when runtime packages or settings change unevenly across machines.",
        "No proactive alerting exists if Gunicorn or web services crash during peak student usage.",
        "Infrastructure architecture and security group changes are not tracked in version control.",
    ]:
        story.append(Paragraph(f"•  {lim}", bullet))

    story.append(Paragraph("3.5. What Is New in the System to Be Developed", h2_blue))
    story.append(Paragraph(
        "The proposed system declares AWS infrastructure in Terraform, automates server setup and zero-downtime "
        "redeployment through Ansible playbooks, enforces localhost WSGI isolation behind Nginx, and installs "
        "Nagios Core + NRPE on a separate EC2 instance for continuous fault-isolated observability.",
        body
    ))

    # =========================================================================
    # 4. PROBLEM ANALYSIS
    # =========================================================================
    story.append(Paragraph("4. PROBLEM ANALYSIS", h1_center))
    story.append(Paragraph("4.1. Product Definition", h2_blue))
    story.append(Paragraph(
        "The product is EduTrack, a full-stack Smart Learning Management System backed by an automated AWS DevOps "
        "delivery pipeline. User-facing modules include Accounts, Courses, Quizzes, Assignments, Academics, Hostels, "
        "Fees, and Analytics. Operational components include a local Control Node, two AWS EC2 instances, Terraform "
        "HCL scripts, Ansible inventory and playbooks, Gunicorn/Nginx configs, and Nagios monitoring definitions.",
        body
    ))

    story.append(Paragraph("4.2. Feasibility Analysis", h2_blue))
    story.append(Paragraph("4.2.1. Technical Feasibility", h3_blue))
    story.append(Paragraph(
        "The project uses proven open-source technologies with well-documented interfaces. Django 6.1 and Gunicorn "
        "serve dynamic LMS requests; Nginx handles reverse proxying and static assets; Terraform provisions AWS "
        "compute and networking; Ansible configures remote hosts over SSH; and Nagios Core + NRPE tracks health.",
        body
    ))
    story.append(Paragraph("4.2.2. Economic Feasibility", h3_blue))
    story.append(Paragraph(
        "The architecture is cost-effective for academic demonstration because it uses only two t3.micro EC2 "
        "instances and keeps the Control Node on the local Mac instead of paying for a third cloud server. Costs "
        "relate to EC2 runtime, 20 GB gp2 EBS volumes, and public IPv4 usage. Stopping or running terraform destroy "
        "eliminates ongoing compute charges cleanly.",
        body
    ))
    story.append(Paragraph("4.2.3. Operational Feasibility", h3_blue))
    story.append(Paragraph(
        "The entire system is operated via simple CLI scripts, Ansible commands, and browser dashboards. Ansible "
        "provides an idempotent deployment entry point, while Nagios Web UI and Django endpoints confirm runtime "
        "health. Operations require valid AWS credentials, the edutrack-key.pem private key, and updated inventory IPs.",
        body
    ))
    story.append(Paragraph("4.2.4. Schedule Feasibility", h3_blue))
    story.append(Paragraph(
        "Work is divided into seven sequential phases: LMS inspection, production hardening, Terraform provisioning, "
        "Ansible deployment, Nagios monitoring setup, end-to-end verification, and documentation. Each stage is "
        "independently validated before progressing to the next.",
        body
    ))

    story.append(Paragraph("4.3. Project Plan", h2_blue))
    t_plan = make_table(
        [
            [Paragraph("Phase", th_style), Paragraph("Activities", th_style), Paragraph("Deliverable", th_style)],
            [Paragraph("Requirements & LMS", td_style), Paragraph("Build and test 8 Django LMS modules and database models.", td_style), Paragraph("Working EduTrack LMS (13 tests)", td_style)],
            [Paragraph("Production Hardening", td_style), Paragraph("Decouple SECRET_KEY/DEBUG via python-decouple and set STATIC_ROOT.", td_style), Paragraph("Production-ready settings & .env", td_style)],
            [Paragraph("Infrastructure (IaC)", td_style), Paragraph("Define App/Monitoring EC2 instances and Security Groups in Terraform.", td_style), Paragraph("Provisioned AWS EC2 environment", td_style)],
            [Paragraph("Configuration (Ansible)", td_style), Paragraph("Create inventory.ini, deploy.yml, and django/gunicorn/nginx roles.", td_style), Paragraph("Idempotent automated deployment", td_style)],
            [Paragraph("Monitoring (Nagios)", td_style), Paragraph("Install Nagios Core + plugins on Monitor EC2 and NRPE on App EC2.", td_style), Paragraph("17 live health checks & alerts", td_style)],
            [Paragraph("Verification & Chaos", td_style), Paragraph("Test HTTP 200, port-8000 isolation, and stop/start Gunicorn alerts.", td_style), Paragraph("Verified system evidence", td_style)],
        ],
        [1.5 * inch, 2.8 * inch, 2.1 * inch],
    )
    story.append(t_plan)

    # =========================================================================
    # 5. SOFTWARE REQUIREMENT ANALYSIS
    # =========================================================================
    story.append(Paragraph("5. SOFTWARE REQUIREMENT ANALYSIS", h1_center))
    story.append(Paragraph("5.1. Introduction", h2_blue))
    story.append(Paragraph(
        "Software requirement analysis defines the functional capabilities, non-functional guarantees, and cloud "
        "operating environment required by EduTrack LMS and its DevOps automation pipeline.",
        body
    ))

    story.append(Paragraph("5.2. General Description", h2_blue))
    story.append(Paragraph("5.2.1. Product Perspective", h3_blue))
    story.append(Paragraph(
        "EduTrack is a standalone Django web application backed by SQLite, served through Gunicorn and Nginx on "
        "AWS EC2. The local Control Node orchestrates cloud infrastructure and deployments via Terraform and Ansible, "
        "while a dedicated Nagios EC2 server monitors system and web health continuously.",
        body
    ))
    story.append(Paragraph("5.2.2. User Classes", h3_blue))
    story.append(Paragraph("•  <b>DevOps Operator / Developer:</b> Runs Terraform/Ansible from the Control Node, inspects logs, and verifies Nagios health.", bullet))
    story.append(Paragraph("•  <b>Faculty / Administrator:</b> Creates courses, grades assignments/quizzes, manages hostels, and reviews fees.", bullet))
    story.append(Paragraph("•  <b>Student:</b> Accesses courses, attempts quizzes, checks attendance, views hostel status, and pays fees online.", bullet))

    story.append(Paragraph("5.2.3. Operating Environment", h3_blue))
    t_env = make_table(
        [
            [Paragraph("Layer", th_style), Paragraph("Technology", th_style)],
            [Paragraph("Cloud Provider", td_style), Paragraph("Amazon Web Services (Region: ap-south-1 Mumbai)", td_style)],
            [Paragraph("Compute", td_style), Paragraph("2 x AWS EC2 t3.micro instances running Ubuntu 22.04 LTS", td_style)],
            [Paragraph("Application & Web Stack", td_style), Paragraph("Python 3.10+, Django 6.1, Gunicorn WSGI, Nginx Reverse Proxy", td_style)],
            [Paragraph("Database", td_style), Paragraph("SQLite (db.sqlite3) with Django ORM migrations", td_style)],
            [Paragraph("Infrastructure as Code", td_style), Paragraph("Terraform (HashiCorp AWS Provider ~> 5.0) & AWS CLI", td_style)],
            [Paragraph("Configuration Management", td_style), Paragraph("Ansible 15.0 (Agentless SSH via edutrack-key.pem)", td_style)],
            [Paragraph("Monitoring & Alerting", td_style), Paragraph("Nagios Core 4.4.14, Nagios Plugins 2.4.6, NRPE Agent, Apache2", td_style)],
            [Paragraph("Network Access", td_style), Paragraph("SSH TCP 22, HTTP TCP 80, HTTPS TCP 443, NRPE TCP 5666, ICMP Ping", td_style)],
        ],
        [2.2 * inch, 4.2 * inch],
    )
    story.append(t_env)

    story.append(Paragraph("5.3. Specific Requirements", h2_blue))
    story.append(Paragraph("5.3.1. Functional Requirements", h3_blue))
    for fr in [
        "FR-01: Serve the EduTrack LMS home, authentication, and role-based dashboards over HTTP Port 80 via Nginx.",
        "FR-02: Support dynamic CRUD and AJAX workflows across Courses, Quizzes, Assignments, Academics, Hostels, and Fees.",
        "FR-03: Proxy dynamic requests from Nginx (Port 80) to Gunicorn (127.0.0.1:8000) while serving /static/ directly.",
        "FR-04: Provision App and Monitoring EC2 instances and Security Groups declaratively using Terraform.",
        "FR-05: Configure Python venv, .env, Django migrations, staticfiles, Gunicorn systemd, and Nginx via Ansible.",
        "FR-06: Continuously monitor Ping, SSH, HTTP, Django response, CPU, RAM, Disk, Nginx, and Gunicorn via Nagios.",
        "FR-07: Trigger CRITICAL alert state in Nagios whenever Gunicorn or Nginx stops, and recover to OK when restored.",
        "FR-08: Support one-command verification and safe infrastructure teardown via destroy scripts.",
    ]:
        story.append(Paragraph(f"•  {fr}", bullet))

    story.append(Paragraph("5.3.2. Non-Functional Requirements", h3_blue))
    for nfr in [
        "Reliability: Gunicorn systemd unit configures Restart=always (3s delay) and Nagios polls every 3–5 minutes.",
        "Idempotency & Maintainability: Re-running Ansible playbooks enforces exact configuration without corrupting DB data.",
        "Security: Restrict Gunicorn to 127.0.0.1:8000, exclude .env/*.pem/*.tfvars via .gitignore, and enforce DEBUG=False.",
        "Fault Isolation: Monitoring runs on a separate EC2 instance so outages on the App Server never disable Nagios.",
        "Performance: Nginx serves 131 collected static files with browser cache headers without invoking Python workers.",
    ]:
        story.append(Paragraph(f"•  {nfr}", bullet))

    story.append(Paragraph("5.3.3. Hardware and Software Requirements", h3_blue))
    t_hw = make_table(
        [
            [Paragraph("Requirement", th_style), Paragraph("Description", th_style)],
            [Paragraph("Control Node (Local Mac)", td_style), Paragraph("macOS workstation running Terraform, Ansible 15.0, AWS CLI, Git, and SSH key.", td_style)],
            [Paragraph("Application Node (EC2 #1)", td_style), Paragraph("AWS EC2 t3.micro Ubuntu 22.04 (20GB gp2) running Nginx, Gunicorn, Django, and NRPE.", td_style)],
            [Paragraph("Monitoring Node (EC2 #2)", td_style), Paragraph("AWS EC2 t3.micro Ubuntu 22.04 (20GB gp2 + 1GB swap) running Nagios Core & Apache2.", td_style)],
            [Paragraph("Software Tools", td_style), Paragraph("Python, Django 6.1, Gunicorn, Nginx, Terraform, Ansible, Nagios Core, GitHub.", td_style)],
        ],
        [2.0 * inch, 4.4 * inch],
    )
    story.append(t_hw)

    # =========================================================================
    # 6. DESIGN
    # =========================================================================
    story.append(Paragraph("6. DESIGN", h1_center))
    story.append(Paragraph("6.1. System Design", h2_blue))
    story.append(Paragraph(
        "The system follows a 1 Control Node and 2 Managed Nodes architecture. The local Mac Control Node performs "
        "cloud provisioning and agentless SSH automation. Managed Node 1 runs the production Django LMS behind "
        "Nginx and Gunicorn, while Managed Node 2 runs Nagios Core for independent observability. The following "
        "block diagram illustrates the components and interactions:",
        body
    ))

    # Colored Architecture Block Diagram matching reference Page 11-12
    C_BLUE = colors.HexColor("#DCE6F1")
    C_GREEN = colors.HexColor("#E2EFDA")
    C_PEACH = colors.HexColor("#FCE4D6")
    arch_data = [
        [Paragraph("GitHub Repository (edutrack-lms)", diag_cell), Paragraph("Local Control Node (Mac)", diag_cell), Paragraph("AWS CLI / Terraform HCL", diag_cell)],
        [Paragraph("", diag_cell), Paragraph("|<br/>v", diag_cell), Paragraph("|<br/>v", diag_cell)],
        [Paragraph("Ansible Inventory (inventory.ini)", diag_cell), Paragraph("Ansible Playbooks (SSH :22)", diag_cell), Paragraph("AWS VPC & Security Groups", diag_cell)],
        [Paragraph("|<br/>v", diag_cell), Paragraph("|<br/>v", diag_cell), Paragraph("|<br/>v", diag_cell)],
        [Paragraph("Managed Node 1: App EC2<br/>Nginx :80 -> Gunicorn :8000 -> Django", diag_cell),
         Paragraph("Managed Node 2: Monitor EC2<br/>Nagios Core -> check_nrpe (:5666)", diag_cell),
         Paragraph("End Users (Browser)<br/>HTTP Port 80", diag_cell)],
    ]
    t_arch = Table(arch_data, colWidths=[2.13 * inch, 2.14 * inch, 2.13 * inch])
    t_arch.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.75, BORDER),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("BACKGROUND", (0, 0), (-1, 0), C_BLUE),
        ("BACKGROUND", (0, 2), (-1, 2), C_GREEN),
        ("BACKGROUND", (0, 4), (-1, 4), C_PEACH),
    ]))
    story.append(t_arch)
    story.append(Spacer(1, 8))

    story.append(Paragraph("6.2. Design Notations", h2_blue))
    story.append(Paragraph(
        "The design separates control, runtime, and observability planes. Terraform manages declarative AWS "
        "infrastructure, Ansible enforces application and monitoring states over SSH, Nginx proxies external HTTP "
        "traffic to localhost Gunicorn workers, and Nagios executes periodic remote and HTTP health checks.",
        body
    ))

    story.append(Paragraph("6.3. Detailed Design", h2_blue))
    story.append(Paragraph("6.3.1. Django LMS Application Layer", h3_blue))
    story.append(Paragraph(
        "The Django 6.1 application exposes 8 modular apps (accounts, courses, quizzes, assignments, academics, "
        "hostels, fees, dashboard) through lms_project.wsgi:application. Settings decouple SECRET_KEY, DEBUG, and "
        "ALLOWED_HOSTS via python-decouple, and STATIC_ROOT collects 131 frontend assets for Nginx delivery.",
        body
    ))
    story.append(Paragraph("6.3.2. Nginx & Gunicorn Layer", h3_blue))
    story.append(Paragraph(
        "Gunicorn runs 3 WSGI worker processes managed by systemd (/etc/systemd/system/gunicorn.service) bound "
        "exclusively to 127.0.0.1:8000 with automatic 3-second restart on failure. Nginx listens on TCP port 80, "
        "serves /static/ and /media/ directly, and forwards all dynamic routes via proxy_pass http://127.0.0.1:8000.",
        body
    ))
    story.append(Paragraph("6.3.3. Terraform Layer", h3_blue))
    story.append(Paragraph(
        "Terraform files inside devops/terraform/ (main.tf, variables.tf, security_groups.tf, outputs.tf) query "
        "the latest Canonical Ubuntu 22.04 LTS AMI in ap-south-1, create two t3.micro EC2 instances with 20 GB gp2 "
        "root disks, configure least-privilege Security Groups (app-sg and monitoring-sg), and output public IPs.",
        body
    ))
    story.append(Paragraph("6.3.4. Ansible Layer", h3_blue))
    story.append(Paragraph(
        "Ansible uses inventory.ini to target [app_servers] and [monitoring_servers] over SSH with edutrack-key.pem. "
        "deploy.yml executes three idempotent roles (django, gunicorn, nginx), generates .env via env.j2, updates "
        "ALLOWED_HOSTS automatically, runs database migrations, and restarts Gunicorn/Nginx via handlers.",
        body
    ))
    story.append(Paragraph("6.3.5. Nagios Core & NRPE Layer", h3_blue))
    story.append(Paragraph(
        "setup_nagios.yml compiles Nagios Core 4.4.14 and Nagios Plugins 2.4.6 on the dedicated monitoring node "
        "and deploys hosts.cfg, services.cfg, and commands_custom.cfg. setup_nrpe.yml configures NRPE and a custom "
        "RAM check script (/usr/local/bin/check_mem.sh) on the App Server, permitting polling on port 5666.",
        body
    ))

    story.append(Paragraph("6.4. Flowcharts", h2_blue))
    story.append(Paragraph("6.4.1. Infrastructure Provisioning", h3_blue))
    story.append(Paragraph("Infrastructure provisioning is performed in the following sequence:", body))
    C_YELLOW = colors.HexColor("#FFF2CC")
    C_RED_SOFT = colors.HexColor("#F8CBAD")
    fc1_data = [
        [Paragraph("START", diag_cell)],
        [Paragraph("Initialize Terraform (terraform init)", diag_cell_plain)],
        [Paragraph("Validate HCL & Dynamic Ubuntu 22.04 AMI Lookup", diag_cell_plain)],
        [Paragraph("Review Execution Plan (terraform plan)", diag_cell_plain)],
        [Paragraph("Provision App EC2, Monitoring EC2 & Security Groups (terraform apply)", diag_cell_plain)],
        [Paragraph("Export Public IPs to Ansible inventory.ini & hosts.cfg", diag_cell_plain)],
        [Paragraph("END", diag_cell)],
    ]
    t_fc1 = Table(fc1_data, colWidths=[6.4 * inch])
    t_fc1.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.75, BORDER),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("BACKGROUND", (0, 0), (0, 0), C_BLUE),
        ("BACKGROUND", (0, 1), (0, 3), C_BLUE),
        ("BACKGROUND", (0, 4), (0, 4), C_GREEN),
        ("BACKGROUND", (0, 5), (0, 5), C_YELLOW),
        ("BACKGROUND", (0, 6), (0, 6), C_BLUE),
    ]))
    story.append(t_fc1)
    story.append(Spacer(1, 8))

    story.append(Paragraph("6.4.2. Application Deployment & Monitoring", h3_blue))
    fc2_data = [
        [Paragraph("START", diag_cell)],
        [Paragraph("Developer pushes verified Django code to GitHub (main)", diag_cell_plain)],
        [Paragraph("Control Node executes ansible-playbook -i inventory.ini playbooks/deploy.yml", diag_cell_plain)],
        [Paragraph("Ansible connects to App EC2 over SSH (:22) with edutrack-key.pem", diag_cell_plain)],
        [Paragraph("Clone/pull repository, configure venv, .env, migrate & collectstatic", diag_cell_plain)],
        [Paragraph("Configure & start Gunicorn systemd (:8000) and Nginx reverse proxy (:80)", diag_cell_plain)],
        [Paragraph("Nagios Core (65.2.127.102) polls HTTP / and NRPE (:5666) metrics", diag_cell_plain)],
        [Paragraph("Decision: Are all 17 Nagios checks returning OK (state 0)?", diag_cell)],
        [Paragraph("YES -> Deployment Verified & Production Healthy", diag_cell)],
        [Paragraph("NO -> Trigger CRITICAL Alert -> Restart Service / Investigate", diag_cell)],
        [Paragraph("END", diag_cell)],
    ]
    t_fc2 = Table(fc2_data, colWidths=[6.4 * inch])
    t_fc2.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.75, BORDER),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("BACKGROUND", (0, 0), (0, 3), C_BLUE),
        ("BACKGROUND", (0, 4), (0, 5), C_GREEN),
        ("BACKGROUND", (0, 6), (0, 7), C_YELLOW),
        ("BACKGROUND", (0, 8), (0, 8), C_GREEN),
        ("BACKGROUND", (0, 9), (0, 9), C_RED_SOFT),
        ("BACKGROUND", (0, 10), (0, 10), C_BLUE),
    ]))
    story.append(t_fc2)
    story.append(Spacer(1, 8))

    story.append(Paragraph("6.5. Pseudocode", h2_blue))
    story.append(Paragraph(
        "PROCEDURE deploy_and_monitor_edutrack:<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;provision App EC2 and Monitoring EC2 with Terraform / AWS CLI<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;load target public IPs and edutrack-key.pem in Ansible inventory.ini<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;connect over SSH to App EC2 and pull latest GitHub main branch<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;configure venv, production .env (DEBUG=False), migrate DB, collectstatic<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;start gunicorn.service on 127.0.0.1:8000 and nginx reverse proxy on :80<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;deploy NRPE agent (:5666) and Nagios Core host/service definitions<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;IF HTTP 200 OK AND all 17 Nagios checks == OK:<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;report deployment and monitoring healthy<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;ELSE:<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;trigger Nagios CRITICAL alert and remediate service",
        code_style
    ))

    story.append(Paragraph("6.6. Security Design", h2_blue))
    for sec in [
        "Store SSH private keys (edutrack-key.pem), terraform.tfvars, and .env outside GitHub using .gitignore.",
        "Bind Gunicorn strictly to 127.0.0.1:8000 so external requests cannot bypass Nginx or attack WSGI directly.",
        "Restrict AWS Security Group ingress: App SG allows 22, 80, 443, 5666, and ICMP; Monitoring SG allows 22 and 80.",
        "Restrict NRPE remote plugin execution on the App Server to allowed_hosts matching the Monitoring Server IP.",
        "Protect Nagios web dashboard with Apache Basic Authentication (htpasswd.users) for nagiosadmin.",
    ]:
        story.append(Paragraph(f"•  {sec}", bullet))

    # =========================================================================
    # 7. TESTING
    # =========================================================================
    story.append(Paragraph("7. TESTING", h1_center))
    story.append(Paragraph("7.1. Functional Testing", h2_blue))
    story.append(Paragraph(
        "Functional testing verifies that the Django application, Nginx reverse proxy, Gunicorn daemon, Ansible "
        "automation, and Nagios monitoring behave according to requirements.",
        body
    ))
    t_ft = make_table(
        [
            [Paragraph("Test ID", th_style), Paragraph("Test Case", th_style), Paragraph("Expected Result", th_style), Paragraph("Recorded Result", th_style)],
            [Paragraph("FT-01", td_style), Paragraph("GET http://13.126.100.213/", td_style), Paragraph("HTTP 200 and LMS HTML", td_style), Paragraph("HTTP 200 OK; full LMS rendered", td_style)],
            [Paragraph("FT-02", td_style), Paragraph("GET /static/css/style.css", td_style), Paragraph("HTTP 200 text/css via Nginx", td_style), Paragraph("HTTP 200 OK after 0755 permissions", td_style)],
            [Paragraph("FT-03", td_style), Paragraph("Direct request to :8000", td_style), Paragraph("Blocked externally; localhost only", td_style), Paragraph("External timeout; ss shows 127.0.0.1:8000", td_style)],
            [Paragraph("FT-04", td_style), Paragraph("Ansible all -m ping", td_style), Paragraph("Both EC2 Managed Nodes reachable", td_style), Paragraph("SUCCESS with pong on both IPs", td_style)],
            [Paragraph("FT-05", td_style), Paragraph("NRPE remote checks", td_style), Paragraph("CPU, RAM, Disk, Nginx, Gunicorn OK", td_style), Paragraph("CPU 0.00-0.18, RAM 32-34%, Disk 86% free", td_style)],
            [Paragraph("FT-06", td_style), Paragraph("Chaos stop/start gunicorn", td_style), Paragraph("Nagios alerts CRITICAL then OK", td_style), Paragraph("502 -> CRITICAL -> recovered to OK", td_style)],
        ],
        [0.7 * inch, 1.8 * inch, 1.8 * inch, 2.1 * inch],
    )
    story.append(t_ft)

    story.append(Paragraph("7.2. Structural Testing", h2_blue))
    story.append(Paragraph(
        "Structural testing verified all internal components: lms_project/settings.py, lms_project/wsgi.py, "
        "requirements.txt, collectstatic output (131 static files), Django's 13-test unit suite, shell script "
        "syntax (bash -n), systemd unit definitions, Nginx syntax (nginx -t), and Nagios pre-flight validation "
        "(nagios -v reporting 0 warnings and 0 errors).",
        body
    ))

    story.append(Paragraph("7.3. Levels of Testing", h2_blue))
    t_lvl = make_table(
        [
            [Paragraph("Level", th_style), Paragraph("Purpose", th_style), Paragraph("Example", th_style)],
            [Paragraph("Unit / Component", td_style), Paragraph("Verify Django models, views, quizzes, hostels, and fees.", td_style), Paragraph("python manage.py test (13/13 tests OK).", td_style)],
            [Paragraph("Integration", td_style), Paragraph("Verify Nginx proxy to Gunicorn and NRPE plugin execution.", td_style), Paragraph("check_nrpe -H 13.126.100.213 -c check_mem.", td_style)],
            [Paragraph("System", td_style), Paragraph("Verify end-to-end cloud deployment on AWS EC2.", td_style), Paragraph("Open LMS & Nagios dashboards via public IPs.", td_style)],
            [Paragraph("Acceptance / Chaos", td_style), Paragraph("Confirm fault detection and recovery objectives.", td_style), Paragraph("Stop/start gunicorn and verify Nagios state change.", td_style)],
        ],
        [1.4 * inch, 2.6 * inch, 2.4 * inch],
    )
    story.append(t_lvl)

    story.append(Paragraph("7.4. Testing the Project", h2_blue))
    story.append(Paragraph(
        "During live AWS verification, all 13 Django unit tests passed cleanly, Nginx returned HTTP 200 OK for "
        "both application pages and static CSS, and Nagios verified all 17 service checks across localhost and "
        "edutrack-app-server with zero problems. Live NRPE output recorded 3 Nginx processes, 4 Gunicorn WSGI "
        "processes, 32–34% memory usage, 86% free disk space, and 0% ICMP packet loss.",
        body
    ))
    story.append(Paragraph(
        "Real issues encountered and resolved during deployment included: fixing Chart.js vertical canvas expansion "
        "by constraining container heights, resolving Nginx 403 Forbidden on /static/ by setting 0755 traversal "
        "permissions on /home/ubuntu, freeing AWS ap-south-1 vCPU quota (8-vCPU limit) before launching the second "
        "instance, adding an ICMP rule in edutrack-app-sg for Nagios ping checks, passing -H $HOSTADDRESS$ to fix "
        "Django 400 Host header warnings, and enabling 1 GB swap on the Monitoring EC2 for Swap Usage compliance.",
        body
    ))

    story.append(Paragraph("7.5. Test Limitations", h2_blue))
    story.append(Paragraph(
        "The recorded tests establish functional correctness, port isolation, and fault-detection behavior for "
        "the academic AWS environment. They do not constitute high-volume load testing, formal penetration "
        "testing, or multi-region high-availability failover testing.",
        body
    ))

    # =========================================================================
    # 8. IMPLEMENTATION
    # =========================================================================
    story.append(Paragraph("8. IMPLEMENTATION", h1_center))
    story.append(Paragraph("8.1. Implementation of the Project", h2_blue))
    story.append(Paragraph("8.1.1. EduTrack Django LMS", h3_blue))
    story.append(Paragraph(
        "EduTrack is built in Python Django 6.1 across 8 modular applications with Bootstrap 5 templates and "
        "Chart.js analytics. Environment configuration uses python-decouple to read .env in production, while "
        "seed_db.py initializes realistic campus courses, quizzes, timetables, hostel rooms, and fee invoices.",
        body
    ))
    story.append(Paragraph("8.1.2. Gunicorn & Nginx Reverse Proxy", h3_blue))
    story.append(Paragraph(
        "Gunicorn executes lms_project.wsgi:application with 3 workers managed by systemd on 127.0.0.1:8000. "
        "Nginx serves /static/ (131 files) and /media/ directly and proxies dynamic traffic to Gunicorn.",
        body
    ))
    story.append(Paragraph(
        "ss -tulpn | grep -E ':(80|8000|5666)'<br/>"
        "tcp  LISTEN  127.0.0.1:8000   users:((\"gunicorn\"))<br/>"
        "tcp  LISTEN  0.0.0.0:80       (Nginx public HTTP)<br/>"
        "tcp  LISTEN  0.0.0.0:5666     (NRPE monitoring agent)",
        code_style
    ))
    story.append(Paragraph("8.1.3. Terraform Provisioning", h3_blue))
    story.append(Paragraph(
        "Terraform defines VPC security groups and two t3.micro Ubuntu 22.04 EC2 instances in ap-south-1. Because "
        "AWS assigns dynamic public IPv4 addresses upon stop/start without Elastic IPs, Ansible inventory.ini "
        "and Nagios hosts.cfg are refreshed with the updated EC2 IPs prior to redeployment.",
        body
    ))
    story.append(Paragraph("8.1.4. Ansible Deployment", h3_blue))
    story.append(Paragraph(
        "Ansible uses inventory.ini containing [app_servers] and [monitoring_servers] along with edutrack-key.pem. "
        "playbooks/deploy.yml installs packages, pulls from GitHub, configures venv and .env (auto-updating "
        "ALLOWED_HOSTS), migrates SQLite, collects static files, and restarts Gunicorn and Nginx idempotently.",
        body
    ))
    story.append(Paragraph("8.1.5. Nagios Core & NRPE Integration", h3_blue))
    story.append(Paragraph(
        "playbooks/setup_nagios.yml installs Nagios Core 4.4.14 and Plugins on 65.2.127.102, while setup_nrpe.yml "
        "configures NRPE and custom resource checks on 13.126.100.213. Together they provide 17 live green checks.",
        body
    ))

    story.append(Paragraph("8.2. Conversion Plan", h2_blue))
    story.append(Paragraph(
        "The project uses an automated Control-Node-to-EC2 deployment workflow. Whenever infrastructure is recreated "
        "or instances are restarted, public IPs are updated in inventory.ini and hosts.cfg, and running Ansible "
        "restores the live LMS and monitoring configuration within minutes.",
        body
    ))

    story.append(Paragraph("8.3. Post-Implementation and Software Maintenance", h2_blue))
    for maint in [
        "Monitor system and application health continuously via http://65.2.127.102/nagios/.",
        "Inspect systemd and web logs (journalctl -u gunicorn, /var/log/nginx/edutrack_error.log) during incidents.",
        "Maintain all Django code, Terraform HCL, Ansible playbooks, and Nagios configs under Git version control.",
        "Update inventory.ini and rerun deploy.yml whenever EC2 instances are stopped and restarted.",
        "Stop EC2 instances or execute ./devops/scripts/destroy_all.sh after demonstrations to avoid AWS billing.",
    ]:
        story.append(Paragraph(f"•  {maint}", bullet))

    # =========================================================================
    # 9. PROJECT LEGACY
    # =========================================================================
    story.append(Paragraph("9. PROJECT LEGACY", h1_center))
    story.append(Paragraph("9.1. Current Status of the Project", h2_blue))
    story.append(Paragraph(
        "EduTrack LMS is live on AWS EC2 at 13.126.100.213 (HTTP 200 OK) with Gunicorn and Nginx properly isolated, "
        "and Nagios Core 4.4.14 is live at 65.2.127.102/nagios/ reporting 2 Hosts Up, 17 Services OK, and 0 Problems. "
        "All Terraform, Ansible, Nagios, and automation scripts are cleanly organized in devops/.",
        body
    ))

    story.append(Paragraph("9.2. Remaining Areas of Concern", h2_blue))
    for concern in [
        "Public IPv4 addresses change when EC2 instances stop and start; Elastic IPs would keep endpoints static.",
        "Traffic currently uses HTTP port 80; adding a custom domain and Let's Encrypt SSL would enable HTTPS (443).",
        "Ansible runs manually from the local Control Node; GitHub Actions CI/CD can automate pushes in future.",
        "SQLite stores data locally on the App EC2; migrating to AWS RDS PostgreSQL will support horizontal scaling.",
        "Nagios currently displays alerts on its web UI; Email/Slack notifications can be enabled via SMTP relay.",
    ]:
        story.append(Paragraph(f"•  {concern}", bullet))

    story.append(Paragraph("9.3. Technical and Managerial Lessons Learnt", h2_blue))
    for lesson in [
        "Infrastructure as Code eliminates manual console errors and makes AWS setups reproducible in minutes.",
        "Agentless Ansible playbooks enforce consistent production state (Continuous Enforcement) without server bloat.",
        "Separating the Monitoring EC2 from the App EC2 ensures true fault isolation when outages occur.",
        "Cloud Security Groups block ICMP and custom ports by default; explicit firewall design is critical.",
        "Linux directory permissions (0755 on /home/ubuntu) directly affect Nginx's ability to serve static files.",
    ]:
        story.append(Paragraph(f"•  {lesson}", bullet))

    # =========================================================================
    # 11. SOURCE CODE / SYSTEM SNAPSHOTS
    # =========================================================================
    story.append(Paragraph("11. SOURCE CODE / SYSTEM SNAPSHOTS", h1_center))
    story.append(Paragraph("11.1. Project Structure", h2_blue))
    story.append(Paragraph(
        "LMS(Django)/<br/>"
        "|-- lms_project/  (settings.py, urls.py, wsgi.py)<br/>"
        "|-- accounts/, courses/, assignments/, quizzes/<br/>"
        "|-- academics/, hostels/, fees/, dashboard/<br/>"
        "|-- templates/, static/, requirements.txt, seed_db.py<br/>"
        "+-- devops/<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;|-- terraform/  (main.tf, variables.tf, security_groups.tf, outputs.tf)<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;|-- ansible/    (ansible.cfg, inventory.ini, playbooks/deploy.yml, roles/)<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;|-- nagios/     (hosts.cfg, services.cfg, commands.cfg)<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;|-- scripts/    (deploy_all.sh, verify_deployment.sh, destroy_all.sh)<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;+-- documentation/  (architecture.md, setup-guide.md, commands-reference.md)",
        code_style
    ))

    story.append(Paragraph("11.2. Application & Monitoring Endpoints", h2_blue))
    t_ep = make_table(
        [
            [Paragraph("Endpoint / URL", th_style), Paragraph("Service / Method", th_style), Paragraph("Purpose", th_style)],
            [Paragraph("http://13.126.100.213/", td_style), Paragraph("Nginx -> Gunicorn (GET)", td_style), Paragraph("Serves EduTrack LMS portal and dashboards.", td_style)],
            [Paragraph("http://13.126.100.213/admin/", td_style), Paragraph("Django Admin (GET)", td_style), Paragraph("Administrative database management console.", td_style)],
            [Paragraph("http://13.126.100.213/static/css/style.css", td_style), Paragraph("Nginx Static Alias", td_style), Paragraph("Serves collected CSS assets directly (200 OK).", td_style)],
            [Paragraph("http://65.2.127.102/nagios/", td_style), Paragraph("Nagios Core + Apache2", td_style), Paragraph("Live 17-check monitoring & alerting dashboard.", td_style)],
        ],
        [2.65 * inch, 1.65 * inch, 2.1 * inch],
    )
    story.append(t_ep)

    story.append(Paragraph("11.3. Deployment Verification Commands", h2_blue))
    story.append(Paragraph(
        "ansible all -i devops/ansible/inventory.ini -m ping<br/>"
        "ansible-playbook -i devops/ansible/inventory.ini devops/ansible/playbooks/deploy.yml<br/>"
        "curl -I http://13.126.100.213/<br/>"
        "curl -I -u nagiosadmin:nagiosadmin http://65.2.127.102/nagios/<br/>"
        "ssh -i ~/.ssh/edutrack-key.pem ubuntu@65.2.127.102 \"/usr/local/nagios/libexec/check_nrpe -H 13.126.100.213 -c check_mem\"",
        code_style
    ))

    story.append(Paragraph("11.4. System Verification Evidence", h2_blue))
    story.append(Paragraph(
        "Recorded live observations: http://13.126.100.213/ and /static/css/style.css returned HTTP 200 OK; "
        "Gunicorn bound strictly to 127.0.0.1:8000 with 4 WSGI processes and Nginx running 3 processes; "
        "Ansible ping returned SUCCESS pong on both EC2 nodes; and Nagios reported 2 Hosts Up and 17 Services OK "
        "(0 Problems) with CPU 0.00–0.18, RAM 32–34%, Disk 86% free, and 0% ping packet loss.",
        body
    ))

    # =========================================================================
    # 12. BIBLIOGRAPHY
    # =========================================================================
    story.append(Paragraph("12. BIBLIOGRAPHY", h1_center))
    bib_items = [
        "1. Django Software Foundation. https://docs.djangoproject.com/en/stable/",
        "2. HashiCorp Terraform AWS Provider Documentation. https://registry.terraform.io/providers/hashicorp/aws/latest/docs",
        "3. Red Hat Ansible Community Documentation. https://docs.ansible.com/ansible/latest/",
        "4. Nagios Core & NRPE Documentation. https://library.nagios.com/library/products/nagios-core/documentation/",
        "5. Amazon EC2 User Guide. https://docs.aws.amazon.com/ec2/",
        "6. Nginx HTTP Server Documentation. https://nginx.org/en/docs/",
        "7. Gunicorn Python WSGI Documentation. https://docs.gunicorn.org/",
    ]
    for b in bib_items:
        story.append(Paragraph(b, ParagraphStyle("Bib", parent=body_left, spaceAfter=4)))

    doc.build(story, canvasmaker=ReportCanvas)
    print(f"Successfully generated Project Report PDF: {output_path}")


if __name__ == "__main__":
    out_pdf = "/Users/omprakashkewatiya/Desktop/LMS(Django)/Project_Report_EduTrack_LMS.pdf"
    build_report_pdf(out_pdf)
