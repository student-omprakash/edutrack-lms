# ============================================================
# security_groups.tf — AWS Firewall Rules (Security Groups)
# ============================================================
# A Security Group is like a firewall for your EC2 instance.
# It controls which PORTS are open and from where.
#
# RULES EXPLAINED:
#   ingress = incoming traffic (people connecting TO your server)
#   egress  = outgoing traffic (your server connecting OUT)
#   port 22  = SSH (remote login to manage the server)
#   port 80  = HTTP (normal web traffic)
#   port 443 = HTTPS (secure web traffic)
#   0.0.0.0/0 = allow from ANYWHERE on the internet
# ============================================================

# ── App Server Security Group ────────────────────────────────
resource "aws_security_group" "app_sg" {
  name        = "${var.project_name}-app-sg"
  description = "Security group for EduTrack LMS application server"

  # Allow SSH (port 22) — needed for Ansible to connect and deploy
  ingress {
    description = "SSH access for deployment"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
    # NOTE: In a real production system, restrict to your IP only.
    # For college project, we allow all to simplify access.
  }

  # Allow HTTP (port 80) — Nginx will serve your Django app here
  ingress {
    description = "HTTP web traffic"
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  # Allow HTTPS (port 443) — for SSL/TLS in future
  ingress {
    description = "HTTPS secure web traffic"
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  # Allow Nagios NRPE (port 5666) — monitoring agent communication
  ingress {
    description = "Nagios NRPE monitoring agent"
    from_port   = 5666
    to_port     = 5666
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
    # In production: restrict to monitoring server IP only
  }

  # Allow ICMP Ping — needed for Nagios check-host-alive and check_ping
  ingress {
    description = "ICMP Ping for Nagios availability check"
    from_port   = -1
    to_port     = -1
    protocol    = "icmp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  # Allow all outgoing traffic — server can download packages, etc.
  egress {
    description = "All outbound traffic"
    from_port   = 0
    to_port     = 0
    protocol    = "-1"  # -1 means all protocols
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name      = "${var.project_name}-app-sg"
    Project   = var.project_name
    ManagedBy = "terraform"
  }
}

# ── Monitoring Server Security Group ─────────────────────────
resource "aws_security_group" "monitoring_sg" {
  name        = "${var.project_name}-monitoring-sg"
  description = "Security group for Nagios monitoring server"

  # SSH access
  ingress {
    description = "SSH access"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  # HTTP (port 80) — Nagios web interface is accessible via browser
  ingress {
    description = "Nagios web interface"
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  # All outgoing (Nagios needs to connect to app server to check services)
  egress {
    description = "All outbound traffic"
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name      = "${var.project_name}-monitoring-sg"
    Project   = var.project_name
    ManagedBy = "terraform"
  }
}
