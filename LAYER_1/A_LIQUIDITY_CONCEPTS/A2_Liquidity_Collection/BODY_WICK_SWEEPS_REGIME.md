# Body + Wick Liquidity Sweeps (Regime Analysis)

## Definition
A "Body + Wick" sweep occurs when a candle *closes* beyond a liquidity level (body breach) but subsequent candles immediately reverse, proving the "breakout" was false. This is a stronger form of "trap" than a wick-only sweep because it convinces breakout traders to commit.

## Session-Based Observations

### Asia Session (00:00 - 08:00 GMT)
*   **Behavior**: The "Range Expansion" Trap.
*   **Observation**: Asia often sees a full body close outside the previous day's range (especially towards the end of the session). This looks like a breakout but is frequently a trap to induce early direction before London reverses it.
*   **Failure Condition**: A body close outside a range in *mid-Asia* (03:00-05:00) is rarely a true breakout. It usually marks the session High/Low before a reversion to the mean.

### London Session (07:00 - 10:00 GMT)
*   **Behavior**: The "Judas Swing" Confirmation.
*   **Observation**: London Open often pushes price *through* Asia levels with a body close on the 15m chart. This tricks traders into thinking the trend has started.
*   **Reversal Signal**: If the *very next* 15m candle engulfs the breakout candle (re-entering the range), this is a high-probability "Body Trap" reversal.
*   **Expansion Window**: 08:00 - 09:00 GMT.

### New York Session (12:00 - 15:00 GMT)
*   **Behavior**: Trend Continuation vs. Reversal.
*   **Observation**:
    *   **Reversal**: NY will often close a 1h body below a London Low to induce shorts, then aggressively reverse (the "2B" setup).
    *   **Continuation**: In a strong trend, a body close through a level is usually *valid* acceptance. Fading a body close in NY during a trend day is dangerous.

## Regime-Conditioned Failures

### Low Volatility / Ranging
*   **Works In**: Range Boundaries. A body close outside a well-defined range that lacks follow-through (volatility doesn't spike) is a classic deviation.
*   **Fails In**: Narrow Ranges. In very tight ranges, body closes are often just "drift" and don't signify a trap OR a breakout. They are noise.

### High Volatility / Trending
*   **Works In**: Deep Pullbacks. A body close below a Swing Low *within* an uptrend (complex correction) can tap deep liquidity before resuming the trend.
*   **Fails In**: Attempting to fade a breakout. If price closes a body outside a multi-day range with HIGH volume/displacement, it is NOT a sweep. It is a regime change (Trend Initiation). Treating this as a "Body Trap" leads to losses.

### Acceptance vs. Rejection Gates

| Feature | "Trap" (Sweep) | "True Breakout" (Acceptance) |
| :--- | :--- | :--- |
| **Follow-Through** | Next candle reverses/engulfs immediately | Next candle continues in breakout direction |
| **Retest** | Price falls back into range effortlessly | Price retests level and holds as support |
| **Speed** | Fast "V" shape recovery | Grind/Build-up or consolidated hold |
| **Time** | Occurs at Session Open/Close | Occurs at random times or on News |

## Logic Gates ("Works in X, Fails in Y")

| Condition | Works (Reversal) | Fails (Continuation) |
| :--- | :--- | :--- |
| **Session** | London Open (Fake Breakout of Asia) | NY PM Trend (Valid Breakout) |
| **Metric** | Instant Re-entry (Candle < 2) | Price holds outside > 3 Candles |
| **Volume** | High Vol on Reversal Candle | High Vol on Breakout Candle |
| **Context** | 15m/1h divergence from HTF | Alignment with HTF Momentum |
