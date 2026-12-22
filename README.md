# Night Shift Dependency Janitor

**Team:** Kirathaka (Solo Build by Nagendra Achari)  
**Hackathon:** WeMakeDevs Night Shift

An automated 3-agent overnight pipeline that scans dependencies against live PyPI, applies upgrades, runs tests, rolls back breaking changes automatically, and generates a clean morning report.

## Architecture
1. **Scout Agent (`agents/scout.py`)**: Scans `demo-app/requirements.txt`, queries the live PyPI JSON API (with offline fallback), and classifies upgrade risk (`low` / `medium` / `high`).
2. **Migrator Agent (`agents/migrator.py`)**: Updates dependency versions and simulates breaking-change code migrations (designed for **Tirion** integration).
3. **Verifier Agent (`agents/verifier.py`)**: Runs `pytest` after each single package upgrade; keeps verified upgrades and rolls back failures.
4. **Orchestrator (`run_pipeline.py`)**: Coordinates the overnight loop (designed for **Omega** agent orchestration) and outputs `reports/morning_report.md`.

## Quick Start
```bash
pip install pytest
python run_pipeline.py