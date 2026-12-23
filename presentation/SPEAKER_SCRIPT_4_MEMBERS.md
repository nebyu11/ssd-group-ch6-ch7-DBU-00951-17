# 4-Member Divided Speaker Script (~3–4 Minutes Each)

## Member 1 — Nebyu Essayas (`DBU/00951/17`) | Slides 1–5
- Introduces the DevSecOps threat lifecycle (Dev -> Build -> Stage -> Prod).
- Explains Shift-Left secret scanning with Gitleaks (regex + entropy, why `fetch-depth: 0` is mandatory, and why `git rm` alone leaves secrets in Git DAG blobs).
- Explains diff-aware Semgrep SAST vs baseline noise and ESLint (`no-eval`, `--max-warnings=0`), emphasizing how server-side CI defeats `git commit --no-verify`.
- **Transition:** *"Catching defects in code is only half the pipeline — next, Member 2 shows how we secure dependencies, running apps, and our Fintech capstone."*

## Member 2 | Slides 6–13
- Walks through SCA (`trivy fs`), CycloneDX SBOMs (`syft`, EO 14028 / EU CRA), and container OS vs npm layers (`ignore-unfixed: true`).
- Compares DAST (black-box ZAP) vs IAST (grey-box runtime instrumentation, <5% FP rate).
- Presents risk prioritization (`CVSS × EPSS × CISA KEV` + reachability) and the two-job Hard/Soft Gate SARIF pattern.
- Demos the Chapter 6 Fintech Capstone transformation (`pipeline-before.yml` -> `.github/workflows/pipeline.yml` with `needs: build-and-test`).
- **Transition:** *"Even a green pipeline cannot save a misconfigured cloud — Member 3 covers Chapter 7's operational hardening."*

## Member 3 | Slides 14–17
- Highlights the top 5 Ops risks (misconfigurations #1, leaked secrets, wildcard IAM, unpatched running images, blind spots).
- Details least-privilege IAM, private VPC subnets, Terraform IaC, admission control (OPA/Kyverno) vs runtime detection (Falco/Tetragon eBPF).
- Covers Vault / Secrets Manager with 90-day rotation and OIDC Workload Identity Federation replacing static cloud keys.
- Compares Blue/Green, Canary, Feature Flags, and automated rollbacks.
- **Transition:** *"Finally, Member 4 walks through monitoring, incident response, and our automated E-Commerce readiness gate."*

## Member 4 | Slides 18–23
- Covers immutable off-host logging, SIEM alerting, immutable backups, and the 6-stage IR lifecycle ending in blameless post-mortems.
- Walks through all 12 checks in `chapter7-ecommerce-capstone/readiness_checklist.md` and explains the live `validate_readiness.py` CI gate.
- Calls out the **"Gotcha" check**: an untested IR playbook fails under real crisis pressure.
- Closes with the three takeaways: automate to scale, harden as the safety net, assume breach and cut MTTR.
