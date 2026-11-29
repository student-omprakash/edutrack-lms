#!/bin/bash
# ============================================================
# scripts/deploy_all.sh — Full Deployment Script
# ============================================================
# This script runs the ENTIRE deployment pipeline in order:
#   1. Terraform: provision AWS infrastructure
#   2. Ansible: deploy Django LMS
#   3. Ansible: install Nagios monitoring
#
# HOW TO RUN:
#   chmod +x devops/scripts/deploy_all.sh
#   ./devops/scripts/deploy_all.sh
#
# PREREQUISITES:
#   - Terraform installed (terraform --version)
#   - Ansible installed (ansible --version)
#   - AWS credentials in devops/terraform/terraform.tfvars
#   - SSH key pair .pem file in ~/.ssh/
#   - GitHub repo URL set in devops/ansible/group_vars/all.yml
# ============================================================

set -e   # Exit immediately if any command fails
set -o pipefail

# Color output for readability
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}╔══════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║   EduTrack LMS — Full Deployment Pipeline    ║${NC}"
echo -e "${BLUE}╚══════════════════════════════════════════════╝${NC}"
echo ""

# ── Prerequisite Checks ──────────────────────────────────────
for cmd in terraform ansible-playbook; do
    if ! command -v "$cmd" >/dev/null 2>&1; then
        echo -e "${RED}❌ Error: '$cmd' is not installed. See devops/documentation/setup-guide.md${NC}"
        exit 1
    fi
done

if [ ! -f "devops/terraform/terraform.tfvars" ]; then
    echo -e "${RED}❌ Error: devops/terraform/terraform.tfvars not found.${NC}"
    echo "   Run: cp devops/terraform/terraform.tfvars.example devops/terraform/terraform.tfvars"
    echo "   Then add your AWS keys and key_pair_name."
    exit 1
fi

if [ ! -f "devops/ansible/inventory.ini" ]; then
    cp devops/ansible/inventory.ini.example devops/ansible/inventory.ini
fi

# ── Phase 1: Terraform ───────────────────────────────────────
echo -e "${YELLOW}📦 Phase 1: Provisioning AWS Infrastructure with Terraform...${NC}"
cd devops/terraform/

echo "  → Running terraform init..."
terraform init

echo "  → Running terraform plan (preview)..."
terraform plan

echo ""
echo -e "${YELLOW}⚠️  Review the plan above. Continue with terraform apply? [y/N]${NC}"
read -r confirm
if [[ "$confirm" != "y" && "$confirm" != "Y" ]]; then
    echo "Deployment cancelled."
    exit 0
fi

echo "  → Running terraform apply..."
terraform apply -auto-approve

# Save IP addresses from Terraform output
APP_SERVER_IP=$(terraform output -raw app_server_public_ip)
MONITORING_IP=$(terraform output -raw monitoring_server_public_ip)

echo -e "${GREEN}✅ Infrastructure created!${NC}"
echo "   App Server IP:        $APP_SERVER_IP"
echo "   Monitoring Server IP: $MONITORING_IP"

cd ../..

# ── Update Ansible inventory with real IPs ───────────────────
echo -e "${YELLOW}📝 Updating Ansible inventory with server IPs...${NC}"
KEY_NAME=$(grep "key_pair_name" devops/terraform/terraform.tfvars | cut -d'"' -f2)
sed -i.bak "s/APP_SERVER_IP/$APP_SERVER_IP/g" devops/ansible/inventory.ini
sed -i.bak "s/MONITORING_SERVER_IP/$MONITORING_IP/g" devops/ansible/inventory.ini
sed -i.bak "s/YOUR_KEY_NAME/$KEY_NAME/g" devops/ansible/inventory.ini
echo -e "${GREEN}✅ inventory.ini updated${NC}"

# Wait for EC2 instances to be ready
echo -e "${YELLOW}⏳ Waiting 60 seconds for EC2 instances to initialize...${NC}"
sleep 60

# ── Phase 2: Ansible — Deploy Django LMS ─────────────────────
echo -e "${YELLOW}🚀 Phase 2: Deploying Django LMS with Ansible...${NC}"
cd devops/ansible/
ansible-playbook -i inventory.ini playbooks/deploy.yml
echo -e "${GREEN}✅ Django LMS deployed!${NC}"

# ── Phase 3: Ansible — NRPE Agent ────────────────────────────
echo -e "${YELLOW}🔌 Phase 3: Installing NRPE agent on app server...${NC}"
ansible-playbook -i inventory.ini playbooks/setup_nrpe.yml
echo -e "${GREEN}✅ NRPE agent installed!${NC}"

# ── Phase 4: Ansible — Nagios Monitoring ─────────────────────
echo -e "${YELLOW}📊 Phase 4: Installing Nagios on monitoring server...${NC}"
ansible-playbook -i inventory.ini playbooks/setup_nagios.yml
echo -e "${GREEN}✅ Nagios installed!${NC}"

cd ../..

# ── Summary ──────────────────────────────────────────────────
echo ""
echo -e "${GREEN}╔══════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║         🎉 DEPLOYMENT COMPLETE! 🎉           ║${NC}"
echo -e "${GREEN}╚══════════════════════════════════════════════╝${NC}"
echo ""
echo -e "  🌐 EduTrack LMS:    ${BLUE}http://$APP_SERVER_IP/${NC}"
echo -e "  👤 Django Admin:    ${BLUE}http://$APP_SERVER_IP/admin/${NC}"
echo -e "  📊 Nagios Monitor:  ${BLUE}http://$MONITORING_IP/nagios/${NC}"
echo ""
echo "  Nagios login: nagiosadmin / nagiosadmin (change this!)"
