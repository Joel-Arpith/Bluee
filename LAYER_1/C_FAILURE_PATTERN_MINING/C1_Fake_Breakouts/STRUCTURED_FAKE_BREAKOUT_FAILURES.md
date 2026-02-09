# STRUCTURED FAILURE KNOWLEDGE: C1 — FAKE BREAKOUTS

## 1. Failure Categories & Enums

| Category | Description | Primary Tags |
| :--- | :--- | :--- |
| **LIQUIDITY_DYNAMIC** | Failures involving liquidity grabs, sweeps, and traps. | `LIQUIDITY_GRAB`, `RETEST_TRAP`, `HTF_COLLISION`, `BUFFER_TRAP` |
| **MOMENTUM_EXHAUSTION** | Failures where breakout energy is spent at the moment of entry. | `VOLUME_CLIMAX`, `CLEAN_CLOSE_TRAP`, `CONFIRMATION_LAG`, `EXHAUSTION_CANDLE` |
| **REGIME_CONSTRAINT** | Failures caused by underlying market environment or timing. | `LOW_VOLUME`, `ATR_LOW`, `OFF_SESSION`, `NEWS_SPIKE` |
| **STRUCTURAL_MISMATCH** | Failures due to timeframe or structure hierarchy conflicts. | `HTF_MISALIGNMENT`, `INTERNAL_STRUCTURE`, `COUNTER_TREND` |

---

## 2. Reusable Failure Tags

- `LIQUIDITY_GRAB`: Price breaches level solely to trigger stops and reverse.
- `VOLUME_CLIMAX`: Peak volume occurring on the breakout candle, indicating exhaustion.
- `RETEST_TRAP`: Price returns to broken level to trap retail "retest" traders.
- `HTF_COLLISION`: LTF breakout occurs directly into an HTF supply/demand barrier.
- `CLEAN_CLOSE_TRAP`: "Perfect" candle close beyond structure used to lure breakout buyers before reversal.
- `CONFIRMATION_LAG`: Entry occurs at the end of a move due to waiting for late indicator signals.
- `SESSION_DRAIN`: Breakout occurring in low-liquidity hours (Asia/Late NY) lacking follow-through.
- `ATR_LOW`: Low volatility environment prevents price expansion beyond the break.

---

## 3. Structured Observations

| ID | Condition | Context / Constraint | Outcome | Tags |
| :--- | :--- | :--- | :--- | :--- |
| **C1.001** | Low volume breakout beyond key resistance | Lateral consolidation with low participation | Price stalls within 1 candle, reverses aggressively into range. | `LOW_VOLUME`, `LIQUIDITY_GRAB` |
| **C1.002** | Large Marubozu candle breakout after 5+ trend candles | Extended trend reaching structural parity | Immediate volume climax followed by sharp reversal wiping gains. | `VOLUME_CLIMAX`, `EXHAUSTION_CANDLE` |
| **C1.003** | LTF breakout against High Timeframe (4H/1D) flow | Counter-trend momentum meeting HTF barrier | Stop run beyond level followed by collapse back into HTF trend. | `HTF_MISALIGNMENT`, `COUNTER_TREND` |
| **C1.004** | Breakout during multi-day ATR lows and ADX < 20 | Low market interest/volatility environment | Price closes beyond structure but fails to expand, drifting back into zone. | `ATR_LOW`, `REGIME_CONSTRAINT` |
| **C1.005** | Breakout candle closes with >25% upper wick | Breach fails to hold intraday momentum | Follow-through fails; price trades back into previous range. | `LIQUIDITY_GRAB`, `REJECTION_WICK` |
| **C1.006** | Internal/minor structure break during Late NY/Asia | Low-liquidity session timing | Clean close without retest, followed by slow bleed back into range. | `OFF_SESSION`, `SESSION_DRAIN` |
| **C1.007** | High-impact news spike breaking structure | Extreme volatility/event-driven liquidity | Brief breach followed by immediate V-reversal as liquidity is absorbed. | `NEWS_SPIKE`, `LIQUIDITY_GRAB` |
| **C1.008** | LTF breakout directly into HTF supply/demand zone | Price at terminal boundary of HTF expansion | Breakout acts as liquidity grab for HTF move; deep reversal occurs. | `HTF_COLLISION`, `LIQUIDITY_GRAB` |
| **C1.009** | Waiting for "textbook" retest of broken level | High-density retail stop cluster at retest zone | Deeper-than-expected reversal (stop run) back into range. | `RETEST_TRAP`, `LIQUIDITY_GRAB` |
| **C1.010** | Waiting for multiple indicator (RSI/EMA) alignments | Late-stage trend momentum | Entry at price climax/exhaustion point followed by reversal. | `CONFIRMATION_LAG`, `EXHAUSTION` |
| **C1.011** | Entry on fixed pip buffer beyond level | Attempting to avoid "early" breakout signals | Entry at the terminal point of a liquidity sweep (wick) into reversal. | `BUFFER_TRAP`, `LIQUIDITY_GRAB` |
| **C1.012** | Waiting for candle close during high velocity break | Momentum too fast for intra-bar entry | Entry at local exhaustion peak followed by immediate reversal. | `CANDLE_CLOSE_DELAY`, `MOMENTUM_EXHAUSTION` |
| **C1.013** | Rapid price expansion on low relative volume | High slippage/thin book environment | Liquidity hunt lacking sustained volume or follow-through. | `ATR_EXPANSION_ILLUSION`, `LOW_VOLUME` |

---

## 4. JSON-Ready Schema (Mapping)

```json
{
  "failure_mining": {
    "topic": "C1_Fake_Breakouts",
    "version": "1.0",
    "schema": {
      "fields": ["id", "condition", "context", "outcome", "tags"],
      "enums": {
        "categories": ["LIQUIDITY_DYNAMIC", "MOMENTUM_EXHAUSTION", "REGIME_CONSTRAINT", "STRUCTURAL_MISMATCH"]
      }
    },
    "observations": [
      {
        "id": "C1.001",
        "category": "REGIME_CONSTRAINT",
        "condition": "Low volume breakout beyond key resistance",
        "context": "Lateral consolidation with low participation",
        "outcome": "Aggressive reversal back into range",
        "tags": ["LOW_VOLUME", "LIQUIDITY_GRAB"]
      }
      // ... (repeat for all indexed IDs)
    ]
  }
}
```
