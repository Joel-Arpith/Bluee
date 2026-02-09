# Conflicting Regime: Failure Cases

## Distortion Principles
Conflicting Regime Signals occur when distinct market drivers (Timeframe, Volatility, Session) pull in opposite directions. The failure arises from **Selective Attention**: the trader picks the signal that confirms their bias and ignores the one that screams "Danger."

- **The Civil War**: When H4 says "Trend" and M15 says "Range," the market enters a state of high-friction chop.
- **The Cancellation Effect**: A Bullish Pattern + Bearish Momentum = Zero Edge. The signals cancel each other out, leaving only noise.

## HTF Trend vs LTF Range (The Timeframe War)
*   **The Scenario**: Daily Chart is in a strong Uptrend. M15 Chart is in a tight Range.
*   **The Conflict**: Trader blindly buys the M15 Range Support, citing "HTF Alignment."
*   **The Failure**: The HTF Trend is *valid*, but the LTF Range determines the *timing*. The price breaks the Range Support (Shakeout) to find liquidity for the Trend. The trader is stopped out just before the Trend resumes.

## Volatility vs Structure (The Fake Break)
*   **The Scenario**: Price breaks a key Swing High (Bullish Structure).
*   **The Conflict**: Volatility is dead (ADX < 15, Spread is stable).
*   **The Failure**: Structure promises "Expansion," but Volatility promises "Stagnation." Stagnation wins. The breakout has no follow-through and drifts back into the range, triggering a stop loss via time decay/whipsaw.

## Session vs Context (The Session Trap)
*   **The Scenario**: Overall Day is Bullish. New York Open flushes down aggressively.
*   **The Conflict**: Trader shorts the flush, citing "Session Momentum."
*   **The Failure**: The Day's Context (Bullish) overrides the Session's Open (Bearish Shakeout). The flush was a "Discount" for macro buyers. The trader sold the exact bottom of the daily profile.

## Regime Disable Conditions
**output = DISABLE_CONFLICT_TRADING** when:
1.  **Metric Divergence**: Price makes a Higher High, but Momentum Indicator makes a Lower High (Divergence = Weakness).
2.  **Timeframe Disagreement**: Trading Long on M5 while H1 is crossing below its 20EMA (Fighting the tide).
3.  **Signal Cancellation**: Entering a trade where one key filter (e.g., VWAP) is Red while another (e.g., Pivot) is Green.
