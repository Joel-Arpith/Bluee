# Wick-Only Liquidity Sweeps (Regime Analysis)

## Session-Based Observations

### Asia Session (00:00 - 08:00 GMT)
*   **Behavior**: High Failure Rate for Reversals.
*   **Observation**: Wick-only sweeps of previous day highs/lows during early Asia often fail to reverse the price. Instead, they act as "pauses" before price grinds through the wick to fill the full candle body.
*   **Failure Condition**: A wick sweep of a key level in Asia (00:00 - 02:00) is often "fake". Strategies relying on this signal for a daily reversal frequently suffer drawdown as London opens and drives through the wick.

### London Session (07:00 - 10:00 GMT)
*   **Behavior**: The "Turtle Soup" Prime Time.
*   **Observation**: Wick-only sweeps in London are the highest probability reversal signals, *provided* they sweep Asia High/Low or a key Daily level.
*   **Expansion Window**: 07:45 - 08:30 GMT. A sharp wick sweep here that immediately retracts is the "golden" signature.
*   **Failure Condition**: If the "wick" lingers. If price spends >15 mins trading *beyond* the level without rejecting, it's not a sweep; it's a breakout/acceptance.

### New York Session (12:00 - 15:00 GMT)
*   **Behavior**: Volatility-Dependent wicks.
*   **Observation**: NY wicks are often news-driven. A wick-only sweep on news (CPI/NFP) is valid *only if* the weekly range is exhausted.
*   **Failure Condition**: "Mid-Trend Wicks". In NY, a wick sweeping a session low during a strong uptrend is often just an entry for buyers (continuation), not a reversal signal for sellers. Fading these wicks leads to being run over by the "NY PM Trend".

## Regime-Conditioned Failures

### Volatility Regime: Low / Ranging
*   **Works In**: Range Extremes. The classic "look above and fail" (wick sweep) is the dominant setup in low-volatility, sideways markets.
*   **Fails In**: Mid-Range. Wicks forming in the middle of a consolidation are noise. They provide no directional bias and are often swept again.

### Volatility Regime: High / Trending
*   **Works In**: Counter-Trend *pullbacks*. A wick sweep of a *previous candle low* in an UPTREND is a strong continuation entry (buy the dip).
*   **Fails In**: Counter-Trend *Reversals*. Trying to short a wick sweep at the High of Day during a strong trend day (Expansion Regime) is a primary account killer. The wick is often filled, and price expands.

### Dead Zones & "Wick-Fills"
*   **The "Wick-Fill" Rule**: In strong momentum (Impulse Regime), a wick of >50% of the candle size is often "filled" (price returns to the end of the wick) within the next 2-3 candles.
*   **Dead Zone**: 10:30 - 12:00 GMT (Pre-NY). Wicks here are often just lack of volume, not true rejection.

## Logic Gates ("Works in X, Fails in Y")

| Condition | Works (Reversal/Reaction) | Fails (Fill/Breakout) |
| :--- | :--- | :--- |
| **Session** | London Open sweeping Asia | Asia sweeping Daily Levels |
| **Trend** | Sideways / Range Bound | Strong Impulse Trend |
| **Time** | 15-min rejection (< 2 candles) | Rejection takes > 1 hour |
| **Structure** | Sweep of Major Swing Point | Sweep of Minor Sub-structure |
