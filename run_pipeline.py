import os
from datetime import datetime
from agents.scout import scan_requirements
from agents.migrator import apply_upgrade, rollback_file
from agents.verifier import verify_app

REQ_PATH = "demo-app/requirements.txt"
APP_PATH = "demo-app/app.py"
REPORT_PATH = "reports/morning_report.md"

def read_file(path):
    with open(path, "r") as f:
        return f.read()

def run_overnight_pipeline():
    print("Starting Night Shift Dependency Janitor...\n")
    plan = scan_requirements(REQ_PATH)

    merged = []
    rolled_back = []

    for item in plan:
        pkg = item["package"]
        target = item["target"]
        print(f"--> Processing {pkg}: {item['current']} -> {target} (risk: {item['risk']})")

        # Save backups before touching anything
        req_backup = read_file(REQ_PATH)
        app_backup = read_file(APP_PATH)

        # 1. Migrator applies the upgrade
        migration = apply_upgrade(pkg, target, REQ_PATH, APP_PATH)

        # 2. Verifier runs tests
        check = verify_app(pkg_name=pkg)

        if check["passed"]:
            print(f"    [VERIFIED] Tests passed for {pkg} {target}. Keeping upgrade.\n")
            merged.append({**item, "migration_note": migration["note"]})
        else:
            print(f"    [ROLLBACK] Tests FAILED for {pkg} {target}. Rolling back changes!\n")
            rollback_file(REQ_PATH, req_backup)
            rollback_file(APP_PATH, app_backup)
            rolled_back.append({**item, "error": check["output"]})

    # 3. Generate Morning Report
    os.makedirs(os.path.dirname(REPORT_PATH), exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    lines = [
        "# Night Shift Dependency Janitor — Morning Report",
        f"**Generated:** {timestamp}",
        f"**Team:** Kirathaka",
        "",
        f"## Upgraded & Verified ({len(merged)})",
    ]
    for m in merged:
        lines.append(f"- **{m['package']}**: `{m['current']}` -> `{m['target']}` ({m['migration_note']})")

    lines.append("")
    lines.append(f"## Rolled Back for Safety ({len(rolled_back)})")
    for r in rolled_back:
        lines.append(f"- **{r['package']}**: `{r['current']}` -> `{r['target']}`")
        lines.append(f"  - Reason: `{r['error']}`")

    with open(REPORT_PATH, "w") as f:
        f.write("\n".join(lines) + "\n")

    print(f"Done! Morning report saved to {REPORT_PATH}")

if __name__ == "__main__":
    run_overnight_pipeline()