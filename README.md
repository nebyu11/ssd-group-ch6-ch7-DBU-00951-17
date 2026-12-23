# Secure Software Development — Group Assignment (Chapters 6 & 7)

**Course:** Secure Software Development — Instructor: **Habtamu Zewdu (MSc)**  
**Scope:** **Group Assignment & Oral Defense ONLY** (completely separate from individual repos `secure-pipeline-assignment-DBU-00951-17` and `ssd-lab-portfolio-DBU-00951-17`).

## Group Members
| # | Full Name | Student ID | Presentation Role |
| :-: | --- | --- | --- |
| 1 | Nebyu Essayas | `DBU/00951/17` | Member 1 — Pre-Commit, SAST & Linting |
| 2 | `[Member 2 Name]` | `[ID]` | Member 2 — SCA, DAST/IAST & Ch. 6 Capstone |
| 3 | `[Member 3 Name]` | `[ID]` | Member 3 — Ch. 7 Ops Threat Landscape, Hardening & Safe Deployments |
| 4 | `[Member 4 Name]` | `[ID]` | Member 4 — SIEM, IR & Ch. 7 Capstone |

## Repository Layout
| Path | Contents |
| --- | --- |
| [`.github/workflows/pipeline.yml`](.github/workflows/pipeline.yml) | Live **Ch. 6 "After"** Fintech CI/CD pipeline (`Semgrep SAST` + `Trivy SCA Hard Gate` + unit tests + Docker build + dependent `dast-scan` via `needs: build-and-test`) |
| [`chapter6-fintech-capstone/`](chapter6-fintech-capstone/) | "Before" pipeline YAML, Node.js Fintech API + unit test, hardened multi-stage `Dockerfile`, tool placement & gate documentation |
| [`chapter7-ecommerce-capstone/`](chapter7-ecommerce-capstone/) | 12-item Production Security Readiness Checklist (`Check | Category | Why It Matters`), runnable Python validator (`validate_readiness.py`), config JSON, and hardened Terraform reference |
| [`presentation/`](presentation/) | Complete 23-slide blueprint, 4-member speaker script, Mermaid architecture diagrams, and 12-question MSc oral defense Q&A |

## Run Locally
```bash
# Chapter 6 Fintech API & unit test
cd chapter6-fintech-capstone && npm test

# Chapter 7 Production Readiness Validator
python chapter7-ecommerce-capstone/validate_readiness.py
```

## Related Individual Repositories (Separate)
- 20-pt Individual LMS Assignment: `https://github.com/nebyu11/secure-pipeline-assignment-DBU-00951-17`
- Individual Labs 1–7 Practical Portfolio: `https://github.com/nebyu11/ssd-lab-portfolio-DBU-00951-17`
