# ============================================================
# outputs.tf — Values Displayed After terraform apply
# ============================================================
# After Terraform creates your servers, it prints these values.
# You'll copy these IP addresses into your Ansible inventory.
# ============================================================

output "app_server_public_ip" {
  description = "Public IP address of the Django application server"
  value       = aws_instance.app_server.public_ip
  # You'll visit: http://<this-IP>/ to see your Django LMS
}

output "app_server_public_dns" {
  description = "Public DNS hostname of the Django application server"
  value       = aws_instance.app_server.public_dns
}

output "monitoring_server_public_ip" {
  description = "Public IP address of the Nagios monitoring server"
  value       = aws_instance.monitoring_server.public_ip
  # You'll visit: http://<this-IP>/nagios/ to see Nagios dashboard
}

output "monitoring_server_public_dns" {
  description = "Public DNS hostname of the Nagios monitoring server"
  value       = aws_instance.monitoring_server.public_dns
}

output "extra_app_server_ids" {
  description = "Instance IDs of extra scalable app/worker instances created via count"
  value       = aws_instance.extra_app_servers[*].id
}

output "extra_app_server_public_ips" {
  description = "Public IP addresses of extra scalable app/worker instances"
  value       = aws_instance.extra_app_servers[*].public_ip
}

output "ssh_app_server_command" {
  description = "SSH command to connect to your application server"
  value       = "ssh -i ~/.ssh/${var.key_pair_name}.pem ubuntu@${aws_instance.app_server.public_ip}"
  # Run this command in your terminal to log into the app server
}

output "ssh_monitoring_server_command" {
  description = "SSH command to connect to your monitoring server"
  value       = "ssh -i ~/.ssh/${var.key_pair_name}.pem ubuntu@${aws_instance.monitoring_server.public_ip}"
}

output "next_step" {
  description = "What to do after terraform apply"
  value       = <<-EOT
    ✅ Infrastructure created! Next steps:
    1. Copy app_server_public_ip → paste into devops/ansible/inventory.ini
    2. Copy monitoring_server_public_ip → paste into devops/ansible/inventory.ini
    3. Run: ansible-playbook -i devops/ansible/inventory.ini devops/ansible/playbooks/deploy.yml
  EOT
}
