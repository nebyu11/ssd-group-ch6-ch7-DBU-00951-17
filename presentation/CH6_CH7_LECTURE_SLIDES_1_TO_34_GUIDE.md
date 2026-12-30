# Chapter 6 & Chapter 7 — Slide-by-Slide Explanation Guide (Instructor PowerPoint Only, Slides 1–34)

**Source:** Instructor's **34-slide lecture PowerPoint ONLY** *(Zero Capstone activities — no Fintech pipeline capstone, no E-Commerce checklist capstone).*  
**Course:** Secure Software Development — Instructor: **Habtamu Zewdu (MSc)**  
**Chapters Covered:**
- **Chapter Six:** Automated Security Testing in the Pipeline (**Slides 1–25**)
- **Chapter Seven:** Securing the Deployment: the "Ops" Side (**Slides 26–33**)
- **Closing:** Thank You (**Slide 34**)

> **Note on Slide Readability:** A few slides in the original PowerPoint slightly clip their bottom line or overlap code images. Each affected slide below explicitly restores the exact visible/cut-off wording so your group doesn't miss anything while presenting.

---

# CHAPTER SIX: AUTOMATED SECURITY TESTING IN THE PIPELINE (Slides 1–25)

## Slide 1 — Chapter Six: Automated Security Testing in the Pipeline
- **Slide Content:** Introduces Chapter 6 with its two core testing pillars: **Static Application Security Testing (SAST)** and **Dynamic Application Security Testing (DAST)**.
- **Detailed Explanation:** Establishes the chapter's goal: embedding automated security checks directly into modern software delivery pipelines rather than relying on slow, manual end-of-project audits. SAST examines code *before* it runs; DAST probes the app *while* it runs.
- **Speaker Tip:** Introduce Chapter 6 in one sentence: *"How do we test code for security automatically every time a developer pushes a change?"*

## Slide 2 — Objectives
- **Slide Content:**
  1. Integrate automated security testing into CI/CD pipelines.
  2. Differentiate between **SAST, DAST, SCA, and Secret Scanning** in a pipeline context.
  3. Configure **security gates and quality thresholds**.
  4. Manage **false positives and triage vulnerabilities** efficiently.
  5. Supports **PO3** (*Secure platforms and applications*) and **PTO2** (*Integrate secure software development principles*).
- **Detailed Explanation:** Connects every technical topic in Slides 3–25 back to the course's Program Outcomes (`PO3`, `PTO2`). Highlight that security testing isn't just running one scanner — it's choosing the right scan type for each stage, deciding what blocks a build, and triaging results cleanly.

## Slide 3 — The CI/CD Security Pipeline Overview
- **Slide Content:** Defines **CI** (frequent merges + immediate automated builds/tests), **CD** (automated prep/deployment), **Security Integration** (every stage—Commit, Build, Test, Deploy—gets an automated check), and the **Goal** (block vulnerable code without slowing developers).
- **Detailed Explanation:** Traditional security ran once before release and acted as a bottleneck. In DevSecOps, security runs *alongside* CI/CD at the exact same frequency as code changes, turning security into a fast, continuous safety net.

## Slide 4 — Why Automated Security Testing?
- **Slide Content:** Explains **Shift-left security** (finding bugs early): manual reviews are slow/expensive; automated checks give fast feedback on every commit; earlier fixes cost far less; developers own security; essential for DevSecOps culture. *(Clipped bottom bullet: "Two complementary approaches: SAST – analyzes source code..." followed conceptually by DAST.)*
- **Detailed Explanation:** Catching a vulnerability during coding takes minutes with full context in the developer's head. Catching the exact same flaw after deployment risks breaches, emergency patches, downtime, and high remediation cost.

## Slide 5 — Pre-Commit & Pull Request (PR) Checks
- **Slide Content:** Three lightweight checks before code merges:
  - **Secret Scanning:** Detect hardcoded API keys, passwords, and tokens before entering Git history (e.g., **Gitleaks**).
  - **Lightweight SAST:** Analyze source code for logic flaws and insecure patterns (SQLi, XSS) on **changed files only**.
  - **Linting:** Enforce secure coding standards.
  - **Action:** **Block the PR** if critical issues or secrets are found.
- **Detailed Explanation:** Running heavy scans on every commit frustrates developers. Pre-commit and PR checks stay fast by focusing on secrets, lint rules, and *only* the files touched in that PR.

