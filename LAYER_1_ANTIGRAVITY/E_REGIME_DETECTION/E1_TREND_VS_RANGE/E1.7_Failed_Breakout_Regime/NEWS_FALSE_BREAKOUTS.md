# News-Triggered: Failed Breakout Regime

## Distortion Principles
A "Failed Breakout" (or Fakeout) occurs when price violates a significant structural level solely due to a momentary impulse of news volatility, rather than a genuine shift in value or order flow.

- **Impulse vs. Intent**: The move is driven by a vacuum of liquidity (thin order books) and algorithmic reaction speeds, not by committed buying/selling.
- **Liquidity Distortion**: During news, spreads widen and depth vanishes. A 50-lot order that usually moves price 1 pip might move it 10 pips, creating a false "break."

## News Spike Characteristics
*   **Timing**: Occurs within the first 60 seconds of a High/Medium impact release.
*   **Velocity**: Vertical displacement that leaves "gaps" in the chart (inefficiency).
*   **Reversion**: The price returns to the pre-spike origin within 5-15 minutes (V-Shape).

## Post-News Reversion
The rapid unraveling of a false break.
*   **The Trap**: Breakout traders enter on the spike.
*   **The Squeeze**: As spreads normalize and liquidity returns, the "air pocket" created by the spike is filled. Price drifts back into the range, triggering stops of the breakout buyers.

## Absorption Failure
When a level is breached but not accepted.
*   **Wick Rejection**: The candle closes back inside the range, leaving a long wick through the level.
*   **No Follow-through**: The breakout candle is immediately followed by an inside bar or a reversal candle.

## Regime Disable Conditions
**output = DISABLE_BREAKOUT_STRATEGIES** when:
1.  **News Spike**: Breakout occurs on the M1 candle of a news event. (Wait for M15 close).
2.  **V-Shape Return**: Price returns to the breakout level within 3 candles. (Treat as a range expansion, not a break).
3.  **Low Volume Break**: The breakout candle has lower volume than the average of the last 10 candles (no fuel).
