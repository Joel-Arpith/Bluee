# STRUCTURED FAILURE KNOWLEDGE: C5 — TEXTBOOK SETUP FAILURES

## 1. Failure Categories & Enums

| Category | Description | Primary Tags |
| :--- | :--- | :--- |
| **OBSERVABILITY_TRAP** | Failures where the pattern's perfection and visibility make it a liquidity target. | `CONSENSUS_PATTERN`, `LIQUIDITY_MAGNET`, `HIGH_VISIBILITY_TRAP` |
| **CONTEXTUAL_OVERRIDE** | Failures where external factors (News, Time, Correlation) invalidate the pattern. | `NEWS_ALGO_OVERRIDE`, `CORRELATION_DRAG`, `DEAD_ZONE_VOLATILITY`, `REGIME_MISMATCH` |
| **STRUCTURAL_ABSORPTION** | Failures where LTF "perfect" patterns are absorbed by hidden HTF order flow. | `HTF_WALL_COLLISION`, `TIMEFRAME_DISCONNECT`, `UNMITIGATED_ZONE_ENTRY` |
| **MECHANICAL_BLINDNESS** | Failures caused by rigid rule adherence ignoring dynamic price action. | `ENGULFING_RETEST`, `INDICATOR_CONFLUENCE_LAG`, `RULE_BASED_FRAGILITY` |
| **EXECUTION_DECAY** | Failures driven by psychological fatigue or desensitization to quality. | `PATTERN_DESENSITIZATION`, `INVALIDATION_BLINDNESS`, `HESITATION_LOOP` |

---

## 2. Reusable Failure Tags

- `CONSENSUS_PATTERN`: A pattern so obvious (e.g., perfect H&S) that it serves only to aggregate liquidity.
- `NEWS_ALGO_OVERRIDE`: Algorithmic volatility during news that ignores all technical boundaries.
- `CORRELATION_DRAG`: A setup failing because a correlated boss asset (e.g., DXY) hit resistance.
- `HTF_WALL_COLLISION`: Entering a breakout that runs immediately into a higher timeframe supply/demand.
- `ENGULFING_RETEST`: A retest that engulfs the breakout candle, signaling a trap instead of support.
- `INDICATOR_CONFLUENCE_LAG`: Waiting for perfect indicator alignment leads to entry at maximum exhaustion.
- `DEAD_ZONE_VOLATILITY`: Valid patterns triggering in low-liquidity windows (Holidays, late session).
- `PATTERN_DESENSITIZATION`: Trading the "shape" of a pattern while ignoring its lack of momentum/context.

---

## 3. Structured Observations

| ID | Condition | Context / Constraint | Outcome | Tags |
| :--- | :--- | :--- | :--- | :--- |
| **C5.001** | Widely recognized "perfect" pattern (Level H&S) | High Retail Visibility | Pattern acts as liquidity magnet; institutional reversal fuels against consensus. | `CONSENSUS_PATTERN`, `OBSERVABILITY_TRAP` |
| **C5.002** | Textbook technical trigger minutes before major News | Algo-driven Event Volatility | Mechanics overridden; slippage/wicks stop out trade regardless of direction. | `NEWS_ALGO_OVERRIDE`, `CONTEXTUAL_OVERRIDE` |
| **C5.003** | Valid setup on asset while correlated asset hits resistance | Inter-market Correlation | Asset is dragged by correlated "boss" asset; independent signal fails. | `CORRELATION_DRAG`, `CONTEXTUAL_OVERRIDE` |
| **C5.004** | Valid setup triggering during Bank Holiday / Dead Zone | Low Liquidity / Thin Books | Erratic volatility hunts stops; price lacks institutional sponsorship. | `DEAD_ZONE_VOLATILITY`, `CONTEXTUAL_OVERRIDE` |
| **C5.005** | Perfect LTF setup forming into Weekly/Daily opposition | Timeframe Hierarchy Conflict | LTF momentum absorbed by HTF passive orders; slow bleed-out. | `HTF_WALL_COLLISION`, `STRUCTURAL_ABSORPTION` |
| **C5.006** | 5+ Indicator Confluence (Perfect Alignment) | Mean-Reverting / Chop Regime | Entry at mathematical exhaustion point; "trap" entry due to lag. | `INDICATOR_CONFLUENCE_LAG`, `MECHANICAL_BLINDNESS` |
| **C5.007** | Retest candle fully engulfs the breakout candle | Breakout Failure Dynamics | "Retest" is a failed break; price accelerates back into range. | `ENGULFING_RETEST`, `MECHANICAL_BLINDNESS` |
| **C5.008** | High-Frequency Pattern Matching (Shape focus) | Alertness Fatigue / Desensitization | Entry into "textbook shapes" lacking momentum; immediate reversal. | `PATTERN_DESENSITIZATION`, `EXECUTION_DECAY` |
| **C5.009** | Strict execution of rules in invalid environment | Context Detachment | Valid logic stopped out by spread/noise in invalid time/regime. | `RULE_BASED_FRAGILITY`, `MECHANICAL_BLINDNESS` |
| **C5.010** | "Bired" (Bored+Tired) State Entry | Threshold Lowering | Subconscious criteria reduction; "Textbook" entry is actually C-grade. | `PATTERN_DESENSITIZATION`, `EXECUTION_DECAY` |
| **C5.011** | Over-checking rules to avoid pain (Hesitation) | Loss Aversion Loop | Textbook entry missed; late entry "chasing" the move. | `HESITATION_LOOP`, `EXECUTION_DECAY` |
| **C5.012** | Robotic/Disconnected Execution State | False Emotional Neutrality | Reaction latency leads to poor fills and skewed R:R. | `REACTION_LATENCY`, `EXECUTION_DECAY` |

---

## 4. JSON-Ready Schema (Mapping)

```json
{
  "failure_mining": {
    "topic": "C5_Textbook_Setup_Failures",
    "version": "1.0",
    "schema": {
      "fields": ["id", "condition", "context", "outcome", "tags"],
      "enums": {
        "categories": ["OBSERVABILITY_TRAP", "CONTEXTUAL_OVERRIDE", "STRUCTURAL_ABSORPTION", "MECHANICAL_BLINDNESS", "EXECUTION_DECAY"]
      }
    },
    "observations": [
      {
        "id": "C5.001",
        "category": "OBSERVABILITY_TRAP",
        "condition": "Widely recognized perfect pattern (Level H&S)",
        "context": "High Retail Visibility",
        "outcome": "Pattern acts as liquidity magnet; reversal against consensus",
        "tags": ["CONSENSUS_PATTERN", "OBSERVABILITY_TRAP"]
      }
      // ... (repeat for all indexed IDs)
    ]
  }
}
```