## Slide 6 — The Developer Workflow (Shift-Left)
- **Slide Content:** Horizontal workflow: `Developer Writes Code → Git Commit (Pre-commit Hook) → Git Push → Pull Request (CI Pipeline) → Merge to Main`.
  - **Pre-Commit:** Runs on developer's laptop; fast; stops bad code before leaving the machine.
  - **PR Check (CI):** Runs on server (e.g., GitHub Actions); thorough; final gatekeeper before merge.
  - **Goal:** Catch issues in **seconds, not days**.
- **Detailed Explanation:** Shows the two-layer defense: local hooks provide instant developer feedback, while server-side CI acts as the authoritative check that cannot be skipped locally.

## Slide 7 — Lab Prerequisites
- **Slide Content:** GitHub (or GitLab) account, Git installed locally, code editor (VS Code recommended), Docker (optional, recommended for local runs), and a sample vulnerable repository.
- **Detailed Explanation:** Ensures every student can reproduce Steps 1–3 locally or inside GitHub Actions using deliberately vulnerable code (fake secrets, SQL injection, insecure patterns) rather than touching real production credentials.

## Slide 8 — Step 1 - Secret Scanning with Gitleaks
- **Slide Content:** Explains why API keys/passwords in Git history are a top breach cause; introduces **Gitleaks** (open source); local install (`brew install gitleaks` or `docker pull zricethezav/gitleaks`); scan command `gitleaks detect --source . -v`; demo using fake AWS key **`AKIAIOSFODNN7EXAMPLE`**.
- **Detailed Explanation:** Hardcoded secrets persist in Git history even after someone edits them out later. Running `gitleaks detect --source . -v` scans commit history verbosely and flags exact file, line, rule ID, and secret pattern.

## Slide 9 — Step 1 (Continued) - Automating Gitleaks
- **Slide Content:** *(Slightly overlapped headings restored: **Option A: `.pre-commit-config.yaml`**, **Option B: `.github/workflows/gitleaks.yml`**.)*
  - **Option A (Local):** Uses `https://github.com/gitleaks/gitleaks` at `rev: v8.18.0`, hook `id: gitleaks`.
  - **Option B (GitHub Actions):** Runs on `pull_request` using `actions/checkout@v3` with **`fetch-depth: 0`**, `gitleaks/gitleaks-action@v2`, and `GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}`.
- **Detailed Explanation:** Highlight **`fetch-depth: 0`** — it pulls the *entire* Git commit history so Gitleaks doesn't miss secrets committed earlier in the PR. *(Quick note if running today: `actions/checkout@v4` replaces deprecated `@v3`.)*

## Slide 10 — Step 2 - Lightweight SAST (Changed Files Only)
- **Slide Content:** Full scans on massive codebases are too slow, so scan only changed files using **Semgrep** (fast, open-source SAST). Install via `pip install semgrep`, run `semgrep --config=auto --verbose`, demo SQL injection: `db.query("SELECT * FROM users WHERE id = " + req.params.id);`.
- **Detailed Explanation:** Concatenating `req.params.id` directly into SQL lets attacker input change the query's logic (e.g., `1 OR 1=1`). Semgrep detects the insecure pattern structurally and recommends parameterized queries.

## Slide 11 — Step 2 (Continued) - Semgrep in the Pipeline
- **Slide Content:** *(Overlapped word restored: `"workflow:"`)* GitHub Actions workflow on `pull_request`, job `semgrep` running `returntocorp/semgrep-action@v1` with config packs **`p/security-audit`** and **`p/secrets`**.
- **Detailed Explanation:** Running Semgrep automatically on every PR enforces consistent rules across the whole team without manual setup on every laptop.

## Slide 12 — Step 3 - Linting for Secure Coding Standards
- **Slide Content:** *(Overlapped phrase restored: `"What it catches:"`)* Enforces style, catches syntax errors, and flags insecure code patterns.
  - **JS/Node:** **ESLint** with **`eslint-plugin-security`**
  - **Python:** **Bandit** or **Flake8** (`pip install bandit` → `bandit -r .`)
  - **Catches:** `eval()`, weak cryptography (e.g., **MD5**), and hardcoded passwords.
- **Detailed Explanation:** Linters are fast, opinionated static checks that catch dangerous built-in functions and weak algorithms before deeper scanners even run.

