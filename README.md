# 💰 Cost Optimisation Playbook

**Practical tools and patterns for reducing cloud spend - FinOps for platform teams.**

This repository is the toolkit our SRE and Platform Engineering teams use to
analyse, visualise, and control cloud costs. It includes Python scripts for
cost reporting and idle resource cleanup, Terraform policies for scheduling
non‑production environments, and Grafana dashboards for real‑time visibility.

## 📂 Repository Structure

```
cost-optimisation-playbook/
├── python/
│   ├── cost-analysis/          # Cost breakdown by service (AWS Cost Explorer)
│   └── cleanup/                # Stop idle EC2 instances
├── terraform/policies/         # Cost‑saving infrastructure policies
├── grafana/dashboards/         # Pre‑configured cost dashboards
├── scripts/                    # Helper scripts
├── docs/                       # Additional documentation
├── .github/workflows/          # CI (lint, Terraform validate)
└── README.md
```

## 🚀 Quick Start

### Prerequisites
- **Python 3.9+**
- **AWS CLI** configured with `ce:GetCostAndUsage` and `ec2:Describe*` permissions
- **Terraform ≥ 1.13** (for policy module)
- **Grafana** (optional, for dashboards)

### Run the Cost Report

```bash
cd python/cost-analysis
pip install -r requirements.txt
python cost_by_service.py
```

Outputs the current month's cost broken down by AWS service.

### Find and Stop Idle Instances

```bash
cd python/cleanup
pip install -r requirements.txt
python stop_idle_instances.py --dry-run
# To actually stop them:
python stop_idle_instances.py --execute
```

This checks the average CPU utilisation over the last 7 days and stops instances
below a threshold (default 5%).

### Apply Terraform Cost Policies

The `terraform/policies/` directory contains example policies for scheduling
non‑production resources (e.g., stopping EC2 instances at night). Customise
the `schedule-nonprod.tf` and apply:

```bash
cd terraform/policies
terraform init
terraform plan
terraform apply
```

### Import Grafana Dashboard

The JSON file in `grafana/dashboards/` can be imported into any Grafana instance
to visualise cost metrics (requires a Prometheus or CloudWatch data source
with cost metrics).

## 🧰 Tool Catalogue

| Tool | Type | Description |
|------|------|-------------|
| `cost_by_service.py` | Python | Current month cost per AWS service |
| `stop_idle_instances.py` | Python | Finds and stops low‑utilisation EC2 instances |
| `schedule-nonprod.tf` | Terraform | Autoscaling schedule to stop non‑prod at night |
| `cost-dashboard.json` | Grafana | Sample dashboard for cost visualisation |

## 🛠️ Customising for Your Organisation

- **Cost analysis:** Extend `cost_by_service.py` to filter by tags, accounts, or regions.
- **Cleanup:** Modify the CPU threshold or add checks for EBS volumes, RDS instances, etc.
- **Terraform policies:** Add more resources (RDS, ECS) or use AWS Instance Scheduler.
- **Grafana dashboards:** Connect to AWS Cost Explorer or Prometheus cost exporters.

## 🔄 CI/CD

A GitHub Actions workflow (`.github/workflows/ci.yml`) runs on every push:

- **Python linting** with `flake8`.
- **Terraform format** check and `terraform validate`.

This ensures the code and infrastructure policies remain clean and functional.

## 🤝 Contributing

We welcome new cost‑saving patterns, additional cloud providers, and improvements
to existing tools. Please see [CONTRIBUTING.md](CONTRIBUTING.md).

## 📄 License

MIT - see [LICENSE](LICENSE).
