# ============================================================
# variables.tf — All Terraform Input Variables
# ============================================================
# This file defines every variable that Terraform accepts.
# Actual values come from terraform.tfvars (which is in .gitignore).
# ============================================================

variable "aws_region" {
  description = "AWS region to deploy resources into"
  type        = string
  default     = "ap-south-1"  # Mumbai region
}

variable "aws_access_key" {
  description = "Optional AWS Access Key ID (leave empty to use ~/.aws/credentials automatically)"
  type        = string
  default     = ""
  sensitive   = true
}

variable "aws_secret_key" {
  description = "Optional AWS Secret Access Key (leave empty to use ~/.aws/credentials automatically)"
  type        = string
  default     = ""
  sensitive   = true
}

variable "key_pair_name" {
  description = "Name of the existing AWS key pair (.pem file) for SSH access"
  type        = string
  default     = "edutrack-key"
}

variable "app_instance_type" {
  description = "EC2 instance type for the Django application server"
  type        = string
  default     = "t3.micro"  # Free tier eligible in ap-south-1 — 2 vCPU, 1GB RAM
}

variable "monitoring_instance_type" {
  description = "EC2 instance type for the Nagios monitoring server"
  type        = string
  default     = "t3.micro"  # Free tier eligible in ap-south-1
}

variable "extra_app_count" {
  description = "Number of extra EC2 app/worker instances to create via Terraform count (e.g. -var='extra_app_count=3')"
  type        = number
  default     = 0
}

variable "extra_app_instance_type" {
  description = "EC2 instance type for extra instances (t2.micro uses 1 vCPU so multiple nodes fit AWS 8-vCPU quota)"
  type        = string
  default     = "t2.micro"
}

variable "app_sg_name" {
  description = "Security group name for the Django application server(s)"
  type        = string
  default     = "edutrack-app-sg"
}

variable "monitoring_sg_name" {
  description = "Security group name for the Nagios monitoring server"
  type        = string
  default     = "edutrack-monitoring-sg"
}

variable "ubuntu_ami" {
  description = "Optional custom Ubuntu 22.04 LTS AMI ID (leave empty to auto-detect latest for your region)"
  type        = string
  default     = ""
}

variable "project_name" {
  description = "Project name used as prefix for all AWS resource names"
  type        = string
  default     = "edutrack-lms"
}