## Slide 13 — The Action: Blocking the PR
- **Slide Content:** Describes a GitHub PR showing a red **"X"** vs. green **"Check"**, and gives the exact 4 steps to enforce it:
  1. `Settings → Branches`
  2. Add Branch Protection Rule for `main`
  3. Enable **"Require status checks to pass before merging"**
  4. Select CI jobs (`Gitleaks`, `Semgrep`, `Linting`)
  - **Result:** Pipeline fails → **"Merge" button is disabled**.
- **Detailed Explanation:** Without Branch Protection, a failing CI job is just a warning anyone can ignore. Branch Protection turns automated testing into an enforceable security gate.

## Slide 14 — Build & Dependency Stage (SCA)
- **Slide Content:**
  - **SCA (Software Composition Analysis):** Scans open-source libraries for known CVEs and license compliance.
  - **SBOM Generation:** Generates a Software Bill of Materials on every build.
  - **Container Scanning:** Scans Docker base images and layers for vulnerabilities before deployment.
  - **Action:** Fail the build if critical/high vulnerabilities **with available patches** are detected.
- **Detailed Explanation:** Modern applications inherit most of their code from third-party libraries and container OS packages. Notice the key wording: failing on vulnerabilities *with available patches* prevents blocking developers when no fix exists yet.

## Slide 15 — Staging & Dynamic Testing (DAST)
- **Slide Content:**
  - **DAST:** Tests the **running application** in staging (e.g., **OWASP ZAP**).
  - **API Security Testing:** Validates authentication, authorization, and input validation on APIs.
  - **IAST (Interactive AST):** Combines static + dynamic testing by instrumenting the runtime environment.
  - **Action:** Generate a vulnerability report for QA and Dev teams.
- **Detailed Explanation:** Static tools never see server headers, live routing, or real auth enforcement. Staging tests interact with the live running app to catch runtime-only bugs before production.

## Slide 16 — Infrastructure as Code (IaC) Scanning
- **Slide Content:** Scans **Terraform, CloudFormation, or Kubernetes manifests** for misconfigurations. Common findings: **open S3 buckets, overly permissive IAM roles, unencrypted databases**. Tools: **Checkov, tfsec, KICS**. *(Clipped bottom text restored: `"Prevent insecure infrastructure from being provisioned."`)*
- **Detailed Explanation:** Treats infrastructure definitions just like application code — catching dangerous cloud settings *before* `terraform apply` or Kubernetes deployment creates vulnerable live resources.

## Slide 17 — Configuring Security Gates & Thresholds
- **Slide Content:** Defines a **Security Gate** (condition required before the pipeline proceeds):
  - **Hard Gates:** Block deployment (e.g., Critical CVEs, exposed secrets).
  - **Soft Gates:** Warning only (e.g., Low-severity issues, missing security headers).
  - **Best Practice:** Continuously tune thresholds to balance security and developer velocity.
- **Detailed Explanation:** Too many Hard Gates slow engineering and trigger workarounds; only Soft Gates let critical risk slip through. Combining both keeps pipelines fast *and* safe.

## Slide 18 — False Positives & Vulnerability Triage
- **Slide Content:** Automated tools produce false positives that erode developer trust. **4-Step Triage Process:**
  1. Validate the finding.
  2. Assess exploitability and business impact.
  3. Prioritize remediation.
  4. Suppress false positives with **documented justification**.
  - **Metrics to track:** **MTTR (Mean Time to Remediate)** and **False Positive Rate**.
- **Detailed Explanation:** Triage ensures engineers fix real, exploitable risk first while keeping tool signal clean enough that teams actually trust failing builds.

## Slide 19 — SAST: Static Application Security Testing
- **Slide Content:** Analyzes source code, bytecode, or binaries **without executing** the program. Finds SQLi, XSS, hardcoded secrets, buffer overflows early in coding phase. **How it works:** parses code into an **AST (Abstract Syntax Tree)** → applies rule sets / **taint analysis** → reports issues with **exact line numbers**.
- **Detailed Explanation:** Because SAST understands code structure (AST) and data flow (taint tracking from user input to dangerous sink), it catches bugs even before the app can compile or run.

## Slide 20 — SAST (Cont...) — Pros & Cons
- **Slide Content:**
  - **Pros:** Fast (runs on every commit), finds issues early, no running environment needed.
  - **Cons:** False positives, cannot find runtime/config issues, language/framework dependent.
