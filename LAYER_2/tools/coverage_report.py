#!/usr/bin/env python3
"""
coverage_report.py — Summarize emitted concept records.

For every record under LAYER_2/datasets/concept_records/, group by Layer-1
section and report:
  - record count
  - confidence_score distribution (mean, min, max, count >= 0.6)
  - outcome distribution
  - event distribution
  - top under-populated fields

Output: prints to stdout + writes LAYER_2/reports/coverage_v1.md.

Usage from project root:
    python3 LAYER_2/tools/coverage_report.py
"""

from __future__ import annotations

import json
import statistics
from collections import Counter, defaultdict
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
RECORDS_ROOT = PROJECT_ROOT / "LAYER_2" / "datasets" / "concept_records"
REPORT_PATH = PROJECT_ROOT / "LAYER_2" / "reports" / "coverage_v1.md"

ARRAY_FIELDS = [
    "necessary_conditions",
    "optional_conditions",
    "false_positives",
    "failure_modes",
    "invalid_if",
    "visual_tags",
]


def section_of(record_path: Path) -> str:
    """Return the top-level Layer-1 section name from a record path."""
    rel = record_path.relative_to(RECORDS_ROOT)
    parts = rel.parts
    if not parts:
        return "ROOT"
    section = parts[0]
    # Group E_REGIME_DETECTION subfolders so the reader sees E1/E2/E3/E4/E5 separately
    if section == "E_REGIME_DETECTION" and len(parts) >= 2:
        return f"E_REGIME_DETECTION/{parts[1]}"
    return section


def summarize() -> tuple[dict, list[dict]]:
    by_section: dict[str, list[dict]] = defaultdict(list)
    all_records: list[dict] = []

    for json_path in sorted(RECORDS_ROOT.rglob("*.json")):
        record = json.loads(json_path.read_text(encoding="utf-8"))
        record["_path"] = str(json_path.relative_to(PROJECT_ROOT))
        by_section[section_of(json_path)].append(record)
        all_records.append(record)

    summary = {}
    for sec, records in sorted(by_section.items()):
        scores = [r["confidence_score"] for r in records]
        high_conf = [r for r in records if r["confidence_score"] >= 0.6]
        events = Counter(r["event"] for r in records)
        outcomes = Counter(r["outcome"] for r in records)
        empty_field_counts = {
            f: sum(1 for r in records if not r[f]) for f in ARRAY_FIELDS
        }
        summary[sec] = {
            "count": len(records),
            "mean_conf": round(statistics.mean(scores), 3) if scores else 0.0,
            "min_conf": min(scores) if scores else 0.0,
            "max_conf": max(scores) if scores else 0.0,
            "high_conf_count": len(high_conf),
            "high_conf_pct": round(100 * len(high_conf) / len(records), 1) if records else 0.0,
            "events": events.most_common(3),
            "outcomes": dict(outcomes),
            "empty_fields": empty_field_counts,
        }
    return summary, all_records


def render(summary: dict, all_records: list[dict]) -> str:
    total = len(all_records)
    high_total = sum(1 for r in all_records if r["confidence_score"] >= 0.6)
    mean_all = round(statistics.mean(r["confidence_score"] for r in all_records), 3)

    lines = []
    lines.append("# LAYER 2 — Coverage Report v1\n")
    lines.append(f"**Records produced:** {total}")
    lines.append(f"**High-confidence records (>= 0.6):** {high_total} ({round(100 * high_total / total, 1)}%)")
    lines.append(f"**Mean confidence across all records:** {mean_all}\n")

    lines.append("## Per-section summary\n")
    lines.append("Sorted by record count.\n")
    lines.append("| Section | Records | Mean conf | High-conf (>=0.6) | % high | Dominant event | Dominant outcome |")
    lines.append("| --- | ---: | ---: | ---: | ---: | --- | --- |")
    for sec, s in sorted(summary.items(), key=lambda kv: -kv[1]["count"]):
        top_event = s["events"][0][0] if s["events"] else "?"
        top_outcome = max(s["outcomes"].items(), key=lambda kv: kv[1])[0] if s["outcomes"] else "?"
        lines.append(
            f"| {sec} | {s['count']} | {s['mean_conf']} | {s['high_conf_count']} | {s['high_conf_pct']}% | `{top_event}` | `{top_outcome}` |"
        )

    lines.append("\n## Under-populated fields by section\n")
    lines.append("Number of records in each section where the field is empty. Lower is better.\n")
    lines.append("| Section | nec | opt | fp | fail | inv | visual |")
    lines.append("| --- | ---: | ---: | ---: | ---: | ---: | ---: |")
    for sec, s in sorted(summary.items()):
        ef = s["empty_fields"]
        lines.append(
            f"| {sec} | {ef['necessary_conditions']} | {ef['optional_conditions']} | {ef['false_positives']} | {ef['failure_modes']} | {ef['invalid_if']} | {ef['visual_tags']} |"
        )

    lines.append("\n## Top 10 highest-confidence records\n")
    top = sorted(all_records, key=lambda r: -r["confidence_score"])[:10]
    for r in top:
        lines.append(f"- **{r['concept_name']}** — conf {r['confidence_score']} — `{r['_path']}`")

    lines.append("\n## Bottom 10 lowest-confidence records\n")
    bot = sorted(all_records, key=lambda r: r["confidence_score"])[:10]
    for r in bot:
        lines.append(f"- **{r['concept_name']}** — conf {r['confidence_score']} — `{r['_path']}`")

    lines.append("\n## Audit-priority recommendation\n")
    # Recommend sections by lowest mean confidence among those with >= 10 records
    candidates = [(sec, s) for sec, s in summary.items() if s["count"] >= 10]
    ranked = sorted(candidates, key=lambda kv: kv[1]["mean_conf"])
    lines.append("Sections with >=10 records, ranked by lowest mean confidence (best v2-rewrite candidates first):\n")
    lines.append("| Rank | Section | Records | Mean conf | % high-conf |")
    lines.append("| ---: | --- | ---: | ---: | ---: |")
    for i, (sec, s) in enumerate(ranked, 1):
        lines.append(f"| {i} | {sec} | {s['count']} | {s['mean_conf']} | {s['high_conf_pct']}% |")

    lines.append("\n## Interpretation\n")
    lines.append(
        "- The `confidence_score` is a structural-completeness proxy: high score means the source markdown "
        "had explicit §4.2-style sections the converter could extract directly. It does NOT measure "
        "research quality — a low score means the source needs a v2 rewrite, not that the content is wrong.\n"
        "- Sections with low mean confidence and high record counts are the highest-leverage audit targets. "
        "The E5 v2 pilot should be replicated against the top-ranked sections above.\n"
        "- Records with `outcome: failure` and confidence >= 0.6 are the highest-value Layer-2 training data."
    )

    return "\n".join(lines) + "\n"


def main() -> int:
    if not RECORDS_ROOT.exists():
        print(f"FATAL: {RECORDS_ROOT} not found")
        return 2
    summary, all_records = summarize()
    report = render(summary, all_records)
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(report, encoding="utf-8")
    print(report)
    print(f"--- written to {REPORT_PATH.relative_to(PROJECT_ROOT)} ---")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
