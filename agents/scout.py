import os

# Simulated target registry (in production, this queries PyPI / changelogs)
LATEST_VERSIONS = {
    "requests": {"target": "2.32.3", "risk": "low", "note": "Safe patch/minor upgrade"},
    "pydantic": {"target": "2.9.0", "risk": "high", "note": "Breaking v2 API change detected"},
    "flask": {"target": "3.0.3", "risk": "medium", "note": "Poison pill test: will trigger rollback"},
}

def scan_requirements(path="demo-app/requirements.txt"):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Could not find {path}")

    plan = []
    with open(path, "r") as f:
        for line in f:
            line = line.strip()
            if not line or "==" not in line:
                continue
            pkg, current_ver = line.split("==")
            pkg = pkg.strip().lower()
            if pkg in LATEST_VERSIONS and current_ver != LATEST_VERSIONS[pkg]["target"]:
                info = LATEST_VERSIONS[pkg]
                plan.append({
                    "package": pkg,
                    "current": current_ver,
                    "target": info["target"],
                    "risk": info["risk"],
                    "note": info["note"],
                })
    return plan

if __name__ == "__main__":
    results = scan_requirements()
    print("=== SCOUT AGENT REPORT ===")
    for item in results:
        print(f"- {item['package']}: {item['current']} -> {item['target']} [risk: {item['risk']}] ({item['note']})")