# STRUCTURED FAILURE KNOWLEDGE: C4 — LATE ENTRIES AFTER CONFIRMATION

## 1. Failure Categories & Enums

| Category | Description | Primary Tags |
| :--- | :--- | :--- |
| **CONFIRMATION_OVERRUN** | Failures where the "confirmation" signal consumes the entire tradable range. | `CANDLE_CLOSE_EXHAUSTION`, `HTF_COLLISION`, `CLIMAX_SIGNAL` |
| **RISK_INVERSION** | Failures where waiting for certainty inverts the Risk:Reward math. | `STOP_LOSS_CHOKING`, `RR_INVERSION`, `ARBITRARY_STOP` |
| **LAG_LATENCY** | Failures caused by reacting to lagging indicators or slow validations. | `INDICATOR_LAG`, `TREND_MATURITY_TRAP`, `NEWS_MEAN_REVERSION` |
| **TIMING_DECAY** | Failures where "safe" entries occur in dead timeframes or exhausted momentum. | `SESSION_DECAY`, `RETEST_STALENESS`, `MULTI_ALIGNMENT_DELAY` |

---

## 2. Reusable Failure Tags

- `CANDLE_CLOSE_EXHAUSTION`: Waiting for a strong candle close leads to entry at local exhaustion.
- `HTF_COLLISION`: The confirmation candle closes directly into a higher timeframe barrier.
- `STOP_LOSS_CHOKING`: Forcing a tight/arbitrary stop because the technical stop is too wide.
- `CLIMAX_SIGNAL`: Using a massive range expansion (climax) as an entry trigger.
- `RR_INVERSION`: Entry point provides mathematically negative expectancy due to distance from invalidation.
- `TREND_MATURITY_TRAP`: Confirmations arriving at the end of a trend cycle (Push 3/4).
- `NEWS_MEAN_REVERSION`: Entry on news confirmation coincides with spread expansion and immediate reversal.
- `SESSION_DECAY`: Valid patterns triggering late in the session when volume has evaporated.

---

## 3. Structured Observations

| ID | Condition | Context / Constraint | Outcome | Tags |
| :--- | :--- | :--- | :--- | :--- |
| **C4.001** | "Strong close" confirmation into HTF resistance | Structural Barrier Interaction | Confirmation candle acts as exhaustion; immediate reversal post-entry. | `HTF_COLLISION`, `CANDLE_CLOSE_EXHAUSTION` |
| **C4.002** | Entry on massive range expansion (climax) candle | Liquidity consumption event | Entry at absolute peak; vacuum collapse as no buyers remain. | `CLIMAX_SIGNAL`, `VOLUME_EXHAUSTION` |
| **C4.003** | Use of lagging indicators (MA/MACD) for confirmation | Trend Phase 3/4 (Maturity) | Signal fires post-impulse; trade enters during correction/distribution phase. | `INDICATOR_LAG`, `TREND_MATURITY_TRAP` |
| **C4.004** | Late entry requiring arbitrary (choked) stop placement | Technical stop is monetarily unviable | Arbitrary stop hit on standard noise before potential continuation. | `STOP_LOSS_CHOKING`, `ARBITRARY_STOP` |
| **C4.005** | News direction confirmation after initial spike | High volatility / Wide spreads | Execution at worst price/spread; immediate mean reversion drawdown. | `NEWS_MEAN_REVERSION`, `SLIPPAGE_TRAP` |
| **C4.006** | Valid retest confirmation in Late NY/Asia session | Time-decayed volatility environment | Volume dries up; price drifts sideways or bleeds back into range. | `SESSION_DECAY`, `RETEST_STALENESS` |
| **C4.007** | Waiting for "Maximum Confirmation" (Break+Close+Retest) | Statistical Risk/Reward Peak | Entry at point of lowest potential R:R; susceptible to deep pullback. | `RR_INVERSION`, `CONFIRMATION_OVERRUN` |
| **C4.008** | Waiting for 3-bar reversal pattern confirmation | Distance from invalidation low/high | Entry point creates inverted R:R profile; stop loss exposed to noise. | `RR_INVERSION`, `TIMING_DELAY` |
| **C4.009** | Waiting for multi-timeframe alignment after signal | Rapid momentum phase (Impulse) | "Easy" move missed; entry occurs in chop/noise of continuation. | `MULTI_ALIGNMENT_DELAY`, `FOMO_ENTRY` |
| **C4.010** | Calculating precise lot size during price movement | Fast-moving execution window | Slippage forces entry at mathematically non-viable level. | `EXECUTION_FRICTION`, `SLIPPAGE_TRAP` |
| **C4.011** | Waiting for new structural low for "safe" stop | High momentum extension | Target reached or move exhausted before "safe" entry criteria met. | `TIMING_DECAY`, `MISSED_OPPORTUNITY` |
| **C4.012** | Waiting for indicator crossover "official" close | 60-80% of move completion | Entry fills near take-profit zone; zero follow-through potential. | `INDICATOR_LAG`, `LATE_CYCLE_ENTRY` |

---

## 4. JSON-Ready Schema (Mapping)

```json
{
  "failure_mining": {
    "topic": "C4_Late_Entries_After_Confirmation",
    "version": "1.0",
    "schema": {
      "fields": ["id", "condition", "context", "outcome", "tags"],
      "enums": {
        "categories": ["CONFIRMATION_OVERRUN", "RISK_INVERSION", "LAG_LATENCY", "TIMING_DECAY"]
      }
    },
    "observations": [
      {
        "id": "C4.001",
        "category": "CONFIRMATION_OVERRUN",
        "condition": "Strong close confirmation into HTF resistance",
        "context": "Structural Barrier Interaction",
        "outcome": "Confirmation acts as exhaustion; immediate reversal",
        "tags": ["HTF_COLLISION", "CANDLE_CLOSE_EXHAUSTION"]
      }
      // ... (repeat for all indexed IDs)
    ]
  }
}
```
