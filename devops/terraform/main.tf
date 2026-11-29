# ============================================================
# main.tf — Core AWS Infrastructure for EduTrack LMS
# ============================================================
# This file tells Terraform:
#   1. Which cloud provider to use (AWS)
#   2. Which AWS region to deploy in
#   3. Create the App Server EC2 instance
#   4. Create the Nagios Monitoring Server EC2 instance
#
# HOW TO USE:
#   terraform init      ← downloads AWS provider plugin
#   terraform plan      ← preview changes (safe, no charges)
#   terraform apply     ← actually create resources (charges apply!)
#   terraform destroy   ← delete all resources (stops charges)
# ============================================================

# ── Provider Configuration ──────────────────────────────────
# Tell Terraform to use AWS and which version of the AWS plugin
terraform {
  required_version = ">= 1.0"  # Terraform version 1.0 or newer required

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"  # Use AWS provider version 5.x
    }
  }
}

# Configure the AWS provider with credentials and region
provider "aws" {
  region     = var.aws_region
  access_key = var.aws_access_key
  secret_key = var.aws_secret_key
}

# ── Auto-detect Latest Ubuntu 22.04 LTS AMI for Chosen Region ──
# This avoids AMI ID errors if you switch regions (e.g. ap-south-1)
data "aws_ami" "ubuntu" {
  most_recent = true
  owners      = ["099720109477"] # Official Canonical AWS account ID

  filter {
    name   = "name"
    values = ["ubuntu/images/hvm-ssd/ubuntu-jammy-22.04-amd64-server-*"]
  }

  filter {
    name   = "virtualization-type"
    values = ["hvm"]
  }
}

locals {
  selected_ami = var.ubuntu_ami != "" ? var.ubuntu_ami : data.aws_ami.ubuntu.id
}

# ── Application Server (Django + Gunicorn + Nginx) ──────────
# This is the EC2 instance that will run your Django LMS
resource "aws_instance" "app_server" {
  ami                    = local.selected_ami      # Ubuntu 22.04 LTS
  instance_type          = var.app_instance_type   # t2.micro (free tier)
  key_name               = var.key_pair_name        # Your SSH key pair
  vpc_security_group_ids = [aws_security_group.app_sg.id]  # Firewall rules

  # Root disk: 20GB (free tier allows up to 30GB)
  root_block_device {
    volume_size = 20
    volume_type = "gp2"  # General Purpose SSD
  }

  # Tags are labels visible in AWS Console
  tags = {
    Name        = "${var.project_name}-app-server"
    Project     = var.project_name
    Role        = "application"
    Environment = "production"
    ManagedBy   = "terraform"
  }
}

# ── Monitoring Server (Nagios) ──────────────────────────────
# A separate EC2 instance dedicated to monitoring
resource "aws_instance" "monitoring_server" {
  ami                    = local.selected_ami
  instance_type          = var.monitoring_instance_type  # t2.micro (free tier)
  key_name               = var.key_pair_name
  vpc_security_group_ids = [aws_security_group.monitoring_sg.id]

  root_block_device {
    volume_size = 20
    volume_type = "gp2"
  }

  tags = {
    Name        = "${var.project_name}-monitoring-server"
    Project     = var.project_name
    Role        = "monitoring"
    Environment = "production"
    ManagedBy   = "terraform"
  }
}
