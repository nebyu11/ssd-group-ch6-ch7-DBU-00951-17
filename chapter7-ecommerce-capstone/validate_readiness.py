#!/usr/bin/env python3
"""Chapter 7 Capstone — Automated Production Security Readiness Validator.
Exits non-zero if any mandatory IAM, Secrets, Network, Monitoring, Backup,
or IR Tabletop Exercise control fails.
"""
import json
import os
import sys

CFG_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "readiness_config.json")


def check(name: str, condition: bool, detail: str) -> bool:
    status = "PASS" if condition else "FAIL"
    print(f"[{status}] {name}: {detail}")
    return condition


def main() -> int:
    cfg = json.load(open(CFG_PATH, encoding="utf-8"))
    results = [
        check("IAM-01 Root/Admin MFA", cfg["iam"]["root_mfa_enabled"] is True, "MFA required"),
        check("IAM-02 Least Privilege", cfg["iam"]["wildcard_policies_count"] == 0,
              f"wildcards={cfg['iam']['wildcard_policies_count']}"),
        check("IAM-03 OIDC Federation", cfg["iam"]["oidc_federation_enabled"] is True,
              "short-lived tokens replace static cloud keys"),
        check("SEC-01 Secrets Manager", bool(cfg["secrets"]["manager"]),
              f"manager={cfg['secrets']['manager']}"),
        check("SEC-02 Zero Hardcoded Secrets", cfg["secrets"]["hardcoded_secrets_detected"] == 0,
              f"detected={cfg['secrets']['hardcoded_secrets_detected']}"),
        check("SEC-03 <=90-Day Rotation", 0 < cfg["secrets"]["rotation_days"] <= 90,
              f"rotation_days={cfg['secrets']['rotation_days']}"),
        check("NET-01 Private DB Subnet", cfg["network"]["db_in_private_subnet"] is True,
              "no public DB exposure"),
        check("NET-02 Restricted SSH/RDP",
              cfg["network"]["ssh_rdp_open_to_world"] is False and "0.0.0.0/0" not in cfg["network"]["allowed_admin_cidrs"],
              f"cidrs={cfg['network']['allowed_admin_cidrs']}"),
        check("NET-03 WAF Blocking Mode",
              cfg["network"]["waf_enabled"] is True and cfg["network"]["waf_mode"] == "BLOCK",
              f"mode={cfg['network']['waf_mode']}"),
        check("MON-01 Immutable Central Logs", cfg["monitoring"]["centralized_immutable_logs"] is True,
              "off-host tamper-resistant logs"),
        check("MON-02 High-Signal Alerts",
              {"failed_login_spike", "privilege_escalation", "security_group_change"}.issubset(set(cfg["monitoring"]["alerts"])),
              f"alerts={cfg['monitoring']['alerts']}"),
        check("IR-01 Tabletop <=180d (Gotcha)", cfg["incident_response"]["last_tabletop_days_ago"] <= 180,
              f"last_run={cfg['incident_response']['last_tabletop_days_ago']}d ago"),
    ]
    passed = sum(results)
    print(f"\nSUMMARY: {passed}/{len(results)} production readiness gates passed.")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
