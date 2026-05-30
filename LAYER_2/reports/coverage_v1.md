# LAYER 2 — Coverage Report v1

**Records produced:** 436
**High-confidence records (>= 0.6):** 107 (24.5%)
**Mean confidence across all records:** 0.332

## Per-section summary

Sorted by record count.

| Section | Records | Mean conf | High-conf (>=0.6) | % high | Dominant event | Dominant outcome |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| A_LIQUIDITY_CONCEPTS | 119 | 0.326 | 28 | 23.5% | `liquidity_sweep` | `unresolved` |
| B_MARKET_STRUCTURE | 67 | 0.378 | 18 | 26.9% | `liquidity_sweep` | `failure` |
| E_REGIME_DETECTION/E2_VOLATILITY_STATE | 57 | 0.275 | 10 | 17.5% | `expansion` | `unresolved` |
| E_REGIME_DETECTION/E1_TREND_VS_RANGE | 52 | 0.302 | 10 | 19.2% | `liquidity_sweep` | `unresolved` |
| E_REGIME_DETECTION/E4_REGIME_TRANSITIONS | 50 | 0.299 | 10 | 20.0% | `compression` | `unresolved` |
| D_TIME_AND_SESSION_BEHAVIOR | 42 | 0.31 | 9 | 21.4% | `liquidity_sweep` | `failure` |
| E_REGIME_DETECTION/E3_NEWS_VS_NO_NEWS | 31 | 0.303 | 7 | 22.6% | `compression` | `unresolved` |
| E_REGIME_DETECTION/E5_STRATEGY_INVALIDATION | 10 | 0.845 | 10 | 100.0% | `conflict` | `unresolved` |
| C_FAILURE_PATTERN_MINING | 5 | 0.65 | 5 | 100.0% | `liquidity_sweep` | `failure` |
| E_REGIME_DETECTION/E3_NEWS_CONDITIONS | 3 | 0.15 | 0 | 0.0% | `structural_breakdown` | `unresolved` |

## Under-populated fields by section

Number of records in each section where the field is empty. Lower is better.

| Section | nec | opt | fp | fail | inv | visual |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A_LIQUIDITY_CONCEPTS | 91 | 91 | 91 | 91 | 92 | 119 |
| B_MARKET_STRUCTURE | 49 | 49 | 49 | 49 | 49 | 67 |
| C_FAILURE_PATTERN_MINING | 0 | 0 | 0 | 5 | 0 | 5 |
| D_TIME_AND_SESSION_BEHAVIOR | 33 | 33 | 33 | 33 | 33 | 42 |
| E_REGIME_DETECTION/E1_TREND_VS_RANGE | 42 | 42 | 37 | 42 | 42 | 52 |
| E_REGIME_DETECTION/E2_VOLATILITY_STATE | 47 | 47 | 45 | 47 | 47 | 57 |
| E_REGIME_DETECTION/E3_NEWS_CONDITIONS | 3 | 3 | 2 | 3 | 3 | 3 |
| E_REGIME_DETECTION/E3_NEWS_VS_NO_NEWS | 24 | 24 | 24 | 24 | 24 | 31 |
| E_REGIME_DETECTION/E4_REGIME_TRANSITIONS | 40 | 40 | 39 | 40 | 40 | 50 |
| E_REGIME_DETECTION/E5_STRATEGY_INVALIDATION | 0 | 0 | 0 | 0 | 1 | 10 |

## Top 10 highest-confidence records

- **Low Volatility Sweep Failure** — conf 1.0 — `LAYER_2/datasets/concept_records/A_LIQUIDITY_CONCEPTS/A5_Failed_Liquidity/A5.1_Low_Volatility_Sweep_Failure/A5.1_Low_Volatility_Sweep_Failure.json`
- **News-Induced Liquidity Failure** — conf 1.0 — `LAYER_2/datasets/concept_records/A_LIQUIDITY_CONCEPTS/A5_Failed_Liquidity/A5.3_News_Induced_Liquidity_Failure/A5.3_News_Induced_Liquidity_Failure.json`
- **Sweep Without Displacement (Absorption Disable)** — conf 1.0 — `LAYER_2/datasets/concept_records/A_LIQUIDITY_CONCEPTS/A5_Failed_Liquidity/A5.5_Sweep_Without_Displacement/A5.5_Sweep_Without_Displacement.json`
- **Clean BOS Baseline** — conf 1.0 — `LAYER_2/datasets/concept_records/B_MARKET_STRUCTURE/B1_BOS_vs_CHoCH/B1.1_Clean_BOS_Baseline/B1.1_Clean_BOS_Baseline.json`
- **BOS Failures** — conf 1.0 — `LAYER_2/datasets/concept_records/B_MARKET_STRUCTURE/B1_BOS_vs_CHoCH/B1.2_BOS_Failures/B1.2_BOS_Failures.json`
- **CHoCH Success Conditions** — conf 1.0 — `LAYER_2/datasets/concept_records/B_MARKET_STRUCTURE/B1_BOS_vs_CHoCH/B1.3_CHoCH_Success_Conditions/B1.3_CHoCH_Success_Conditions.json`
- **CHoCH Failures** — conf 1.0 — `LAYER_2/datasets/concept_records/B_MARKET_STRUCTURE/B1_BOS_vs_CHoCH/B1.4_CHoCH_Failures/B1.4_CHoCH_Failures.json`
- **External Structure Failure** — conf 1.0 — `LAYER_2/datasets/concept_records/B_MARKET_STRUCTURE/B2_Internal_vs_External_Structure/B2.2_External_Structure_Failure/B2.2_External_Structure_Failure.json`
- **Alignment Failure Conditions** — conf 1.0 — `LAYER_2/datasets/concept_records/B_MARKET_STRUCTURE/B3_HTF_vs_LTF_Traps/B3.2_Alignment_Failure_Conditions/B3.2_Alignment_Failure_Conditions.json`
- **Classic Fake Breaks** — conf 1.0 — `LAYER_2/datasets/concept_records/B_MARKET_STRUCTURE/B4_Failed_Structure_Breaks/B4.1_Classic_Fake_Breaks/B4.1_Classic_Fake_Breaks.json`

