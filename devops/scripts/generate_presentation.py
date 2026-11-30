#!/usr/bin/env python3
"""
Generate a professional, human-crafted 16:9 widescreen PowerPoint presentation (11 slides)
for the EduTrack LMS DevOps project presentation.
Adheres strictly to user requirements:
  - Clean light background (no dark themes)
  - Large, highly readable font sizes (projector-ready)
  - Clear explanations of what each tool does and how it was created
  - Built-in visual diagrams for the DevOps pipeline and Development Lifecycle
  - Authentic student academic feel with student details
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_presentation(filename):
    prs = Presentation()
    # 16:9 widescreen dimensions (13.333 x 7.5 inches)
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Clean Color Palette
    COLOR_BG = RGBColor(255, 255, 255)         # Pure White
    COLOR_CARD_BG = RGBColor(248, 250, 252)    # Slate 50
    COLOR_CARD_BORDER = RGBColor(226, 232, 240)# Slate 200
    COLOR_PRIMARY = RGBColor(30, 58, 138)      # Deep Navy Blue (#1E3A8A)
    COLOR_ACCENT = RGBColor(37, 99, 235)       # Royal Blue (#2563EB)
    COLOR_SUCCESS = RGBColor(16, 185, 129)     # Emerald (#10B981)
    COLOR_TEXT_MAIN = RGBColor(15, 23, 42)     # Slate 900
    COLOR_TEXT_MUTED = RGBColor(71, 85, 105)   # Slate 600
    COLOR_ORANGE = RGBColor(234, 88, 12)       # Orange (#EA580C)

    blank_layout = prs.slide_layouts[6] # Blank slide layout

    def add_header(slide, title_text, category_text=""):
        """Standardized, human-crafted header for every content slide."""
        # Category tag
        if category_text:
            cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.5), Inches(0.4))
            tf_c = cat_box.text_frame
            tf_c.word_wrap = True
            p_c = tf_c.paragraphs[0]
            p_c.text = category_text.upper()
            p_c.font.size = Pt(11)
            p_c.font.bold = True
            p_c.font.color.rgb = COLOR_ACCENT

        # Main Title
        title_top = Inches(0.7) if category_text else Inches(0.5)
        title_box = slide.shapes.add_textbox(Inches(0.8), title_top, Inches(11.5), Inches(0.8))
        tf = title_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.size = Pt(28)
        p.font.bold = True
        p.font.color.rgb = COLOR_PRIMARY

        # Thin dividing rule
        line = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0.8), Inches(1.5), Inches(11.733), Inches(0.02)
        )
        line.fill.solid()
        line.fill.fore_color.rgb = COLOR_CARD_BORDER
        line.line.color.rgb = COLOR_CARD_BORDER

    def add_card(slide, left, top, width, height, title="", title_color=COLOR_PRIMARY, bg_color=COLOR_CARD_BG, border_color=COLOR_CARD_BORDER):
        """Creates a clean background card shape with a title."""
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1.5)

        if title:
            tb = slide.shapes.add_textbox(left + Inches(0.25), top + Inches(0.2), width - Inches(0.5), Inches(0.5))
            tf = tb.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = title
            p.font.size = Pt(20)
            p.font.bold = True
            p.font.color.rgb = title_color
        return card

    # =========================================================================
    # SLIDE 1: TITLE SLIDE (Clean, Human, High Contrast)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)

    # Accent top border banner
    top_bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.15))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = COLOR_ACCENT
    top_bar.line.fill.background()

    # Main Title Box
    tbox = s1.shapes.add_textbox(Inches(1.0), Inches(1.3), Inches(11.333), Inches(2.2))
    tf1 = tbox.text_frame
    tf1.word_wrap = True

    p0 = tf1.paragraphs[0]
    p0.text = "B.TECH CAPSTONE / MAJOR PROJECT PRESENTATION"
    p0.font.size = Pt(13)
    p0.font.bold = True
    p0.font.color.rgb = COLOR_ACCENT
    p0.space_after = Pt(10)

    p1 = tf1.add_paragraph()
    p1.text = "EduTrack: Smart Learning Management System"
    p1.font.size = Pt(36)
    p1.font.bold = True
    p1.font.color.rgb = COLOR_PRIMARY
    p1.space_after = Pt(8)

    p2 = tf1.add_paragraph()
    p2.text = "Cloud-Automated Infrastructure with Terraform, Ansible & Nagios Monitoring on AWS"
    p2.font.size = Pt(20)
    p2.font.color.rgb = COLOR_TEXT_MUTED

    # Student Info Card (Left)
    add_card(s1, Inches(1.0), Inches(4.0), Inches(5.4), Inches(2.5), title="Student Details", title_color=COLOR_ACCENT)
    info_box = s1.shapes.add_textbox(Inches(1.25), Inches(4.7), Inches(4.9), Inches(1.6))
    itf = info_box.text_frame
    itf.word_wrap = True

    ip1 = itf.paragraphs[0]
    ip1.text = "Name: Om Prakash Kewatiya"
    ip1.font.size = Pt(17)
    ip1.font.bold = True
    ip1.font.color.rgb = COLOR_TEXT_MAIN
    ip1.space_after = Pt(6)

    ip2 = itf.add_paragraph()
    ip2.text = "Registration No: 12316999"
    ip2.font.size = Pt(16)
    ip2.font.color.rgb = COLOR_TEXT_MUTED
    ip2.space_after = Pt(4)

    ip3 = itf.add_paragraph()
    ip3.text = "Programme: B.Tech CSE | Section: K2O2314"
    ip3.font.size = Pt(16)
    ip3.font.color.rgb = COLOR_TEXT_MUTED

    # Project Guide Card (Right)
    add_card(s1, Inches(6.8), Inches(4.0), Inches(5.5), Inches(2.5), title="Academic Guide & Focus", title_color=COLOR_PRIMARY)
    g_box = s1.shapes.add_textbox(Inches(7.05), Inches(4.7), Inches(5.0), Inches(1.6))
    gtf = g_box.text_frame
    gtf.word_wrap = True

    gp1 = gtf.paragraphs[0]
    gp1.text = "Project Faculty Guide:"
    gp1.font.size = Pt(15)
    gp1.font.color.rgb = COLOR_TEXT_MUTED
    gp1.space_after = Pt(2)

    gp2 = gtf.add_paragraph()
    gp2.text = "Dr. Harpreet Kaur"
    gp2.font.size = Pt(19)
    gp2.font.bold = True
    gp2.font.color.rgb = COLOR_PRIMARY
    gp2.space_after = Pt(6)

    gp3 = gtf.add_paragraph()
    gp3.text = "Department of Computer Science & Engineering"
    gp3.font.size = Pt(15)
    gp3.font.color.rgb = COLOR_TEXT_MUTED

    # =========================================================================
    # SLIDE 2: PROJECT OVERVIEW & MOTIVATION
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Problem Statement & Project Motivation", "Introduction")

    # Card 1: The Traditional Problem
    add_card(s2, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.0), title="❌ The Traditional Problem", title_color=COLOR_ORANGE)
    c1_box = s2.shapes.add_textbox(Inches(1.05), Inches(2.5), Inches(5.1), Inches(4.0))
    tf_c1 = c1_box.text_frame
    tf_c1.word_wrap = True

    bullets_p1 = [
        "Manual Server Setups: Administrators manually SSH into virtual machines and install packages by hand.",
        "Configuration Drift: Development, testing, and production servers end up with mismatched libraries and broken versions.",
        "Unmonitored Crashes: Sudden student surges during exams or fee deadlines crash the server without warning.",
        "Slow Disaster Recovery: Rebuilding a crashed server manually takes hours or days.",
        "High Operational Friction: Developers spend more time fixing server issues than building features."
    ]
    for idx, b in enumerate(bullets_p1):
        p = tf_c1.paragraphs[0] if idx == 0 else tf_c1.add_paragraph()
        p.text = "• " + b
        p.font.size = Pt(16)
        p.font.color.rgb = COLOR_TEXT_MAIN
        p.space_after = Pt(10)

    # Card 2: The EduTrack DevOps Solution
    add_card(s2, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0), title="✅ The EduTrack DevOps Solution", title_color=COLOR_SUCCESS)
    c2_box = s2.shapes.add_textbox(Inches(7.05), Inches(2.5), Inches(5.2), Inches(4.0))
    tf_c2 = c2_box.text_frame
    tf_c2.word_wrap = True

    bullets_p2 = [
        "Infrastructure as Code (Terraform): Entire AWS EC2 cloud infrastructure provisioned in under 2 minutes with one command.",
        "Idempotent Configuration (Ansible): Zero-touch automated deployment directly from GitHub to production.",
        "Continuous 24/7 Monitoring (Nagios Core): Proactive alerting on CPU, RAM, Disk, Nginx, and Gunicorn health.",
        "Production-Grade Web Stack: Nginx reverse proxy + Gunicorn WSGI workers + decoupled security.",
        "High Reliability & Low Overhead: Complete reproducibility with zero manual SSH commands required."
    ]
    for idx, b in enumerate(bullets_p2):
        p = tf_c2.paragraphs[0] if idx == 0 else tf_c2.add_paragraph()
        p.text = "• " + b
        p.font.size = Pt(16)
        p.font.color.rgb = COLOR_TEXT_MAIN
        p.space_after = Pt(10)

    # =========================================================================
    # SLIDE 3: WHAT EACH TOOL DOES IN THIS PROJECT
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "DevOps Tools Breakdown: What Each Tool Does", "Architecture Core")

    tool_cards = [
        {
            "tool": "Terraform",
            "role": "Infrastructure as Code",
            "desc": "Declares and provisions AWS EC2 instances, security groups, and networking automatically in ap-south-1.",
            "color": COLOR_ACCENT,
            "x": Inches(0.8), "y": Inches(1.8)
        },
        {
            "tool": "Ansible",
            "role": "Configuration & Deployment",
            "desc": "Connects over SSH, installs Python/Nginx, clones GitHub code, runs Django migrations, and sets up systemd.",
            "color": COLOR_PRIMARY,
            "x": Inches(4.8), "y": Inches(1.8)
        },
        {
            "tool": "Nagios Core",
            "role": "Health & Service Monitoring",
            "desc": "Runs on a dedicated server, polls 9 vital metrics (CPU, RAM, Disk, Nginx, Gunicorn) and fires real-time alerts.",
            "color": COLOR_SUCCESS,
            "x": Inches(8.8), "y": Inches(1.8)
        },
        {
            "tool": "AWS EC2",
            "role": "Cloud Virtual Compute",
            "desc": "Hosts the Ubuntu 22.04 virtual machines (App Server + Monitoring Server) with dedicated security firewalls.",
            "color": COLOR_ORANGE,
            "x": Inches(0.8), "y": Inches(4.5)
        },
        {
            "tool": "Nginx & Gunicorn",
            "role": "Production Web Servers",
            "desc": "Nginx acts as high-speed reverse proxy & static asset server; Gunicorn manages multiple Django WSGI workers.",
            "color": COLOR_PRIMARY,
            "x": Inches(4.8), "y": Inches(4.5)
        },
        {
            "tool": "Git & GitHub",
            "role": "Version Control & Source of Truth",
            "desc": "Stores all LMS code and DevOps configurations without exposing secrets, acting as the pull target for Ansible.",
            "color": COLOR_ACCENT,
            "x": Inches(8.8), "y": Inches(4.5)
        }
    ]

    for tc in tool_cards:
        add_card(s3, tc["x"], tc["y"], Inches(3.7), Inches(2.4), title=tc["tool"], title_color=tc["color"])
        tb = s3.shapes.add_textbox(tc["x"] + Inches(0.2), tc["y"] + Inches(0.7), Inches(3.3), Inches(1.5))
        tf = tb.text_frame
        tf.word_wrap = True

        p_role = tf.paragraphs[0]
        p_role.text = tc["role"]
        p_role.font.size = Pt(14)
        p_role.font.bold = True
        p_role.font.color.rgb = COLOR_TEXT_MUTED
        p_role.space_after = Pt(4)

        p_desc = tf.add_paragraph()
        p_desc.text = tc["desc"]
        p_desc.font.size = Pt(14)
        p_desc.font.color.rgb = COLOR_TEXT_MAIN

    # =========================================================================
    # SLIDE 4: THE DJANGO APPLICATION LAYER
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "EduTrack LMS: Core Modules & Architecture", "Application Layer")

    # Left Card: The 8 Modular Subsystems
    add_card(s4, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.0), title="8 Core Academic Modules", title_color=COLOR_PRIMARY)
    m_box = s4.shapes.add_textbox(Inches(1.05), Inches(2.5), Inches(5.1), Inches(4.0))
    mtf = m_box.text_frame
    mtf.word_wrap = True

    modules = [
        "Accounts: Custom role-based users (Student, Teacher, Admin) with report cards.",
        "Courses & Lessons: Syllabus tracking, video lectures, and live progress bars.",
        "Quizzes: Interactive MCQs, instant timer grading, and student leaderboards.",
        "Assignments: Digital homework submissions, file uploads, and instructor grading.",
        "Academics: Departments, timetable scheduling, and student attendance tracking.",
        "Hostel Allocation: Multi-block room management with real-time occupancy status.",
        "Fee Management: Fee category invoices, payment ledgers, and instant receipt generation.",
        "Interactive Dashboard: Live Chart.js analytics for performance trajectory and attendance."
    ]
    for idx, m in enumerate(modules):
        p = mtf.paragraphs[0] if idx == 0 else mtf.add_paragraph()
        p.text = "• " + m
        p.font.size = Pt(14.5)
        p.font.color.rgb = COLOR_TEXT_MAIN
        p.space_after = Pt(6)

    # Right Card: How It Was Prepared for Production
    add_card(s4, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0), title="Production Readiness Steps", title_color=COLOR_ACCENT)
    p_box = s4.shapes.add_textbox(Inches(7.05), Inches(2.5), Inches(5.2), Inches(4.0))
    ptf = p_box.text_frame
    ptf.word_wrap = True

    prod_steps = [
        "Decoupled Configuration: Migrated SECRET_KEY, DEBUG=False, and ALLOWED_HOSTS into .env via python-decouple.",
        "Static File Collection: Configured STATIC_ROOT = BASE_DIR / 'staticfiles' for high-performance Nginx delivery.",
        "Security Exclusions: Added .env, *.pem, and local SQLite database to .gitignore to ensure zero leaks to GitHub.",
        "Automated Seeding: Built seed_db.py to instantly initialize demo users, courses, hostels, and academic records.",
        "Unit Test Verification: Ran Django test suite verifying 13/13 unit tests pass before any production push."
    ]
    for idx, ps in enumerate(prod_steps):
        p = ptf.paragraphs[0] if idx == 0 else ptf.add_paragraph()
        p.text = "• " + ps
        p.font.size = Pt(15.5)
        p.font.color.rgb = COLOR_TEXT_MAIN
        p.space_after = Pt(10)

    # =========================================================================
    # SLIDE 5: TERRAFORM & AWS INFRASTRUCTURE
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Infrastructure as Code: Provisioning with Terraform", "Cloud Infrastructure")

    # Left Column: How it was created
    add_card(s5, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.0), title="Terraform Configuration Files", title_color=COLOR_PRIMARY)
    t_box = s5.shapes.add_textbox(Inches(1.05), Inches(2.5), Inches(5.1), Inches(4.0))
    ttf = t_box.text_frame
    ttf.word_wrap = True

    tf_files = [
        "main.tf: Defines AWS provider (ap-south-1), queries official Ubuntu 22.04 LTS AMIs, and specifies the 2 EC2 instances.",
        "security_groups.tf: Configures firewall rules for App Server (ports 22, 80, 443, 5666) and Monitoring Server (ports 22, 80).",
        "variables.tf: Parameterizes instance types (t3.micro), region, and key pair names for reusability across environments.",
        "outputs.tf: Automatically captures and prints the public IP addresses of both provisioned servers.",
        "terraform.tfvars: Safely stores sensitive AWS credentials locally without committing them to version control."
    ]
    for idx, t in enumerate(tf_files):
        p = ttf.paragraphs[0] if idx == 0 else ttf.add_paragraph()
        p.text = "• " + t
        p.font.size = Pt(15)
        p.font.color.rgb = COLOR_TEXT_MAIN
        p.space_after = Pt(10)

    # Right Column: The Execution Commands & AWS Outcome
    add_card(s5, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0), title="Execution & Provisioned Resources", title_color=COLOR_ACCENT)
    e_box = s5.shapes.add_textbox(Inches(7.05), Inches(2.5), Inches(5.2), Inches(4.0))
    etf = e_box.text_frame
    etf.word_wrap = True

    tf_exec = [
        "1. terraform init: Downloads the AWS HashiCorp provider plugins.",
        "2. terraform plan: Previews exact cloud resources before creation.",
        "3. terraform apply: Provisions both EC2 instances in ~60 seconds.",
        "App Server Instance: edutrack-lms-app-server (t3.micro, 20GB SSD, IP: 13.203.86.239).",
        "Monitoring Server Instance: edutrack-lms-monitoring-server (t3.micro, 20GB SSD, IP: 13.233.158.69).",
        "4. terraform destroy: Destroys all AWS resources with one command when testing is complete to avoid unexpected billing."
    ]
    for idx, e in enumerate(tf_exec):
        p = etf.paragraphs[0] if idx == 0 else etf.add_paragraph()
        p.text = "• " + e
        p.font.size = Pt(15)
        p.font.color.rgb = COLOR_TEXT_MAIN
        p.space_after = Pt(8)

    # =========================================================================
    # SLIDE 6: ANSIBLE AUTOMATION & DEPLOYMENT
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Configuration Management & Deployment with Ansible", "Automation Layer")

    # Left Card: Playbook & Roles
    add_card(s6, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.0), title="Ansible Architecture & Roles", title_color=COLOR_PRIMARY)
    a_box = s6.shapes.add_textbox(Inches(1.05), Inches(2.5), Inches(5.1), Inches(4.0))
    atf = a_box.text_frame
    atf.word_wrap = True

    ans_roles = [
        "SSH-Based & Agentless: Connects securely to EC2 instances using edutrack-key.pem without needing client agent software.",
        "inventory.ini: Maintains target IP addresses for app_servers and monitoring_servers with global Python interpreters.",
        "Role 'django': Installs system packages, clones GitHub repo, creates venv, runs migrate and collectstatic.",
        "Role 'gunicorn': Sets up systemd service unit with 3 worker processes binding to 127.0.0.1:8000.",
        "Role 'nginx': Deploys reverse proxy config, routes /static/ directly, and proxies web requests to Gunicorn."
    ]
    for idx, ar in enumerate(ans_roles):
        p = atf.paragraphs[0] if idx == 0 else atf.add_paragraph()
        p.text = "• " + ar
        p.font.size = Pt(15)
        p.font.color.rgb = COLOR_TEXT_MAIN
        p.space_after = Pt(10)

    # Right Card: The Core DevOps Benefit (Idempotency)
    add_card(s6, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0), title="Why Ansible? Idempotency & Speed", title_color=COLOR_SUCCESS)
    i_box = s6.shapes.add_textbox(Inches(7.05), Inches(2.5), Inches(5.2), Inches(4.0))
    itf = i_box.text_frame
    itf.word_wrap = True

    benefits = [
        "True Idempotency: Running the playbook once or a hundred times produces the exact same desired state without side effects.",
        "Automated Secret Generation: Automatically generates a secure 50-character Django SECRET_KEY on first run and preserves it.",
        "Zero-Downtime Code Updates: Developers push to GitHub -> run deploy.yml -> Ansible pulls code and smoothly restarts Gunicorn.",
        "Automated Error Recovery: If Gunicorn crashes, systemd automatically restarts it within 3 seconds.",
        "Repeatable Environments: New servers can be spun up and fully configured in under 3 minutes."
    ]
    for idx, b in enumerate(benefits):
        p = itf.paragraphs[0] if idx == 0 else itf.add_paragraph()
        p.text = "• " + b
        p.font.size = Pt(15)
        p.font.color.rgb = COLOR_TEXT_MAIN
        p.space_after = Pt(10)

    # =========================================================================
    # SLIDE 7: NAGIOS MONITORING & ALERTING
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Proactive Health Monitoring with Nagios Core & NRPE", "Monitoring Layer")

    # Left Card: How Monitoring Works
    add_card(s7, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.0), title="Monitoring Architecture", title_color=COLOR_PRIMARY)
    n_box = s7.shapes.add_textbox(Inches(1.05), Inches(2.5), Inches(5.1), Inches(4.0))
    ntf = n_box.text_frame
    ntf.word_wrap = True

    nag_arch = [
        "Dedicated Monitoring Server: Runs Nagios Core 4.4 on a separate EC2 instance (13.233.158.69) for complete isolation.",
        "NRPE Agent (Port 5666): Installed on the App Server to securely run local system checks and report back to Nagios.",
        "Web Dashboard: Apache-powered real-time portal showing green (OK), yellow (WARNING), and red (CRITICAL) states.",
        "Polling Frequency: Active checks run every 3 to 5 minutes with automatic retry policies on intermittent failures.",
        "Security Restricted: NRPE configuration restricts check queries strictly to the Nagios server's private/public IP."
    ]
    for idx, na in enumerate(nag_arch):
        p = ntf.paragraphs[0] if idx == 0 else ntf.add_paragraph()
        p.text = "• " + na
        p.font.size = Pt(15)
        p.font.color.rgb = COLOR_TEXT_MAIN
        p.space_after = Pt(10)

    # Right Card: 9 Monitored Metrics & Thresholds
    add_card(s7, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0), title="The 9 Live Monitored Services", title_color=COLOR_ACCENT)
    s_box = s7.shapes.add_textbox(Inches(7.05), Inches(2.5), Inches(5.2), Inches(4.0))
    stf = s_box.text_frame
    stf.word_wrap = True

    services_list = [
        "1. Server Ping: Host availability & packet loss detection.",
        "2. SSH Service: Port 22 connectivity for remote access.",
        "3. HTTP Nginx Web Server: Port 80 availability & HTTP status.",
        "4. Django Application Response: Confirms HTTP 200 on home page.",
        "5. CPU Utilization: Warns at 80% load, Critical at 90% load.",
        "6. RAM Memory Usage: Custom bash plugin; Warns at 85%, Critical at 95%.",
        "7. Disk Space Utilization: Warns at 80% used, Critical at 90% used.",
        "8. Nginx Process: Verifies master & worker processes are active.",
        "9. Gunicorn Process: Verifies WSGI daemon processes are running."
    ]
    for idx, sl in enumerate(services_list):
        p = stf.paragraphs[0] if idx == 0 else stf.add_paragraph()
        p.text = "• " + sl
        p.font.size = Pt(14)
        p.font.color.rgb = COLOR_TEXT_MAIN
        p.space_after = Pt(4)

    # =========================================================================
    # SLIDE 8: VISUAL DIAGRAM: DEVOPS DEPLOYMENT PIPELINE
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "Visual Architecture: DevOps Deployment Pipeline", "System Diagram")

    # Step-by-step pipeline diagram using clean horizontal visual flow
    steps = [
        {"num": "1", "title": "Developer / Git", "desc": "Code committed & pushed to GitHub main branch", "color": COLOR_PRIMARY, "x": Inches(0.8)},
        {"num": "2", "title": "Terraform", "desc": "Provisions 2 AWS EC2 Instances & Security Groups", "color": COLOR_ACCENT, "x": Inches(3.2)},
        {"num": "3", "title": "Ansible", "desc": "Automates venv, pip, Nginx, Gunicorn & migrations", "color": COLOR_PRIMARY, "x": Inches(5.6)},
        {"num": "4", "title": "AWS App Server", "desc": "Nginx (:80) -> Gunicorn (:8000) -> Django LMS", "color": COLOR_SUCCESS, "x": Inches(8.0)},
        {"num": "5", "title": "Nagios Server", "desc": "Monitors 9 metrics 24/7 via NRPE (:5666)", "color": COLOR_ORANGE, "x": Inches(10.4)}
    ]

    for idx, st in enumerate(steps):
        # Card Box
        card = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, st["x"], Inches(2.0), Inches(2.1), Inches(3.4))
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_CARD_BG
        card.line.color.rgb = st["color"]
        card.line.width = Pt(2)

        # Step Number Badge
        badge = s8.shapes.add_shape(MSO_SHAPE.OVAL, st["x"] + Inches(0.75), Inches(2.2), Inches(0.6), Inches(0.6))
        badge.fill.solid()
        badge.fill.fore_color.rgb = st["color"]
        badge.line.fill.background()
        tf_b = badge.text_frame
        p_b = tf_b.paragraphs[0]
        p_b.text = st["num"]
        p_b.font.size = Pt(16)
        p_b.font.bold = True
        p_b.font.color.rgb = RGBColor(255, 255, 255)
        p_b.alignment = PP_ALIGN.CENTER

        # Title
        tb_t = s8.shapes.add_textbox(st["x"] + Inches(0.1), Inches(2.9), Inches(1.9), Inches(0.7))
        tf_t = tb_t.text_frame
        tf_t.word_wrap = True
        p_t = tf_t.paragraphs[0]
        p_t.text = st["title"]
        p_t.font.size = Pt(16)
        p_t.font.bold = True
        p_t.font.color.rgb = st["color"]
        p_t.alignment = PP_ALIGN.CENTER

        # Description
        tb_d = s8.shapes.add_textbox(st["x"] + Inches(0.1), Inches(3.6), Inches(1.9), Inches(1.6))
        tf_d = tb_d.text_frame
        tf_d.word_wrap = True
        p_d = tf_d.paragraphs[0]
        p_d.text = st["desc"]
        p_d.font.size = Pt(13)
        p_d.font.color.rgb = COLOR_TEXT_MAIN
        p_d.alignment = PP_ALIGN.CENTER

        # Arrow connector between cards
        if idx < len(steps) - 1:
            arrow = s8.shapes.add_shape(
                MSO_SHAPE.RIGHT_ARROW,
                st["x"] + Inches(2.15), Inches(3.5), Inches(0.2), Inches(0.3)
            )
            arrow.fill.solid()
            arrow.fill.fore_color.rgb = COLOR_ACCENT
            arrow.line.fill.background()

    # Bottom summary banner
    add_card(s8, Inches(0.8), Inches(5.7), Inches(11.7), Inches(1.3), title="", bg_color=COLOR_CARD_BG)
    sum_box = s8.shapes.add_textbox(Inches(1.0), Inches(5.8), Inches(11.3), Inches(1.1))
    stf2 = sum_box.text_frame
    stf2.word_wrap = True
    sp1 = stf2.paragraphs[0]
    sp1.text = "Key Takeaway: Completely Closed-Loop DevOps Pipeline"
    sp1.font.size = Pt(16)
    sp1.font.bold = True
    sp1.font.color.rgb = COLOR_PRIMARY
    sp1.space_after = Pt(2)

    sp2 = stf2.add_paragraph()
    sp2.text = "Infrastructure is declared in code -> provisioned automatically -> deployed without manual SSH -> verified continuously with live telemetry."
    sp2.font.size = Pt(15)
    sp2.font.color.rgb = COLOR_TEXT_MUTED

    # =========================================================================
    # SLIDE 9: VISUAL DIAGRAM: DEVELOPMENT & DEVOPS LIFECYCLE
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "Visual Diagram: The End-to-End Development Lifecycle", "Process Workflow")

    lifecycle_phases = [
        {"phase": "1. Plan & Code", "tool": "Django 6.1 & Python", "desc": "Build LMS modules, unit tests, and templates locally."},
        {"phase": "2. Version Control", "tool": "Git & GitHub", "desc": "Push clean code; secrets isolated in .env and .gitignore."},
        {"phase": "3. Provision Cloud", "tool": "Terraform & AWS", "desc": "Create EC2 instances, VPC, and firewalls in ap-south-1."},
        {"phase": "4. Configure & Deploy", "tool": "Ansible Playbooks", "desc": "Install packages, pull code, run migrate & collectstatic."},
        {"phase": "5. Run in Production", "tool": "Nginx + Gunicorn", "desc": "High-concurrency reverse proxy & WSGI systemd service."},
        {"phase": "6. Monitor & Alert", "tool": "Nagios Core & NRPE", "desc": "Continuous checks on 9 service metrics with auto-alerts."}
    ]

    for idx, lp in enumerate(lifecycle_phases):
        row = idx // 3
        col = idx % 3
        x = Inches(0.8) + col * Inches(3.95)
        y = Inches(1.8) + row * Inches(2.6)

        add_card(s9, x, y, Inches(3.7), Inches(2.35), title=lp["phase"], title_color=COLOR_PRIMARY)
        b = s9.shapes.add_textbox(x + Inches(0.2), y + Inches(0.75), Inches(3.3), Inches(1.4))
        tf = b.text_frame
        tf.word_wrap = True

        p_t = tf.paragraphs[0]
        p_t.text = "Tool: " + lp["tool"]
        p_t.font.size = Pt(15)
        p_t.font.bold = True
        p_t.font.color.rgb = COLOR_ACCENT
        p_t.space_after = Pt(4)

        p_d = tf.add_paragraph()
        p_d.text = lp["desc"]
        p_d.font.size = Pt(14)
        p_d.font.color.rgb = COLOR_TEXT_MAIN

    # =========================================================================
    # SLIDE 10: LIVE DEMONSTRATION & TEST RESULTS
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "Live Deployment Verification & Chaos Testing", "Demonstration")

    # Left Card: Live Deployment Endpoints
    add_card(s10, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.0), title="Active Cloud Endpoints", title_color=COLOR_SUCCESS)
    ep_box = s10.shapes.add_textbox(Inches(1.05), Inches(2.5), Inches(5.1), Inches(4.0))
    eptf = ep_box.text_frame
    eptf.word_wrap = True

    endpoints_data = [
        "AWS Cloud Region: ap-south-1 (Mumbai Region, India).",
        "EduTrack LMS Web App: http://13.203.86.239/ (HTTP 200 OK).",
        "Django Admin Portal: http://13.203.86.239/admin/.",
        "Nagios Monitoring UI: http://13.233.158.69/nagios/ (HTTP 200 OK).",
        "GitHub Repository: github.com/student-omprakash/edutrack-lms.",
        "Static & Media Assets: High-performance delivery verified via Nginx without Django overhead."
    ]
    for idx, ep in enumerate(endpoints_data):
        p = eptf.paragraphs[0] if idx == 0 else eptf.add_paragraph()
        p.text = "• " + ep
        p.font.size = Pt(15)
        p.font.color.rgb = COLOR_TEXT_MAIN
        p.space_after = Pt(8)

    # Right Card: Chaos Alert Simulation
    add_card(s10, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0), title="Chaos Alert Simulation Test", title_color=COLOR_ORANGE)
    ct_box = s10.shapes.add_textbox(Inches(7.05), Inches(2.5), Inches(5.2), Inches(4.0))
    cttf = ct_box.text_frame
    cttf.word_wrap = True

    chaos_steps = [
        "Test Scenario: How does the system respond when an unexpected crash happens?",
        "1. Baseline: All 9 Nagios checks show status OK (Green).",
        "2. Chaos Injection: Manually stopped Gunicorn daemon via 'sudo systemctl stop gunicorn'.",
        "3. Instant Alert: Nagios immediately detected the failure and flagged 'Gunicorn Django Process' as CRITICAL (Red).",
        "4. Auto Recovery: Restarted Gunicorn; Nagios re-checked and automatically restored status to OK (Green).",
        "Conclusion: 100% operational visibility and instant failure detection proven live."
    ]
    for idx, cs in enumerate(chaos_steps):
        p = cttf.paragraphs[0] if idx == 0 else cttf.add_paragraph()
        p.text = "• " + cs
        p.font.size = Pt(15)
        p.font.color.rgb = COLOR_TEXT_MAIN
        p.space_after = Pt(8)

    # =========================================================================
    # SLIDE 11: CONCLUSION & KEY LEARNINGS (Thank You)
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "Project Summary & Engineering Learnings", "Conclusion")

    # Left Card: Summary of Achievements
    add_card(s11, Inches(0.8), Inches(1.8), Inches(5.6), Inches(5.0), title="Key Achievements", title_color=COLOR_PRIMARY)
    ach_box = s11.shapes.add_textbox(Inches(1.05), Inches(2.5), Inches(5.1), Inches(4.0))
    actf = ach_box.text_frame
    actf.word_wrap = True

    achievements = [
        "Seamless Full-Stack Integration: 8 institutional LMS modules operating smoothly on modern Django 6.1.",
        "Production-Grade Automation: Eliminated all manual SSH configuration with Terraform and Ansible.",
        "Resilient Infrastructure: 24/7 proactive monitoring via Nagios Core prevents unhandled application downtime.",
        "Security Best Practices: Complete decoupling of secrets, SSH key authentication, and isolated security groups.",
        "Enterprise-Ready Architecture: A proven blueprint scalable from a college project to real institutional deployment."
    ]
    for idx, a in enumerate(achievements):
        p = actf.paragraphs[0] if idx == 0 else actf.add_paragraph()
        p.text = "• " + a
        p.font.size = Pt(15.5)
        p.font.color.rgb = COLOR_TEXT_MAIN
        p.space_after = Pt(10)

    # Right Card: Thank You & Q&A
    add_card(s11, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0), title="Thank You!", title_color=COLOR_ACCENT)
    ty_box = s11.shapes.add_textbox(Inches(7.05), Inches(2.6), Inches(5.2), Inches(3.8))
    tytf = ty_box.text_frame
    tytf.word_wrap = True

    tp1 = tytf.paragraphs[0]
    tp1.text = "Questions & Answers"
    tp1.font.size = Pt(24)
    tp1.font.bold = True
    tp1.font.color.rgb = COLOR_PRIMARY
    tp1.space_after = Pt(14)

    tp2 = tytf.add_paragraph()
    tp2.text = "Presented by:"
    tp2.font.size = Pt(16)
    tp2.font.color.rgb = COLOR_TEXT_MUTED
    tp2.space_after = Pt(4)

    tp3 = tytf.add_paragraph()
    tp3.text = "Om Prakash Kewatiya (12316999)"
    tp3.font.size = Pt(20)
    tp3.font.bold = True
    tp3.font.color.rgb = COLOR_ACCENT
    tp3.space_after = Pt(4)

    tp4 = tytf.add_paragraph()
    tp4.text = "B.Tech CSE | Section K2O2314"
    tp4.font.size = Pt(16)
    tp4.font.color.rgb = COLOR_TEXT_MUTED
    tp4.space_after = Pt(14)

    tp5 = tytf.add_paragraph()
    tp5.text = "Project Guide: Dr. Harpreet Kaur"
    tp5.font.size = Pt(16)
    tp5.font.bold = True
    tp5.font.color.rgb = COLOR_PRIMARY

    prs.save(filename)
    print(f"Presentation successfully saved to: {filename}")

if __name__ == "__main__":
    output_path = "/Users/omprakashkewatiya/Desktop/LMS(Django)/EduTrack_LMS_DevOps_Presentation.pptx"
    create_presentation(output_path)
