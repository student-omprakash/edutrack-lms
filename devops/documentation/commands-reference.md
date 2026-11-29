# EduTrack DevOps — Commands Reference & Troubleshooting

Every terminal command used in this project, explained in plain language.

---

## 1. Terraform Commands

| Command | Plain-English Explanation |
|---|---|
| `terraform init` | Downloads the AWS provider plugin needed to talk to AWS. Run once inside `devops/terraform/`. |
| `terraform fmt` | Formats `.tf` files neatly. |
| `terraform validate` | Checks `.tf` files for syntax errors without touching AWS. |
| `terraform plan` | Shows a preview of what AWS resources will be created, changed, or destroyed. Safe & free. |
| `terraform apply` | Actually creates the EC2 instances and Security Groups on AWS. |
| `terraform output` | Prints the saved outputs (server public IPs and SSH commands). |
| `terraform destroy` | Deletes everything Terraform created so you don't pay ongoing AWS bills. |

---

## 2. Ansible Commands

| Command | Plain-English Explanation |
|---|---|
| `ansible all -i inventory.ini -m ping` | Tests SSH access + Python availability on all servers listed in `inventory.ini`. |
| `ansible-playbook -i inventory.ini playbooks/deploy.yml` | Installs Python/Nginx/Gunicorn, clones GitHub code, runs migrations & `collectstatic`, and starts the app. |
| `ansible-playbook -i inventory.ini playbooks/deploy.yml --syntax-check` | Checks YAML playbook syntax without connecting to any server. |
| `ansible-playbook -i inventory.ini playbooks/setup_nrpe.yml` | Installs the NRPE agent on the App Server so Nagios can check CPU, RAM, Disk, Nginx, and Gunicorn. |
| `ansible-playbook -i inventory.ini playbooks/setup_nagios.yml` | Compiles and configures Nagios Core + Apache web UI on the Monitoring Server. |

---

## 3. Useful Linux Commands on the EC2 App Server

Connect via SSH:
```bash
ssh -i ~/.ssh/YOUR_KEY.pem ubuntu@APP_SERVER_IP
```

Once logged in:
```bash
# Check if Gunicorn is running
sudo systemctl status gunicorn

# Restart Gunicorn (after manual changes)
sudo systemctl restart gunicorn

# Check Gunicorn error logs
sudo tail -n 50 /var/log/gunicorn/error.log

# Check if Nginx is running
sudo systemctl status nginx

# Test Nginx configuration syntax
sudo nginx -t

# Check Nginx error logs
sudo tail -n 50 /var/log/nginx/edutrack_error.log

# Check NRPE monitoring agent status
sudo systemctl status nagios-nrpe-server

# Create a Django admin superuser or load sample LMS data
cd /home/ubuntu/edutrack-lms
source venv/bin/activate
python manage.py createsuperuser
python seed_db.py
```

---

## 4. Nagios Commands on the Monitoring Server

Connect via SSH:
```bash
ssh -i ~/.ssh/YOUR_KEY.pem ubuntu@MONITORING_SERVER_IP
```

```bash
# Verify Nagios config files (must show 0 Errors, 0 Warnings)
sudo /usr/local/nagios/bin/nagios -v /usr/local/nagios/etc/nagios.cfg

# Restart Nagios after changing .cfg files
sudo systemctl restart nagios

# Manually test an NRPE check against the App Server
/usr/local/nagios/libexec/check_nrpe -H APP_SERVER_IP -c check_mem
/usr/local/nagios/libexec/check_nrpe -H APP_SERVER_IP -c check_disk
/usr/local/nagios/libexec/check_nrpe -H APP_SERVER_IP -c check_gunicorn_process
```

---

## 5. Common Troubleshooting

| Problem | Cause & Fix |
|---|---|
| `UNPROTECTED PRIVATE KEY FILE!` during SSH/Ansible | Run `chmod 400 ~/.ssh/your-key.pem`. |
| Browser shows **502 Bad Gateway** | Nginx works, but Gunicorn isn't running. SSH into App Server and run `sudo systemctl status gunicorn` and `sudo journalctl -u gunicorn -n 30`. |
| Browser shows **DisallowedHost** error | App Server IP isn't in `.env` `ALLOWED_HOSTS`. Check `/home/ubuntu/edutrack-lms/.env` and restart Gunicorn. |
| CSS/styling missing on live site | `collectstatic` didn't run or Nginx `/static/` alias path doesn't match `STATIC_ROOT`. Check `ls /home/ubuntu/edutrack-lms/staticfiles`. |
| Nagios shows **CHECK_NRPE: Socket timeout / Connection refused** | Ensure Port `5666` is open in App Server Security Group and `allowed_hosts` in `/etc/nagios/nrpe.cfg` includes the Monitoring Server IP. |
