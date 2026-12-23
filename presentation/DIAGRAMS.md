# Architecture Diagrams (Mermaid.js — Drop Directly Into Slides / Docs)

## 1. Chapter 6 — Automated DevSecOps CI/CD Pipeline With Hard & Soft Gates
```mermaid
flowchart LR
    Dev["Developer Commit<br/>(Pre-Commit: Gitleaks, Semgrep, ESLint)"] --> PR["Open Pull Request"]
    PR --> G1["Secret Scan<br/>(Gitleaks, fetch-depth: 0)"]
    PR --> G2["Diff-Aware SAST<br/>(Semgrep)"]
    PR --> G3["Lint & Standards<br/>(ESLint --max-warnings=0)"]
    G1 & G2 & G3 --> Build["Build + SCA + SBOM<br/>(Trivy FS + Syft CycloneDX)"]
    Build --> Hard{"Hard Gate<br/>Fixable CRITICAL/HIGH<br/>exit-code: 1"}
    Build --> Soft["Soft Gate<br/>MEDIUM/LOW / Unfixed<br/>exit-code: 0 -> SARIF"]
    Hard -- "PASS" --> Image["Build Hardened<br/>node:22-alpine Image"]
    Hard -- "FAIL" --> Block["PR Blocked<br/>(Merge Disabled)"]
    Image --> DAST["Dependent dast-scan<br/>(needs: build-and-test)<br/>OWASP ZAP Baseline"]
    DAST --> Deploy["Deploy to Staging / Prod<br/>(Ch. 7 Readiness Gate)"]
```

## 2. Chapter 7 — Hardened Production Cloud Reference Architecture
```mermaid
flowchart TB
    Internet["Public Internet"] --> WAF["AWS WAF / Cloud Armor<br/>(SQLi, XSS, DDoS BLOCK)"]
    WAF --> ALB["Public Subnet<br/>ALB (TLS 1.3)"]
    ALB --> App["Private App Subnet<br/>ECS / EKS Pods (Non-Root)"]
    App --> DB["Private DB Subnet<br/>RDS / Postgres (Zero Public Access)"]
    Vault["Secrets Manager / Vault<br/>(90-Day Auto Rotation)"] -.-> App
    OIDC["OIDC Workload Identity<br/>(No Static Cloud Keys)"] -.-> App
    App --> Logs["Centralized Immutable Logs<br/>(CloudWatch / ELK / S3 Lock)"]
    App --> eBPF["eBPF Runtime Sensor<br/>(Falco / Tetragon)"]
    eBPF --> SIEM["SIEM + Real-Time Alerts<br/>& IR Playbook (6-mo Tabletop)"]
    Logs --> SIEM
```
