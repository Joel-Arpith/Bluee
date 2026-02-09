# STRUCTURED ASIA SESSION FAILURES

> **Role:** D_STRUCTURER
> **Topic:** TIME_AND_SESSION_BEHAVIOR
> **Focus:** Asia Session (D1)

## 1. Volatility & Range Traps
*Failures caused by misinterpreting low volatility as stability or opportunity.*

- **Condition:** Breakout attempt from ultra-tight compression (<10% ADR).
    - **Context:** [ASIA_STASIS] Lack of inertial volume to sustain escape velocity.
    - **Outcome:** Price stalls immediately outside range, drifts back to mean (False Breakout).
    - **Tags:** `[LOW_VOL]`, `[TRAP_BREAKOUT]`, `[ASIA_DRIFT]`

- **Condition:** Scalping entries inside a defined 15-pip range.
    - **Context:** [ALGO_CHOP] High-frequency wicking without structural progression.
    - **Outcome:** "Death by a thousand cuts" due to spread ratio vs. target size.
    - **Tags:** `[EXECUTION_DRAWDOWN]`, `[CHOP_RANGE]`

- **Condition:** Tight stop placement behind recent swing pivots.
    - **Context:** [THIN_LIQUIDITY] Random spread widening due to low participation.
    - **Outcome:** Stop triggered by bid/ask gap without actual price trade (Phantom Stop).
    - **Tags:** `[SPREAD_STOP]`, `[LIQUIDITY_GAP]`

- **Condition:** Expecting rejection from "obvious" support/resistance levels.
    - **Context:** [PASSIVE_DRIFT] Order flow is too thin to absorb or reject price violently.
    - **Outcome:** Price "oozes" through the level instead of bouncing, trapping limit orders.
    - **Tags:** `[OOZING_BREAK]`, `[LEVEL_FAILURE]`

## 2. Participation & Momentum Failures
*Failures caused by assuming presence of major market participants.*

- **Condition:** Entry on isolated high-momentum candle.
    - **Context:** [VACUUM_MOVE] Price jumping through gaps in the order book (no volume backing).
    - **Outcome:** Momentum dies instantly, retracing 100% of the candle within minutes.
    - **Tags:** `[VACUUM_SPIKE]`, `[NO_FOLLOW_THROUGH]`

- **Condition:** Clean, textbook chart patterns (Flags, Triangles).
    - **Context:** [RETAIL_BAIT] Absence of institutional algorithms invalidates technical geometry.
    - **Outcome:** Pattern boundaries are ignored; price drifts randomly through lines.
    - **Tags:** `[PATTERN_FAILURE]`, `[NO_ALGO]`

- **Condition:** Reaction to minor Asia economic data (e.g., secondary AUD/JPY prints).
    - **Context:** [NEWS_APATHY] Western desks are offline; liquidity does not step in.
    - **Outcome:** Zero follow-through; initial reaction creates a wick and returns to pre-news price.
    - **Tags:** `[NEWS_FADE]`, `[VOLUME_DIVERGENCE]`

## 3. Session Transition & Traps (Pre-London)
*Failures occurring in the transition zone before London Open.*

- **Condition:** Late Asia session aggressive move ("Pump/Dump").
    - **Context:** [PRE_LONDON_POSITIONING] Market makers validating liquidity before the real move.
    - **Outcome:** "Open Hook" reversal; price reverses immediately upon London Open.
    - **Tags:** `[LATE_ASIA_FAKE]`, `[SESSION_TRANSITION]`

- **Condition:** Holding a trade through Asia expecting expansion.
    - **Context:** [TIME_DECAY] Opportunity cost of time and swap fees.
    - **Outcome:** Decay/Swaps exceed the potential PnL of the move (Negative Expectancy).
    - **Tags:** `[HOLDING_COST]`, `[DEAD_MONEY]`

- **Condition:** Shorting a directional trend because "Asia always ranges".
    - **Context:** [TREND_EXTENSION] Rare high-volume Asia flows (often Policy driven).
    - **Outcome:** London accelerates the trend rather than reversing it, creating a runaway day.
    - **Tags:** `[TREND_MISMATCH]`, `[BIAS_ERROR]`

## 4. JSON-Ready Filters & Classifiers
*Standardized labels for algorithmic filtering.*

| Filter ID | Context Label | Volatility State | Actionable State |
| :--- | :--- | :--- | :--- |
| `ASIA_01` | `DRIFT_CHANNEL` | `COMPRESSED (<15% ADR)` | `WAIT_LONDON` |
| `ASIA_02` | `VACUUM_SPIKE` | `ERRATIC_WICKS` | `FADE_EXTREME` |
| `ASIA_03` | `NEWS_EVENT` | `TEMP_EXPANSION` | `IGNORE_NO_VOL` |
| `ASIA_04` | `PRE_LONDON_HOOK` | `DIRECTIONAL_PULSE` | `TRAP_ALERT` |

## 5. Global Failure Tags
`[ASIA_DRIFT]`
`[SPREAD_WIDENING]`
`[LIQUIDITY_VACUUM]`
`[SESSION_TRANSITION_TRAP]`
`[FALSE_STABILITY]`
