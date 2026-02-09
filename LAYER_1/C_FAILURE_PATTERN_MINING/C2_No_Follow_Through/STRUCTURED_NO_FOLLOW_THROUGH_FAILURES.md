# STRUCTURED FAILURE KNOWLEDGE: C2 — NO FOLLOW-THROUGH

## 1. Failure Categories & Enums

| Category | Description | Primary Tags |
| :--- | :--- | :--- |
| **VOLATILITY_COLLAPSE** | Failures where price energy evaporates instantly upon entry. | `VOID_FILL_STALL`, `ADR_EXHAUSTION`, `SESSION_END_DRAIN`, `PRE_NEWS_PIN` |
| **PASSIVE_ABSORPTION** | Failures where institutional limit orders absorb all market momentum. | `ROUND_NUMBER_ABSORPTION`, `HTF_LEVEL_COLLISION`, `ENTRY_LIQUIDITY_TRAP` |
| **EXHAUSTION_ENTRY** | Failures caused by entering at the "point of maximum certainty." | `CONFIRMATION_LAG`, `SECOND_RETEST_STALL`, `MOMENTUM_PEAK_ENTRY` |
| **STAGNATION_ENVIRONMENT** | Failures driven by low-participation or non-trending regimes. | `DEAD_ZONE`, `RANGE_MIDPOINT_STALL`, `LOW_VOLUME_TRIGGER` |

---

## 2. Reusable Failure Tags

- `VOID_FILL_STALL`: Price stops moving once a liquidity gap or wick is filled.
- `ROUND_NUMBER_ABSORPTION`: Price hits institutional passive orders at psychological levels (.000, .500).
- `HTF_LEVEL_COLLISION`: LTF entry occurs immediately before an HTF barrier, causing an instant halt.
- `SESSION_END_DRAIN`: Entry triggered during the final 60 minutes of a session (London/NY Close).
- `PRE_NEWS_PIN`: Price remains static at entry while the market waits for high-impact data.
- `ENTRY_LIQUIDITY_TRAP`: The "textbook" signal provides exit liquidity for early entrants to close positions.
- `CONFIRMATION_LAG`: Entering after multi-alignment of indicators, coinciding with move completion.
- `DEAD_ZONE`: Low-volatility areas where price has no directional drive or mechanical reason to move.

---

## 3. Structured Observations

| ID | Condition | Context / Constraint | Outcome | Tags |
| :--- | :--- | :--- | :--- | :--- |
| **C2.001** | Valid trigger following breakout on declining volume | Low ADR / Volatility contraction | Price moves marginally beyond entry then enters multi-hour decay. | `LOW_VOLUME_TRIGGER`, `ADR_EXHAUSTION` |
| **C2.002** | Trigger immediately after liquidity void/wick fill | Imbalance neutralization | Volatility collapses instantly; trade enters a directional "dead zone." | `VOID_FILL_STALL`, `DEAD_ZONE` |
| **C2.003** | Entry at high-visibility round numbers (.000, .500) | Institutional passive liquidity presence | Price stall followed by slow rotation against the entry direction. | `ROUND_NUMBER_ABSORPTION`, `PASSIVE_ABSORPTION` |
| **C2.004** | LTF entry triggered 5-10 pips from unmitigated HTF level | Proximity to HTF supply/demand barrier | Initial move stalls instantly; sharp reversal wipes out LTF setup. | `HTF_LEVEL_COLLISION`, `HTF_MISALIGNMENT` |
| **C2.005** | Execution within final 60 mins of London/NY session | Session withdrawal period | Volume drops; trade is exposed to spread widening and gap stops. | `SESSION_END_DRAIN`, `VOLATILITY_COLLAPSE` |
| **C2.006** | Technical trigger during pre-news "wait-and-see" periods | Lack of institutional commitment | Price pins to entry for hours; aggressive opposite move on news. | `PRE_NEWS_PIN`, `STAGNATION` |
| **C2.007** | Entry after "extra validation" (second retest) | Point of maximum exhaustion | Immediate stall; early participants use new liquidity to exit. | `ENTRY_LIQUIDITY_TRAP`, `EXHAUSTION_ENTRY` |
| **C2.008** | Waiting for "strong" candle close confirmation | Momentum peak at the time of execution | Price enters immediate consolidation or flag formation after entry. | `MOMENTUM_PEAK_ENTRY`, `CONFIRMATION_LAG` |
| **C2.009** | Delay until second candle closes beyond break | Exhaustion of immediate local order flow | Trade stalls and drifts sideways without directional expansion. | `TRAILING_BREAK_FAIL`, `EXHAUSTION` |
| **C2.010** | Hesitation at range boundary until price reaches middle | HTF Range midpoint execution | Trade enters low-volatility zone with zero directional bias. | `RANGE_MIDPOINT_STALL`, `DEAD_ZONE` |
| **C2.011** | Entry on multi-alignment of lagging indicators | Late-stage trend validation | Zero follow-through; entry occurs at the mathematical move peak. | `CONFIRMATION_LAG`, `MATHEMATICAL_PEAK` |
| **C2.012** | Manual entry after observing high-velocity move | FOMO / Slippage-adjusted execution | Risk-to-reward collapse; immediate stall or reversal due to overshoot. | `FOMO_ENTRY`, `MOMENTUM_OVERSHOOT` |
| **C2.013** | Triggering valid limit order followed by instant return | Neutralization of immediate demand/supply | Price oscillates at entry indefinitely until session/news break. | `NEUTRAL_OSCILLATION`, `STAGNATION` |

---

## 4. JSON-Ready Schema (Mapping)

```json
{
  "failure_mining": {
    "topic": "C2_No_Follow_Through",
    "version": "1.0",
    "schema": {
      "fields": ["id", "condition", "context", "outcome", "tags"],
      "enums": {
        "categories": ["VOLATILITY_COLLAPSE", "PASSIVE_ABSORPTION", "EXHAUSTION_ENTRY", "STAGNATION_ENVIRONMENT"]
      }
    },
    "observations": [
      {
        "id": "C2.002",
        "category": "VOLATILITY_COLLAPSE",
        "condition": "Trigger immediately after liquidity void/wick fill",
        "context": "Imbalance neutralization / Mechanism completion",
        "outcome": "Instant volatility collapse and dead zone entry",
        "tags": ["VOID_FILL_STALL", "DEAD_ZONE"]
      }
      // ... (repeat for all indexed IDs)
    ]
  }
}
```
