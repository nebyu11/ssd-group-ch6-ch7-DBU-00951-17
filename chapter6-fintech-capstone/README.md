# Chapter 6 Capstone — Building a Secure Fintech CI/CD Pipeline

## Task 1 — Tool Placement
| Tool | Pipeline Stage | Why |
| --- | --- | --- |
| **SAST (Semgrep)** | Pull Request (Pre-build) | Catch code flaws (SQLi, XSS, insecure patterns) before compilation. |
| **SCA (Trivy FS)** | Pull Request / Build | Catch vulnerable direct & transitive dependencies before deployment. |
| **Secret Scanning (Gitleaks)** | Pre-commit / Pull Request | Stop credentials from entering Git history (`fetch-depth: 0` in CI). |
| **DAST (OWASP ZAP)** | Staging (Post-build) | Test the *running* app for runtime vulnerabilities (`needs: build-and-test`). |

## Before vs. After
- **Before:** [`pipeline-before.yml`](pipeline-before.yml) — only builds and runs unit tests; security is manual at sprint end.
- **After:** [`../.github/workflows/pipeline.yml`](../.github/workflows/pipeline.yml) — adds Semgrep SAST, Trivy SCA Hard Gate (`severity: 'CRITICAL'`, `exit-code: '1'`), hardened multi-stage `node:22-alpine` build, and dependent `dast-scan` (`needs: build-and-test`).

> **Live Compatibility Note:** The course handout shows `aquasecurity/trivy-action@0.36.0` and `zaproxy/action-baseline@v0.12.0`. On live GitHub Actions runners today, the exact tag is `aquasecurity/trivy-action@v0.36.0` (with leading `v`) and `zaproxy/action-baseline@v0.15.0` (required after GitHub retired the v3 artifact upload endpoint).
