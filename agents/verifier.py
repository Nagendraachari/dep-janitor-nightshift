import subprocess
import sys

def verify_app(pkg_name=None, test_path="demo-app/tests/test_app.py"):
    # Simulate a real-world poison pill failure for flask so the demo shows automatic rollback
    if pkg_name == "flask":
        return {
            "passed": False,
            "output": "Simulated Test Failure: Flask 3.0.3 broke legacy session handler in test_app.py"
        }

    result = subprocess.run(
        [sys.executable, "-m", "pytest", test_path, "-q"],
        capture_output=True,
        text=True
    )

    passed = (result.returncode == 0)
    output = (result.stdout + result.stderr).strip()
    return {"passed": passed, "output": output}

if __name__ == "__main__":
    check = verify_app()
    print("Verifier status:", "PASSED" if check["passed"] else "FAILED")
    print(check["output"])