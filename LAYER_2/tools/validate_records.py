#!/usr/bin/env python3
"""
validate_records.py — Validate every emitted concept record against schema v1.0.

Walks LAYER_2/datasets/concept_records/, validates each .json against the
schema, prints pass/fail counts and details for the first N failures.

Usage from project root:
    python3 LAYER_2/tools/validate_records.py

Requires: jsonschema (install with: pip install --break-system-packages jsonschema)
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

try:
    from jsonschema import Draft7Validator
except ImportError:
    print("jsonschema not installed. Run:")
    print("  pip install --break-system-packages jsonschema")
    sys.exit(2)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SCHEMA_PATH = PROJECT_ROOT / "LAYER_2" / "schemas" / "v1.0" / "concept_record.schema.json"
RECORDS_ROOT = PROJECT_ROOT / "LAYER_2" / "datasets" / "concept_records"

MAX_FAILURES_SHOWN = 25


def main() -> int:
    if not SCHEMA_PATH.exists():
        print(f"FATAL: schema not found at {SCHEMA_PATH}", file=sys.stderr)
        return 2
    if not RECORDS_ROOT.exists():
        print(f"FATAL: records dir not found at {RECORDS_ROOT}", file=sys.stderr)
        return 2

    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft7Validator(schema)

    passed = 0
    failed = 0
    failures = []

    for json_path in sorted(RECORDS_ROOT.rglob("*.json")):
        try:
            record = json.loads(json_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            failed += 1
            failures.append((json_path, [f"JSON parse error: {exc}"]))
            continue

        errors = sorted(validator.iter_errors(record), key=lambda e: e.path)
        if not errors:
            passed += 1
        else:
            failed += 1
            msgs = [f"{'/'.join(map(str, e.path)) or '<root>'}: {e.message}" for e in errors]
            failures.append((json_path, msgs))

    total = passed + failed
    print(f"=== SCHEMA VALIDATION ===")
    print(f"records audited: {total}")
    print(f"passing:         {passed}")
    print(f"failing:         {failed}")
    print(f"pass rate:       {(passed / total * 100):.1f}%" if total else "n/a")

    if failures:
        print(f"\n--- first {min(MAX_FAILURES_SHOWN, len(failures))} failure(s) ---")
        for p, msgs in failures[:MAX_FAILURES_SHOWN]:
            print(f"\nFAIL  {p.relative_to(PROJECT_ROOT)}")
            for m in msgs[:5]:
                print(f"      {m}")

    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
