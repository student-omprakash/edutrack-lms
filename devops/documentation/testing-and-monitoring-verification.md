# EduTrack DevOps — Testing, Alert Verification & College Project Checklist

Use this guide during Phase 6 testing and while preparing screenshots/results for your college project report.

---

## 1. Pre-Deployment Local Checks

Run the verification script from the project root:

```bash
./devops/scripts/verify_deployment.sh
```

This verifies:
- `python manage.py check` passes with 0 issues
- `python manage.py test` passes all 13 Django unit tests
- All shell scripts pass `bash -n` syntax validation
- Terraform & Ansible syntax checks (if installed locally)

---

## 2. Testing Each DevOps Stage

### Stage A — Terraform Provisioning
1. Run `terraform plan` → verify it plans **4 resources**:
   - `aws_instance.app_server`
   - `aws_instance.monitoring_server`
   - `aws_security_group.app_sg`
   - `aws_security_group.monitoring_sg`
2. Run `terraform apply` → verify EC2 Console shows 2 running instances.

### Stage B — Ansible Deployment & Idempotency
1. Run `ansible-playbook -i inventory.ini playbooks/deploy.yml`.
2. Verify EduTrack loads at `http://<APP_SERVER_IP>/` with CSS styling intact.
3. **Idempotency Test:** Run `deploy.yml` a second time. Ansible should complete with `failed=0` and minimal `changed` tasks without breaking the running site.

### Stage C — Nagios Monitoring & Alert Simulation
Open `http://<MONITORING_SERVER_IP>/nagios/` → click **Services** in the left menu.

All **9 monitored checks** on `edutrack-app-server` should appear in **GREEN (OK)**:
1. Server Ping Availability
2. SSH Service
3. HTTP Nginx Web Server
4. Django LMS Application Response
5. CPU Utilization
6. RAM Memory Utilization
7. Disk Space Utilization
8. Nginx Process Running
9. Gunicorn Django Process Running

#### Simulate a Service Failure Alert (Great for College Project Demo!)
1. SSH into the App Server:
   ```bash
   ssh -i ~/.ssh/YOUR_KEY.pem ubuntu@APP_SERVER_IP
   ```
2. Temporarily stop Gunicorn:
   ```bash
   sudo systemctl stop gunicorn
   ```
3. In Nagios UI (**Services** → click **Gunicorn Django Process Running** → click **Re-schedule the next check of this service**):
   - **Gunicorn Django Process Running** turns **RED (CRITICAL)**.
   - **Django LMS Application Response** returns HTTP 502 → **RED (CRITICAL)**.
4. Take a screenshot of the Nagios CRITICAL alert!
5. Restart Gunicorn to recover:
   ```bash
   sudo systemctl start gunicorn
   ```
6. Re-schedule check in Nagios → services return to **GREEN (OK)**!

---

## 3. Recommended Screenshots for College Project Report

1. **AWS EC2 Console** — Showing both running instances (`edutrack-lms-app-server` and `edutrack-lms-monitoring-server`).
2. **Terminal: `terraform apply`** — Showing resources created and public IP outputs.
3. **Terminal: `ansible-playbook playbooks/deploy.yml`** — Showing `PLAY RECAP` with `failed=0`.
4. **Browser: EduTrack LMS Live on EC2** — Showing the URL `http://<EC2-IP>/` working with full UI.
5. **Browser: Nagios Dashboard (All OK)** — Showing all 9 checks green.
6. **Browser: Nagios Critical Alert & Recovery** — Showing alert detection when Gunicorn is stopped, then recovery after restart.
7. **Terminal: `terraform destroy`** — Showing clean infrastructure teardown.