## Bottom 10 lowest-confidence records

- **DERIVED LIQUIDITY LOCATIONS** — conf 0.1 — `LAYER_2/datasets/concept_records/A_LIQUIDITY_CONCEPTS/A1_Liquidity_Location/DERIVED_LIQUIDITY_LOCATIONS.json`
- **Equal Highs (EQH) Liquidity Regime Analysis** — conf 0.1 — `LAYER_2/datasets/concept_records/A_LIQUIDITY_CONCEPTS/A1_Liquidity_Location/EQUAL_HIGHS_REGIME.json`
- **Equal Lows (EQL) Liquidity Regime Analysis** — conf 0.1 — `LAYER_2/datasets/concept_records/A_LIQUIDITY_CONCEPTS/A1_Liquidity_Location/EQUAL_LOWS_REGIME.json`
- **LIQUIDITY OBSERVATIONS EQH** — conf 0.1 — `LAYER_2/datasets/concept_records/A_LIQUIDITY_CONCEPTS/A1_Liquidity_Location/LIQUIDITY_OBSERVATIONS_EQH.json`
- **Liquidity Observations: Equal Lows (EQL)** — conf 0.1 — `LAYER_2/datasets/concept_records/A_LIQUIDITY_CONCEPTS/A1_Liquidity_Location/LIQUIDITY_OBSERVATIONS_EQUAL_LOWS.json`
- **STRUCTURAL LIQUIDITY CONTEXTS** — conf 0.1 — `LAYER_2/datasets/concept_records/A_LIQUIDITY_CONCEPTS/A1_Liquidity_Location/STRUCTURAL_LIQUIDITY_CONTEXTS.json`
- **TIME ANCHORED LIQUIDITY** — conf 0.1 — `LAYER_2/datasets/concept_records/A_LIQUIDITY_CONCEPTS/A1_Liquidity_Location/TIME_ANCHORED_LIQUIDITY.json`
- **Body + Wick Liquidity Sweeps (Regime Analysis)** — conf 0.1 — `LAYER_2/datasets/concept_records/A_LIQUIDITY_CONCEPTS/A2_Liquidity_Collection/BODY_WICK_SWEEPS_REGIME.json`
- **Liquidity Observations: Body + Wick Sweeps** — conf 0.1 — `LAYER_2/datasets/concept_records/A_LIQUIDITY_CONCEPTS/A2_Liquidity_Collection/LIQUIDITY_OBSERVATIONS_BODY_WICK.json`
- **Liquidity Observations: Multi-Candle Grind** — conf 0.1 — `LAYER_2/datasets/concept_records/A_LIQUIDITY_CONCEPTS/A2_Liquidity_Collection/LIQUIDITY_OBSERVATIONS_MULTI_CANDLE_GRIND.json`

## Audit-priority recommendation

Sections with >=10 records, ranked by lowest mean confidence (best v2-rewrite candidates first):

| Rank | Section | Records | Mean conf | % high-conf |
| ---: | --- | ---: | ---: | ---: |
| 1 | E_REGIME_DETECTION/E2_VOLATILITY_STATE | 57 | 0.275 | 17.5% |
| 2 | E_REGIME_DETECTION/E4_REGIME_TRANSITIONS | 50 | 0.299 | 20.0% |
| 3 | E_REGIME_DETECTION/E1_TREND_VS_RANGE | 52 | 0.302 | 19.2% |
| 4 | E_REGIME_DETECTION/E3_NEWS_VS_NO_NEWS | 31 | 0.303 | 22.6% |
| 5 | D_TIME_AND_SESSION_BEHAVIOR | 42 | 0.31 | 21.4% |
| 6 | A_LIQUIDITY_CONCEPTS | 119 | 0.326 | 23.5% |
| 7 | B_MARKET_STRUCTURE | 67 | 0.378 | 26.9% |
| 8 | E_REGIME_DETECTION/E5_STRATEGY_INVALIDATION | 10 | 0.845 | 100.0% |

## Interpretation

- The `confidence_score` is a structural-completeness proxy: high score means the source markdown had explicit §4.2-style sections the converter could extract directly. It does NOT measure research quality — a low score means the source needs a v2 rewrite, not that the content is wrong.
- Sections with low mean confidence and high record counts are the highest-leverage audit targets. The E5 v2 pilot should be replicated against the top-ranked sections above.
- Records with `outcome: failure` and confidence >= 0.6 are the highest-value Layer-2 training data.
