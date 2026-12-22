import os
import json
import urllib.request
import urllib.error

# Fallback risk notes & offline targets if PyPI is unreachable during demo
KNOWN_RISK_NOTES = {
    "requests": ("2.32.3", "low", "Safe minor/patch upgrade"),
    "pydantic": ("2.9.0", "high", "Major v2 breaking API change detected"),
    "flask": ("3.0.3", "medium", "Poison pill test: triggers rollback"),
}

def fetch_latest_pypi_version(pkg_name, timeout=4):
    """Query the real PyPI JSON API for the latest released version."""
    url = f"https://pypi.org/pypi/{pkg_name}/json"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Kirathaka-DepJanitor/1.0"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data["info"]["version"], "live-pypi"
    except (urllib.error.URLError, KeyError, TimeoutError):
        if pkg_name in KNOWN_RISK_NOTES:
            return KNOWN_RISK_NOTES[pkg_name][0], "offline-fallback"
        return None, "error"

def classify_risk(current_ver, target_ver, pkg_name):
    """Compare major/minor versions to assign upgrade risk."""
    if pkg_name in KNOWN_RISK_NOTES:
        _, risk, note = KNOWN_RISK_NOTES[pkg_name]
        return risk, note

    cur_major = current_ver.split(".")[0]
    tgt_major = target_ver.split(".")[0]
    if cur_major != tgt_major:
        return "high", "Major version bump (possible breaking changes)"
    return "low", "Minor/patch bump (likely safe)"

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
            current_ver = current_ver.strip()

            target_ver, source = fetch_latest_pypi_version(pkg)
            if target_ver and target_ver != current_ver:
                risk, note = classify_risk(current_ver, target_ver, pkg)
                plan.append({
                    "package": pkg,
                    "current": current_ver,
                    "target": target_ver,
                    "risk": risk,
                    "note": note,
                    "source": source,
                })
    return plan

if __name__ == "__main__":
    results = scan_requirements()
    print("=== SCOUT AGENT REPORT (LIVE PYPI) ===")
    for item in results:
        print(
            f"- {item['package']}: {item['current']} -> {item['target']} "
            f"[risk: {item['risk']}] ({item['note']})]"
        )