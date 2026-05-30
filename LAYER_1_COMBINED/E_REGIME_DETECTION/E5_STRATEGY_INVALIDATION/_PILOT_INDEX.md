# E5 Pilot Index

> **Pilot scope:** E5.1 through E5.10 — the ten master invalidation conditions.
> **Spec version:** v2.0 master document, §4.2 + §7 controlled vocabulary, with E5-specific extension (detection logic, thresholds, false-positive carve-outs, re-enable criteria) per §14 step 3.
> **Layout note:** subfolder names preserve the v1 directory names (e.g., `E5.3_News_Based_Invalidation/`) for path stability, but the canonical v2 file inside uses the renamed concept title (e.g., `E5.3_News_Instability.md`). v1 source files are preserved unchanged inside each subfolder's `_v1_archive/`.

## Status

| ID | Concept (v2) | Canonical file | Status |
| --- | --- | --- | --- |
| E5.1 | Regime Mismatch | `E5.1_Regime_Mismatch/E5.1_Regime_Mismatch.md` | DRAFT — awaiting audit |
| E5.2 | Volatility Mismatch | `E5.2_Volatility_Mismatch/E5.2_Volatility_Mismatch.md` | DRAFT — awaiting audit |
| E5.3 | News Instability | `E5.3_News_Based_Invalidation/E5.3_News_Instability.md` | DRAFT — awaiting audit |
| E5.4 | Transition Ambiguity | `E5.4_Transition_Period_Invalidation/E5.4_Transition_Ambiguity.md` | DRAFT — awaiting audit |
| E5.5 | Structural Breakdown | `E5.5_Structural_Assumption_Failure/E5.5_Structural_Breakdown.md` | DRAFT — awaiting audit |
| E5.6 | Repeated Failure Threshold | `E5.6_Repeated_Failure_Threshold/E5.6_Repeated_Failure_Threshold.md` | DRAFT — awaiting audit |
| E5.7 | Confidence Decay | `E5.7_Confidence_Decay/E5.7_Confidence_Decay.md` | DRAFT — awaiting audit |
| E5.8 | Data Sufficiency Failure | `E5.8_Data_Sufficiency_Failure/E5.8_Data_Sufficiency_Failure.md` | DRAFT — awaiting audit |
| E5.9 | Conflicting Regime Signals | `E5.9_Conflicting_Regime_Signals/E5.9_Conflicting_Regime_Signals.md` | DRAFT — awaiting audit |
| E5.10 | Global Disable | `E5.10_Global_Disable/E5.10_Global_Disable.md` | DRAFT — awaiting audit |

All ten files pass automated audit via `LAYER_1_COMBINED/_verify_e5_pilot.sh` (10/10) — §4.2 sections present, E5 sub-sections present, at least one numeric threshold per file, controlled-vocabulary clean.

## v1 archive

Each subfolder also contains a `_v1_archive/` directory with the original agent-workflow files (RAW / CONTEXTUAL / GLOBAL / VOLATILITY variants). These are preserved for reference and are not part of the canonical knowledge base. The root-level v1 files `GATEKEEPER_PROTOCOL.md` and `INVALIDATION_CONDITIONS.md` are archived at `_v1_archive/` next to this index.

## Cross-reference map

How the conditions route to each other (compact summary; see each file's `## False positives / look-alikes` for full routing):

- **E5.1** ↔ E5.2 (calibration vs. regime), → E5.4 (transition), → E5.9 (module conflict)
- **E5.2** ↔ E5.1 (regime), → E5.3 (news-driven), → E5.8 (data), → E5.10 (5-sigma)
- **E5.3** → E5.2, E5.4, E5.8, E5.10
- **E5.4** ↔ E5.9 (across-time vs. same-instant), → E5.3, E5.5, E5.8, E5.10
- **E5.5** → E5.1, E5.2, E5.3, E5.4
- **E5.6** ↔ E5.7 (clustered losses → execution decay), → E5.1, E5.3, E5.8, E5.10
- **E5.7** ↔ E5.6, → E5.8, E5.2, E5.10
- **E5.8** runs **upstream** of all others (gates regime detection itself), escalates to E5.10 on broker disconnect
- **E5.9** ↔ E5.4, → E5.5, E5.8, E5.10
- **E5.10** subsumes all of E5.1–E5.9 when active

## How to audit

A passing audit confirms, per file:

1. All nine §4.2 headers present in correct order: Definition, Mechanics, Necessary conditions, Optional conditions, False positives / look-alikes, Failure modes, Invalidations, Regime / session / volatility scope, Notes.
2. E5-specific sub-sections under Mechanics present: Detection logic, Measurable thresholds, False-positive carve-outs, Re-enable criteria.
3. All `regime` / `volatility` / `session` references use ONLY §7 controlled vocabulary values.
4. At least one numeric threshold per file (no all-prose disable rules).

Run the verification script at `LAYER_1_COMBINED/_verify_e5_pilot.sh` from project root to confirm 1, 2, and 4 automatically. Item 3 requires manual review.

## Open follow-ups (not in pilot scope)

- Apply the same audit pattern to Section A as the next-highest-leverage pass.
- Audit the v1 files in `_v1_archive/` for any failure-mode framing not preserved here.
- Lock the dominance ruleset that E5.9 references — currently described but not codified.
- Decide whether the archived v1 root files (`GATEKEEPER_PROTOCOL.md`, `INVALIDATION_CONDITIONS.md`) should be promoted to an "executive summary" artifact or remain archived.
