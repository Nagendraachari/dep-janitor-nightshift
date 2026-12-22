# Night Shift Dependency Janitor — Morning Report
**Generated:** 2026-12-22 22:34:30
**Team:** Kirathaka

## Upgraded & Verified (2)
- **requests**: `2.25.1` -> `2.32.3` (Updated version in requirements.txt)
- **pydantic**: `1.10.2` -> `2.9.0` (Updated version + migrated breaking API comment in app.py)

## Rolled Back for Safety (1)
- **flask**: `2.0.1` -> `3.0.3`
  - Reason: `Simulated Test Failure: Flask 3.0.3 broke legacy session handler in test_app.py`
