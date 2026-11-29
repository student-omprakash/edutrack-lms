#!/bin/bash
# ============================================================
# scripts/destroy_all.sh — Safely Destroy AWS Infrastructure
# ============================================================
# Use this script when you are done testing to STOP all AWS
# charges by destroying both EC2 instances and security groups.
#
# HOW TO RUN:
#   chmod +x devops/scripts/destroy_all.sh
#   ./devops/scripts/destroy_all.sh
# ============================================================

set -e

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo -e "${RED}╔══════════════════════════════════════════════╗${NC}"
echo -e "${RED}║   EduTrack LMS — Destroy AWS Infrastructure  ║${NC}"
echo -e "${RED}╚══════════════════════════════════════════════╝${NC}"
echo ""
echo -e "${YELLOW}⚠️  WARNING: This will permanently delete:${NC}"
echo "   - App Server EC2 instance"
echo "   - Monitoring Server EC2 instance"
echo "   - AWS Security Groups created by Terraform"
echo ""
echo -n "Type 'yes' to confirm destruction: "
read -r confirm

if [[ "$confirm" != "yes" ]]; then
    echo "Cancelled. No AWS resources were touched."
    exit 0
fi

cd devops/terraform/
echo -e "${YELLOW}🗑️  Running terraform destroy...${NC}"
terraform destroy -auto-approve

echo ""
echo -e "${GREEN}✅ All AWS resources destroyed! No further EC2 charges will occur.${NC}"
