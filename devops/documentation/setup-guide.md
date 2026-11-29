# EduTrack LMS — Step-by-Step AWS Setup Guide (Beginner Friendly)

Follow these steps in order to deploy EduTrack LMS on AWS using Terraform, Ansible, and Nagios.

---

## Step 1: Install Required Tools on Your Mac

Open Terminal and install Terraform and Ansible via Homebrew:

```bash
brew install terraform ansible
```

Verify installation:
```bash
terraform --version
ansible --version
```

---

## Step 2: Push Your Project to GitHub

Ansible clones your code directly from GitHub onto the EC2 server.

1. Create a new repository on GitHub (e.g., `edutrack-lms`).
2. Check that secrets are ignored (`.env` and `*.tfvars` are already in `.gitignore`):
   ```bash
   git status
   ```
   *(Make sure `.env` and `terraform.tfvars` do NOT show up!)*
3. Push your code:
   ```bash
   git add .
   git commit -m "Add DevOps automation (Terraform, Ansible, Nagios)"
   git remote add origin https://github.com/YOUR_USERNAME/edutrack-lms.git
   git push -u origin main
   ```
4. Edit `devops/ansible/group_vars/all.yml` and set `github_repo_url` to your repository URL.

---

## Step 3: Set Up AWS Credentials & EC2 Key Pair

> [!IMPORTANT]
> Never commit your AWS keys or `.pem` file to GitHub!

### A. Create an EC2 SSH Key Pair
1. Log into the **AWS Console** → search for **EC2**.
2. In the left sidebar, click **Key Pairs** → **Create key pair**.
3. Name it (e.g., `edutrack-key`), choose **RSA**, format **.pem**, and download it.
4. Move it to `~/.ssh/` and lock permissions (required by SSH):
   ```bash
   mv ~/Downloads/edutrack-key.pem ~/.ssh/
   chmod 400 ~/.ssh/edutrack-key.pem
   ```

### B. Get AWS Access Keys
1. In AWS Console, go to **IAM** → **Users** → select your user (or create one with `AmazonEC2FullAccess` + `AmazonVPCFullAccess`).
2. Open **Security credentials** → **Create access key** → choose **CLI** → save the **Access Key ID** and **Secret Access Key**.

### C. Add Keys to Terraform Variables
```bash
cd devops/terraform/
cp terraform.tfvars.example terraform.tfvars
```
Open `devops/terraform/terraform.tfvars` and fill in your values:
```hcl
aws_region     = "us-east-1"        # or ap-south-1 for Mumbai
aws_access_key = "YOUR_ACCESS_KEY"
aws_secret_key = "YOUR_SECRET_KEY"
key_pair_name  = "edutrack-key"
```

---

## Step 4: Provision AWS Infrastructure with Terraform

```bash
cd devops/terraform/

# 1. Download AWS plugin
terraform init

# 2. Preview what will be created (FREE — creates nothing yet)
terraform plan

# 3. Create the two EC2 servers and Security Groups
terraform apply
```
Type `yes` when prompted. After ~1 minute, Terraform prints:
- `app_server_public_ip`
- `monitoring_server_public_ip`

---

## Step 5: Deploy Django LMS with Ansible

1. Create `devops/ansible/inventory.ini` from the example:
   ```bash
   cd ../ansible/
   cp inventory.ini.example inventory.ini
   ```
2. Replace `APP_SERVER_IP`, `MONITORING_SERVER_IP`, and `YOUR_KEY_NAME` with your real values from Step 4.
3. Wait ~60 seconds for Ubuntu to finish booting, then test SSH connection:
   ```bash
   ansible all -i inventory.ini -m ping
   ```
   You should see `"ping": "pong"` for both servers!
4. Run the Django deployment playbook:
   ```bash
   ansible-playbook -i inventory.ini playbooks/deploy.yml
   ```
   *(Press `Enter` at the `SECRET_KEY` prompt to auto-generate a secure 50-character key, or paste your own.)*

---

## Step 6: Install Nagios Monitoring

1. Install the NRPE monitoring agent on the **App Server**:
   ```bash
   ansible-playbook -i inventory.ini playbooks/setup_nrpe.yml
   ```
2. Install Nagios Core on the **Monitoring Server**:
   ```bash
   ansible-playbook -i inventory.ini playbooks/setup_nagios.yml
   ```

*(Alternatively, Steps 4–6 can all be run automatically via `./devops/scripts/deploy_all.sh`!)*

---

## Step 7: Open Your Live Websites

- **EduTrack LMS:** `http://<APP_SERVER_IP>/`
- **Django Admin:** `http://<APP_SERVER_IP>/admin/`
- **Nagios Dashboard:** `http://<MONITORING_SERVER_IP>/nagios/`
  - Username: `nagiosadmin`
  - Password: `nagiosadmin`

---

## Step 8: Clean Up (Stop AWS Charges)

When finished testing or after your project demo, destroy all AWS resources:

```bash
./devops/scripts/destroy_all.sh
```
Or manually:
```bash
cd devops/terraform/
terraform destroy
```
