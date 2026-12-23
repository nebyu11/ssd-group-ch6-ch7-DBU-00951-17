# Chapters 6 & 7 Group Presentation — 23-Slide Technical Blueprint

1. **Cover Slide:** End-to-End DevSecOps — Automated Pipeline Security (Ch. 6) & Production Ops Hardening (Ch. 7) + Group Member Table.
2. **Roadmap & Threat Surface:** Dev -> Build -> Stage -> Prod.
3. **Ch. 6 — Secret Scanning (Gitleaks):** Regex + entropy, `fetch-depth: 0`, Golden Rule history rewriting (`git commit --amend`, `git-filter-repo`).
4. **Ch. 6 — Diff-Aware SAST (Semgrep):** AST/taint matching, `--error`, PR diff-only vs baseline noise.
5. **Ch. 6 — Secure Coding Linting:** ESLint (`eslint-plugin-security`, `no-eval`, `--max-warnings=0`) & Python Bandit; defeating `--no-verify` via server-side CI.
6. **Ch. 6 — Supply Chain Security:** SCA (`trivy fs`), SBOM (`syft` CycloneDX, EO 14028 / EU CRA), container OS vs language layers (`ignore-unfixed: true`).
7. **Ch. 6 — Dynamic & Interactive Testing:** OWASP ZAP baseline vs authenticated active full scan vs OpenAPI scan vs IAST (<5% FP, exact line attribution).
8. **Ch. 6 — Risk-Based Prioritization:** `Real Priority = CVSS × EPSS × CISA KEV` + reachability; P0–P4 SLA table.
9. **Ch. 6 — Policy-as-Code Gates:** Hard Gate (`exit-code: 1`) vs Soft Gate (`exit-code: 0` + SARIF upload).
10. **Ch. 6 — Policy YAML & Overrides:** `security-policy.yaml`, expiring waivers, path overrides (`auth/**`, `payment/**`).
11. **Ch. 6 Capstone — Before Pipeline:** Manual end-of-sprint security bottleneck (`pipeline-before.yml`).
12. **Ch. 6 Capstone — After Pipeline:** Semgrep + Trivy Hard Gate (`severity: 'CRITICAL'`, `exit-code: '1'`).
13. **Ch. 6 Capstone — Dependent DAST:** `dast-scan` (`needs: build-and-test`, `zaproxy/action-baseline@v0.15.0`).
14. **Ch. 7 — Ops Threat Landscape:** Misconfigurations, leaked secrets, over-privileged IAM, vulnerable running images, blind spots.
15. **Ch. 7 — Hardening & Runtime Security:** Least privilege IAM, VPC segmentation, Terraform IaC, Kyverno/OPA admission control, Falco/Tetragon eBPF.
16. **Ch. 7 — Secrets & Identity:** Vault / Secrets Manager, 90-day rotation, short-lived OIDC Workload Identity Federation.
17. **Ch. 7 — Zero-Downtime Deployments:** Blue/Green vs Canary vs Feature Flags vs automated health-check rollback.
18. **Ch. 7 — Centralized Logging & SIEM:** Immutable off-host logs, anomaly alerting, patch SLAs, ransomware-resistant backups.
19. **Ch. 7 — Incident Response Lifecycle:** Prepare -> Detect -> Contain -> Eradicate -> Recover -> Learn (blameless post-mortem).
20. **Ch. 7 Capstone — Readiness Table (IAM & Secrets):** Checks 1–5 (`validate_readiness.py`).
21. **Ch. 7 Capstone — Readiness Table (Network & Monitoring):** Checks 6–11.
22. **Ch. 7 Capstone — The "Gotcha" Check:** 6-month IR tabletop exercise (`IR-01`).
23. **Synthesis & Key Takeaways:** Automation scales security; hardening is the safety net; assume breach and minimize MTTR.
