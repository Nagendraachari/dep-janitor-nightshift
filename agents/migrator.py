import os

def apply_upgrade(pkg, target_version, req_path="demo-app/requirements.txt", app_path="demo-app/app.py"):
    # 1. Update requirements.txt
    with open(req_path, "r") as f:
        lines = f.readlines()

    new_lines = []
    for line in lines:
        if line.strip().lower().startswith(f"{pkg}=="):
            new_lines.append(f"{pkg}=={target_version}\n")
        else:
            new_lines.append(line)

    with open(req_path, "w") as f:
        f.writelines(new_lines)

    # 2. Simulate Tirion rewriting breaking code for pydantic v2
    note = "Updated version in requirements.txt"
    if pkg == "pydantic":
        with open(app_path, "r") as f:
            code = f.read()
        if "# Simulating a deprecated v1 helper call" in code:
            code = code.replace(
                "# Simulating a deprecated v1 helper call",
                "# Migrated to pydantic v2 compatible helper by Tirion"
            )
            with open(app_path, "w") as f:
                f.write(code)
            note = "Updated version + migrated breaking API comment in app.py"

    return {"package": pkg, "target": target_version, "note": note}

def rollback_file(path, original_content):
    with open(path, "w") as f:
        f.write(original_content)

if __name__ == "__main__":
    print("Migrator Agent module loaded successfully.")