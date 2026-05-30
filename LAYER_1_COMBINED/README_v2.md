# LAYER_1_COMBINED — Bluee Layer 1 Knowledge Base

This folder is the merged Layer 1 knowledge base. It combines:

- The original `LAYER_1/` agent-workflow research (~400 .md files across A/B/C/D/E sections)
- The v2 §4.2-conformant rewrites (currently only E5.1–E5.10)

v2 files take precedence wherever they exist. Original v1 files for those concepts are preserved alongside the v2 file in a `_v1_archive/` subfolder so nothing is lost.

## Layout

```
LAYER_1_COMBINED/
├── README_v2.md                          # this file
├── _verify_e5_pilot.sh                   # audit script (run from project root)
├── layer 1 .json                         # training-pair JSON (preserved as-is from v1)
├── layer 1 A.json                        # training-pair JSON for Section A
├── A_LIQUIDITY_CONCEPTS/                 # v1 agent-workflow files, 91 .md
├── B_MARKET_STRUCTURE/                   # v1 agent-workflow files, 50 .md
├── C_FAILURE_PATTERN_MINING/             # v1 agent-workflow files, 26 .md
├── D_TIME_AND_SESSION_BEHAVIOR/          # v1 agent-workflow files, 34 .md
└── E_REGIME_DETECTION/
    ├── E1_TREND_VS_RANGE/                # v1, 42 .md
    ├── E2_VOLATILITY_STATE/              # v1, 47 .md
    ├── E3_NEWS_CONDITIONS/               # v1, 3 .md
    ├── E3_NEWS_VS_NO_NEWS/               # v1, 24 .md (duplicate-named folder; see audit follow-ups)
    ├── E4_REGIME_TRANSITIONS/            # v1, 40 .md
    └── E5_STRATEGY_INVALIDATION/         # v2 canonical + v1 archived
        ├── _PILOT_INDEX.md
        ├── _v1_archive/                  # GATEKEEPER_PROTOCOL.md + INVALIDATION_CONDITIONS.md
        ├── E5.1_Regime_Mismatch/
        │   ├── E5.1_Regime_Mismatch.md   # v2 canonical
        │   └── _v1_archive/              # original 4 v1 files
        └── ... (E5.2 through E5.10 same pattern)
```

## Status by section

| Section | v1 files | v2 canonical files | Audit status |
| --- | --- | --- | --- |
| A — Liquidity | 91 | 0 | v1 only — audit pending |
| B — Market Structure | 50 | 0 | v1 only — audit pending |
| C — Failure Mining | 26 | 0 | v1 only — audit pending |
| D — Session Behavior | 34 | 0 | v1 only — audit pending |
| E1 — Trend vs Range | 42 | 0 | v1 only — audit pending |
| E2 — Volatility State | 47 | 0 | v1 only — audit pending |
| E3 — News | 27 | 0 | v1 only — note: duplicate folder names |
| E4 — Regime Transitions | 40 | 0 | v1 only — audit pending |
| E5 — Strategy Invalidation | 42 (archived) | **10 (passing audit)** | **v2 pilot complete** |

## What v2 means

For files inside `E5_STRATEGY_INVALIDATION/E5.*/`, the `.md` file at the top of each subfolder is the canonical version. It conforms to:

1. **§4.2 structure.** Every file contains: Definition → Mechanics → Necessary conditions → Optional conditions → False positives / look-alikes → Failure modes → Invalidations → Regime / session / volatility scope → Notes.
2. **§7 controlled vocabulary only.** No inline invention of regime / session / volatility / event / outcome / concept_type terms.
3. **E5-specific extension.** Four additional subsections under `## Mechanics`: Detection logic, Measurable thresholds, False-positive carve-outs, Re-enable criteria.
4. **Pressure-tested** per §4.1 Stage 4.

Anything downstream of Layer 1 (RAG ingestion, JSON canonicalization, evaluation) should read from the top-level v2 file and ignore `_v1_archive/`. The v1 files remain available for reference and diffing — they will not be deleted automatically.

## Audit script

`bash LAYER_1_COMBINED/_verify_e5_pilot.sh` (run from project root) checks all v2 E5 files for §4.2 structure, E5-specific subsections, and presence of numeric thresholds. Current result: **10/10 pass**.

## Outstanding issues

- Two empty shell directories (`LAYER_1/`, `LAYER_1_v2/`) remain at the project root because automatic deletion required interactive permission. They contain nothing meaningful. Delete them manually if desired.
- The `E3_NEWS_CONDITIONS/` and `E3_NEWS_VS_NO_NEWS/` folders both exist and represent the same concept. This naming drift was flagged in the v2.0 master document and should be resolved in the Section E audit pass.
- The v2 pilot pattern applied to E5 should be the template for the A/B/C/D/E1–E4 audit pass.
