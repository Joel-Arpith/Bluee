# LAYER 2 — Image → JSON Canonicalization

This folder is the machine-readable representation of Layer 1. It converts the
human-readable markdown research files in `LAYER_1_COMBINED/` into structured
JSON records conforming to the canonical schema v1.0.

## Layout

```
LAYER_2/
├── README_v2.md                        # this file
├── schemas/
│   └── v1.0/
│       ├── concept_record.schema.json  # canonical JSON Schema (Draft-07)
│       └── EXAMPLE_RECORD.json         # reference record (E5.3)
├── datasets/
│   └── concept_records/                # one JSON record per Layer-1 .md file
│       ├── A_LIQUIDITY_CONCEPTS/
│       ├── B_MARKET_STRUCTURE/
│       ├── C_FAILURE_PATTERN_MINING/
│       ├── D_TIME_AND_SESSION_BEHAVIOR/
│       └── E_REGIME_DETECTION/
├── tools/
│   ├── md_to_jsonl.py                  # markdown → JSON converter
│   ├── validate_records.py             # validates every record vs. schema
│   └── coverage_report.py              # produces per-section confidence stats
└── reports/
    └── coverage_v1.md                  # latest coverage analysis
```

Existing legacy files in `LAYER_2/` (`layer_2_reasoning.json`,
`permission_matrix.yaml`, `regime_states.json`, `_axis_evaluator_DRAFT.md`,
`failure_overrides.log`, `LAYER_2_PHASES.png`) predate this work and are
unaffected. They will be either integrated or archived in a future pass.

## Schema v1.0

Matches the v2.0 master document §6 exactly, with §7 controlled vocabulary
enforced as JSON Schema enums. Required fields:

- `concept_name`, `concept_type`, `regime`, `volatility`, `session`, `event`,
  `outcome`
- `necessary_conditions`, `optional_conditions`, `false_positives`,
  `failure_modes`, `invalid_if`, `visual_tags`
- `confidence_score`, `source_research_file`, `schema_version`

Optional: `source_image` (null until the visual-labeling pass).

The schema is strict — `additionalProperties: false` — so any field drift will
fail validation immediately.

## Confidence score (important to understand)

`confidence_score` is a **structural-completeness proxy**, not a research-quality
score. It measures how much of the schema the converter was able to populate
from explicit, structured sections in the source markdown. A score of 0.1 means
the source had no explicit §4.2 sections to extract — the content may be
excellent, but it isn't machine-readable yet. A score of >= 0.6 means the
source had real structured sections and the record can be trusted as
training-grade.

## How to run

From project root:

```bash
# Convert all Layer 1 markdown → JSON records (idempotent, overwrites)
python3 LAYER_2/tools/md_to_jsonl.py

# Validate every record against schema v1.0
python3 LAYER_2/tools/validate_records.py

# Regenerate coverage report
python3 LAYER_2/tools/coverage_report.py
```

Requires `jsonschema` (`pip install --break-system-packages jsonschema`).

## Current status (auto-generated below; refresh by re-running coverage_report.py)

- **Records produced:** 436
- **Schema validation:** 436 / 436 pass (100%)
- **High-confidence records (>= 0.6):** 107 (24.5%)
- **Mean confidence:** ~0.332 (blended)

The 107 high-confidence records: 10 E5 + 7 E3 + 10 E2 + 10 E4 + 28 A + 10 E1 + 18 B + 9 D + 5 C v2 files.
C section: 5 v2 files (C1.1–C5.1), mean 0.65, 5/5 (100%) high-confidence. All fields fully populated.
All major sections now have at least one v2 canonical file. Stale v1 JSON records pruned from C section.

## Audit priority (from coverage report)

Sections ranked by lowest mean confidence (= best v2-rewrite candidates):

1. E2 — Volatility State (57 records, mean 0.275) ← v2 complete (E2.1–E2.10); blended with v1 legacy
2. E4 — Regime Transitions (50 records, mean 0.299) ← v2 complete (E4.1–E4.10); blended with v1 legacy
3. E1 — Trend vs Range (52 records, mean 0.302) ← v2 complete (E1.1–E1.10); blended with v1 legacy
4. E3 — News vs No News (31 records, mean 0.303) ← v2 complete (E3.0–E3.6); blended with v1 legacy
5. D — Time and Session Behavior (42 records, mean 0.310) ← v2 complete (D1.1–D6.4, 9 files)
6. A — Liquidity Concepts (119 records, mean 0.326) ← v2 complete (A1.1–A6.5, 28 files)
7. B — Market Structure (67 records, mean 0.378) ← v2 complete (B1.1–B5.4, 19 files)
8. **C — Failure Pattern Mining (5 records, mean 0.650) ← v2 complete (C1.1–C5.1, all canonical)**
9. E5 — Strategy Invalidation (10 records, mean 0.845) ← v2 pilot, already canonical

## Schema version policy

- Schema changes are versioned (`v1.0`, `v1.1`, `v2.0`, …) and live in
  `LAYER_2/schemas/<version>/`.
- Records carry `schema_version` as a required field so downstream code can
  filter by version.
- Backwards-incompatible changes increment the major version and create a new
  records subtree (`LAYER_2/datasets/concept_records_v2/`); the old tree is
  retained until migration completes.

## What this unblocks

- **Layer 3 (RAG):** records are now retrievable units. Embedding + vector DB
  setup can begin against this dataset.
- **§14 step 2 (audit pass):** the coverage report is the audit prioritization
  signal. B — Market Structure (49 records, mean 0.165) is the next v2 rewrite target.
- **Layer 4 (QLoRA):** the `outcome: failure` records with `confidence_score >= 0.6`
  are the first training shard. Section A v2 files (A5.1–A5.5, `invalidation` type)
  are candidate failure records — the A5 disables are the closest to `outcome: failure`
  semantics in the A section. E1/B/D/C rewrites will produce the first confirmed
  `outcome: failure` training records once those sections are canonicalized.
