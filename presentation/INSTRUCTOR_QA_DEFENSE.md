# Oral Defense — 12 Hard MSc Instructor Questions & Model Answers

1. **Why isn't CVSS alone sufficient to break a build?**  
   CVSS measures theoretical severity, not real exploitation. Combining `CVSS × EPSS × CISA KEV` plus reachability prioritizes vulnerabilities that are actually exploitable and reachable in production.
2. **Why does Gitleaks require `fetch-depth: 0` in GitHub Actions?**  
   Default `actions/checkout@v4` creates a shallow clone (`depth: 1`). `fetch-depth: 0` pulls the full commit DAG so secrets introduced in earlier PR commits cannot hide behind a later commit.
3. **How do you defeat `git commit --no-verify`?**  
   Local hooks are developer convenience only. Re-run the exact same checks server-side in CI and enforce them via protected `main` branch status checks.
4. **Why does deleting a leaked `.env` file in a new commit still fail a PR scan?**  
   Git commits are immutable snapshots in a DAG. The follow-up commit removes the file from HEAD, but the secret blob remains permanently in the parent commit until rewritten (`git commit --amend` / `git-filter-repo`) and rotated.
5. **What vulnerability classes evade both SAST and DAST?**  
   Business logic flaws (e.g., coupon stacking, workflow step skipping), multi-step authorization bypasses, and distributed race conditions / TOCTOU.
6. **Why run two Trivy jobs (Hard + Soft) instead of one?**  
   A single strict threshold causes alert fatigue and blocks urgent fixes; a soft-only gate lets critical flaws ship. Hard Gate (`exit-code: 1`) blocks fixable critical/high risk, while Soft Gate (`exit-code: 0` + SARIF) preserves visibility for lower/unfixed issues.
7. **What is the tradeoff of `ignore-unfixed: true`?**  
   It preserves developer velocity when no upstream patch exists, but leaves risk exposed unless tracked via Soft Gate SARIF alerts, WAF/network compensating controls, and periodic review.
8. **Why use OIDC Workload Identity Federation instead of GitHub Secrets cloud keys?**  
   OIDC mints short-lived, scoped tokens per workflow run with zero static credentials to leak, copy, or forget to rotate.
9. **Difference between Admission Control (Kyverno/OPA) and Runtime Detection (Falco)?**  
   Admission Control is *preventive* before a pod starts (blocks root/untrusted images); Falco is *detective* at runtime via eBPF syscalls (catches reverse shells, `/etc/shadow` reads after deployment).
10. **How do Blue/Green and Canary differ in blast radius and rollback?**  
    Blue/Green switches 100% traffic atomically (instant rollback, higher infra cost, full blast radius if buggy); Canary shifts small % traffic first (minimal blast radius, progressive verification, slightly slower full rollout).
11. **Why must production logs be immutable and off-host?**  
    If logs live only on the compromised host, attackers wipe `/var/log` to erase forensic traces. Off-host append-only storage preserves tamper-proof evidence.
12. **Why is a tested IR tabletop exercise a "gotcha" production gate?**  
    Teams routinely check off cloud controls while leaving IR plans untested on paper. Without rehearsing roles, escalation paths, and containment steps within the last 6 months, MTTR balloons during a real breach.
