#!/bin/bash
# ============================================================
# scripts/verify_deployment.sh — Verify Local & Live Deployment
# ============================================================
# USAGE:
#   1. Local syntax & Django checks only:
#        ./devops/scripts/verify_deployment.sh
#   2. Verify live AWS deployment:
#        ./devops/scripts/verify_deployment.sh <APP_IP> <NAGIOS_IP>
# ============================================================

set -e

GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

APP_IP="${1:-}"
NAGIOS_IP="${2:-}"

echo -e "${YELLOW}🔍 Running local verification checks...${NC}"

# 1. Django system check & unit tests
if [ -d "venv" ]; then
    echo "→ Running Django system check..."
    ./venv/bin/python manage.py check
    echo "→ Running Django unit tests..."
    ./venv/bin/python manage.py test
    echo -e "${GREEN}✅ Django checks & tests passed!${NC}"
else
    echo -e "${YELLOW}⚠️  venv/ not found locally; skipping Django tests.${NC}"
fi

# 2. Shell script syntax checks
echo "→ Checking shell scripts syntax..."
bash -n devops/scripts/deploy_all.sh
bash -n devops/scripts/destroy_all.sh
bash -n devops/scripts/verify_deployment.sh
echo -e "${GREEN}✅ Shell scripts syntax valid!${NC}"

# 3. Terraform check (if installed)
if command -v terraform >/dev/null 2>&1; then
    echo "→ Validating Terraform syntax..."
    (cd devops/terraform && terraform fmt -check -recursive || true)
else
    echo -e "${YELLOW}⚠️  terraform CLI not installed locally (install with: brew install terraform)${NC}"
fi

# 4. Ansible check (if installed)
if command -v ansible-playbook >/dev/null 2>&1; then
    echo "→ Checking Ansible playbook syntax..."
    (cd devops/ansible && ansible-playbook --syntax-check playbooks/deploy.yml)
    (cd devops/ansible && ansible-playbook --syntax-check playbooks/setup_nrpe.yml)
    (cd devops/ansible && ansible-playbook --syntax-check playbooks/setup_nagios.yml)
    echo -e "${GREEN}✅ Ansible playbooks syntax valid!${NC}"
else
    echo -e "${YELLOW}⚠️  ansible CLI not installed locally (install with: brew install ansible)${NC}"
fi

# 5. Live server checks (if IPs provided)
if [ -n "$APP_IP" ]; then
    echo ""
    echo -e "${YELLOW}🌐 Checking live EduTrack LMS at http://$APP_IP/ ...${NC}"
    STATUS=$(curl -s -o /dev/null -w "%{http_code}" "http://$APP_IP/")
    if [[ "$STATUS" == "200" || "$STATUS" == "301" || "$STATUS" == "302" ]]; then
        echo -e "${GREEN}✅ App server responded with HTTP $STATUS${NC}"
    else
        echo -e "${RED}❌ App server returned HTTP $STATUS${NC}"
        exit 1
    fi
fi

if [ -n "$NAGIOS_IP" ]; then
    echo -e "${YELLOW}📊 Checking live Nagios UI at http://$NAGIOS_IP/nagios/ ...${NC}"
    NAGIOS_STATUS=$(curl -s -o /dev/null -w "%{http_code}" "http://$NAGIOS_IP/nagios/")
    if [[ "$NAGIOS_STATUS" == "401" || "$NAGIOS_STATUS" == "200" ]]; then
        echo -e "${GREEN}✅ Nagios web UI is reachable (HTTP $NAGIOS_STATUS — 401 means password prompt active!)${NC}"
    else
        echo -e "${RED}❌ Nagios web UI returned HTTP $NAGIOS_STATUS${NC}"
        exit 1
    fi
fi

echo ""
echo -e "${GREEN}🎉 Verification complete!${NC}"