- **Detailed Explanation:** Reinforces why SAST is great at Shift-Left feedback on PRs but can never be the *only* security test in a pipeline.

## Slide 21 — DAST: Dynamic Application Security Testing
- **Slide Content:** Tests a **running application from the outside (black-box)**. Simulates attacks (SQLi, XSS, CSRF) against staging/test. **How it works:** crawls/spiders the app → sends malicious payloads → analyzes responses for vulnerability indicators.
- **Detailed Explanation:** Mimics how an external attacker sees the deployed app — requiring no access to source code, which also catches deployment/configuration flaws SAST misses.

## Slide 22 — DAST (Cont...) — Pros & Cons
- **Slide Content:**
  - **Pros:** Finds runtime issues (auth, config, server misconfig), **language agnostic**, lower false positives (compared to SAST).
  - **Cons:** Requires running app, **cannot pinpoint exact line of code**, slower than SAST, limited coverage (only reachable endpoints).
- **Detailed Explanation:** SAST and DAST cover each other's blind spots: SAST gives fast line-level accuracy inside code; DAST verifies real behavior against the deployed environment.

## Slide 23 — SAST vs DAST Comparison
- **Slide Content:** Side-by-side table *(clipped bottom row: `"Best for"` → Early bug detection vs. Runtime/config issues)*:
  | Aspect | SAST | DAST |
  | --- | --- | --- |
  | **Analysis Type** | White-box (source code) | Black-box (running app) |
  | **When** | Coding / commit | After deployment (staging) |
  | **Speed** | Fast (seconds–minutes) | Slower (minutes–hours) |
  | **False Positives** | High | Low |
  | **Code Location** | Yes (line numbers) | No |
  | **Runtime Issues** | No | Yes |
  | **Language Support** | Language-specific | Language-agnostic |
  | **Best For** | Early bug detection | Runtime / config issues |
- **Detailed Explanation:** This is the single most likely exam/oral-defense comparison question in Chapter 6 — memorize the trade-off across *when, speed, code location, runtime, and language*.

## Slide 24 — Where They Fit in the Pipeline
- **Slide Content:** Diagram mapping the 6 pipeline stages: `1. CODE → 2. BUILD → 3. TEST → 4. DEPLOY (STAGING) → 5. DAST (DYNAMIC) → 6. DEPLOY (PROD)`, showing **SAST** looping off every PR/commit with Quality Gates before test, and **DAST** running after staging deployment with Quality Gates before production.
- **Detailed Explanation:** Ties Slides 3–23 into one visual picture: fast static feedback early, thorough dynamic verification before prod, and Quality Gates controlling both transitions.

## Slide 25 — Integrating SAST into CI/CD
- **Slide Content:** Visual showing `.github/workflows/sast.yml` running Semgrep (`p/security-audit`) with `generateSarif: true`, uploading results via `github/codeql-action/upload-sarif@v2` into GitHub's PR/Actions UI.
- **Detailed Explanation:** Exporting findings as **SARIF** lets GitHub display security warnings directly in the **Security tab / PR checks** in a standardized format. *(Note if running today: use `actions/checkout@v4` and `upload-sarif@v3` instead of the older `@v3`/`@v2` shown in the graphic.)*

---

# CHAPTER SEVEN: SECURING THE DEPLOYMENT: THE "OPS" SIDE (Slides 26–33)

## Slide 26 — Chapter Seven: Securing the Deployment : the "Ops" Side
- **Slide Content:** Introduces Chapter 7's headline focus: **Interactive Application Security Testing (IAST)**, **Docker Security & Kubernetes Basics**, and **Final Exam** preparation.
- **Detailed Explanation:** Marks the shift from securing code inside CI/CD (Ch. 6) to securing the live cloud, containers, identities, and monitoring systems that run that code in production (Ch. 7).

## Slide 27 — Chapter Objectives
- **Slide Content:**
  1. Secure deployment environments and infrastructure configurations.
  2. Protect secrets and identities in production.
  3. Harden containers, Kubernetes, and cloud environments.
  4. Implement safe deployment strategies and continuous monitoring.
  5. Supports **PO4** (*Secure network design, configure security devices*), **PO5** (*Incident response and recovery*), and **PTO3** (*Manage incident response and recovery*).
