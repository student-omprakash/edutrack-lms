# EduTrack LMS — DevOps Architecture Documentation

## 1. System Overview

EduTrack is deployed on **AWS EC2** using three core DevOps tools:

1. **Terraform** — Provisions cloud infrastructure (2 Ubuntu 22.04 EC2 instances + Security Groups).
2. **Ansible** — Automates server setup, pulls the Django project from GitHub, configures Gunicorn + Nginx, and installs Nagios + NRPE.
3. **Nagios Core** — Monitors server availability, system resources (CPU, RAM, Disk), and application services (SSH, HTTP, Django, Nginx, Gunicorn).

---

## 2. Architecture Diagram

```mermaid
flowchart LR
    Dev["Developer / GitHub Repo"] -->|"1. git push"| GH["GitHub Repository"]
    Dev -->|"2. terraform apply"| AWS["AWS Cloud"]

    subgraph AWS ["AWS Region (e.g. us-east-1)"]
        subgraph AppEC2 ["EC2 App Server (t2.micro Ubuntu 22.04)"]
            Nginx["Nginx Reverse Proxy (:80)"]
            Static["Static & Media Files"]
            Gunicorn["Gunicorn WSGI (:8000)"]
            Django["EduTrack Django LMS + SQLite"]
            NRPE["NRPE Agent (:5666)"]
        end

        subgraph MonEC2 ["EC2 Monitoring Server (t2.micro Ubuntu 22.04)"]
            Nagios["Nagios Core + Apache Web UI (:80/nagios)"]
        end
    end

    GH -->|"3. Ansible git clone/pull"| AppEC2
    User["Students / Teachers (Browser)"] -->|"HTTP :80"| Nginx
    Nginx -->|"/static/ & /media/"| Static
    Nginx -->|"proxy_pass 127.0.0.1:8000"| Gunicorn
    Gunicorn --> Django
    Nagios -->|"Ping, SSH :22, HTTP :80"| AppEC2
    Nagios -->|"NRPE :5666 (CPU/RAM/Disk/Procs)"| NRPE
```

---

## 3. Server & Port Matrix

| Server | Instance Type | Open Ports | Purpose |
|---|---|---|---|
| **App Server** (`edutrack-lms-app-server`) | `t2.micro` (1 vCPU, 1 GB RAM, 20 GB Disk) | `22` (SSH), `80` (HTTP), `443` (HTTPS), `5666` (Nagios NRPE) | Runs Nginx → Gunicorn → Django LMS |
| **Monitoring Server** (`edutrack-lms-monitoring-server`) | `t2.micro` (1 vCPU, 1 GB RAM, 20 GB Disk) | `22` (SSH), `80` (HTTP) | Runs Nagios Core + Apache2 Dashboard |

---

## 4. End-to-End Request Flow

1. A student opens `http://<APP_SERVER_IP>/` in their browser.
2. **AWS Security Group** allows incoming TCP traffic on Port `80`.
3. **Nginx** receives the request:
   - If URL starts with `/static/` or `/media/`, Nginx serves the file directly from disk (fast, zero Django overhead).
   - For all dynamic LMS pages (`/dashboard/`, `/courses/`, `/quizzes/`, `/hostels/`, `/fees/`), Nginx forwards the request via `proxy_pass` to `127.0.0.1:8000`.
4. **Gunicorn** (managed by `systemd` as `gunicorn.service`) runs 3 Python worker processes executing `lms_project.wsgi:application`.
5. **Django** processes the request, reads/writes `db.sqlite3`, renders Bootstrap 5 templates, and returns the response back through Gunicorn → Nginx → User.

---

## 5. Folder Structure

```text
LMS(Django)/
├── lms_project/               # Existing Django configuration
├── accounts/, courses/, ...   # Existing 8 Django LMS apps (unchanged)
├── .env.example               # Template for environment variables
├── requirements.txt           # Includes gunicorn & python-decouple
└── devops/
    ├── terraform/             # AWS EC2 & Security Group IaC
    ├── ansible/               # Idempotent deployment & Nagios playbooks
    ├── nagios/                # Host, service, and command definitions
    ├── scripts/               # Automation & verification bash scripts
    └── documentation/         # Architecture, setup, and test guides
```
