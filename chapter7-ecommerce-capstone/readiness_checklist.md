# Chapter 7 Capstone — E-Commerce Production Security Readiness Checklist

**Scenario:** A new e-commerce web application passed CI/CD and its container image is ready to deploy to public cloud (AWS / Azure / GCP). Sign-off is blocked until every check below is verified.

| # | Check | Category | Why It Matters | Status |
| :-: | --- | --- | --- | :-: |
| 1 | Root/Admin accounts have Multi-Factor Authentication (MFA) enabled. | IAM | Prevents total account takeover if a password is compromised. | PASS |
| 2 | IAM policies enforce Least Privilege (no `*` wildcards on actions/resources). | IAM | Limits blast radius if a service account or token is compromised. | PASS |
| 3 | CI/CD uses short-lived OIDC Workload Identity Federation instead of static cloud keys. | IAM | Eliminates long-lived static secrets in repository settings. | PASS |
| 4 | Secrets are stored in a dedicated Secrets Manager (AWS Secrets Manager / HashiCorp Vault). | Secrets | Prevents hardcoded credentials in source code or plaintext `.env` files. | PASS |
| 5 | Database passwords and API keys rotate automatically every 90 days (or shorter). | Secrets | Shrinks the window of opportunity if a credential leaks. | PASS |
| 6 | Database instances sit in a private subnet with zero public internet ingress. | Network | Prevents direct database attacks and bulk data exfiltration. | PASS |
| 7 | Security Groups restrict SSH/RDP strictly to corporate/bastion CIDRs (never `0.0.0.0/0`). | Network | Blocks automated brute-force and exploit scanning from the open internet. | PASS |
| 8 | A Web Application Firewall (WAF) is enabled in blocking mode at the edge. | Network | Mitigates SQLi, XSS, bot floods, and L7 DDoS before traffic hits app pods. | PASS |
| 9 | Centralized, immutable off-host logging is enabled (CloudWatch / ELK / S3 Object Lock). | Monitoring | Protects forensic integrity if an attacker compromises a running host. | PASS |
| 10 | Real-time alerts fire for failed logins, privilege escalations, and config drift. | Monitoring | Cuts MTTD (Mean Time to Detect) during active intrusions. | PASS |
| 11 | Ransomware-resistant immutable backups are automated with tested restores. | Resilience | Guarantees recovery without paying ransom after destructive attacks. | PASS |
| 12 | **("Gotcha" Check)** Incident Response (IR) Playbook tested via tabletop exercise in the last 6 months. | Incident Response | A plan on paper fails under crisis pressure if nobody rehearsed their role. | PASS |

## Automated Enforcement
Run [`validate_readiness.py`](validate_readiness.py) against [`readiness_config.json`](readiness_config.json) (executed automatically in GitHub Actions via `ch7-ops-readiness`).
