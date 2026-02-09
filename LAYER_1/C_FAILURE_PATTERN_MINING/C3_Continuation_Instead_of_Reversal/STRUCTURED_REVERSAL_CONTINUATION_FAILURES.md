# STRUCTURED FAILURE KNOWLEDGE: C3 — CONTINUATION INSTEAD OF REVERSAL

## 1. Failure Categories & Enums

| Category | Description | Primary Tags |
| :--- | :--- | :--- |
| **MOMENTUM_OVERRUN** | Failures where reversal logic is overpowered by dominant trend momentum. | `PARABOLIC_OVERRUN`, `VOLUME_VACUUM`, `CLIMAX_VACUUM` |
| **INDUCTION_TRAP** | Failures where "reversal signals" are engineered to fuel trend continuation. | `INDUCED_CHOCH`, `NECKLINE_TRAP`, `PINBAR_FUEL`, `FAKE_STRUCTURE_BREAK` |
| **STRUCTURAL_MISALIGNMENT** | Failures caused by LTF reversal signals conflicting with HTF objectives. | `HTF_DOMINANCE`, `WEAK_ZONE_REVERSAL`, `UNMITIGATED_MAGNET` |
| **INDICATOR_ILLUSION** | Failures derived from relying on oscillators/divergence in strong trends. | `DIVERGENCE_MIRAGE`, `SMT_ALIGNMENT`, `INDICATOR_RESET` |

---

## 2. Reusable Failure Tags

- `PARABOLIC_OVERRUN`: Strong impulsive trend ignores standard reversal patterns.
- `INDUCED_CHOCH`: Local Change of Character used to induce counter-trend liquidity.
- `HTF_DOMINANCE`: High timeframe flow overrides valid Low Timeframe reversal signals.
- `DIVERGENCE_MIRAGE`: Oscillator divergence signaling a "pause" rather than a "turn."
- `NECKLINE_TRAP`: Break of a reversal pattern (e.g., Double Top) that immediately snaps back.
- `PINBAR_FUEL`: Rejection candles whose betting volume provides fuel for trend continuation.
- `RETEST_AS_BASE`: Expected "retest" of a reversal level turns into a base for trend continuation.
- `COMPLEX_PULLBACK`: "Reversal" pattern was actually just a complex correction in the ongoing trend.

---

## 3. Structured Observations

| ID | Condition | Context / Constraint | Outcome | Tags |
| :--- | :--- | :--- | :--- | :--- |
| **C3.001** | Reversal pattern (Double Top/Head & Shoulders) on declining volume | Divergence present but trend is dominant | Price breaks neckline marginally then snaps back for aggressive continuation. | `NECKLINE_TRAP`, `FAKE_STRUCTURE_BREAK` |
| **C3.002** | Textbook reversal pattern against parabolic move | Impulsive/Parabolic Market State | Reversal logic is "overrun"; pattern becomes a continuation flag. | `PARABOLIC_OVERRUN`, `MOMENTUM_OVERRUN` |
| **C3.003** | Local CHoCH (Change of Character) without HTF objective met | Price aiming for unmitigated HTF zone | "Lower High" is swept immediately; trend resumes to hit HTF target. | `INDUCED_CHOCH`, `UNMITIGATED_MAGNET` |
| **C3.004** | LTF Reversal in "Weak" / Mitigated Zone | HTF trend heavy and intact | LTF setup stalls and fails, serving as liquidity bucket for HTF move. | `WEAK_ZONE_REVERSAL`, `HTF_DOMINANCE` |
| **C3.005** | Massive exhaustion candle (Pinbar) at move end | Counter-trend entry on "rejection" | Price consolidates (flagging) then uses pinbar stops to launch next leg. | `PINBAR_FUEL`, `CLIMAX_VACUUM` |
| **C3.006** | S&P/DXY Divergence (SMT) signaling reversal | HTF structure allows further expansion | Price aligns with HTF trend after local divergence; continuation to new high/low. | `SMT_ALIGNMENT`, `INDICATOR_ILLUSION` |
| **C3.007** | Waiting for bearish candle close after parabolic move | Execution timing delay | Entry falls into the "flag" portion of a continuation pattern. | `PARABOLIC_OVERRUN`, `TIMING_DELAY` |
| **C3.008** | Waiting for oscillator crossover confirmation | Momentum reset period | Price expands structurally in original direction while indicator cools off. | `INDICATOR_RESET`, `DIVERGENCE_MIRAGE` |
| **C3.009** | Waiting for "safer" lower high retest | Strong trend continuation phase | The "retest" transforms into a continuation base; entry sells the breakout. | `RETEST_AS_BASE`, `COMPLEX_PULLBACK` |
| **C3.010** | Waiting for break of rejection wick low/high | Liquidity trapping mechanism | Price wicks the entry order to trap liquidity, then resumes trend. | `PINBAR_FUEL`, `INDUCTION_TRAP` |
| **C3.011** | Waiting for multi-timeframe alignment | Complex pullback nearing completion | LTF reversal confirmed as "aligned" exactly when HTF correction ends. | `COMPLEX_PULLBACK`, `HTF_DOMINANCE` |
| **C3.012** | Valid reversal trigger with clean close beyond neckline | Immediate rejection wick post-close | Stop-run in original direction; "Breakout" was a liquidity grab. | `NECKLINE_TRAP`, `FAKE_STRUCTURE_BREAK` |

---

## 4. JSON-Ready Schema (Mapping)

```json
{
  "failure_mining": {
    "topic": "C3_Continuation_Instead_of_Reversal",
    "version": "1.0",
    "schema": {
      "fields": ["id", "condition", "context", "outcome", "tags"],
      "enums": {
        "categories": ["MOMENTUM_OVERRUN", "INDUCTION_TRAP", "STRUCTURAL_MISALIGNMENT", "INDICATOR_ILLUSION"]
      }
    },
    "observations": [
      {
        "id": "C3.002",
        "category": "MOMENTUM_OVERRUN",
        "condition": "Textbook reversal pattern against parabolic move",
        "context": "Impulsive/Parabolic Market State",
        "outcome": "Reversal logic overrun; pattern becomes continuation flag",
        "tags": ["PARABOLIC_OVERRUN", "MOMENTUM_OVERRUN"]
      }
      // ... (repeat for all indexed IDs)
    ]
  }
}
```
