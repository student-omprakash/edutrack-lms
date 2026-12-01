#!/usr/bin/env python3
"""
Generate a human-crafted, projector-ready 16:9 PowerPoint presentation (12 slides)
for EduTrack: Cloud-Automated Smart Learning Management System.

Design & Content Principles:
  - Clean white/light backgrounds (NO dark themes)
  - Large, high-contrast fonts readable from the back of a classroom
  - Strong, clear points covering:
      * Exact AWS EC2 machines created and what each machine does
      * Control Node (Mac) vs. Managed Nodes (EC2) + where Terraform & Ansible live
      * Exact Terraform, Ansible, and Nagios files used
      * Key DevOps & AWS concepts (IaC, Idempotency, Continuous Enforcement, Security)
      * Native visual diagrams for Pipeline, Control-vs-Managed, and Lifecycle
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE


def create_presentation(filename):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Clean Light Color Palette
    COLOR_BG = RGBColor(255, 255, 255)          # Pure White
    COLOR_CARD_BG = RGBColor(248, 250, 252)     # Soft Slate 50
    COLOR_CARD_ALT = RGBColor(239, 246, 255)    # Very Soft Blue Tint
    COLOR_CARD_BORDER = RGBColor(203, 213, 225) # Slate 300
    COLOR_PRIMARY = RGBColor(30, 58, 138)       # Deep Navy (#1E3A8A)
    COLOR_ACCENT = RGBColor(37, 99, 235)        # Royal Blue (#2563EB)
    COLOR_SUCCESS = RGBColor(5, 150, 105)       # Emerald (#059669)
    COLOR_ORANGE = RGBColor(217, 70, 15)        # Warm Burnt Orange
    COLOR_TEXT_MAIN = RGBColor(15, 23, 42)      # Dark Slate 900
    COLOR_TEXT_MUTED = RGBColor(71, 85, 105)    # Slate 600

    blank_layout = prs.slide_layouts[6]

    def set_white_bg(slide):
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = COLOR_BG

    def add_header(slide, title_text, category_text="", slide_num=None):
        set_white_bg(slide)
        if category_text:
            cat_box = slide.shapes.add_textbox(Inches(0.75), Inches(0.32), Inches(10.5), Inches(0.35))
            tf_c = cat_box.text_frame
            tf_c.word_wrap = True
            p_c = tf_c.paragraphs[0]
            p_c.text = category_text.upper()
            p_c.font.size = Pt(12)
            p_c.font.bold = True
            p_c.font.color.rgb = COLOR_ACCENT

        if slide_num is not None:
            num_box = slide.shapes.add_textbox(Inches(11.6), Inches(0.32), Inches(1.0), Inches(0.35))
            tf_n = num_box.text_frame
            p_n = tf_n.paragraphs[0]
            p_n.text = f"{slide_num} / 12"
            p_n.font.size = Pt(12)
            p_n.font.bold = True
            p_n.font.color.rgb = COLOR_TEXT_MUTED
            p_n.alignment = PP_ALIGN.RIGHT

        title_top = Inches(0.62) if category_text else Inches(0.45)
        title_box = slide.shapes.add_textbox(Inches(0.75), title_top, Inches(11.8), Inches(0.75))
        tf = title_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.size = Pt(28)
        p.font.bold = True
        p.font.color.rgb = COLOR_PRIMARY

        line = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(0.75), Inches(1.38), Inches(11.83), Inches(0.025)
        )
        line.fill.solid()
        line.fill.fore_color.rgb = COLOR_CARD_BORDER
        line.line.fill.background()

    def add_card(slide, left, top, width, height, title="", title_color=COLOR_PRIMARY,
                 bg_color=COLOR_CARD_BG, border_color=COLOR_CARD_BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.adjustments[0] = 0.03
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1.5)

        if title:
            tb = slide.shapes.add_textbox(left + Inches(0.25), top + Inches(0.18), width - Inches(0.5), Inches(0.5))
            tf = tb.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = title
            p.font.size = Pt(20)
            p.font.bold = True
            p.font.color.rgb = title_color
        return card

    def add_bullets(slide, left, top, width, height, items, font_size=16, space_after=10):
        """items can be list of strings or list of (bold_prefix, rest_text) tuples."""
        tb = slide.shapes.add_textbox(left, top, width, height)
        tf = tb.text_frame
        tf.word_wrap = True
        for idx, item in enumerate(items):
            p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
            p.space_after = Pt(space_after)
            if isinstance(item, tuple):
                r1 = p.add_run()
                r1.text = "• " + item[0] + " "
                r1.font.size = Pt(font_size)
                r1.font.bold = True
                r1.font.color.rgb = COLOR_PRIMARY

                r2 = p.add_run()
                r2.text = item[1]
                r2.font.size = Pt(font_size)
                r2.font.color.rgb = COLOR_TEXT_MAIN
            else:
                r = p.add_run()
                r.text = "• " + item
                r.font.size = Pt(font_size)
                r.font.color.rgb = COLOR_TEXT_MAIN

    # =========================================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_white_bg(s1)

    top_bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.16))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = COLOR_ACCENT
    top_bar.line.fill.background()

    tbox = s1.shapes.add_textbox(Inches(0.9), Inches(1.1), Inches(11.5), Inches(2.4))
    tf1 = tbox.text_frame
    tf1.word_wrap = True

    p0 = tf1.paragraphs[0]
    p0.text = "B.TECH CSE PROJECT PRESENTATION"
    p0.font.size = Pt(14)
    p0.font.bold = True
    p0.font.color.rgb = COLOR_ACCENT
    p0.space_after = Pt(12)

    p1 = tf1.add_paragraph()
    p1.text = "EduTrack: Cloud-Automated Smart Learning Management System"
    p1.font.size = Pt(36)
    p1.font.bold = True
    p1.font.color.rgb = COLOR_PRIMARY
    p1.space_after = Pt(10)

    p2 = tf1.add_paragraph()
    p2.text = "End-to-End AWS Cloud Provisioning, Ansible Automation & Nagios Monitoring"
    p2.font.size = Pt(21)
    p2.font.color.rgb = COLOR_TEXT_MUTED

    # Student Card
    add_card(s1, Inches(0.9), Inches(4.0), Inches(5.55), Inches(2.55), title="Presented By", title_color=COLOR_ACCENT)
    add_bullets(
        s1, Inches(1.15), Inches(4.72), Inches(5.05), Inches(1.7),
        [
            ("Student Name:", "Om Prakash Kewatiya"),
            ("Registration No.:", "12316999"),
            ("Programme / Section:", "B.Tech CSE | Section K2O2314"),
        ],
        font_size=17, space_after=8
    )

    # Guide & Cloud Stack Card
    add_card(s1, Inches(6.85), Inches(4.0), Inches(5.55), Inches(2.55), title="Faculty Guide & DevOps Stack", title_color=COLOR_PRIMARY)
    add_bullets(
        s1, Inches(7.1), Inches(4.72), Inches(5.05), Inches(1.7),
        [
            ("Project Guide:", "Dr. Harpreet Kaur"),
            ("Department:", "Computer Science & Engineering"),
            ("Core Stack:", "Django, AWS EC2, Terraform, Ansible, Nagios"),
        ],
        font_size=17, space_after=8
    )

    # =========================================================================
    # SLIDE 2: PROBLEM STATEMENT & WHY DEVOPS
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Problem Statement & Why DevOps Automation?", "Introduction", 2)

    add_card(s2, Inches(0.75), Inches(1.65), Inches(5.7), Inches(5.25),
             title="Traditional Manual Deployment Issues", title_color=COLOR_ORANGE)
    add_bullets(
        s2, Inches(1.0), Inches(2.35), Inches(5.2), Inches(4.3),
        [
            ("Manual Server Setup:", "Engineers SSH into servers and install packages by hand — slow and error-prone."),
            ("Configuration Drift:", "Servers diverge over time when manual edits are made directly in production."),
            ("Silent Downtime:", "Traffic spikes during exams or quizzes crash Gunicorn without immediate alerts."),
            ("No Reproducibility:", "Rebuilding a failed cloud server from scratch wastes hours of manual effort."),
        ],
        font_size=17, space_after=16
    )

    add_card(s2, Inches(6.85), Inches(1.65), Inches(5.7), Inches(5.25),
             title="EduTrack Automated DevOps Solution", title_color=COLOR_SUCCESS, bg_color=COLOR_CARD_ALT)
    add_bullets(
        s2, Inches(7.1), Inches(2.35), Inches(5.2), Inches(4.3),
        [
            ("Infrastructure as Code:", "Terraform defines EC2 instances & firewalls in code — repeatable in under 2 minutes."),
            ("Agentless Deployment:", "Ansible pulls code from GitHub and configures Django, Gunicorn & Nginx automatically."),
            ("24/7 Watchdog Monitoring:", "A dedicated Nagios server checks 9 health metrics and raises instant alerts."),
            ("Continuous Enforcement:", "Idempotent playbooks restore desired server state automatically and eliminate drift."),
        ],
        font_size=17, space_after=16
    )

    # =========================================================================
    # SLIDE 3: CONTROL NODE vs MANAGED NODES (WHERE TERRAFORM & ANSIBLE LIVE)
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Control Node vs. Managed Nodes (Where Tools Live)", "Node Architecture", 3)

    # Left: 1 Control Node
    add_card(s3, Inches(0.75), Inches(1.65), Inches(4.85), Inches(4.35),
             title="1 Control Node (Local Mac)", title_color=COLOR_ACCENT, bg_color=COLOR_CARD_ALT, border_color=COLOR_ACCENT)
    add_bullets(
        s3, Inches(0.98), Inches(2.32), Inches(4.4), Inches(3.5),
        [
            ("Role:", "Central master controller that gives all orders."),
            ("Installed Tools:", "Terraform, Ansible (15.0), and AWS CLI."),
            ("Holds Blueprints:", "main.tf, inventory.ini, playbooks/*.yml, and ~/.ssh/edutrack-key.pem."),
            ("Security:", "Private to developer; never exposed to students."),
        ],
        font_size=16, space_after=12
    )

    # Middle Arrow & Connection Label
    arrow_lbl = s3.shapes.add_textbox(Inches(5.68), Inches(2.55), Inches(1.95), Inches(0.95))
    tf_al = arrow_lbl.text_frame
    tf_al.word_wrap = True
    pa1 = tf_al.paragraphs[0]
    pa1.text = "AWS API +\nAgentless SSH\n(Port 22)"
    pa1.font.size = Pt(14)
    pa1.font.bold = True
    pa1.font.color.rgb = COLOR_PRIMARY
    pa1.alignment = PP_ALIGN.CENTER

    mid_arrow = s3.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(5.85), Inches(3.55), Inches(1.6), Inches(0.45))
    mid_arrow.fill.solid()
    mid_arrow.fill.fore_color.rgb = COLOR_ACCENT
    mid_arrow.line.fill.background()

    # Right: 2 Managed Nodes
    add_card(s3, Inches(7.7), Inches(1.65), Inches(4.88), Inches(4.35),
             title="2 Managed Nodes (AWS EC2)", title_color=COLOR_SUCCESS, bg_color=COLOR_CARD_BG, border_color=COLOR_SUCCESS)
    add_bullets(
        s3, Inches(7.95), Inches(2.32), Inches(4.4), Inches(3.5),
        [
            ("Role:", "Target cloud servers executing live workloads."),
            ("Node 1 (App):", "edutrack-lms-app-server (13.203.86.239)"),
            ("Node 2 (Monitor):", "edutrack-lms-monitoring-server (13.233.158.69)"),
            ("Agentless Rule:", "NO Terraform or Ansible installed on these servers — Ansible manages them over SSH!"),
        ],
        font_size=16, space_after=12
    )

    # Bottom Key Difference Bar
    add_card(s3, Inches(0.75), Inches(6.2), Inches(11.83), Inches(0.9), title="", bg_color=COLOR_CARD_BG)
    diff_tb = s3.shapes.add_textbox(Inches(0.95), Inches(6.32), Inches(11.4), Inches(0.7))
    dtf = diff_tb.text_frame
    dtf.word_wrap = True
    dp = dtf.paragraphs[0]
    r_b = dp.add_run()
    r_b.text = "Key Viva Point — 1 Central Control Node → 2 Managed Nodes: "
    r_b.font.size = Pt(16)
    r_b.font.bold = True
    r_b.font.color.rgb = COLOR_PRIMARY
    r_t = dp.add_run()
    r_t.text = "Your Mac controls provisioning and deployment; AWS EC2 nodes only run the production web app and Nagios monitor."
    r_t.font.size = Pt(16)
    r_t.font.color.rgb = COLOR_TEXT_MAIN

    # =========================================================================
    # SLIDE 4: THE TWO EC2 MACHINES & WHAT EACH MACHINE DOES
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "AWS Cloud Machines Created & Their Exact Roles", "EC2 Infrastructure", 4)

    # Machine 1 Card
    add_card(s4, Inches(0.75), Inches(1.65), Inches(5.7), Inches(4.25),
             title="EC2 #1: edutrack-lms-app-server", title_color=COLOR_ACCENT, border_color=COLOR_ACCENT)
    add_bullets(
        s4, Inches(1.0), Inches(2.3), Inches(5.2), Inches(3.45),
        [
            ("AWS Specs:", "t3.micro | Ubuntu 22.04 | 20GB SSD | ap-south-1"),
            ("Public IP:", "13.203.86.239 (Ports 22, 80, 443, 5666)"),
            ("Nginx (:80):", "Receives user traffic, serves /static/ & /media/, reverse-proxies to Gunicorn."),
            ("Gunicorn (:8000):", "3 WSGI workers running Django managed by systemd."),
            ("NRPE (:5666):", "Reports CPU, RAM, Disk & process health to Nagios."),
        ],
        font_size=15.5, space_after=9
    )

    # Machine 2 Card
    add_card(s4, Inches(6.85), Inches(1.65), Inches(5.7), Inches(4.25),
             title="EC2 #2: edutrack-lms-monitoring-server", title_color=COLOR_SUCCESS, border_color=COLOR_SUCCESS)
    add_bullets(
        s4, Inches(7.1), Inches(2.3), Inches(5.2), Inches(3.45),
        [
            ("AWS Specs:", "t3.micro | Ubuntu 22.04 | 20GB SSD | ap-south-1"),
            ("Public IP:", "13.233.158.69 (Ports 22, 80)"),
            ("Nagios Core 4.4:", "Polls App Server every 3–5 mins across 9 checks."),
            ("Apache2 (:80):", "Serves live dashboard at /nagios/ with auth."),
            ("Check Plugins:", "Uses check_http, check_ssh, check_ping & check_nrpe."),
        ],
        font_size=15.5, space_after=9
    )

    # Bottom Banner: Why 2 Separate Machines?
    add_card(s4, Inches(0.75), Inches(6.08), Inches(11.8), Inches(1.02), title="", bg_color=COLOR_CARD_ALT)
    why_tb = s4.shapes.add_textbox(Inches(0.95), Inches(6.18), Inches(11.4), Inches(0.85))
    wtf = why_tb.text_frame
    wtf.word_wrap = True
    wp = wtf.paragraphs[0]
    wr1 = wp.add_run()
    wr1.text = "Why 2 Separate EC2 Machines Instead of 1?  "
    wr1.font.size = Pt(16)
    wr1.font.bold = True
    wr1.font.color.rgb = COLOR_PRIMARY
    wr2 = wp.add_run()
    wr2.text = "(1) Fault Isolation: If the App Server crashes, Nagios stays alive to alert you.  (2) Zero Performance Overhead on students.  (3) Tests real external HTTP reachability."
    wr2.font.size = Pt(15.5)
    wr2.font.color.rgb = COLOR_TEXT_MAIN

    # =========================================================================
    # SLIDE 5: WHAT EACH TOOL DOES IN THIS PROJECT
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Core DevOps & AWS Tools: What Each Tool Does", "Toolchain", 5)

    tool_cards = [
        ("Terraform", "Infrastructure as Code",
         "Declares EC2 servers, dynamic Ubuntu AMI lookup, and Security Group firewalls in HCL code.", COLOR_ACCENT, Inches(0.75), Inches(1.65)),
        ("Ansible", "Config & Enforcement",
         "Connects via SSH to install packages, pull GitHub code, run migrations & prevent config drift.", COLOR_PRIMARY, Inches(4.78), Inches(1.65)),
        ("Nagios + NRPE", "24/7 Live Monitoring",
         "Tracks Ping, SSH, HTTP, Django latency, CPU, RAM, Disk, Nginx & Gunicorn with alerts.", COLOR_SUCCESS, Inches(8.81), Inches(1.65)),
        ("AWS CLI & EC2", "Cloud Compute & VPC",
         "Authenticated to Mumbai region (ap-south-1); provisions key pair edutrack-key & t3.micro VMs.", COLOR_ORANGE, Inches(0.75), Inches(4.45)),
        ("Nginx & Gunicorn", "Web Server Stack",
         "Nginx serves static/media files and proxies traffic to Gunicorn's 3 Django WSGI worker processes.", COLOR_PRIMARY, Inches(4.78), Inches(4.45)),
        ("Git & GitHub", "Single Source of Truth",
         "Hosts edutrack-lms repo cleanly without secrets so Ansible pulls exact production code.", COLOR_ACCENT, Inches(8.81), Inches(4.45)),
    ]

    for name, role, desc, col, x, y in tool_cards:
        add_card(s5, x, y, Inches(3.75), Inches(2.55), title=name, title_color=col)
        tb = s5.shapes.add_textbox(x + Inches(0.22), y + Inches(0.72), Inches(3.3), Inches(1.65))
        tf = tb.text_frame
        tf.word_wrap = True
        pr = tf.paragraphs[0]
        pr.text = role
        pr.font.size = Pt(15)
        pr.font.bold = True
        pr.font.color.rgb = COLOR_TEXT_MUTED
        pr.space_after = Pt(6)

        pd = tf.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(15)
        pd.font.color.rgb = COLOR_TEXT_MAIN

    # =========================================================================
    # SLIDE 6: EXACT TERRAFORM FILES USED TO CREATE EC2 INSTANCES
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Terraform Files Used to Provision AWS EC2 Instances", "Infrastructure as Code", 6)

    add_card(s6, Inches(0.75), Inches(1.65), Inches(6.2), Inches(5.3),
             title="Files in devops/terraform/", title_color=COLOR_PRIMARY)
    add_bullets(
        s6, Inches(1.0), Inches(2.3), Inches(5.7), Inches(4.45),
        [
            ("main.tf:", "Defines AWS provider, auto-finds Ubuntu 22.04 AMI via data \"aws_ami\", and creates aws_instance.app_server & aws_instance.monitoring_server."),
            ("security_groups.tf:", "Creates edutrack-app-sg (ports 22, 80, 443, 5666) & edutrack-monitoring-sg (ports 22, 80)."),
            ("variables.tf:", "Parameterizes region (ap-south-1), instance_type (t3.micro), and key_pair_name."),
            ("outputs.tf:", "Prints public IPs & ready-to-use SSH commands after creation."),
            ("terraform.tfvars:", "Holds AWS keys locally (excluded in .gitignore)."),
        ],
        font_size=15.5, space_after=11
    )

    add_card(s6, Inches(7.2), Inches(1.65), Inches(5.38), Inches(5.3),
             title="AWS Key Points & Lifecycle", title_color=COLOR_ACCENT, bg_color=COLOR_CARD_ALT)
    add_bullets(
        s6, Inches(7.45), Inches(2.3), Inches(4.9), Inches(4.45),
        [
            ("terraform init:", "Downloads HashiCorp AWS provider plugin (~> 5.0)."),
            ("terraform plan:", "Dry-run preview before creating billable resources."),
            ("terraform apply:", "Provisions both EC2 VMs & firewalls in ~60s."),
            ("terraform destroy:", "Deletes instances cleanly to prevent AWS charges."),
            ("AWS CLI Integration:", "Key pair edutrack-key.pem, VPC vpc-0de85227f93784240, & EC2 tags automated via CLI."),
        ],
        font_size=15.5, space_after=12
    )

    # =========================================================================
    # SLIDE 7: ANSIBLE AUTOMATION, IDEMPOTENCY & CONTINUOUS ENFORCEMENT
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Ansible Playbooks, Idempotency & Continuous Enforcement", "Automation & Governance", 7)

    add_card(s7, Inches(0.75), Inches(1.65), Inches(5.8), Inches(5.3),
             title="Files in devops/ansible/", title_color=COLOR_PRIMARY)
    add_bullets(
        s7, Inches(1.0), Inches(2.3), Inches(5.3), Inches(4.45),
        [
            ("inventory.ini:", "Defines [app_servers] (13.203.86.239) & [monitoring_servers] (13.233.158.69) with edutrack-key.pem."),
            ("playbooks/deploy.yml:", "Runs 3 roles: django (venv, pip, .env, migrate, collectstatic), gunicorn (systemd), and nginx (reverse proxy)."),
            ("playbooks/setup_nrpe.yml:", "Installs NRPE agent & custom check_mem.sh on App Server."),
            ("playbooks/setup_nagios.yml:", "Compiles Nagios Core 4.4 & deploys Nagios configs."),
            ("templates/env.j2:", "Generates production .env securely on the server."),
        ],
        font_size=15.5, space_after=10
    )

    add_card(s7, Inches(6.8), Inches(1.65), Inches(5.78), Inches(5.3),
             title="Continuous Enforcement & Idempotency", title_color=COLOR_SUCCESS)
    add_bullets(
        s7, Inches(7.05), Inches(2.3), Inches(5.3), Inches(4.45),
        [
            ("True Idempotency:", "Running deploy.yml 1x or 100x ensures exact desired state without breaking existing data or sessions."),
            ("What is Continuous Enforcement?", "Automatically keeping live servers aligned with Git blueprints to prevent Configuration Drift."),
            ("Managed by Ansible:", "Achieved via scheduled playbook runs, ansible-pull self-healing, or Nagios event triggers."),
            ("Auto-Recovery:", "Gunicorn systemd unit uses Restart=always (3s recovery) + handlers reload Nginx safely."),
        ],
        font_size=15.5, space_after=12
    )

    # =========================================================================
    # SLIDE 8: NAGIOS CORE & NRPE MONITORING (9 HEALTH CHECKS)
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "Nagios Monitoring Config & 9 Live Health Checks", "Observability", 8)

    add_card(s8, Inches(0.75), Inches(1.65), Inches(5.4), Inches(5.3),
             title="Nagios Files (devops/nagios/)", title_color=COLOR_PRIMARY)
    add_bullets(
        s8, Inches(1.0), Inches(2.3), Inches(4.9), Inches(4.45),
        [
            ("hosts.cfg:", "Registers edutrack-app-server (13.203.86.239) with 24x7 check-host-alive monitoring."),
            ("commands.cfg:", "Defines check_http_url and check_nrpe command templates."),
            ("services.cfg:", "Declares all 9 service checks with Warning & Critical thresholds."),
            ("NRPE Security:", "App server's /etc/nagios/nrpe.cfg allows queries ONLY from the Nagios server IP."),
            ("Web Dashboard:", "Accessible at http://13.233.158.69/nagios/ (nagiosadmin auth)."),
        ],
        font_size=15.5, space_after=12
    )

    add_card(s8, Inches(6.4), Inches(1.65), Inches(6.18), Inches(5.3),
             title="9 Verified Services (All Live Status: OK)", title_color=COLOR_SUCCESS, bg_color=COLOR_CARD_ALT)
    add_bullets(
        s8, Inches(6.65), Inches(2.3), Inches(5.7), Inches(4.45),
        [
            ("1. Server Ping:", "Checks network availability & packet loss."),
            ("2. SSH Service:", "Verifies Port 22 remote access is open."),
            ("3. HTTP Nginx:", "Verifies Port 80 web server responds."),
            ("4. Django Response:", "Tests live HTTP 200 OK on home page (/)."),
            ("5. CPU Load:", "Warn 80% / Crit 90% (observed: 0.00, 0.13, 0.14)."),
            ("6. RAM Usage:", "Warn 85% / Crit 95% via check_mem.sh (31% used)."),
            ("7. Disk Space:", "Warn 80% / Crit 90% (87% free space)."),
            ("8–9. Daemon Processes:", "Confirms 3 Nginx + 4 Gunicorn processes active."),
        ],
        font_size=14.5, space_after=6
    )

    # =========================================================================
    # SLIDE 9: VISUAL DIAGRAM — DEVOPS PIPELINE
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "Visual Diagram: End-to-End DevOps Automation Pipeline", "System Architecture", 9)

    pipeline_steps = [
        ("1", "GitHub Repo", "Clean Django & DevOps code pushed to main (no secrets).", COLOR_PRIMARY, Inches(0.75)),
        ("2", "Terraform / AWS CLI", "Creates EC2 VMs, Security Groups & edutrack-key.", COLOR_ACCENT, Inches(3.15)),
        ("3", "Control Node Ansible", "Agentless SSH deploy: venv, Nginx, Gunicorn & NRPE.", COLOR_PRIMARY, Inches(5.55)),
        ("4", "EC2 App Server", "Nginx (:80) -> Gunicorn (:8000) -> Django LMS.", COLOR_SUCCESS, Inches(7.95)),
        ("5", "EC2 Nagios Server", "Polls 9 checks over HTTP & NRPE (:5666) 24/7.", COLOR_ORANGE, Inches(10.35)),
    ]

    for idx, (num, title, desc, col, x) in enumerate(pipeline_steps):
        card = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.85), Inches(2.18), Inches(3.6))
        card.adjustments[0] = 0.05
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_CARD_BG
        card.line.color.rgb = col
        card.line.width = Pt(2)

        badge = s9.shapes.add_shape(MSO_SHAPE.OVAL, x + Inches(0.79), Inches(2.08), Inches(0.6), Inches(0.6))
        badge.fill.solid()
        badge.fill.fore_color.rgb = col
        badge.line.fill.background()
        pb = badge.text_frame.paragraphs[0]
        pb.text = num
        pb.font.size = Pt(18)
        pb.font.bold = True
        pb.font.color.rgb = RGBColor(255, 255, 255)
        pb.alignment = PP_ALIGN.CENTER

        tb_t = s9.shapes.add_textbox(x + Inches(0.1), Inches(2.85), Inches(1.98), Inches(0.75))
        tf_t = tb_t.text_frame
        tf_t.word_wrap = True
        pt = tf_t.paragraphs[0]
        pt.text = title
        pt.font.size = Pt(17)
        pt.font.bold = True
        pt.font.color.rgb = col
        pt.alignment = PP_ALIGN.CENTER

        tb_d = s9.shapes.add_textbox(x + Inches(0.12), Inches(3.65), Inches(1.94), Inches(1.6))
        tf_d = tb_d.text_frame
        tf_d.word_wrap = True
        pd = tf_d.paragraphs[0]
        pd.text = desc
        pd.font.size = Pt(14.5)
        pd.font.color.rgb = COLOR_TEXT_MAIN
        pd.alignment = PP_ALIGN.CENTER

        if idx < len(pipeline_steps) - 1:
            arr = s9.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, x + Inches(2.21), Inches(3.48), Inches(0.17), Inches(0.32))
            arr.fill.solid()
            arr.fill.fore_color.rgb = COLOR_ACCENT
            arr.line.fill.background()

    add_card(s9, Inches(0.75), Inches(5.75), Inches(11.83), Inches(1.2), title="", bg_color=COLOR_CARD_ALT)
    sb = s9.shapes.add_textbox(Inches(1.0), Inches(5.9), Inches(11.3), Inches(0.95))
    stf = sb.text_frame
    stf.word_wrap = True
    sp = stf.paragraphs[0]
    sr1 = sp.add_run()
    sr1.text = "End-to-End Request Flow: "
    sr1.font.size = Pt(16.5)
    sr1.font.bold = True
    sr1.font.color.rgb = COLOR_PRIMARY
    sr2 = sp.add_run()
    sr2.text = "Student Browser -> AWS Security Group (:80) -> Nginx (serves static CSS/JS directly) -> proxy_pass 127.0.0.1:8000 -> Gunicorn (3 workers) -> Django LMS -> SQLite DB."
    sr2.font.size = Pt(16)
    sr2.font.color.rgb = COLOR_TEXT_MAIN

    # =========================================================================
    # SLIDE 10: VISUAL DIAGRAM — DEVELOPMENT & DEVOPS LIFECYCLE
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "Visual Diagram: Project Development & DevOps Lifecycle", "Lifecycle Workflow", 10)

    phases = [
        ("1. Code & Test", "Django 6.1 & Python", "Build 8 LMS modules; verify 13/13 Django unit tests locally.", COLOR_PRIMARY),
        ("2. Production Prep", "python-decouple & .env", "Move SECRET_KEY & DEBUG to .env; configure STATIC_ROOT.", COLOR_ACCENT),
        ("3. Version Control", "Git & GitHub", "Push clean repo; block .env, *.pem & *.tfvars via .gitignore.", COLOR_PRIMARY),
        ("4. Provision Cloud", "Terraform & AWS CLI", "Create 2 Ubuntu EC2 VMs & Security Groups in ap-south-1.", COLOR_ORANGE),
        ("5. Deploy & Enforce", "Ansible Playbooks", "Configure venv, Nginx, Gunicorn & pull latest code idempotently.", COLOR_ACCENT),
        ("6. Monitor & Heal", "Nagios Core & NRPE", "Track 9 live checks every 5 mins & alert on service failure.", COLOR_SUCCESS),
    ]

    for idx, (phase, tool, desc, col) in enumerate(phases):
        row = idx // 3
        col_i = idx % 3
        x = Inches(0.75) + col_i * Inches(4.02)
        y = Inches(1.7) + row * Inches(2.75)

        add_card(s10, x, y, Inches(3.78), Inches(2.45), title=phase, title_color=col, border_color=col)
        tb = s10.shapes.add_textbox(x + Inches(0.22), y + Inches(0.75), Inches(3.34), Inches(1.55))
        tf = tb.text_frame
        tf.word_wrap = True
        pt = tf.paragraphs[0]
        pt.text = "Tool: " + tool
        pt.font.size = Pt(15)
        pt.font.bold = True
        pt.font.color.rgb = COLOR_TEXT_MUTED
        pt.space_after = Pt(6)

        pd = tf.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(15)
        pd.font.color.rgb = COLOR_TEXT_MAIN

        # Forward arrow between columns 1->2 and 2->3
        if col_i < 2:
            arr = s10.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, x + Inches(3.81), y + Inches(1.08), Inches(0.18), Inches(0.28))
            arr.fill.solid()
            arr.fill.fore_color.rgb = COLOR_ACCENT
            arr.line.fill.background()

    # =========================================================================
    # SLIDE 11: APPLICATION MODULES & PRODUCTION SECURITY HIGHLIGHTS
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "EduTrack Django LMS Modules & AWS Security Design", "Application & Security", 11)

    add_card(s11, Inches(0.75), Inches(1.65), Inches(5.7), Inches(5.3),
             title="8 Core Django LMS Modules", title_color=COLOR_PRIMARY)
    add_bullets(
        s11, Inches(1.0), Inches(2.3), Inches(5.2), Inches(4.45),
        [
            ("Accounts:", "Role-based Student, Teacher & Admin portals + report cards."),
            ("Courses & Lessons:", "Enrollments, syllabus lessons & AJAX progress."),
            ("Quizzes:", "Timed MCQs, instant scoring & class leaderboards."),
            ("Assignments:", "File upload submissions & instructor grading."),
            ("Academics & Hostels:", "Timetables, attendance % & room allocation."),
            ("Fees & Dashboard:", "Invoice Quick-Pay AJAX + Chart.js analytics."),
        ],
        font_size=15.5, space_after=10
    )

    add_card(s11, Inches(6.85), Inches(1.65), Inches(5.7), Inches(5.3),
             title="AWS & DevOps Security Highlights", title_color=COLOR_ACCENT, bg_color=COLOR_CARD_ALT)
    add_bullets(
        s11, Inches(7.1), Inches(2.3), Inches(5.2), Inches(4.45),
        [
            ("Zero Secrets in GitHub:", ".gitignore blocks .env, *.tfvars, *.tfstate, and *.pem SSH keys."),
            ("Encrypted SSH Access:", "All Ansible automation authenticates via edutrack-key.pem (chmod 400)."),
            ("Least-Privilege Ports:", "Gunicorn binds only to 127.0.0.1:8000 — hidden from public internet behind Nginx."),
            ("Production Mode:", "DEBUG=False and random 50-char SECRET_KEY generated via Ansible."),
            ("Clean Folder Isolation:", "All DevOps configs live cleanly in devops/ without touching app logic."),
        ],
        font_size=15.5, space_after=10
    )

    # =========================================================================
    # SLIDE 12: LIVE VERIFICATION, CHAOS TESTING & THANK YOU
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "Live AWS Verification, Chaos Testing & Conclusion", "Results & Q&A", 12)

    add_card(s12, Inches(0.75), Inches(1.65), Inches(6.0), Inches(5.3),
             title="Live Proof & Chaos Alert Test", title_color=COLOR_SUCCESS)
    add_bullets(
        s12, Inches(1.0), Inches(2.3), Inches(5.5), Inches(4.45),
        [
            ("Live LMS URL:", "http://13.203.86.239/ (HTTP 200 OK, CSS & Chart.js verified)."),
            ("Live Nagios UI:", "http://13.233.158.69/nagios/ (All 9 service checks green OK)."),
            ("13/13 Unit Tests:", "All Django tests & 131 static files verified."),
            ("Chaos Failure Test:", "Stopped Gunicorn -> Nagios detected outage and raised CRITICAL alert -> restarted service -> Nagios recovered to OK."),
            ("One-Command Teardown:", "destroy_all.sh / terraform destroy stops all AWS billing cleanly."),
        ],
        font_size=15.5, space_after=11
    )

    add_card(s12, Inches(7.05), Inches(1.65), Inches(5.53), Inches(5.3),
             title="Thank You! Questions?", title_color=COLOR_ACCENT, bg_color=COLOR_CARD_ALT)
    ty_box = s12.shapes.add_textbox(Inches(7.35), Inches(2.45), Inches(4.95), Inches(4.2))
    tytf = ty_box.text_frame
    tytf.word_wrap = True

    tp1 = tytf.paragraphs[0]
    tp1.text = "EduTrack: Smart LMS + DevOps"
    tp1.font.size = Pt(22)
    tp1.font.bold = True
    tp1.font.color.rgb = COLOR_PRIMARY
    tp1.space_after = Pt(14)

    for line_txt, size, bold, col in [
        ("Presented by: Om Prakash Kewatiya", 18, True, COLOR_TEXT_MAIN),
        ("Registration No.: 12316999", 17, False, COLOR_TEXT_MUTED),
        ("B.Tech CSE | Section K2O2314", 17, False, COLOR_TEXT_MUTED),
        ("", 10, False, COLOR_TEXT_MUTED),
        ("Project Guide: Dr. Harpreet Kaur", 18, True, COLOR_ACCENT),
        ("GitHub: student-omprakash/edutrack-lms", 15.5, False, COLOR_PRIMARY),
    ]:
        p = tytf.add_paragraph()
        p.text = line_txt
        p.font.size = Pt(size)
        p.font.bold = bold
        p.font.color.rgb = col
        p.space_after = Pt(6)

    prs.save(filename)
    print(f"Presentation successfully saved to: {filename} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    output_path = "/Users/omprakashkewatiya/Desktop/LMS(Django)/EduTrack_LMS_DevOps_Presentation.pptx"
    create_presentation(output_path)
