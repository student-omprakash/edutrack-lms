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
  description = "AWS Access Key ID — set in terraform.tfvars, never hardcode here"
  type        = string
  sensitive   = true  # Terraform will hide this in output logs
}

variable "aws_secret_key" {
  description = "AWS Secret Access Key — set in terraform.tfvars, never hardcode here"
  type        = string
  sensitive   = true
}

variable "key_pair_name" {
  description = "Name of the existing AWS key pair (.pem file) for SSH access"
  type        = string
  # Example: "my-aws-key"  (the name shown in AWS Console → EC2 → Key Pairs)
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