- **Detailed Explanation:** Summarizes the operational security lifecycle and links directly to `PO4`, `PO5`, and `PTO3`.

## Slide 28 — The Ops Threat Landscape
- **Slide Content:** Five biggest production threats:
  1. **Misconfigurations:** `#1` cause of cloud breaches (public storage buckets, open ports).
  2. **Exposed Secrets:** Hardcoded credentials in env vars or config files.
  3. **Over-privileged Identities:** Services or users with excessive permissions.
  4. **Vulnerable Images:** Unpatched containers running in production.
  5. **Lack of Visibility:** Insufficient logging to detect active attacks.
- **Detailed Explanation:** Proves why a clean Ch. 6 build is not enough — most real-world cloud breaches exploit simple configuration, identity, or visibility mistakes rather than exotic zero-days.

## Slide 29 — Infrastructure & Environment Hardening
- **Slide Content:**
  - **Principle of Least Privilege:** Strict IAM policies for cloud services.
  - **Network Segmentation:** Isolate prod, staging, and dev using VPCs and Security Groups.
  - **Minimize Attack Surface:** Disable unnecessary ports, services, and default accounts.
  - **Configuration Management:** Use **Ansible** or **Terraform** to enforce consistent, secure baselines.
- **Detailed Explanation:** Reduces both the likelihood of compromise (smaller attack surface) and the **blast radius** if one component gets breached (strict IAM + segmented VPCs).

## Slide 30 — Secrets & Identity Management
- **Slide Content:** Never store secrets in code or Git; use a dedicated **Secrets Manager** (**HashiCorp Vault**, **AWS Secrets Manager**); **rotate** DB credentials and API keys automatically on a regular schedule; use short-lived tokens (**OIDC**) for CI/CD service accounts instead of long-lived passwords/keys.
- **Detailed Explanation:** Long-lived static credentials are prime targets for theft. Vault/Secrets Manager centralizes encryption and rotation, while OIDC eliminates static cloud keys inside CI/CD completely.

## Slide 31 — Safe Deployment Strategies
- **Slide Content:**
  - **Blue/Green Deployment:** Two identical environments; flip traffic only after verifying the new version.
  - **Canary Releases:** Roll out to a small percentage of users first and monitor.
  - **Feature Flags:** Deploy dark and toggle features on only when securely tested and ready.
  - **Automated Rollback:** Automatically revert to the previous stable state if security or performance alerts fire.
- **Detailed Explanation:** Safe rollout strategies protect both uptime and security — containing the blast radius of a faulty release and cutting rollback time to seconds.

## Slide 32 — Monitoring, Logging, & Alerting
- **Slide Content:**
  - **Centralized Logging:** Aggregate app, server, and cloud logs (**ELK Stack**, **Splunk**).
  - **SIEM:** Correlate events across sources to detect attacks in real time.
  - **Key Metrics:** Failed login attempts, unauthorized API calls, config changes, CPU/memory spikes (potential DDoS).
  - **Actionable Alerts:** Route high-signal alerts to the on-call security/ops team for immediate triage.
- **Detailed Explanation:** Off-host centralized logging preserves forensic evidence if an attacker compromises a server, while SIEM correlation turns raw noisy logs into actionable security alerts.

## Slide 33 — Incident Response & Patch Management (The "Ops" Reality)
- **Slide Content:**
  - **Patch Management:** Continuously scan production for unpatched vulnerabilities; apply critical patches immediately.
  - **Incident Response Plan (IRP):** Define roles, playbooks, and communication channels before a breach happens.
  - **The IR Lifecycle:** **`Prepare → Detect → Contain → Eradicate → Recover → Learn`** *(Blameless Post-Mortem)*.
  - **Backups:** Maintain **immutable backups** and test restores regularly (defense against **ransomware**).
- **Detailed Explanation:** Assumes breaches *will* eventually happen. Fast patching shrinks exposure, a rehearsed IRP cuts panic and recovery time, immutable tested backups beat ransomware, and blameless post-mortems convert every incident into stronger defenses.

---

# CLOSING (Slide 34)

## Slide 34 — Thank You!!
- **Slide Content:** Closing slide inviting audience and instructor questions.
- **Speaker Tip:** Close with one crisp sentence tying both chapters together: *"Chapter 6 prevents vulnerable code from reaching production; Chapter 7 hardens, monitors, and recovers production when threats appear. Thank you—we are ready for your questions."*
